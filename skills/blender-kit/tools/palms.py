"""Palm v2: coconut and royal palms with folded, drooping leaflets, twisting fronds and real trunk detail.
Meshes carry a UV map (u along each leaflet / frond, v across) used for tip browning."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix
import furniture as P
from furniture import srgb


class MB:
    def __init__(s): s.V = []; s.F = []; s.M = []; s.UV = []
    def add(s, V, F, M, UV):
        o = len(s.V); s.V += V; s.F += [tuple(i + o for i in f) for f in F]; s.M += M; s.UV += UV
    def mesh(s, name):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in s.V], [], s.F); me.update()
        me.polygons.foreach_set('material_index', s.M)
        uvl = me.uv_layers.new(name='UVMap'); loops = [uv for f in s.F for uv in [s.UV[i] for i in f]]
        uvl.data.foreach_set('uv', np.array(loops, dtype=np.float32).ravel())
        me.shade_smooth(); return me


def tube(mb, pts, rad, n, mat, vscale=1.0):
    P_ = [Vector(p) for p in pts]; base = len(mb.V); V = []; UV = []; F = []
    acc = 0
    for i, p in enumerate(P_):
        t = (P_[min(i + 1, len(P_) - 1)] - P_[max(i - 1, 0)]).normalized()
        a = Vector((0, 0, 1)) if abs(t.z) < .95 else Vector((1, 0, 0)); u = t.cross(a).normalized(); w = t.cross(u)
        r = rad(i / (len(P_) - 1))
        if i: acc += (P_[i] - P_[i - 1]).length
        for k in range(n + 1):
            th = 2 * math.pi * k / n; V.append(p + r * (math.cos(th) * u + math.sin(th) * w)); UV.append((k / n, acc * vscale))
    for i in range(len(P_) - 1):
        for k in range(n):
            a0 = i * (n + 1) + k; F.append((a0, a0 + 1, a0 + n + 2, a0 + n + 1))
    mb.add(V, F, [mat] * len(F), UV)


def frond(mb, rnd, base, az, el, Lf, droop, kind, dead=False, mat_leaf=1, mat_rachis=2):
    """one pinnate frond. kind 'coco' leaflets in a drooping V; 'royal' plumose (leaflets in several planes)"""
    d0 = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    side = Vector((-math.sin(az), math.cos(az), 0))
    ns = 18; pts = []
    for i in range(ns + 1):
        t = i / ns; pts.append(base + d0 * (Lf * t) + Vector((0, 0, -droop * (Lf * t) ** 2 / Lf)) + side * (.15 * math.sin(math.pi * t) * rnd.uniform(-1, 1)))
    tube(mb, [tuple(p) for p in pts], lambda t: .045 * (1 - .85 * t) + .01, 6, mat_rachis)
    twist = rnd.uniform(-.5, .5)
    npair = int(rnd.uniform(62, 78)); Lmax = Lf * rnd.uniform(.24, .3); wmax = .034 if kind == 'coco' else .028
    for i in range(npair):
        t = .07 + .91 * i / (npair - 1) + rnd.uniform(-.004, .004); j = min(int(t * ns), ns - 1); fr = t * ns - j
        p = pts[j].lerp(pts[j + 1], fr); T = (pts[j + 1] - pts[j]).normalized()
        S = (side - T * side.dot(T)).normalized(); U = S.cross(T).normalized()
        rot = Matrix.Rotation(twist * t, 3, T); S = rot @ S; U = rot @ U
        lf = Lmax * (.32 + .68 * math.sin(math.pi * min(1, t * 1.05)) ** .55) * rnd.uniform(.86, 1.1)
        if t > .93: lf *= (1 - (t - .93) * 6)
        for sg in (-1, 1):
            if dead and rnd.random() < .25: continue
            a = math.radians(rnd.uniform(52, 66))
            if kind == 'coco': b = math.radians(rnd.uniform(-28, -12) - 22 * t)
            else: b = math.radians((rnd.choice((-35, -5, 25)) + rnd.uniform(-10, 10)))
            dirv = (T * math.cos(a) + S * sg * math.sin(a) * math.cos(b) + U * math.sin(b)).normalized()
            nrm = dirv.cross(T).normalized()
            if nrm.dot(U) < 0: nrm = -nrm
            wv = T.cross(dirv).normalized()
            grav = rnd.uniform(.35, .6) * (1.4 if dead else 1)
            segs = 5; V = []; UV = []; F = []
            for s in range(segs + 1):
                q = s / segs
                c = p + dirv * (lf * q) + Vector((0, 0, -grav * lf * q * q)) + nrm * (.02 * math.sin(math.pi * q))
                w = wmax * (math.sin(math.pi * min(1, .12 + q * .95)) ** .7) * (1 - .3 * q) * (lf / Lmax) ** .3
                fold = w * .45
                V += [c - wv * w - nrm * fold * .3, c + nrm * fold * .3, c + wv * w - nrm * fold * .3]
                UV += [(q, 0), (q, .5), (q, 1)]
            for s in range(segs):
                o = s * 3; F += [(o, o + 3, o + 4, o + 1), (o + 1, o + 4, o + 5, o + 2)]
            mb.add(V, F, [3 if dead else mat_leaf] * len(F), UV)


def palm(name, kind='coco', h=8.0, seed=1, crown_only=False):
    """mat 0 trunk, 1 leaflets, 2 rachis/petiole, 3 dead frond, 4 crownshaft / coconuts"""
    rnd = random.Random(seed); mb = MB()
    if crown_only: top = Vector((0, 0, 0))
    else:
        lean = Vector((rnd.uniform(-.6, .6), rnd.uniform(-.6, .6), 0)) * (1 if kind == 'coco' else .15)
        pts = [lean * (i / 24) ** 2 + Vector((0, 0, h * i / 24)) for i in range(25)]
        if kind == 'coco': rad = lambda t: .17 + .12 * max(0, .12 - t) / .12 - .03 * t
        else: rad = lambda t: .2 + .06 * math.sin(math.pi * min(1, t * 1.6)) * (t < .65) + .1 * max(0, .06 - t) / .06 - .05 * t
        tube(mb, [tuple(p) for p in pts], rad, 18, 0, vscale=1.0)
        top = pts[-1]
    if kind == 'royal':
        cs = [top + Vector((0, 0, k * .2)) for k in range(9)]
        tube(mb, [tuple(p) for p in cs], lambda t: .2 + .03 * math.sin(math.pi * t) - .05 * t ** 2, 18, 4)
        crown_base = cs[-1]
    else:
        crown_base = top + Vector((0, 0, .2))
        # leaf bases / fibrous boots wrapping the top of the trunk
        for k in range(8):
            az = k / 8 * 2 * math.pi; b0 = top + Vector((0, 0, -.25 + .05 * k / 8))
            tube(mb, [tuple(b0 + Vector((math.cos(az), math.sin(az), 0)) * .14 * q + Vector((0, 0, .5 * q))) for q in (0, .5, 1)], lambda t: .09 - .04 * t, 6, 2)
        for k in range(rnd.randint(6, 11)):                          # coconuts under the crown
            az = rnd.uniform(0, 6.28); r = rnd.uniform(.18, .3)
            v, f = P.superq(.11, .1, .13, 1, 1, 10, 6); c = crown_base + Vector((math.cos(az) * r, math.sin(az) * r, rnd.uniform(-.25, .05)))
            mb.add([Vector(x) + c for x in v], f, [4] * len(f), [(0, 0)] * len(v))
    n = rnd.randint(24, 30) if kind == 'coco' else rnd.randint(18, 22)
    for k in range(n):
        age = k / n
        az = 2 * math.pi * ((k * .618034) % 1) + rnd.uniform(-.1, .1)
        if kind == 'coco':
            el = math.radians(68 - 90 * age + rnd.uniform(-7, 7)); Lf = rnd.uniform(2.1, 2.6) * (1 - .22 * age); droop = .3 + .7 * age
        else:
            el = math.radians(80 - 75 * age + rnd.uniform(-6, 6)); Lf = rnd.uniform(2.2, 2.6) * (1 - .2 * age); droop = .5 + .55 * age
        b = crown_base + Vector((math.cos(az), math.sin(az), 0)) * .12
        frond(mb, rnd, b, az, el, Lf, droop, kind)
    for k in range(rnd.randint(1, 3) if kind == 'coco' else 0):     # hanging dead fronds
        az = rnd.uniform(0, 6.28); frond(mb, rnd, crown_base + Vector((0, 0, -.2)), az, math.radians(-70), rnd.uniform(1.4, 1.8), .1, kind, dead=True)
    return mb.mesh(name)


def leaf_mat(name):
    m, nt, out = P.new_mat(name); N = nt.nodes.new; L = nt.links.new
    b = P.principled(nt, srgb(70, 96, 40), .38, **{'Specular IOR Level': .55})
    geo = N('ShaderNodeNewGeometry'); uv = N('ShaderNodeUVMap'); sep = N('ShaderNodeSeparateXYZ'); L(uv.outputs[0], sep.inputs[0])
    oi = N('ShaderNodeObjectInfo')
    rr = N('ShaderNodeMath'); rr.operation = 'ADD'; L(geo.outputs['Random Per Island'], rr.inputs[0]); L(oi.outputs['Random'], rr.inputs[1])
    fr = N('ShaderNodeMath'); fr.operation = 'FRACT'; L(rr.outputs[0], fr.inputs[0])
    base = N('ShaderNodeValToRGB'); e = base.color_ramp.elements
    e[0].color = (*srgb(48, 72, 28), 1); e[1].color = (*srgb(104, 124, 50), 1); x = e.new(.5); x.color = (*srgb(70, 98, 36), 1)
    L(fr.outputs[0], base.inputs[0])
    # brown dry tips on some leaflets, lighter yellow-green toward the base
    tip = N('ShaderNodeMapRange'); tip.inputs['From Min'].default_value = .78; tip.inputs['From Max'].default_value = .98; L(sep.outputs['X'], tip.inputs['Value'])
    gate = N('ShaderNodeMath'); gate.operation = 'GREATER_THAN'; gate.inputs[1].default_value = .72; L(fr.outputs[0], gate.inputs[0])
    tg = N('ShaderNodeMath'); tg.operation = 'MULTIPLY'; L(tip.outputs['Result'], tg.inputs[0]); L(gate.outputs[0], tg.inputs[1])
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(tg.outputs[0], mx.inputs['Factor']); L(base.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = (*srgb(150, 120, 70), 1)
    vein = N('ShaderNodeMapRange'); vein.inputs['From Min'].default_value = .44; vein.inputs['From Max'].default_value = .5; L(sep.outputs['Y'], vein.inputs['Value'])
    L(mx.outputs[2], b.inputs['Base Color'])
    tr = N('ShaderNodeBsdfTranslucent'); L(mx.outputs[2], tr.inputs['Color'])
    ms = N('ShaderNodeMixShader'); ms.inputs[0].default_value = .22; L(b.outputs[0], ms.inputs[1]); L(tr.outputs[0], ms.inputs[2]); L(ms.outputs[0], out.inputs[0])
    return m


def trunk_mat(name, kind):
    m, nt, out = P.new_mat(name); N = nt.nodes.new; L = nt.links.new
    b = P.principled(nt, srgb(120, 112, 100), .85)
    geo = N('ShaderNodeNewGeometry'); sep = N('ShaderNodeSeparateXYZ'); L(geo.outputs['Position'], sep.inputs[0])
    tc = N('ShaderNodeTexCoord')
    ring = N('ShaderNodeMath'); ring.operation = 'MULTIPLY'; ring.inputs[1].default_value = 2 * math.pi / (.09 if kind == 'coco' else .35); L(sep.outputs['Z'], ring.inputs[0])
    nz0 = N('ShaderNodeTexNoise'); nz0.inputs['Scale'].default_value = 2.0; L(tc.outputs['Object'], nz0.inputs['Vector'])
    ad0 = N('ShaderNodeMath'); ad0.operation = 'MULTIPLY_ADD'; ad0.inputs[1].default_value = 3.0; L(nz0.outputs['Fac'], ad0.inputs[0]); L(ring.outputs[0], ad0.inputs[2])
    sn = N('ShaderNodeMath'); sn.operation = 'SINE'; L(ad0.outputs[0], sn.inputs[0])
    pw = N('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 6.0
    ab = N('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L(sn.outputs[0], ab.inputs[0]); L(ab.outputs[0], pw.inputs[0])
    # vertical fissures
    mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, 14, 1.2); L(tc.outputs['Object'], mp.inputs['Vector'])
    fs = N('ShaderNodeTexNoise'); fs.inputs['Scale'].default_value = 3; fs.inputs['Detail'].default_value = 10; L(mp.outputs[0], fs.inputs['Vector'])
    h = N('ShaderNodeMath'); h.operation = 'MULTIPLY_ADD'; h.inputs[1].default_value = .6 if kind == 'coco' else .15; L(fs.outputs['Fac'], h.inputs[0]); L(pw.outputs[0], h.inputs[2])
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .012; bp.invert = True; L(h.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    cr = N('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    if kind == 'coco': e[0].color = (*srgb(78, 70, 60), 1); e[1].color = (*srgb(150, 140, 124), 1)
    else: e[0].color = (*srgb(150, 148, 140), 1); e[1].color = (*srgb(196, 194, 186), 1)
    L(fs.outputs['Fac'], cr.inputs[0])
    dk = N('ShaderNodeMix'); dk.data_type = 'RGBA'; dk.blend_type = 'MULTIPLY'
    rf = N('ShaderNodeMath'); rf.operation = 'MULTIPLY'; rf.inputs[1].default_value = 1.0 if kind == 'coco' else .25; L(pw.outputs[0], rf.inputs[0]); L(rf.outputs[0], dk.inputs['Factor']); L(cr.outputs[0], dk.inputs['A']); dk.inputs['B'].default_value = (.55, .5, .45, 1)
    L(dk.outputs[2], b.inputs['Base Color']); L(b.outputs[0], out.inputs[0])
    return m


_MC = {}
def materials(kind):
    if kind in _MC: return _MC[kind]
    _MC[kind] = [trunk_mat(f'palm2_trunk_{kind}', kind), leaf_mat(f'palm2_leaf_{kind}'), P.mat_paint(f'palm2_rachis_{kind}', srgb(132, 128, 70), .55),
            P.mat_paint(f'palm2_dead_{kind}', srgb(112, 88, 58), .85),
            P.mat_paint('palm2_crownshaft', srgb(96, 120, 62), .45) if kind == 'royal' else P.mat_paint('palm2_coconut', srgb(110, 112, 46), .5)]
    return _MC[kind]
