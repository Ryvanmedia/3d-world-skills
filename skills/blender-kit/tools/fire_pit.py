"""fire_pit.py - an outdoor fire pit without a fluid simulation: cast ring, lava rock, charred logs with glowing cracks, a noise-shaped flame volume."""
import bpy, math, random
import numpy as np
from mathutils import Vector
import furniture as P
from furniture import srgb


def ring(name, r_out=1.05, r_in=.52, h=.44, edge=.06):
    """lathe a rounded rectangle profile around Z"""
    prof = []
    for k in range(7): a = math.pi / 2 * k / 6; prof.append((r_out - edge + edge * math.cos(a - math.pi / 2 + math.pi / 2) * 0 + edge * math.sin(a), h - edge + edge * math.cos(a)))
    prof = [(r_out, 0)] + [(r_out - edge + edge * math.cos(a), h - edge + edge * math.sin(a)) for a in [math.pi / 2 * k / 6 for k in range(7)]]
    prof += [(r_in + edge - edge * math.cos(a), h - edge + edge * math.sin(a)) for a in [math.pi / 2 - math.pi / 2 * k / 6 for k in range(7)]]
    prof += [(r_in, .12), (r_in - .02, .12), (r_in - .02, .3)]              # dark steel liner lip inside
    n = 96; V = []; F = []
    for (r, z) in prof:
        for k in range(n):
            a = 2 * math.pi * k / n; V.append((r * math.cos(a), r * math.sin(a), z))
    for i in range(len(prof) - 1):
        for k in range(n):
            j = (k + 1) % n; F.append((i * n + k, i * n + j, (i + 1) * n + j, (i + 1) * n + k))
    bd = P.B(); M = [0 if i < len(prof) - 4 else 1 for i in range(len(prof) - 1) for _ in range(n)]
    bd.add(V, F, M); return bd.mesh(name, angle=50)


def rocks(name, r=.5, ztop=.3, n=260, seed=2):
    rnd = random.Random(seed); bd = P.B()
    for i in range(n):
        rr = r * math.sqrt(rnd.random()); a = rnd.uniform(0, 6.28); s = rnd.uniform(.025, .05)
        z = ztop - rnd.uniform(0, .06) - .03 * (rr / r) ** 2
        v, f = P.superq(s * rnd.uniform(.8, 1.3), s * rnd.uniform(.8, 1.2), s * rnd.uniform(.6, .9), .9, .9, 8, 5)
        v = [(x * (1 + .25 * rnd.uniform(-1, 1)), y * (1 + .25 * rnd.uniform(-1, 1)), zz) for x, y, zz in v]
        bd.add(P.xf(v, P.T((rr * math.cos(a), rr * math.sin(a), z), (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6)))), f, 0)
    return bd.mesh(name, angle=30)


def logs(name, z0=.3, seed=4):
    """split logs leaning into a teepee plus two cross logs; mat 0 wood"""
    rnd = random.Random(seed); bd = P.B()
    def log(pts, r0, sides=7):
        prof = [r0 * rnd.uniform(.75, 1.15) for _ in range(sides)]
        v, f = P.tube([tuple(p) for p in pts], lambda t: r0, sides)
        # make the section irregular (split firewood is not round)
        out = []
        for idx, q in enumerate(v):
            out.append(q)
        bd.add(out, f, 0)
    for k in range(7):
        az = 2 * math.pi * k / 7 + rnd.uniform(-.2, .2); L_ = rnd.uniform(.5, .6); lean = math.radians(rnd.uniform(50, 62))
        foot = Vector((math.cos(az) * .3, math.sin(az) * .3, z0)); d = Vector((-math.cos(az) * math.cos(lean), -math.sin(az) * math.cos(lean), math.sin(lean)))
        log([foot + d * (L_ * i / 6) for i in range(7)], rnd.uniform(.06, .08), 5)
    for k in range(3):
        az = rnd.uniform(0, 3.14); c = Vector((rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), z0 + .04 + .05 * k)); d = Vector((math.cos(az), math.sin(az), 0))
        log([c + d * s for s in (-.3, -.1, .1, .3)], .07, 5)
    return bd.mesh(name, angle=35)


def mat_logs(name):
    """charred split wood with glowing ember cracks near the burning ends"""
    m, nt, out = P.new_mat(name); N = nt.nodes.new; L = nt.links.new
    b = P.principled(nt, srgb(60, 44, 32), .85)
    tc = N('ShaderNodeTexCoord'); geo = N('ShaderNodeNewGeometry'); sz = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sz.inputs[0])
    vo = N('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 40; L(tc.outputs['Object'], vo.inputs['Vector'])
    crack = N('ShaderNodeMapRange'); crack.inputs['From Min'].default_value = .0; crack.inputs['From Max'].default_value = .06; crack.inputs['To Min'].default_value = 1; crack.inputs['To Max'].default_value = 0
    L(vo.outputs['Distance'], crack.inputs['Value'])
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 6; L(tc.outputs['Object'], nz.inputs['Vector'])
    # charring increases toward the centre / top of the stack (where the flame is)
    rad = N('ShaderNodeVectorMath'); rad.operation = 'LENGTH'; L(tc.outputs['Object'], rad.inputs[0])
    hot = N('ShaderNodeMapRange'); hot.inputs['From Min'].default_value = .6; hot.inputs['From Max'].default_value = .2; L(rad.outputs['Value'], hot.inputs['Value'])
    char = N('ShaderNodeMath'); char.operation = 'MULTIPLY_ADD'; L(nz.outputs['Fac'], char.inputs[0]); char.inputs[1].default_value = .8; L(hot.outputs['Result'], char.inputs[2])
    cc = N('ShaderNodeMapRange'); cc.inputs['From Min'].default_value = .7; cc.inputs['From Max'].default_value = 1.1; L(char.outputs[0], cc.inputs['Value'])
    col = N('ShaderNodeMix'); col.data_type = 'RGBA'; L(cc.outputs['Result'], col.inputs['Factor']); col.inputs['A'].default_value = (*srgb(96, 70, 48), 1); col.inputs['B'].default_value = (*srgb(16, 13, 11), 1)
    L(col.outputs[2], b.inputs['Base Color'])
    emb = N('ShaderNodeMath'); emb.operation = 'MULTIPLY'; L(crack.outputs['Result'], emb.inputs[0]); L(cc.outputs['Result'], emb.inputs[1])
    es = N('ShaderNodeMath'); es.operation = 'MULTIPLY'; es.inputs[1].default_value = 14; L(emb.outputs[0], es.inputs[0])
    b.inputs['Emission Color'].default_value = (1, .32, .06, 1); L(es.outputs[0], b.inputs['Emission Strength'])
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .006; L(nz.outputs['Fac'], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    L(b.outputs[0], out.inputs[0]); return m


def flame_box(name, sx=.62, sz=1.15):
    v, f = [(-sx, -sx, 0), (sx, -sx, 0), (sx, sx, 0), (-sx, sx, 0), (-sx, -sx, sz), (sx, -sx, sz), (sx, sx, sz), (-sx, sx, sz)], \
           [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    bd = P.B(); bd.add(v, f, 0); return bd.mesh(name, smooth=False)


def mat_flame(name, H=1.05, R0=.34, strength=40.0, seed=1.3):
    """procedural flame volume: warped noise tongues inside a tapering envelope, blackbody colours"""
    m, nt, out = P.new_mat(name); N = nt.nodes.new; L = nt.links.new
    tc = N('ShaderNodeTexCoord')
    # domain warp, stronger with height, stretched vertically
    mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.6, 2.6, 1.1); mp.inputs['Location'].default_value = (0, 0, -seed); L(tc.outputs['Object'], mp.inputs['Vector'])
    w1 = N('ShaderNodeTexNoise'); w1.noise_dimensions = '3D'; w1.inputs['Scale'].default_value = 2.2; w1.inputs['Detail'].default_value = 4; w1.inputs['Roughness'].default_value = .5
    L(mp.outputs[0], w1.inputs['Vector'])
    sub = N('ShaderNodeVectorMath'); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (.5, .5, .5); L(w1.outputs['Color'], sub.inputs[0])
    sep0 = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sep0.inputs[0])
    hz = N('ShaderNodeMath'); hz.operation = 'DIVIDE'; hz.inputs[1].default_value = H; L(sep0.outputs['Z'], hz.inputs[0])
    amp = N('ShaderNodeMath'); amp.operation = 'MULTIPLY_ADD'; amp.inputs[1].default_value = .8; amp.inputs[2].default_value = .14; L(hz.outputs[0], amp.inputs[0])
    sc_ = N('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; L(sub.outputs[0], sc_.inputs[0]); L(amp.outputs[0], sc_.inputs['Scale'])
    wz = N('ShaderNodeVectorMath'); wz.operation = 'MULTIPLY'; wz.inputs[1].default_value = (1, 1, .25); L(sc_.outputs[0], wz.inputs[0])
    q = N('ShaderNodeVectorMath'); q.operation = 'ADD'; L(tc.outputs['Object'], q.inputs[0]); L(wz.outputs[0], q.inputs[1])
    sq = N('ShaderNodeSeparateXYZ'); L(q.outputs[0], sq.inputs[0])
    cxy = N('ShaderNodeCombineXYZ'); L(sq.outputs['X'], cxy.inputs['X']); L(sq.outputs['Y'], cxy.inputs['Y'])
    r = N('ShaderNodeVectorMath'); r.operation = 'LENGTH'; L(cxy.outputs[0], r.inputs[0])
    t = N('ShaderNodeMath'); t.operation = 'DIVIDE'; t.inputs[1].default_value = H; L(sq.outputs['Z'], t.inputs[0])
    tc1 = N('ShaderNodeClamp'); L(t.outputs[0], tc1.inputs['Value'])
    om = N('ShaderNodeMath'); om.operation = 'SUBTRACT'; om.inputs[0].default_value = 1.0; L(tc1.outputs[0], om.inputs[1])
    env = N('ShaderNodeMath'); env.operation = 'POWER'; env.inputs[1].default_value = .6; L(om.outputs[0], env.inputs[0])
    Rz = N('ShaderNodeMath'); Rz.operation = 'MULTIPLY_ADD'; Rz.inputs[1].default_value = R0; Rz.inputs[2].default_value = 1e-4; L(env.outputs[0], Rz.inputs[0])
    rr = N('ShaderNodeMath'); rr.operation = 'DIVIDE'; L(r.outputs['Value'], rr.inputs[0]); L(Rz.outputs[0], rr.inputs[1])
    shape = N('ShaderNodeMapRange'); shape.inputs['From Min'].default_value = 1.0; shape.inputs['From Max'].default_value = .7; L(rr.outputs[0], shape.inputs['Value'])
    # tongues: fine noise carves the body into licking flames, more so higher up
    mp2 = N('ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (7.5, 7.5, 1.5); mp2.inputs['Location'].default_value = (seed, 0, -seed * 2); L(q.outputs[0], mp2.inputs['Vector'])
    n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.0; n2.inputs['Detail'].default_value = 7; n2.inputs['Roughness'].default_value = .62; n2.inputs['Distortion'].default_value = .4; L(mp2.outputs[0], n2.inputs['Vector'])
    thr = N('ShaderNodeMath'); thr.operation = 'MULTIPLY_ADD'; thr.inputs[1].default_value = .26; thr.inputs[2].default_value = .44; L(tc1.outputs[0], thr.inputs[0])
    cut = N('ShaderNodeMath'); cut.operation = 'SUBTRACT'; L(n2.outputs['Fac'], cut.inputs[0]); L(thr.outputs[0], cut.inputs[1])
    cutm = N('ShaderNodeMapRange'); cutm.inputs['From Min'].default_value = 0; cutm.inputs['From Max'].default_value = .045; L(cut.outputs[0], cutm.inputs['Value'])
    dens = N('ShaderNodeMath'); dens.operation = 'MULTIPLY'; L(shape.outputs['Result'], dens.inputs[0]); L(cutm.outputs['Result'], dens.inputs[1])
    # temperature: hot (yellow-white) low and in the core, cooler (orange-red) at the tips
    tmp = N('ShaderNodeMath'); tmp.operation = 'MULTIPLY'; L(dens.outputs[0], tmp.inputs[0]); L(env.outputs[0], tmp.inputs[1])
    tk = N('ShaderNodeMapRange'); tk.inputs['To Min'].default_value = 1350; tk.inputs['To Max'].default_value = 2500; L(tmp.outputs[0], tk.inputs['Value'])
    bb = N('ShaderNodeValToRGB'); e_ = bb.color_ramp.elements
    e_[0].position = 0; e_[0].color = (1, .16, .01, 1); e_[1].position = 1; e_[1].color = (1, .78, .36, 1); x_ = e_.new(.45); x_.color = (1, .42, .05, 1)
    tn = N('ShaderNodeMapRange'); tn.inputs['From Min'].default_value = 1350; tn.inputs['From Max'].default_value = 2500; L(tk.outputs['Result'], tn.inputs['Value']); L(tn.outputs['Result'], bb.inputs[0])
    es = N('ShaderNodeMath'); es.operation = 'MULTIPLY'; es.inputs[1].default_value = strength; L(dens.outputs[0], es.inputs[0])
    es2 = N('ShaderNodeMath'); es2.operation = 'MULTIPLY_ADD'; es2.inputs[1].default_value = 1.0; es2.inputs[2].default_value = .25; L(env.outputs[0], es2.inputs[0])
    es3 = N('ShaderNodeMath'); es3.operation = 'MULTIPLY'; L(es.outputs[0], es3.inputs[0]); L(es2.outputs[0], es3.inputs[1])
    mp3 = N('ShaderNodeMapping'); mp3.inputs['Scale'].default_value = (12, 12, 3); L(q.outputs[0], mp3.inputs['Vector'])
    n3 = N('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 1.0; n3.inputs['Detail'].default_value = 4; L(mp3.outputs[0], n3.inputs['Vector'])
    var = N('ShaderNodeMapRange'); var.inputs['From Min'].default_value = .3; var.inputs['From Max'].default_value = .7; var.inputs['To Min'].default_value = .25; var.inputs['To Max'].default_value = 1.6; L(n3.outputs['Fac'], var.inputs['Value'])
    es4 = N('ShaderNodeMath'); es4.operation = 'MULTIPLY'; L(es3.outputs[0], es4.inputs[0]); L(var.outputs['Result'], es4.inputs[1]); es3 = es4
    vol = N('ShaderNodeVolumePrincipled'); vol.inputs['Density'].default_value = 0
    dd = N('ShaderNodeMath'); dd.operation = 'MULTIPLY'; dd.inputs[1].default_value = .6; L(dens.outputs[0], dd.inputs[0]); L(dd.outputs[0], vol.inputs['Density'])
    vol.inputs['Color'].default_value = (.3, .25, .2, 1)
    L(bb.outputs[0], vol.inputs['Emission Color']); L(es3.outputs[0], vol.inputs['Emission Strength'])
    L(vol.outputs[0], out.inputs['Volume']); return m


def mat_concrete(name, color=(222, 217, 206)):
    m, nt, out = P.new_mat(name); N = nt.nodes.new; L = nt.links.new
    b = P.principled(nt, srgb(*color), .82)
    tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.7, .7, .7); L(tc.outputs['Object'], mp.inputs['Vector'])
    it = P.photo(nt, 'painted_concrete_diff_2k.jpg', 14.); L(mp.outputs[0], it.inputs['Vector'])
    bw = N('ShaderNodeRGBToBW'); L(it.outputs[0], bw.inputs[0])
    vr = N('ShaderNodeMapRange'); vr.inputs['From Min'].default_value = .2; vr.inputs['From Max'].default_value = .6; vr.inputs['To Min'].default_value = .86; vr.inputs['To Max'].default_value = 1.04; L(bw.outputs[0], vr.inputs['Value'])
    mul = N('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1; mul.inputs['A'].default_value = (*srgb(*color), 1)
    cc = N('ShaderNodeCombineColor'); [L(vr.outputs['Result'], cc.inputs[i]) for i in range(3)]; L(cc.outputs[0], mul.inputs['B']); L(mul.outputs[2], b.inputs['Base Color'])
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; bp.inputs['Distance'].default_value = .002; L(bw.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    L(b.outputs[0], out.inputs[0]); return m
