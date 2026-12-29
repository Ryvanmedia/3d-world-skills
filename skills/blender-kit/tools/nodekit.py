"""nodekit.py - small helpers that make Blender node materials and big instanced scenes short to write. Blender 4.2 or newer (tested in 5.3).

    m, g, b = principled('stone', Roughness=.6)      # fresh material, node writer, Principled BSDF
    g._set(b.inputs['Base Color'], g.mix(g.noise(g.pos(), 2.), (.2, .18, .15), (.3, .28, .24)))
    instancer('trees', protos, points, rot, scale, colour, pick, collection, 'tree_protos')     # thousands of copies, one object

Metres, z up. Texture files: set TEX to your own folder, or pass absolute paths."""
import bpy, math, os, numpy as np
from mathutils import Vector
TEX = os.environ.get('KIT_TEXTURES', '')

# ------------------------------------------------------------------ nodes
class NT:
    def __init__(s, tree, clear=False):
        s.t = tree
        if clear: tree.nodes.clear()
    def _set(s, sock, v):
        if v is None: return
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif isinstance(v, bpy.types.Node): s.t.links.new(v.outputs[0], sock)
        else:
            if hasattr(sock.default_value, '__len__') and not isinstance(sock.default_value, str) and len(sock.default_value) == 4 and len(v) == 3: v = (*v, 1)
            sock.default_value = v
    def n(s, typ, props=None, ins=None):
        nd = s.t.nodes.new(typ)
        for k, v in (props or {}).items(): setattr(nd, k, v)
        for k, v in (ins or {}).items(): s._set(nd.inputs[k], v)
        return nd
    def m(s, op, a, b=None, c=None, clamp=False):
        nd = s.t.nodes.new('ShaderNodeMath'); nd.operation = op; nd.use_clamp = clamp
        for i, v in enumerate((a, b, c)): s._set(nd.inputs[i], v)
        return nd.outputs[0]
    def mix(s, f, a, b, blend='MIX'):
        nd = s.t.nodes.new('ShaderNodeMix'); nd.data_type = 'RGBA'; nd.blend_type = blend; nd.clamp_factor = True
        s._set(nd.inputs[0], f); s._set(nd.inputs[6], a); s._set(nd.inputs[7], b); return nd.outputs[2]
    def mixf(s, f, a, b):
        nd = s.t.nodes.new('ShaderNodeMix'); nd.data_type = 'FLOAT'; s._set(nd.inputs[0], f); s._set(nd.inputs[2], a); s._set(nd.inputs[3], b); return nd.outputs[0]
    def ramp(s, f, stops, interp='LINEAR'):
        nd = s.t.nodes.new('ShaderNodeValToRGB'); s._set(nd.inputs[0], f); cr = nd.color_ramp; cr.interpolation = interp
        while len(cr.elements) > 1: cr.elements.remove(cr.elements[-1])
        cr.elements[0].position = stops[0][0]; cr.elements[0].color = (*stops[0][1], 1)
        for p, c in stops[1:]: e = cr.elements.new(p); e.color = (*c, 1)
        return nd.outputs[0]
    def rng(s, v, a, b, c=0., d=1., smooth=False):
        nd = s.t.nodes.new('ShaderNodeMapRange'); nd.interpolation_type = 'SMOOTHSTEP' if smooth else 'LINEAR'
        for i, x in enumerate((v, a, b, c, d)): s._set(nd.inputs[i], x)
        return nd.outputs[0]
    def noise(s, vec, scale, detail=2., rough=.5, dist=0.):
        nd = s.n('ShaderNodeTexNoise', None, {'Vector': vec, 'Scale': scale, 'Detail': detail, 'Roughness': rough, 'Distortion': dist}); return nd.outputs[0]
    def pos(s): return s.t.nodes.new('ShaderNodeNewGeometry').outputs['Position']
    def dist(s): return s.t.nodes.new('ShaderNodeCameraData').outputs['View Distance']
    def attr(s, name, out='Color', typ='GEOMETRY'):
        nd = s.t.nodes.new('ShaderNodeAttribute'); nd.attribute_name = name; nd.attribute_type = typ; return nd.outputs[out]
    def xyz(s, v): nd = s.n('ShaderNodeSeparateXYZ', None, {0: v}); return nd.outputs
    def img(s, name, vec, cs='sRGB', box=True, interp='Linear', ext='REPEAT'):
        nd = s.t.nodes.new('ShaderNodeTexImage'); nd.image = image(name, cs); nd.interpolation = interp; nd.extension = ext
        if box: nd.projection = 'BOX'; nd.projection_blend = .3
        s._set(nd.inputs[0], vec); return nd.outputs[0]
    def scale(s, v, k):
        nd = s.t.nodes.new('ShaderNodeVectorMath'); nd.operation = 'SCALE'; s._set(nd.inputs[0], v); s._set(nd.inputs[3], k); return nd.outputs[0]
    def lum(s, c): nd = s.n('ShaderNodeRGBToBW', None, {0: c}); return nd.outputs[0]

def image(name, cs='sRGB'):
    b = os.path.basename(name); im = bpy.data.images.get(b)
    if im is None: im = bpy.data.images.load(name if os.path.isabs(name) else f'{TEX}/{name}')
    im.colorspace_settings.name = cs; return im

def principled(name, **kw):
    """fresh material -> (mat, NT, principled node)"""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; g = NT(m.node_tree, True)
    o = g.n('ShaderNodeOutputMaterial'); b = g.n('ShaderNodeBsdfPrincipled'); g.t.links.new(b.outputs[0], o.inputs[0])
    for k, v in kw.items(): g._set(b.inputs[k.replace('_', ' ')], v)
    return m, g, b

def plain(name, col, rough=.6, metal=0., spec=None):
    m, g, b = principled(name, Base_Color=col, Roughness=rough, Metallic=metal)
    if spec is not None: b.inputs['Specular IOR Level'].default_value = spec
    return m

# ------------------------------------------------------------------ mesh accumulator
class Acc:
    """collects polygons with per-face material, tint (rgb), rnd (float) and per-corner uv; builds one mesh fast"""
    def __init__(s): s.v = []; s.f = []; s.mi = []; s.tint = []; s.rnd = []; s.uv = []; s.nv = 0; s.mats = []; s.ix = {}
    def mat(s, m):
        if m.name not in s.ix: s.ix[m.name] = len(s.mats); s.mats.append(m)
        return s.ix[m.name]
    def face(s, pts, m, tint=(1, 1, 1), rnd=0., uv=None):
        k = len(pts); s.v.extend(pts); s.f.append(tuple(range(s.nv, s.nv + k))); s.nv += k
        s.mi.append(s.mat(m)); s.tint.append(tint); s.rnd.append(rnd); s.uv.extend(uv if uv else [(0, 0)] * k)
    def box(s, c, U, V, hu, hv, z0, z1, m, tint=(1, 1, 1), rnd=0., bottom=True, top=True, mtop=None):
        """oriented box; c, U, V are 2D (x, y) tuples"""
        P = [(c[0] + U[0] * a * hu + V[0] * b * hv, c[1] + U[1] * a * hu + V[1] * b * hv) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        if U[0] * V[1] - U[1] * V[0] < 0: P = P[::-1]
        for i in range(4):
            a, b = P[i], P[(i + 1) % 4]; w = math.hypot(b[0] - a[0], b[1] - a[1]); h = z1 - z0
            s.face([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], m, tint, rnd, [(0, 0), (w, 0), (w, h), (0, h)])
        if top: s.face([(*p, z1) for p in P], mtop or m, tint, rnd, [(p[0], p[1]) for p in P])
        if bottom: s.face([(*p, z0) for p in P[::-1]], m, tint, rnd)
    def prism(s, pts, z0, z1, m, tint=(1, 1, 1), rnd=0., top=None, bottom=None):
        n = len(pts)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]; w = math.hypot(b[0] - a[0], b[1] - a[1])
            s.face([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], m, tint, rnd, [(0, 0), (w, 0), (w, z1 - z0), (0, z1 - z0)])
        if top: s.face([(*p, z1) for p in pts], top, tint, rnd, [tuple(p) for p in pts])
        if bottom: s.face([(*p, z0) for p in pts[::-1]], bottom, tint, rnd)
    def tris(s, V2, T, z, m, tint=(1, 1, 1), rnd=0.):
        for t in T: s.face([(V2[i][0], V2[i][1], z) for i in t], m, tint, rnd, [tuple(V2[i]) for i in t])
    def mesh(s, name, smooth=False):
        me = bpy.data.meshes.new(name); nf = len(s.f); lens = np.fromiter((len(f) for f in s.f), np.int32, nf)
        me.vertices.add(s.nv); me.vertices.foreach_set('co', np.asarray(s.v, np.float32).ravel())
        me.loops.add(int(lens.sum())); me.loops.foreach_set('vertex_index', np.arange(s.nv, dtype=np.int32))
        me.polygons.add(nf); me.polygons.foreach_set('loop_start', np.concatenate(([0], np.cumsum(lens)[:-1])).astype(np.int32))
        me.polygons.foreach_set('material_index', np.asarray(s.mi, np.int32))
        for m in s.mats: me.materials.append(m)
        uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', np.asarray(s.uv, np.float32).ravel())
        a = me.attributes.new('tint', 'FLOAT_COLOR', 'FACE'); t = np.ones((nf, 4), np.float32); t[:, :3] = s.tint; a.data.foreach_set('color', t.ravel())
        a = me.attributes.new('rnd', 'FLOAT', 'FACE'); a.data.foreach_set('value', np.asarray(s.rnd, np.float32))
        me.polygons.foreach_set('use_smooth', np.full(nf, smooth)); me.update(calc_edges=True); me.validate(); return me
    def obj(s, name, col, smooth=False):
        o = bpy.data.objects.new(name, s.mesh(name, smooth)); col.objects.link(o); return o

# ------------------------------------------------------------------ instancing on points (Geometry Nodes, same pattern as the older instancers)
def instancer(name, protos, pts, rot, scl, icol, pick, col, proto_col):
    """protos: list of objects (one collection). pts Nx3, rot Nx3 euler, scl Nx3, icol Nx3, pick N ints."""
    pc = bpy.data.collections.get(proto_col) or bpy.data.collections.new(proto_col)
    for i, o in enumerate(protos):
        for c in list(o.users_collection): c.objects.unlink(o)
        o.name = f'{proto_col}_{i:02d}'; pc.objects.link(o)          # collection info sorts children by name
    me = bpy.data.meshes.new(name); n = len(pts); me.vertices.add(n); me.vertices.foreach_set('co', np.asarray(pts, np.float32).ravel())
    def at(nm, ty, key, arr): a = me.attributes.new(nm, ty, 'POINT'); a.data.foreach_set(key, arr)
    at('rot', 'FLOAT_VECTOR', 'vector', np.asarray(rot, np.float32).ravel()); at('scl', 'FLOAT_VECTOR', 'vector', np.asarray(scl, np.float32).ravel())
    c4 = np.ones((n, 4), np.float32); c4[:, :3] = icol; at('icol', 'FLOAT_COLOR', 'color', c4.ravel()); at('pick', 'INT', 'value', np.asarray(pick, np.int32))
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    ng = bpy.data.node_groups.new(name + '_gn', 'GeometryNodeTree'); g = NT(ng)
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gi, go = g.n('NodeGroupInput'), g.n('NodeGroupOutput'); ci = g.n('GeometryNodeCollectionInfo', {'transform_space': 'ORIGINAL'})
    ci.inputs['Collection'].default_value = pc; ci.inputs['Separate Children'].default_value = True; ci.inputs['Reset Children'].default_value = True
    def na(nm, ty): a = g.n('GeometryNodeInputNamedAttribute', {'data_type': ty}); a.inputs['Name'].default_value = nm; return a.outputs[0]
    er = g.n('FunctionNodeEulerToRotation', None, {0: na('rot', 'FLOAT_VECTOR')})
    ip = g.n('GeometryNodeInstanceOnPoints'); L = ng.links.new
    L(gi.outputs[0], ip.inputs['Points']); L(ci.outputs[0], ip.inputs['Instance']); ip.inputs['Pick Instance'].default_value = True
    L(na('pick', 'INT'), ip.inputs['Instance Index']); L(er.outputs[0], ip.inputs['Rotation']); L(na('scl', 'FLOAT_VECTOR'), ip.inputs['Scale']); L(ip.outputs[0], go.inputs[0])
    md = o.modifiers.new('instances', 'NODES'); md.node_group = ng; return o
def icol(g): return g.attr('icol', 'Color', 'INSTANCER')

def hexc(h):
    h = h.lstrip('#'); f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
