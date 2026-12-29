"""plants.py - turn grow_tree.py results into Blender objects with leaf, bark and petal materials.

    import plants
    plants.tree('live_oak', seed=7, collection=col, at=(0, 0, 0))            # one tree, every leaf modelled
    protos = plants.variants([('mahogany', 1), ('mahogany', 2)], detail=.85) # meshes ready for nodekit.instancer
    plants.low('hedge', 3)                                                   # hedge, mound, cover, grass, strap
Every seed is a different plant. Light: leaves get their colour from a tone per leaf that is darker deep in the crown, plus light through the leaf."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nodekit import *
import grow_tree as G
_m = {}
def bark(name, dark, light, scale=7.):
    if name in _m: return _m[name]
    m, g, b = principled(name, Roughness=.92); u = g.t.nodes.new('ShaderNodeUVMap'); u.uv_map = 'bark'; X = g.xyz(u.outputs[0]); v = g.n('ShaderNodeCombineXYZ', None, {0: g.m('MULTIPLY', X[0], 5.), 1: g.m('MULTIPLY', X[1], 1.1)}).outputs[0]; n1 = g.noise(v, scale, 6., .7); n2 = g.noise(g.pos(), 1.3, 3.); r = g.attr('rad')
    c = g.mix(g.rng(n1, .34, .66), dark, light); c = g.mix(g.m('MULTIPLY', g.rng(n2, .5, .72), .35), c, (.10, .115, .07)); g._set(b.inputs['Base Color'], c); g._set(b.inputs['Normal'], g.n('ShaderNodeBump', None, {'Strength': .9, 'Distance': .022, 'Height': n1}).outputs[0]); b.inputs['Specular IOR Level'].default_value = .2; _m[name] = m; return m
def foliage(name, ramp, trans, gloss=.42, back=1.25):
    """thin leaf: colour from a tone per leaf (attribute 'tone'), a little gloss on top, light through from behind"""
    if name in _m: return _m[name]
    m, g, b = principled(name, Roughness=gloss); t = g.lum(g.attr('tone')); oi = g.n('ShaderNodeObjectInfo').outputs['Random']; k = g.m('ADD', g.m('MULTIPLY', t, .82), g.m('MULTIPLY', oi, .18)); c = g.ramp(k, ramp); g._set(b.inputs['Base Color'], c); b.inputs['Specular IOR Level'].default_value = .35
    tr = g.n('ShaderNodeBsdfTranslucent', None, {'Color': g.mix(1., c, (back, back * .98, back * .55 if ramp[0][1][1] > ramp[0][1][0] else back), 'MULTIPLY')}); mx = g.n('ShaderNodeMixShader', None, {0: trans}); g.t.links.new(b.outputs[0], mx.inputs[1]); g.t.links.new(tr.outputs[0], mx.inputs[2]); o = [n for n in g.t.nodes if n.type == 'OUTPUT_MATERIAL'][0]; g.t.links.new(mx.outputs[0], o.inputs[0]); _m[name] = m; return m
OAK = [(0, (.030, .050, .014)), (.35, (.048, .080, .020)), (.7, (.074, .116, .030)), (.92, (.115, .150, .045)), (1, (.165, .170, .070))]
MAH = [(0, (.036, .066, .015)), (.4, (.062, .110, .024)), (.75, (.098, .155, .038)), (1, (.165, .210, .065))]
PINK = [(0, (.44, .135, .34)), (.25, (.56, .215, .455)), (.55, (.67, .325, .565)), (.82, (.77, .47, .68)), (1, (.86, .65, .80))]
def mats(sp):
    if sp == 'trumpet_tree': return bark('bark_trumpet', (.030, .025, .022), (.115, .098, .084)), foliage('leaf_trumpet', MAH, .40)
    if sp == 'live_oak': return bark('bark_oak', (.034, .030, .026), (.135, .122, .106)), foliage('leaf_oak', OAK, .36)
    return bark('bark_mahogany', (.045, .036, .030), (.150, .125, .102)), foliage('leaf_mahogany', MAH, .38)
def mesh(name, v, f, mt, uv=None, attrs=(), smooth=True):
    me = bpy.data.meshes.new(name); k = f.shape[1]; me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(f), k, np.int32)); me.update(calc_edges=True)
    if uv is not None: l = me.uv_layers.new(name='bark'); l.data.foreach_set('uv', uv[f.ravel()].astype(np.float32).ravel())
    for n, a in attrs: x = me.attributes.new(n, 'FLOAT_COLOR', 'POINT'); x.data.foreach_set('color', np.c_[np.repeat(a[:, None], 3, 1), np.ones(len(a))].astype(np.float32).ravel())
    me.materials.append(mt); smooth and me.shade_smooth(); return me
HEDGE = [(0, (.036, .066, .015)), (.4, (.064, .112, .025)), (.75, (.105, .165, .038)), (1, (.190, .225, .068))]
LIME = [(0, (.130, .180, .025)), (.4, (.235, .300, .040)), (.75, (.340, .400, .065)), (1, (.460, .490, .120))]
GRASSY = [(0, (.080, .115, .030)), (.4, (.140, .180, .052)), (.8, (.230, .260, .095)), (1, (.360, .350, .175))]
WINE = [(0, (.075, .018, .022)), (.4, (.165, .034, .045)), (.75, (.270, .062, .078)), (1, (.400, .130, .135))]
# ---------------------------------------------------------------- flowers: a round head of trumpets, each with a tube, five ruffled lobes and a pale throat
def pompom(seed, n=15, R=.092):
    rs = np.random.default_rng(seed); V, F, T = [], [], []; i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** .5) * i; D = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1) + rs.normal(0, .22, (n, 3)); D = D[D[:, 2] > -.80]; D = G._norm(D)
    for d in D:
        L = R * rs.uniform(.72, 1.18); u = np.cross(d, rs.normal(0, 1, 3)); u /= np.linalg.norm(u); w = np.cross(d, u); tone = rs.uniform(0, 1) ** 1.1; o = len(V); m = 5; ang = 2 * np.pi * (np.arange(m) + rs.uniform(-.12, .12, m)) / m; r0, r1, r2 = .005, .014, R * rs.uniform(.36, .50)
        ring = lambda r, z, a: [d * z + (np.cos(q) * u + np.sin(q) * w) * r for q in a]
        V += ring(r0, L * .12, ang); V += ring(r1, L * .72, ang); half = ang + np.pi / m; V += [d * (L * rs.uniform(.84, .98)) + (np.cos(q) * u + np.sin(q) * w) * r2 * rs.uniform(.80, 1.12) for q in ang]; V += [d * (L * rs.uniform(.90, 1.04)) + (np.cos(q) * u + np.sin(q) * w) * r2 * rs.uniform(.70, .92) for q in half]
        T += [max(0, tone - .30)] * m + [min(1, tone + .32)] * m + [tone] * (2 * m)
        for k in range(m): j = (k + 1) % m; F += [(o + k, o + j, o + m + j), (o + k, o + m + j, o + m + k), (o + m + k, o + 2 * m + k, o + 3 * m + k), (o + m + k, o + 3 * m + k, o + m + j), (o + m + j, o + 3 * m + k, o + 2 * m + j)]
    return np.array(V), np.array(F), np.array(T)
def heads(t, seed):
    """flower heads: at the end of most shoots, a few along the last twigs, thinner low and inside; a tree also has a barer side"""
    rs = np.random.default_rng(seed + 99); S, N = t.shoots, t.near; side = _side(S.p, rs); keep = rs.uniform(0, 1, len(S.p)) < (.86 - .50 * S.depth) * side * (S.p[:, 2] > t.zc - (t.H - t.zc) * .62); k2 = (rs.uniform(0, 1, len(N.p)) < .10 * (1 - N.depth)) & (N.p[:, 2] > t.zc - (t.H - t.zc) * .5); p = np.r_[S.p[keep], N.p[k2] + rs.normal(0, .05, (k2.sum(), 3))]; d = np.r_[S.d[keep], N.d[k2]]; s = rs.uniform(.55, 1.22, len(p)) ** 1.0; return p, d, s
def _side(p, rs):
    a = rs.uniform(0, 6.28); return np.clip(.86 + .22 * np.cos(np.arctan2(p[:, 1], p[:, 0]) - a), .55, 1)
def build(t, col, blossoms=True):
    B, L = mats(t.species); out = []; o = bpy.data.objects.new('%s_%d_wood' % (t.species, t.seed), mesh('%s_%d_wood' % (t.species, t.seed), t.wood.v, t.wood.f, B, t.wood.uv, [('rad', t.wood.r)])); col.objects.link(o); out.append(o)
    if t.leaves is not None: o = bpy.data.objects.new('%s_%d_leaves' % (t.species, t.seed), mesh('%s_%d_leaves' % (t.species, t.seed), t.leaves.v, t.leaves.f, L, None, [('tone', np.clip(t.leaves.tone * (1 - .35 * t.leaves.depth) + .06, 0, 1))])); col.objects.link(o); out.append(o)
    if t.species == 'trumpet_tree' and blossoms:                       # stand-alone version (the scene uses instanced heads)
        P = [pompom(i) for i in range(6)]; p, d, s = heads(t, t.seed); rs = np.random.default_rng(t.seed); V, F, T = [], [], []; n = 0
        for a, b, c in zip(p, d, s):
            v, f, tn = P[rs.integers(0, 6)]; q = Vector(b * .6 + np.array([0, 0, .5]) + rs.normal(0, .25, 3)).to_track_quat('Z', 'Y').to_matrix(); M = np.array(q) ; V.append((v * c) @ M.T + a); F.append(f + n); T.append(np.clip(tn * .75 + rs.uniform(0, .25), 0, 1)); n += len(v)
        o = bpy.data.objects.new('bloom', mesh('bloom', np.concatenate(V), np.concatenate(F), foliage('petal_trumpet', PINK, .42, .55, 1.1), None, [('tone', np.concatenate(T))])); col.objects.link(o); out.append(o); pass
    return out

def joined(name, t, scale=None):
    """wood + leaves as one mesh with two materials (for instancing)"""
    B, L = mats(t.species); v = [t.wood.v]; q = t.wood.f; f1 = np.r_[q[:, [0, 1, 2]], q[:, [0, 2, 3]]]; nw = len(t.wood.v); V = np.r_[t.wood.v, t.leaves.v]; F = np.r_[f1, t.leaves.f + nw]; tone = np.r_[np.zeros(nw), np.clip(t.leaves.tone * (1 - .35 * t.leaves.depth) + .06, 0, 1)]; uv = np.r_[t.wood.uv, np.zeros((len(t.leaves.v), 2))]; rad = np.r_[t.wood.r, np.zeros(len(t.leaves.v))]
    if scale is not None: V = V * np.array(scale)
    me = mesh(name, V, F, B, uv, [('tone', tone), ('rad', rad)]); me.materials.append(L); mi = np.zeros(len(F), np.int32); mi[len(f1):] = 1; me.polygons.foreach_set('material_index', mi); me.shade_smooth(); return bpy.data.objects.new(name, me)
def petal_mat():
    m = foliage('petal_trumpet', PINK, .42, .55, 1.1)
    if 'tinted' in m: return m
    m['tinted'] = 1; g = NT(m.node_tree); ic = icol(g)          # each head a slightly different pink, each tree its own cast
    for n in [n for n in g.t.nodes if n.type in ('BSDF_PRINCIPLED', 'BSDF_TRANSLUCENT')]:
        s = n.inputs[0]; src = s.links[0].from_socket; g.t.links.new(g.mix(1., src, ic, 'MULTIPLY'), s)
    return m

def tree(species, seed, collection, at=(0, 0, 0), detail=1., tall=None, wide=None, blossoms=True):
    t = G.grow(species, seed, detail, tall, wide); out = build(t, collection, blossoms)
    for o in out: o.location = at
    return out
def variants(spec, detail=1., unit=False):
    """joined wood + leaf meshes for instancing; unit=True makes them 1 m wide and 1 m high, so scale can carry the real size"""
    out = []
    for i, (sp, seed) in enumerate(spec): t = G.grow(sp, seed, detail); out.append(joined('%s_%d_d%d' % (sp, seed, round(detail * 100)), t, (1 / t.W, 1 / t.W, 1 / t.H) if unit else None))
    return out
LOW = {'hedge': ('leaf_hedge', HEDGE, .28, .38), 'mound': ('leaf_hedge', HEDGE, .28, .38), 'cover': ('leaf_lime', LIME, .38, .45), 'grass': ('leaf_grass', GRASSY, .35, .5), 'strap': ('leaf_wine', WINE, .35, .35)}
def low(kind, seed, detail=1.):
    s = G.shrub(kind, seed, detail); return bpy.data.objects.new('%s_%d' % (kind, seed), mesh('%s_%d' % (kind, seed), s.v, s.f, foliage(*LOW[kind]), None, [('tone', s.tone)]))
