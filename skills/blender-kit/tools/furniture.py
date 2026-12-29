"""furniture.py - outdoor furniture and soft goods built from numbers: umbrella, sun lounger with cushions, rattan, fabric, piping, wrinkles.
Every builder returns a mesh in its own frame: x width, y depth (+y = back or head end), z up, base at z = 0. Metres.
Optional photo textures: put rough_linen_diff_2k.jpg and painted_concrete_diff_2k.jpg (both CC0 on Poly Haven) in the folder KIT_TEXTURES points to."""
import os
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix

PH = os.environ.get('KIT_TEXTURES', '')
def has(name): return bool(PH) and os.path.exists(os.path.join(PH, name))


# ---------------------------------------------------------------- mesh plumbing
class B:
    def __init__(s): s.V = []; s.F = []; s.M = []
    def add(s, verts, faces, mat=0):
        o = len(s.V); s.V += [tuple(map(float, v)) for v in verts]
        s.F += [tuple(int(i) + o for i in f) for f in faces]
        s.M += ([mat] * len(faces) if isinstance(mat, int) else list(mat))
    def add_bm(s, bm, mat=0, M=None):
        if M is not None: bm.transform(M)
        bm.verts.index_update(); s.add([v.co[:] for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces], mat); bm.free()
    def mesh(s, name, smooth=True, angle=40):
        me = bpy.data.meshes.new(name); me.from_pydata(s.V, [], s.F); me.update()
        if s.M: me.polygons.foreach_set('material_index', s.M)
        if smooth:
            me.shade_smooth()
            if angle: me.set_sharp_from_angle(angle=math.radians(angle))
        return me


def T(loc=(0, 0, 0), rot=(0, 0, 0), scale=None):
    M = Matrix.Translation(Vector(loc)) @ (Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X'))
    if scale: M = M @ Matrix.Diagonal((*scale, 1))
    return M


def xf(verts, M):
    return [tuple(M @ Vector(v)) for v in verts]


def rbox(sx, sy, sz, r, seg=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    r = min(r, min(sx, sy, sz) / 2 - 1e-4)
    if r > 0: bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges), offset=r, segments=seg, affect='EDGES', profile=0.5, clamp_overlap=True)
    return bm


def cyl(r0, r1, h, n=16, cap=True):
    V = []; F = []
    for k in range(n):
        a = 2 * math.pi * k / n; V += [(r0 * math.cos(a), r0 * math.sin(a), 0), (r1 * math.cos(a), r1 * math.sin(a), h)]
    for k in range(n):
        j = (k + 1) % n; F.append((2 * k, 2 * j, 2 * j + 1, 2 * k + 1))
    if cap: F += [tuple(2 * k for k in range(n))[::-1], tuple(2 * k + 1 for k in range(n))]
    return V, F


def tube(path, radius, n=8):
    """sweep a circle along a polyline (list of 3D points)"""
    P = [Vector(p) for p in path]; V = []; F = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        a = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)); u = t.cross(a).normalized(); w = t.cross(u)
        r = radius(i / (len(P) - 1)) if callable(radius) else radius
        for k in range(n):
            th = 2 * math.pi * k / n; V.append(tuple(p + r * (math.cos(th) * u + math.sin(th) * w)))
    for i in range(len(P) - 1):
        for k in range(n):
            j = (k + 1) % n; F.append((i * n + k, i * n + j, (i + 1) * n + j, (i + 1) * n + k))
    F.append(tuple(range(n))[::-1]); F.append(tuple((len(P) - 1) * n + k for k in range(n)))
    return V, F


def superq(a, b, c, e1, e2, nu=40, nv=20, bulge=0.0, flat_bottom=False):
    """superellipsoid; bulge puffs the top and bottom like a cushion"""
    C = lambda w, m: math.copysign(abs(math.cos(w)) ** m, math.cos(w))
    S = lambda w, m: math.copysign(abs(math.sin(w)) ** m, math.sin(w))
    V = []; F = []
    for j in range(1, nv):
        v = -math.pi / 2 + math.pi * j / nv
        for i in range(nu):
            u = -math.pi + 2 * math.pi * i / nu
            x, y, z = a * C(v, e1) * C(u, e2), b * C(v, e1) * S(u, e2), c * S(v, e1)
            if bulge: z += math.copysign(bulge * max(0, 1 - (x / a) ** 2) * max(0, 1 - (y / b) ** 2), z) * abs(S(v, .6))
            if flat_bottom and z < 0: z *= .55
            V.append((x, y, z))
    V.append((0, 0, -c * (.55 if flat_bottom else 1) - (bulge if not flat_bottom else 0))); V.append((0, 0, c + bulge))
    bot, top = len(V) - 2, len(V) - 1
    for j in range(nv - 2):
        for i in range(nu):
            k = (i + 1) % nu; F.append((j * nu + i, j * nu + k, (j + 1) * nu + k, (j + 1) * nu + i))
    for i in range(nu):
        k = (i + 1) % nu; F.append((bot, k, i)); F.append((top, (nv - 2) * nu + i, (nv - 2) * nu + k))
    return V, F


# ---------------------------------------------------------------- materials
def _img(path, non_color=False):
    im = bpy.data.images.load(path, check_existing=True)
    if non_color: im.colorspace_settings.name = 'Non-Color'
    return im


def new_mat(name):
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); out.location = (600, 0)
    return m, nt, out


def principled(nt, color=(.8, .8, .8), rough=.5, metal=0.0, **kw):
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    for k, v in kw.items():
        inp = b.inputs.get(k)
        if inp is None: continue
        inp.default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 else v
    return b


def L(nt, a, b, ai=0, bi=0):
    nt.links.new(a.outputs[ai] if isinstance(ai, int) or isinstance(ai, str) else ai, b.inputs[bi] if isinstance(bi, (int, str)) else bi)


def photo(nt, name, noise_scale):
    """a box-projected photo if you have it, otherwise noise that does the same job from a metre away"""
    if has(name): it = nt.nodes.new('ShaderNodeTexImage'); it.image = _img(os.path.join(PH, name)); it.projection = 'BOX'; it.projection_blend = .3; return it
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise_scale; n.inputs['Detail'].default_value = 4.; return n


def fabric_bump(nt, scale=6.0, strength=.35, coords='Object'):
    """woven-linen bump (a linen photo when KIT_TEXTURES has one, else fine noise), box-projected in object space"""
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale,) * 3
    L(nt, tc, mp, coords, 'Vector')
    it = photo(nt, 'rough_linen_diff_2k.jpg', 90.)
    L(nt, mp, it, 0, 'Vector')
    bw = nt.nodes.new('ShaderNodeRGBToBW'); L(nt, it, bw)
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength; bp.inputs['Distance'].default_value = .003
    L(nt, bw, bp, 0, 'Height')
    return bp


def mat_fabric(name, color, rough=.85, sheen=.6, scale=6.0, instancer_color=False, stripes=None, stripe_axis='Z', stripe_w=.09):
    m, nt, out = new_mat(name)
    b = principled(nt, color, rough, **{'Sheen Weight': sheen, 'Sheen Roughness': .35})
    if instancer_color:
        at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_type = 'INSTANCER'; at.attribute_name = 'icol'
        L(nt, at, b, 'Color', 'Base Color')
    if stripes:
        tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); L(nt, tc, sx, 'Object', 0)
        dv = nt.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = stripe_w * len(stripes)
        L(nt, sx, dv, stripe_axis, 0)
        fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'; L(nt, dv, fr)
        cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
        els = cr.color_ramp.elements
        while len(els) < len(stripes): els.new(0)
        for i, c in enumerate(stripes): els[i].position = i / len(stripes); els[i].color = (*c, 1)
        L(nt, fr, cr); L(nt, cr, b, 'Color', 'Base Color')
    bp = fabric_bump(nt, scale); L(nt, bp, b, 'Normal', 'Normal')
    src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].is_linked else None
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.5; nz.inputs['Detail'].default_value = 3
    tco = nt.nodes.new('ShaderNodeTexCoord'); L(nt, tco, nz, 'Object', 'Vector')
    vr = nt.nodes.new('ShaderNodeMapRange'); vr.inputs['To Min'].default_value = .9; vr.inputs['To Max'].default_value = 1.07; L(nt, nz, vr, 'Fac', 'Value')
    ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 6; ao.inputs['Distance'].default_value = .12
    am = nt.nodes.new('ShaderNodeMapRange'); am.inputs['To Min'].default_value = .62; am.inputs['To Max'].default_value = 1.0; L(nt, ao, am, 'AO', 'Value')
    k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; L(nt, vr, k, 'Result', 0); L(nt, am, k, 'Result', 1)
    mul = nt.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1
    if src is not None: nt.links.new(src, mul.inputs['A'])
    else: mul.inputs['A'].default_value = (*color, 1)
    cc = nt.nodes.new('ShaderNodeCombineColor'); [L(nt, k, cc, 0, i) for i in range(3)]; L(nt, cc, mul, 0, 'B'); nt.links.new(mul.outputs[2], b.inputs['Base Color'])
    L(nt, b, out)
    return m


def mat_paint(name, color, rough=.35, metal=0.0, coat=0.0, bump=0.0):
    m, nt, out = new_mat(name)
    b = principled(nt, color, rough, metal, **{'Coat Weight': coat, 'Coat Roughness': .08})
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 180; n.inputs['Detail'].default_value = 4
        tc = nt.nodes.new('ShaderNodeTexCoord'); L(nt, tc, n, 'Object', 'Vector')
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .001
        L(nt, n, bp, 'Fac', 'Height'); L(nt, bp, b, 'Normal', 'Normal')
        # faint roughness break-up so painted metal does not read as plastic
        rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = rough * .8; rr.inputs['To Max'].default_value = rough * 1.25
        L(nt, n, rr, 'Fac', 'Value'); L(nt, rr, b, 'Result', 'Roughness')
    L(nt, b, out); return m


def mat_rattan(name, color):
    """woven rattan: two crossing wave textures drive colour variation and bump"""
    m, nt, out = new_mat(name)
    b = principled(nt, color, .7, **{'Sheen Weight': .2})
    tc = nt.nodes.new('ShaderNodeTexCoord')
    waves = []
    for rot in (0.0, math.pi / 2):
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, rot); mp.inputs['Scale'].default_value = (1, 1, 1)
        L(nt, tc, mp, 'Object', 'Vector')
        w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'X' if rot == 0 else 'Z'; w.inputs['Scale'].default_value = 28
        w.inputs['Distortion'].default_value = 1.5; w.inputs['Detail'].default_value = 2
        L(nt, mp, w, 'Vector', 'Vector'); waves.append(w)
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; L(nt, waves[0], mx, 'Fac', 0); L(nt, waves[1], mx, 'Fac', 1)
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .006; L(nt, mx, bp, 0, 'Height')
    mr = nt.nodes.new('ShaderNodeMix'); mr.data_type = 'RGBA'; mr.inputs['A'].default_value = (*[c * .55 for c in color], 1); mr.inputs['B'].default_value = (*color, 1)
    L(nt, mx, mr, 0, 'Factor'); L(nt, mr, b, 'Result', 'Base Color'); L(nt, bp, b, 'Normal', 'Normal'); L(nt, b, out)
    return m


# ---------------------------------------------------------------- props
def umbrella(name, R=1.6, apex=3.2, ribs=16, fringe=True):
    """scalloped market umbrella: striped canopy (mat 0 colour / 1 white), valance with scallops, fringe (2), pole + finial (3), base (4)"""
    bd = B(); per = 8; N = ribs * per; rings = 12; z_edge = apex - .82
    V = []; F = []; M = []
    for i in range(rings + 1):
        r = R * i / rings
        for k in range(N):
            th = 2 * math.pi * k / N; f = (k % per) / per
            sag = .07 * (r / R) ** 1.2 * math.sin(math.pi * f)
            z = apex - .82 * (r / R) ** 1.1 - sag
            rr = r * (1 - .012 * math.sin(math.pi * f))
            V.append((rr * math.cos(th), rr * math.sin(th), z))
    for i in range(rings):
        for k in range(N):
            j = (k + 1) % N; F.append((i * N + k, i * N + j, (i + 1) * N + j, (i + 1) * N + k)); M.append((k // per) % 2)
    bd.add(V, F, M)
    # valance: hangs from the canopy edge, scalloped bottom edge
    V = []; F = []; M = []; rows = 6
    for rw in range(rows + 1):
        t = rw / rows
        for k in range(N):
            th = 2 * math.pi * k / N; f = (k % per) / per
            sc = .15 * math.sin(math.pi * f) if k % per else 0.0
            z = z_edge - .07 * math.sin(math.pi * f) * 1.0 - t * (.17 + sc)
            r = R * (1 - .012 * math.sin(math.pi * f)) + .01
            V.append((r * math.cos(th), r * math.sin(th), z))
    for rw in range(rows):
        for k in range(N):
            j = (k + 1) % N; F.append((rw * N + k, rw * N + j, (rw + 1) * N + j, (rw + 1) * N + k)); M.append((k // per) % 2)
    bd.add(V, F, M)
    if fringe:
        V = []; F = []; cnt = 0; rnd = random.Random(7)
        n_f = int(2 * math.pi * R / .022)
        for q in range(n_f):
            th = 2 * math.pi * q / n_f; kf = th / (2 * math.pi) * N; f = (kf % per) / per
            zb = z_edge - .07 * math.sin(math.pi * f) - .17 - .15 * math.sin(math.pi * f)
            r = R * (1 - .012 * math.sin(math.pi * f)) + .012; ln = .13 + .03 * rnd.random()
            c, s = math.cos(th), math.sin(th); tx, ty = -s * .004, c * .004
            for k in range(4):
                V.append((r * c + (tx if k in (1, 2) else -tx), r * s + (ty if k in (1, 2) else -ty), zb if k < 2 else zb - ln))
            F.append((cnt, cnt + 1, cnt + 2, cnt + 3)); cnt += 4
        bd.add(V, F, 2)
    # ribs, hub, pole, finial, weighted base
    for k in range(ribs):
        th = 2 * math.pi * k / ribs
        p = [(R * .98 * i / 6 * math.cos(th), R * .98 * i / 6 * math.sin(th), apex - .82 * (i / 6) ** 1.1 - .03) for i in range(7)]
        v, f = tube(p, .008, 5); bd.add(v, f, 3)
    v, f = cyl(.028, .026, apex + .05, 14); bd.add(v, f, 3)
    v, f = cyl(.05, .05, .14, 14); bd.add(xf(v, T((0, 0, apex - .55))), f, 3)
    v, f = superq(.05, .05, .07, 1, 1, 14, 8); bd.add(xf(v, T((0, 0, apex + .14))), f, 3)
    v, f = cyl(.02, .002, .12, 8); bd.add(xf(v, T((0, 0, apex + .2))), f, 3)
    bm = rbox(.5, .5, .09, .03, 2); bd.add_bm(bm, 4, T((0, 0, .045)))
    return bd.mesh(name, angle=60)


def lounger_frame(name):
    """white powder-coated aluminium chaise frame, head end at +Y, matching the web chaise footprint"""
    bd = B()
    for sx in (-.34, .34):
        path = [(sx, -1.06, .3), (sx, .22, .3), (sx, .3, .34), (sx, .82, .86)]
        bm = None
        for a, b2 in zip(path[:-1], path[1:]):
            a, b2 = Vector(a), Vector(b2); d = b2 - a; L_ = d.length
            box = rbox(.05, L_ + .03, .065, .012, 2)
            ang = math.atan2(d.z, d.y)
            bd.add_bm(box, 0, T(((a + b2) / 2), (ang, 0, 0)))
        for ly in (-.98, .12):
            bd.add_bm(rbox(.05, .05, .3, .01, 2), 0, T((sx, ly, .15)))
        bd.add_bm(rbox(.05, .05, .52, .01, 2), 0, T((sx, .6, .38), (-.55, 0, 0)))
    # slats under the seat and up the back
    for i in range(14):
        y = -1.0 + i * .088
        bd.add_bm(rbox(.66, .055, .018, .006, 1), 0, T((0, y, .33)))
    for i in range(6):
        t = (i + .5) / 6; p = Vector((0, .3, .34)).lerp(Vector((0, .8, .84)), t)
        bd.add_bm(rbox(.66, .055, .018, .006, 1), 0, T((p.x, p.y, p.z + .01), (math.radians(45), 0, 0)))
    # small wheels at the head end
    for sx in (-.34, .34):
        v, f = cyl(.07, .07, .035, 18); bd.add(xf(v, T((sx + (.035 if sx > 0 else -.035), .12, .07), (0, math.pi / 2, 0))), f, 1)
    return bd.mesh(name, angle=45)


def lounger_cushion(name):
    """thick seat pad + back pad (mat 0), piping implied by the superellipse edge"""
    bd = B()
    v, f = superq(.33, .64, .055, .22, .12, 48, 14, bulge=.012); bd.add(xf(v, T((0, -.42, .405))), f, 0)
    v, f = superq(.33, .3, .05, .22, .12, 44, 14, bulge=.012); bd.add(xf(v, T((0, .575, .64), (math.radians(45), 0, 0))), f, 0)
    for dz in (.04, -.04):
        v, f = piping_loop(.33, .64, .12, dz, .006, 72); bd.add(xf(v, T((0, -.42, .405))), f, 0)
        v, f = piping_loop(.33, .3, .12, dz, .006, 56); bd.add(xf(v, T((0, .575, .64), (math.radians(45), 0, 0))), f, 0)
    return bd.mesh(name, angle=0)


def lounger_pillow(name):
    v, f = superq(.24, .09, .14, .35, .25, 40, 18, bulge=.0)
    bd = B(); bd.add(xf(v, T((0, .86, .9), (math.radians(-40), 0, 0))), f, 0)
    return bd.mesh(name, angle=0)


def srgb(*c):
    return tuple(((x / 255) / 12.92) if x / 255 <= .04045 else (((x / 255) + .055) / 1.055) ** 2.4 for x in c)


def piping_loop(a, b, e2, z, r=.007, n=96, out=.004):
    """welt cord around a superellipse outline at height z"""
    C = lambda w, m: math.copysign(abs(math.cos(w)) ** m, math.cos(w)); S = lambda w, m: math.copysign(abs(math.sin(w)) ** m, math.sin(w))
    pts = [((a + out) * C(u, e2), (b + out) * S(u, e2), z) for u in [-math.pi + 2 * math.pi * i / n for i in range(n + 1)]]
    return tube(pts, r, 6)


def soft_detail(obj, strength=.006, size=.1, levels=1):
    """subdivide and add fine wrinkles/puckering to upholstery"""
    sm = obj.modifiers.new('subdiv', 'SUBSURF'); sm.levels = levels; sm.render_levels = levels
    tx = bpy.data.textures.get(f'wrinkle_{size}') or bpy.data.textures.new(f'wrinkle_{size}', 'CLOUDS')
    tx.noise_scale = size; tx.noise_depth = 2; tx.noise_basis = 'ORIGINAL_PERLIN'
    dm = obj.modifiers.new('wrinkles', 'DISPLACE'); dm.texture = tx; dm.strength = strength; dm.mid_level = .5; dm.texture_coords = 'LOCAL'
