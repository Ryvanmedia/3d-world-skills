"""materials.py - finished node materials for the things that look fake most often: car paint and glass, lawns, stone paving, pool water, shop glass, haze.

    import materials as M
    obj.data.materials.append(M.lawn('lawn'))
    M.haze([list of materials], colour=(1.02, 1.045, 1.09), start=240, length=7500)
All work in Cycles, use world metres (z up) and need no texture files; pass photo='some.jpg' to lawn and limestone to add photographed detail."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nodekit import *

def _out(g): return [n for n in g.t.nodes if n.type == 'OUTPUT_MATERIAL'][0]
def _grey(g, k): return g.n('ShaderNodeCombineColor', None, {0: k, 1: k, 2: k}).outputs[0]

# ------------------------------------------------------------------ cars
def car_paint(name, roof=None, colour=None):
    """clear-coated paint. Colour: pass one, or leave None to read the instance attribute 'icol' (see nodekit.instancer). Road dust low on the body.
    roof=(x0, x1, half_width, z): a black glass roof cut by position"""
    m, g, b = principled(name); c = colour or icol(g); tc = g.t.nodes.new('ShaderNodeTexCoord').outputs['Object']; X = g.xyz(tc); lum = g.lum(c)
    road = g.m('MULTIPLY', g.rng(X[2], .22, .52, .42, 0, True), g.rng(g.noise(tc, 3., 4., .7), .35, .7, .25, 1.))
    col = g.mix(road, c, (.15, .138, .12)); met = g.m('MULTIPLY', g.rng(lum, .03, .14, .3, .82), g.rng(lum, .42, .58, 1, 0)); ro = g.mixf(road, .21, .7); ct = g.mixf(road, .03, .35)       # white and black paint is hardly metallic, silver is
    if roof:
        x0, x1, w, z = roof; e = .004; k = g.m('MULTIPLY', g.m('MULTIPLY', g.rng(X[0], x0, x0 + e, 0, 1), g.rng(X[0], x1 - e, x1, 1, 0)), g.m('MULTIPLY', g.rng(g.m('ABSOLUTE', X[1]), w - e, w, 1, 0), g.rng(X[2], z, z + e, 0, 1)))
        col = g.mix(k, col, (.006, .007, .008)); met = g.mixf(k, met, 0.); ro = g.mixf(k, ro, .03)
    g._set(b.inputs['Base Color'], col); g._set(b.inputs['Metallic'], met); g._set(b.inputs['Roughness'], ro); b.inputs['Coat Weight'].default_value = 1.; g._set(b.inputs['Coat Roughness'], ct); b.inputs['Coat IOR'].default_value = 1.62; return m
def car_glass(name, front=1, sunshades=.16):
    """one opaque surface that reads as a window with a cabin behind it: interior tone per car, seat shapes, sky in the pane, a sunshade in some cars. front: +1 if the nose points to +x"""
    m, g, b = principled(name, Roughness=.012, IOR=1.85); r = g.n('ShaderNodeObjectInfo').outputs['Random']; tc = g.n('ShaderNodeTexCoord'); P = tc.outputs['Object']; X = g.xyz(P); N = g.xyz(tc.outputs['Normal']); r2 = g.m('FRACT', g.m('MULTIPLY', r, 37.7)); r3 = g.m('FRACT', g.m('MULTIPLY', r, 91.3))
    inn = g.ramp(r2, [(0, (.012, .013, .014)), (.55, (.020, .021, .022)), (.72, (.055, .055, .056)), (.86, (.095, .078, .058)), (1, (.13, .115, .095))]); seat = g.m('MULTIPLY', g.rng(g.noise(P, 2.6, 2.), .47, .56), g.rng(X[2], 1.25, .85)); c = g.mix(seat, (.010, .012, .013), inn)
    sh = g.m('MULTIPLY', g.m('GREATER_THAN', g.m('MULTIPLY', N[0], front), .22), g.m('GREATER_THAN', N[2], .25)); sh = g.m('MULTIPLY', sh, g.m('LESS_THAN', r3, sunshades)); g._set(b.inputs['Base Color'], g.mix(sh, c, _grey(g, g.m('MULTIPLY_ADD', g.m('SINE', g.m('MULTIPLY', X[1], 46.)), .10, .50)))); return m

# ------------------------------------------------------------------ ground
def lawn(name, lane=1.3, angle=25., photo=None):
    """a kept lawn: deep green, faint mower lanes, clumps and tone patches. Every detail fades out with distance before it gets finer than a pixel"""
    m, g, b = principled(name, Roughness=1.); P = g.pos(); d = g.dist(); X = g.xyz(P); near = g.rng(d, 90, 420, 1, 0, True); mid = g.rng(d, 250, 900, 1, 0, True); hue = g.noise(P, .035, 4., .6); tone = g.noise(P, .012, 3., .55); cl = g.noise(P, 1.7, 3., .65); fine = g.noise(P, 9., 2., .7)
    c = g.mix(g.rng(hue, .32, .70), (.0330, .0530, .0205), (.0520, .0740, .0290)); c = g.mix(g.m('MULTIPLY', g.rng(tone, .52, .74), .45), c, (.0720, .0850, .0390)); q = math.radians(angle); a = g.m('ADD', g.m('MULTIPLY', X[0], math.sin(q)), g.m('MULTIPLY', X[1], math.cos(q))); lanes = g.rng(g.m('SINE', g.m('MULTIPLY', a, math.pi / lane)), -.35, .35, -1, 1, True)
    k = g.m('ADD', 1., g.m('MULTIPLY', g.m('MULTIPLY', lanes, .075), mid)); k = g.m('MULTIPLY', k, g.m('ADD', 1., g.m('MULTIPLY', g.m('MULTIPLY', g.m('SUBTRACT', cl, .5), 1.05), mid))); k = g.m('MULTIPLY', k, g.m('ADD', 1., g.m('MULTIPLY', g.m('MULTIPLY', g.m('SUBTRACT', fine, .5), 1.3), near)))
    if photo: k = g.m('MULTIPLY', k, g.mixf(near, 1., g.m('MINIMUM', g.m('MULTIPLY_ADD', g.lum(g.img(photo, g.scale(P, 1 / 2.1))), 4.6, .30), 1.7)))
    g._set(b.inputs['Base Color'], g.mix(1., c, _grey(g, k), 'MULTIPLY')); b.inputs['Specular IOR Level'].default_value = .12; h = g.m('ADD', g.m('MULTIPLY', cl, .7), g.m('MULTIPLY', fine, .3)); g._set(b.inputs['Normal'], g.n('ShaderNodeBump', None, {'Strength': g.m('MULTIPLY', mid, .55), 'Distance': .12, 'Height': h}).outputs[0]); b.inputs['Sheen Weight'].default_value = .12; b.inputs['Sheen Roughness'].default_value = .6; b.inputs['Sheen Tint'].default_value = (.60, .70, .42, 1); return m
def limestone(name, length=1.2, width=.6, photo=None):
    """honed stone slabs in running bond, 6 mm joints, long side along y. Slabs differ by a few percent only: more looks like a chessboard"""
    m, g, b = principled(name); P = g.pos(); X = g.xyz(P); d = g.dist(); near = g.rng(d, 60, 190, 1, 0, True); row = g.m('FLOOR', g.m('DIVIDE', X[0], width)); u = g.m('ADD', g.m('DIVIDE', X[1], length), g.m('MULTIPLY', g.m('FLOORED_MODULO', row, 2.), .5)); col = g.m('FLOOR', u); fu, fv = g.m('FRACT', u), g.m('FRACT', g.m('DIVIDE', X[0], width))
    ed = lambda f, s: g.m('MULTIPLY', g.m('MINIMUM', f, g.m('SUBTRACT', 1., f)), s); joint = g.rng(g.m('MINIMUM', ed(fu, length), ed(fv, width)), .003, .009, 1, 0); r = g.n('ShaderNodeTexWhiteNoise', {'noise_dimensions': '2D'}, {'Vector': g.n('ShaderNodeCombineXYZ', None, {0: row, 1: col}).outputs[0]}).outputs[0]; wash = g.noise(P, .16, 4., .6); vein = g.noise(P, 2.3, 5., .65)
    c = g.mix(g.rng(vein, .3, .7), (.405, .374, .322), (.462, .430, .374)); k = g.m('MULTIPLY', g.m('ADD', .94, g.m('MULTIPLY', r, .12)), g.rng(wash, .3, .72, .90, 1.05))
    if photo: k = g.m('MULTIPLY', k, g.mixf(near, 1., g.m('MULTIPLY_ADD', g.lum(g.img(photo, g.scale(P, 1 / 3.1))), .55, .80)))
    c = g.mix(1., c, _grey(g, k), 'MULTIPLY'); g._set(b.inputs['Base Color'], g.mix(g.m('MULTIPLY', joint, g.mixf(near, .35, .85)), c, (.150, .138, .120))); g._set(b.inputs['Roughness'], g.rng(wash, .3, .7, .50, .66)); g._set(b.inputs['Normal'], g.n('ShaderNodeBump', {'invert': True}, {'Strength': g.m('MULTIPLY', near, .6), 'Distance': .003, 'Height': joint}).outputs[0]); return m

# ------------------------------------------------------------------ swimming pool (animated, closes after `frames`)
def _clock(g, R, frames):
    out = []
    for fn in (math.cos, math.sin):
        v = g.t.nodes.new('ShaderNodeValue'); s = v.outputs[0]
        for f in range(1, frames + 2, 4): s.default_value = R * fn(2 * math.pi * (f - 1) / frames); s.keyframe_insert('default_value', frame=f)
        out.append(s)
    return out
def _n4(g, X, s, clock, off=0., detail=1.): v = g.n('ShaderNodeCombineXYZ', None, {0: g.m('MULTIPLY_ADD', X[0], s, off), 1: g.m('MULTIPLY_ADD', X[1], s, off * 1.7), 2: clock[0]}).outputs[0]; return g.n('ShaderNodeTexNoise', {'noise_dimensions': '4D'}, {'Vector': v, 'W': clock[1], 'Scale': 1., 'Detail': detail, 'Roughness': .5}).outputs[0]
def pool_water(name, tint=(.70, .955, .985), wave=1., reflect=3.4, frames=240):
    """calm water: one slow swell, a small ripple, almost no fine ripple. reflect: how much the mirror is lifted over plain physics (1 = physics), which is what a polariser-free photo looks like"""
    m, g, b = principled(name, Base_Color=tint, Roughness=0., IOR=1.333, Transmission_Weight=1.); X = g.xyz(g.pos()); hs = [g.m('MULTIPLY', _n4(g, X, s, _clock(g, R, frames), s * 3.1, d), a) for s, a, R, d in ((.42, .72, .35, 1.), (1.5, .20, .55, 1.), (4.6, .022, .8, 0.))]
    nr = g.n('ShaderNodeBump', None, {'Strength': 1., 'Distance': .058 * wave, 'Height': g.m('ADD', g.m('ADD', hs[0], hs[1]), hs[2])}).outputs[0]; g._set(b.inputs['Normal'], nr); fr = g.n('ShaderNodeFresnel', None, {'IOR': 1.333, 'Normal': nr}).outputs[0]; k = g.m('MULTIPLY_ADD', fr, reflect, .055, clamp=True); gl = g.n('ShaderNodeBsdfAnisotropic', None, {'Color': (1, 1, 1), 'Roughness': .01, 'Normal': nr}); mx = g.n('ShaderNodeMixShader', None, {0: k}); L = g.t.links.new; L(b.outputs[0], mx.inputs[1]); L(gl.outputs[0], mx.inputs[2])
    tr = g.n('ShaderNodeBsdfTransparent', None, {'Color': (.90, .985, 1.)}); m2 = g.n('ShaderNodeMixShader', None, {0: g.n('ShaderNodeLightPath').outputs['Is Shadow Ray']}); L(mx.outputs[0], m2.inputs[1]); L(tr.outputs[0], m2.inputs[2]); L(m2.outputs[0], _out(g).inputs[0]); return m      # shadow rays pass: sunlight reaches the floor
def pool_mosaic(name, waterline=None, tile=.025, caustics=.20, frames=240):
    """glass mosaic with grout; a moving net of light on it. waterline: height above which the tiles turn grey"""
    m, g, b = principled(name); P = g.pos(); X = g.xyz(P); e = [g.rng(g.m('MULTIPLY', g.m('ABSOLUTE', g.m('SUBTRACT', g.m('FRACT', g.m('DIVIDE', g.m('ADD', X[i], (.0071, .0113, .0129)[i]), tile)), .5)), 2.), .84, .93) for i in range(3)]; N = g.xyz(g.t.nodes.new('ShaderNodeNewGeometry').outputs['Normal']); flat = g.m('GREATER_THAN', g.m('ABSOLUTE', N[2]), .7); side = g.m('MAXIMUM', g.mixf(g.m('GREATER_THAN', g.m('ABSOLUTE', N[0]), .7), e[0], e[1]), e[2]); gr = g.mixf(flat, side, g.m('MAXIMUM', e[0], e[1]))
    sn = g.n('ShaderNodeVectorMath', {'operation': 'SNAP'}); ad = g.n('ShaderNodeVectorMath', {'operation': 'ADD'}); g._set(ad.inputs[0], P); ad.inputs[1].default_value = (.0071, .0113, .0129); g._set(sn.inputs[0], ad.outputs[0]); sn.inputs[1].default_value = (tile,) * 3; wn = g.n('ShaderNodeTexWhiteNoise', None, {'Vector': sn.outputs[0]}).outputs[0]
    c = g.ramp(wn, [(0, (.055, .44, .58)), (.3, (.095, .53, .66)), (.55, (.035, .37, .52)), (.78, (.16, .60, .71)), (.93, (.40, .74, .80))], 'CONSTANT')
    if waterline is not None: c = g.mix(g.rng(X[2], waterline - .002, waterline + .002), c, g.ramp(wn, [(0, (.30, .33, .34)), (.35, (.41, .44, .44)), (.7, (.23, .25, .27)), (.9, (.55, .56, .55))], 'CONSTANT'))
    C = _clock(g, .32, frames); w1, w2 = [g.m('MULTIPLY', g.m('SUBTRACT', _n4(g, X, s, C, o), .5), 1.3) for s, o in ((.6, 5.), (.7, 11.))]; Ls = []
    for s, a, R in ((.80, .15, .26), (1.20, .13, .34)): q = _clock(g, R, frames); v = g.n('ShaderNodeCombineXYZ', None, {0: g.m('MULTIPLY', g.m('ADD', X[0], w1), s), 1: g.m('MULTIPLY', g.m('ADD', X[1], w2), s), 2: q[0]}).outputs[0]; vo = g.n('ShaderNodeTexVoronoi', {'voronoi_dimensions': '4D', 'feature': 'DISTANCE_TO_EDGE'}, {'Vector': v, 'W': q[1], 'Scale': 1.}); Ls.append(g.m('POWER', g.rng(vo.outputs['Distance'], 0, a * 2.6, 1, 0, True), 2.2))
    net = g.m('ADD', g.m('MULTIPLY', g.m('ADD', Ls[0], Ls[1]), .55), g.m('MULTIPLY', g.m('MULTIPLY', Ls[0], Ls[1]), 1.6)); c = g.mix(g.m('MULTIPLY', gr, .7), c, (.16, .46, .52)); mu = g.n('ShaderNodeMix', {'data_type': 'RGBA', 'blend_type': 'MULTIPLY', 'clamp_result': False}); g._set(mu.inputs[0], 1.); g._set(mu.inputs[6], c); g._set(mu.inputs[7], _grey(g, g.m('MULTIPLY_ADD', net, caustics, .93))); g._set(b.inputs['Base Color'], mu.outputs[2]); g._set(b.inputs['Roughness'], g.mixf(gr, .18, .7)); return m
def pool_light(name, at, normal, collection, watts=190., size=.30, colour=(.22, .80, 1.)):
    """the light a pool lamp throws: tilted down and narrowed so it colours the water, never the wall above it"""
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'DISK'; l.size = size; l.energy = watts; l.spread = math.radians(105); l.color = colour; o = bpy.data.objects.new(name, l); d = (Vector(normal) + Vector((0, 0, -.55 if abs(normal[2]) < .5 else 0))).normalized(); o.location = Vector(at) + Vector(normal) * .05; o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = o.visible_glossy = False; collection.objects.link(o); return o

# ------------------------------------------------------------------ buildings
def shop_glass(name, tint=(.60, .635, .62)):
    """thin clear glass for a single pane: you see the room behind it and the street in it. Put a real, lit room behind"""
    m, g, b = principled(name); g.t.nodes.remove(b); L = g.t.links.new; F = g.n('ShaderNodeFresnel', None, {'IOR': 1.95}).outputs[0]; gl = g.n('ShaderNodeBsdfAnisotropic', None, {'Color': (.95, .97, .98), 'Roughness': 0.}); tr = g.n('ShaderNodeBsdfTransparent', None, {'Color': tint}); mx = g.n('ShaderNodeMixShader', None, {0: F}); L(tr.outputs[0], mx.inputs[1]); L(gl.outputs[0], mx.inputs[2])
    t2 = g.n('ShaderNodeBsdfTransparent', None, {'Color': (.70, .73, .72)}); m2 = g.n('ShaderNodeMixShader', None, {0: g.n('ShaderNodeLightPath').outputs['Is Shadow Ray']}); L(mx.outputs[0], m2.inputs[1]); L(t2.outputs[0], m2.inputs[2]); L(m2.outputs[0], _out(g).inputs[0]); return m

# ------------------------------------------------------------------ air
def haze(materials, colour=(1.02, 1.045, 1.09), start=240., length=7500., most=.90):
    """distance haze inside the materials, seen by the camera only: clean edges, no glow round near things, nothing to render as a volume. Safe to call twice"""
    ng = bpy.data.node_groups.get('distance_haze')
    if not ng:
        ng = bpy.data.node_groups.new('distance_haze', 'ShaderNodeTree'); ng.interface.new_socket('Shader', in_out='INPUT', socket_type='NodeSocketShader'); ng.interface.new_socket('Shader', in_out='OUTPUT', socket_type='NodeSocketShader'); g = NT(ng); gi, go = g.n('NodeGroupInput'), g.n('NodeGroupOutput'); e = g.m('EXPONENT', g.m('MULTIPLY', g.m('MAXIMUM', g.m('SUBTRACT', g.dist(), start), 0.), -1. / length))
        f = g.m('MULTIPLY', g.m('MULTIPLY', g.m('SUBTRACT', 1., e), most), g.n('ShaderNodeLightPath').outputs['Is Camera Ray']); em = g.n('ShaderNodeEmission', None, {'Color': colour, 'Strength': 1.}); mx = g.n('ShaderNodeMixShader', None, {0: f}); ng.links.new(gi.outputs[0], mx.inputs[1]); ng.links.new(em.outputs[0], mx.inputs[2]); ng.links.new(mx.outputs[0], go.inputs[0])
    n = 0
    for m in {m for m in materials if m and m.node_tree}:
        for o in [q for q in m.node_tree.nodes if q.type == 'OUTPUT_MATERIAL' and q.inputs['Surface'].is_linked]:
            l = o.inputs['Surface'].links[0]
            if l.from_node.type == 'GROUP' and l.from_node.node_tree == ng: continue
            s = l.from_socket; h = m.node_tree.nodes.new('ShaderNodeGroup'); h.node_tree = ng; m.node_tree.links.new(s, h.inputs[0]); m.node_tree.links.new(h.outputs[0], o.inputs['Surface']); n += 1
    return n
