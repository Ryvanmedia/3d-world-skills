"""grow_tree.py - grow real trees from a species rule and a seed. Pure numpy + scipy, no 3D package needed; blender_tree() turns the result into meshes.

    t = grow('live_oak', seed=7, detail=1.0)
    t.wood   -> verts (n,3), quads (m,4), uv metres, radius per vertex
    t.shoots -> where leaves or flowers go: position, direction, depth in the crown (0 = outside, 1 = middle)
    t.leaves -> verts, faces and a random tone per leaf, ready to draw (species with leaves)

How it works: the crown is a cloud of points the tree wants to reach (space colonisation). Branches grow toward the nearest free points, a little
at a time, and compete, so no two seeds give the same tree and limbs never look like a pattern. Thickness then follows the pipe rule: a limb is as
thick as all the twigs it feeds. Metres, z up, the foot of the trunk at (0, 0, 0)."""
import numpy as np
from math import pi, cos, sin
from types import SimpleNamespace as NS
from scipy.spatial import cKDTree

SPECIES = {
    # tall, wide: metres (range) | clear: height of the first fork as a share of tall | flat: crown top (1 round, >1 flatter) | low: how far the crown hangs below its middle
    # step: growth step | reach/kill: in steps | points: crown points for a tree of average size | trunk: radius above the root flare as a share of tall | up: pull to the light | crook: gnarl | tip: twig radius | pipe: thickness rule
    'trumpet_tree': dict(gaps=.20, shoots=3, tall=(6.6, 9.2), wide=(5.6, 8.0), clear=(.24, .34), flat=1.0, low=.62, step=.17, reach=9., kill=1.55, points=5600, trunk=.0190, up=.10, crook=.30, tip=.0045, pipe=2.35, lobes=5, hollow=.45, lean=.06),
    'live_oak':     dict(tall=(8.0, 11.5), wide=(11., 16.), clear=(.16, .24), flat=1.5, low=.70, step=.27, reach=8., kill=1.5, points=11500, trunk=.0360, up=.04, crook=.42, tip=.0060, pipe=2.25, lobes=8, hollow=.50, lean=.05, leaf=(.150, .085), per=26, droop=.10, clump=.30),
    'mahogany':     dict(tall=(9.0, 13.0), wide=(7.5, 10.), clear=(.26, .36), flat=1.0, low=.75, step=.25, reach=8., kill=1.5, points=9000, trunk=.0200, up=.14, crook=.24, tip=.0055, pipe=2.35, lobes=7, hollow=.40, lean=.04, leaf=(.165, .075), per=24, droop=.28, clump=.33),
    'small_street': dict(gaps=.16, tall=(4.8, 6.8), wide=(3.8, 5.4), clear=(.30, .40), flat=1.0, low=.80, step=.17, reach=8., kill=1.5, points=4800, trunk=.0170, up=.16, crook=.22, tip=.0045, pipe=2.4, lobes=5, hollow=.35, lean=.03, leaf=(.130, .070), per=22, droop=.12, clump=.24),
}
def _norm(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

def crown_points(sp, rs, H, W):
    """the cloud the tree grows into: several overlapping lobes, empty near the trunk, ragged at the edge"""
    z0 = H * rs.uniform(*sp['clear']); zc = z0 + (H - z0) * .46; up = H - zc; dn = (zc - z0) * sp['low'] / .62; n = int(sp['points'] * (W * W * H / (np.mean(sp['wide']) ** 2 * np.mean(sp['tall']))) ** (2 / 3)); P = []
    L = [(np.array([0, 0, zc + .12 * (H - z0)]), np.array([.50, .50, .85]))]
    for i in range(sp['lobes']):
        a = 2 * pi * (i + rs.uniform(-.3, .3)) / sp['lobes']; r = W * rs.uniform(.22, .34); L.append((np.array([r * cos(a), r * sin(a), zc + rs.uniform(-.30, .34) * (H - z0) * .5]), rs.uniform(.30, .52) * np.array([1, 1, rs.uniform(.6, 1.0)])))
    while len(P) < n:
        q = rs.uniform(-1, 1, (n, 3)); q = q[np.linalg.norm(q, axis=1) < 1]; k = rs.integers(0, len(L), len(q)); c = np.array([L[i][0] for i in k]); s = np.array([L[i][1] for i in k]); p = c + q * s * np.array([W / 2, W / 2, 1]) * np.array([1, 1, 1]); p[:, 2] = c[:, 2] + q[:, 2] * s[:, 2] * np.where(q[:, 2] > 0, up, dn)
        e = np.sqrt((p[:, 0] ** 2 + p[:, 1] ** 2) / (W / 2) ** 2 + (np.where(p[:, 2] > zc, (p[:, 2] - zc) / up, (p[:, 2] - zc) / dn)) ** 2); ok = (e < 1.02) & (e > sp['hollow'] * rs.uniform(.2, 1.3, len(p))) & (p[:, 2] > z0 * .9); P.extend(p[ok].tolist())
    P = np.array(P[:n]); f = rs.normal(0, 1, (26, 3)); f = f / np.linalg.norm(f, axis=1)[:, None] * rs.uniform(.8, 2.1, (26, 1)) / (W * .16); ph = rs.uniform(0, 6.28, 26); g = np.cos(P @ f.T + ph).sum(1) / 26 ** .5      # soft 3D noise: foliage hangs in clouds with sky between them
    P = P[g > np.quantile(g, sp.get('gaps', .30))]; k = int(len(P) * .05); z = rs.uniform(z0, zc + up * rs.uniform(.25, .7), k); ax = rs.normal(0, .10, 2); S = np.c_[ax[0] * (z - z0) + rs.normal(0, .035 * W, k), ax[1] * (z - z0) + rs.normal(0, .035 * W, k), z]; return np.r_[P, S], z0, zc

def grow(species, seed, detail=1., tall=None, wide=None):
    sp = SPECIES[species]; rs = np.random.default_rng(seed * 7919 + 13); H = tall or rs.uniform(*sp['tall']); W = wide or rs.uniform(*sp['wide']) * (H / np.mean(sp['tall'])) ** .5; D = sp['step'] / max(detail, .35) ** .5
    A, z0, zc = crown_points(sp, rs, H, W); A = A[rs.permutation(len(A))[:int(len(A) * min(1, detail ** .8))]]
    # trunk: leans, bends and never stands dead straight
    n = max(3, int(z0 / D)); ln = rs.normal(0, sp['lean'], 2); bend = rs.normal(0, .035, (n + 1, 2)).cumsum(0); N = [np.array([ln[0] * z + bend[i, 0], ln[1] * z + bend[i, 1], z]) for i, z in enumerate(np.linspace(0, z0, n + 1))]; par = [-1] + list(range(n)); dr = [np.array([0, 0, 1.])] * (n + 1)
    N = np.array(N); par = np.array(par); dr = np.array(dr); alive = np.ones(len(A), bool); kids = np.zeros(len(N), int); kids[:-1] = 1
    for it in range(400):
        if not alive.any(): break
        T = cKDTree(N[n:]) ; d, i = T.query(A[alive], distance_upper_bound=sp['reach'] * D * (3.5 if it < 14 else 1.)); hit = np.isfinite(d)
        if not hit.any():
            d, i = T.query(A[alive]); hit = d <= d.min() + D * 2
        i = i[hit] + n; v = _norm(A[alive][hit] - N[i]); S = np.zeros((len(N), 3)); np.add.at(S, i, v); src = np.unique(i); g = _norm(S[src] / np.maximum(np.linalg.norm(S[src], axis=1, keepdims=True), 1e-9) + rs.normal(0, sp['crook'] * .42, (len(src), 3)) + dr[src] * .85 + np.array([0, 0, sp['up']])); new = N[src] + g * D * rs.uniform(.85, 1.15, (len(src), 1))
        dd, _ = T.query(new); keep = dd > D * .35; new, s2, g2 = new[keep], src[keep], g[keep]
        if not len(new): break
        kids = np.r_[kids, np.zeros(len(new), int)]; np.add.at(kids, s2, 1); N = np.r_[N, new]; par = np.r_[par, s2]; dr = np.r_[dr, g2]; dk, _ = cKDTree(new).query(A); alive &= dk > sp['kill'] * D
    m = len(N); ch = [[] for _ in range(m)]
    for q in range(1, m): ch[par[q]].append(q)
    # pipe rule for thickness, from the twigs down (children always come after their parent)
    R = np.zeros(m); p = sp['pipe']
    for q in range(m - 1, -1, -1): R[q] = (sum(R[c] ** p for c in ch[q])) ** (1 / p) if ch[q] else sp['tip'] / min(1, detail ** .25)
    want = max(sp['trunk'] * H, sp['tip'] * 3); R = sp['tip'] * (R / sp['tip']) ** (np.log(want / sp['tip']) / np.log(max(R[n], sp['tip'] * 1.5) / sp['tip'])); foot = np.clip(1 - N[:, 2] / (z0 * .55), 0, 1); R *= 1 + .55 * foot ** 2.2 * (np.arange(m) <= n)
    big = np.array([max(c, key=lambda q: R[q]) if c else -1 for c in ch])
    for _ in range(3):
        k = np.where((big >= 0) & (np.arange(m) > 0))[0]; M = N.copy(); M[k] = .5 * N[k] + .25 * (N[par[k]] + N[big[k]]); N = M
    # chains: from each fork follow the thickest child; everything else starts a new branch
    main = [max(c, key=lambda q: R[q]) if c else -1 for c in ch]; chains = []; stack = [(0, -1)]
    while stack:
        s, frm = stack.pop(); c = ([frm] if frm >= 0 else []) + [s]
        while main[c[-1]] >= 0:
            q = c[-1]; stack += [(k, q) for k in ch[q] if k != main[q]]; c.append(main[q])
        chains.append(c)
    # wood
    V, F, UV, RR = [], [], [], []; nv = 0; own = np.full(m, -1); lines = []
    for ci, c in enumerate(chains):
        P = N[c].copy(); r = R[c].copy()
        if len(c) > 1 and par[c[1]] == c[0] and main[c[0]] != c[1]: r[0] = min(R[c[0]] * .85, r[1] * 1.35)     # a side branch leaves its parent with a collar
        if len(P) > 3:
            keep = [0]
            for j in range(1, len(P) - 1):
                a, b = P[j] - P[keep[-1]], P[j + 1] - P[j]; bend_ = 1 - np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9)
                if bend_ > (.012 if r[j] > .03 else .05) / max(detail, .3) or np.linalg.norm(a) > max(.9 / max(detail, .3), D * 1.2): keep.append(j)
            keep.append(len(P) - 1); P, r = P[keep], r[keep]
        own[c if ci == 0 else c[1:]] = ci
        if ci and own[c[0]] >= 0:            # start exactly on the parent's centre line, so no joint shows a cut end
            Q = lines[own[c[0]]]; a_, b_ = Q[:-1], Q[1:] - Q[:-1]; u_ = np.clip(((P[0] - a_) * b_).sum(1) / np.maximum((b_ * b_).sum(1), 1e-12), 0, 1); C = a_ + b_ * u_[:, None]; P[0] = C[np.argmin(np.linalg.norm(C - P[0], axis=1))]
        lines.append(P.copy())
        k = int(np.clip(round(3 + 26 * r.max() ** .75 * min(1, detail + .2)), 3, 16)); t = _norm(np.gradient(P, axis=0)) if len(P) > 1 else np.array([[0, 0, 1.]]); u = np.cross(t[0], [0.3, .9, .2]); u /= np.linalg.norm(u); L = 0.; ph = rs.uniform(0, 6.28); base = nv
        for j in range(len(P)):
            u = u - t[j] * np.dot(u, t[j]); u /= np.linalg.norm(u) + 1e-9; w = np.cross(t[j], u); L += np.linalg.norm(P[j] - P[j - 1]) if j else 0
            a = np.arange(k) * 2 * pi / k; lump = 1 + (.10 * np.sin(3 * a + ph + L * .8) + .06 * np.sin(5 * a - L * 1.3 + ph)) * (r[j] > .05) + (.22 * np.maximum(0, np.sin(5 * a + ph)) * max(0, 1 - P[j][2] / .6) if c[0] == 0 and P[j][2] < .6 else 0)
            V.append(P[j] + (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w) * (r[j] * lump)[:, None] if np.ndim(lump) else P[j] + (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w) * r[j]); UV.append(np.stack([a / (2 * pi) * max(1, round(2 * pi * r.max() / .35)), np.full(k, L / .7)], 1)); RR.append(np.full(k, r[j])); nv += k
            if j: q0, q1 = nv - 2 * k, nv - k; e = np.arange(k); F.append(np.stack([q0 + e, q0 + (e + 1) % k, q1 + (e + 1) % k, q1 + e], 1))
    wood = NS(v=np.concatenate(V), f=np.concatenate(F), uv=np.concatenate(UV), r=np.concatenate(RR))
    # tips: twig ends, and the last nodes before them
    end = np.array([q for q in range(m) if not ch[q] and q > n], int); lim = np.quantile(R[n + 1:], .62) if m > n + 4 else 9.; near = np.array([q for q in range(m) if q > n and R[q] <= lim], int); dep = lambda P: np.clip(1 - np.sqrt((P[:, 0] ** 2 + P[:, 1] ** 2) / (W / 2) ** 2 + ((P[:, 2] - zc) / (H - zc)) ** 2), 0, 1)
    e0, d0 = N[end], _norm(N[end] - N[par[end]]); ns = sp.get('shoots', 3); i = np.repeat(np.arange(len(end)), ns); d1 = _norm(d0[i] + rs.normal(0, .55, (len(i), 3)) + np.array([0, 0, .22])); ln_ = D * rs.uniform(.5, 1.25, len(i)); p0 = e0[i]; p1 = p0 + d1 * ln_[:, None] * .5; d2 = _norm(d1 + rs.normal(0, .25, d1.shape) + np.array([0, 0, .18])); p2 = p1 + d2 * ln_[:, None] * .5; r0 = sp['tip'] / min(1, detail ** .25) * .8     # fine shoots past every twig end
    if ns:
        a = np.arange(3) * 2 * pi / 3; u = _norm(np.cross(d1, np.array([.31, .87, .21]))); w = np.cross(d1, u); ring = lambda c, r: c[:, None] + r * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]); vv = np.concatenate([ring(p0, r0), ring(p1, r0 * .75), ring(p2, r0 * .4)], 1).reshape(-1, 3); o = np.arange(len(i))[:, None] * 9 + len(wood.v); q = np.concatenate([np.stack([o[:, 0] + b + j, o[:, 0] + b + (j + 1) % 3, o[:, 0] + b + 3 + (j + 1) % 3, o[:, 0] + b + 3 + j], 1) for b in (0, 3) for j in range(3)])
        wood = NS(v=np.r_[wood.v, vv], f=np.r_[wood.f, q], uv=np.r_[wood.uv, np.tile([[0, 0], [.33, 0], [.66, 0], [0, .1], [.33, .1], [.66, .1], [0, .2], [.33, .2], [.66, .2]], (len(i), 1))], r=np.r_[wood.r, np.full(len(vv), r0)])
    shoots = NS(p=p2, d=d2, depth=dep(p2))
    t = NS(shoots=shoots, species=species, seed=seed, H=H, W=W, wood=wood, nodes=N, ends=NS(p=N[end], d=_norm(N[end] - N[par[end]]), depth=dep(N[end])), near=NS(p=N[near], d=_norm(N[near] - N[par[near]]), depth=dep(N[near])), leaves=None, zc=zc)
    if 'leaf' in sp: t.leaves = leaves(t, sp, rs, detail)
    return t

def leaves(t, sp, rs, detail):
    """every leaf its own small folded kite: 4 corners, 2 faces, bent along the middle; shoots cluster round the twig ends, looser inside"""
    S, B = t.shoots, t.near; E = NS(p=np.r_[S.p, B.p], d=np.r_[S.d, B.d], depth=np.r_[S.depth, B.depth]); w = np.clip(1.15 - .55 * E.depth, .25, 1.15) * np.r_[np.ones(len(S.p)), np.full(len(B.p), .45)]; per = max(2, int(round(sp['per'] * min(1, detail) ** .35))); k = rs.poisson(per * w * .62); i = np.repeat(np.arange(len(E.p)), k); n = len(i); big = 1 / min(1, detail) ** .42
    out = _norm(E.p[i] - np.array([0, 0, t.zc * .82])); off = rs.normal(0, 1, (n, 3)); off = _norm(off) * rs.uniform(.15, 1, (n, 1)) ** .5 * sp['clump'] * big ** .5; P = E.p[i] + off + E.d[i] * sp['clump'] * .35; P[:, 2] -= sp['droop'] * rs.uniform(0, 1, n) * .5
    ax = _norm(_norm(off) * .8 + E.d[i] * .6 + out * .35 + np.array([0, 0, -sp['droop']]) + rs.normal(0, .35, (n, 3))); up = _norm(np.array([0, 0, 1.]) * 1.0 + out * .65 + rs.normal(0, .55, (n, 3))); side = _norm(np.cross(ax, up)); up = np.cross(side, ax); s = rs.uniform(.72, 1.25, n)[:, None] * big; L, Wd = sp['leaf']
    a = P; b = P + ax * L * .48 * s + side * Wd * .5 * s + up * L * .10 * s; c = P + ax * L * s - up * L * .10 * s; d = P + ax * L * .48 * s - side * Wd * .5 * s + up * L * .10 * s
    v = np.stack([a, b, c, d], 1).reshape(-1, 3); o = np.arange(n)[:, None] * 4; f = np.concatenate([np.stack([o[:, 0], o[:, 0] + 1, o[:, 0] + 2], 1), np.stack([o[:, 0], o[:, 0] + 2, o[:, 0] + 3], 1)]); return NS(v=v, f=f, tone=np.repeat(rs.uniform(0, 1, n), 4), depth=np.repeat(E.depth[i], 4), along=np.tile([0, .5, 1, .5], n))

# ---------------------------------------------------------------- low planting: hedges, mounds, grasses, groundcover. Same idea, no wood needed: every leaf is real and random
SHRUBS = {
    # w, h metres | n leaves | leaf length, width | tilt: 0 leaves lie on the surface, 1 stand up | shape: dome, box, tuft
    'hedge':  dict(w=1.10, h=1.05, n=4200, leaf=(.058, .036), tilt=.40, shape='box'),
    'mound':  dict(w=1.20, h=.95, n=3000, leaf=(.068, .038), tilt=.42, shape='dome'),
    'cover':  dict(w=.62, h=.26, n=760, leaf=(.050, .034), tilt=.50, shape='dome'),
    'grass':  dict(w=.90, h=.62, n=260, leaf=(.62, .012), tilt=1., shape='tuft'),
    'strap':  dict(w=.70, h=.85, n=70, leaf=(.52, .070), tilt=1., shape='tuft'),
}
def shrub(kind, seed, detail=1.):
    sp = SHRUBS[kind]; rs = np.random.default_rng(seed * 131 + 7); n = int(sp['n'] * detail); W, H = sp['w'], sp['h']; L, B = sp['leaf']; big = 1 / detail ** .45
    if sp['shape'] == 'tuft':                    # blades rise from one crown and arch over: 4 segments each
        a = rs.uniform(0, 2 * pi, n); lean = rs.uniform(.12, 1.05, n) ** .8; ln = L * rs.uniform(.65, 1.2, n) * (H / .62 if kind == 'grass' else 1); V, F, T = [], [], []; o = np.c_[rs.normal(0, W * .07, (n, 2)), np.zeros(n)]
        k = 5; u = np.linspace(0, 1, k); dirh = np.c_[np.cos(a), np.sin(a), np.zeros(n)]; side = np.c_[-np.sin(a), np.cos(a), np.zeros(n)]; ang = lean[:, None] * (.35 + 1.25 * u[None] ** 1.6); step = ln[:, None] / (k - 1); r = np.cumsum(np.sin(ang) * step, 1) - np.sin(ang[:, :1]) * step; z = np.cumsum(np.cos(ang) * step, 1) - np.cos(ang[:, :1]) * step
        c = o[:, None] + dirh[:, None] * r[..., None] + np.array([0, 0, 1.]) * z[..., None]; wd = B * big * .5 * np.sin(np.clip(u * .92 + .10, 0, 1) * pi) ** .6; v = np.stack([c - side[:, None] * wd[None, :, None], c + side[:, None] * wd[None, :, None]], 2).reshape(-1, 3); b = np.arange(n)[:, None] * 2 * k
        f = np.concatenate([np.concatenate([np.stack([b[:, 0] + 2 * j, b[:, 0] + 2 * j + 1, b[:, 0] + 2 * j + 3], 1), np.stack([b[:, 0] + 2 * j, b[:, 0] + 2 * j + 3, b[:, 0] + 2 * j + 2], 1)]) for j in range(k - 1)]); return NS(v=v, f=f, tone=np.clip(np.repeat(rs.uniform(.15, .85, n), 2 * k) + np.tile(np.repeat(u, 2), n) * .25 - .1, 0, 1), W=W, H=H)
    q = _norm(rs.normal(0, 1, (n, 3))); q[:, 2] = np.abs(q[:, 2]); ph = rs.uniform(0, 6.28, 3); lump = 1 + .10 * np.sin(q[:, 0] * 5 + ph[0]) + .10 * np.sin(q[:, 1] * 6 + ph[1]) + .07 * np.sin(q[:, 2] * 7 + ph[2]); r = np.where(rs.uniform(0, 1, n) < .68, rs.uniform(.80, 1.04, n), rs.uniform(.38, .80, n)) * lump      # two thirds make the skin, the rest a dark inside, so you never look through
    if sp['shape'] == 'box': m = np.abs(q).max(1)[:, None]; q2 = q / m; P = (q2 * .72 + q * .28) * r[:, None] * np.array([W / 2, W * .36, H * .5]) ; low = rs.uniform(0, 1, n) < .5; P[:, 2] = np.where(low, -P[:, 2], P[:, 2]) + H * .5
    else: P = q * r[:, None] * np.array([W / 2, W / 2, H * .92])
    out = _norm(P - np.array([0, 0, H * .35])); ax = _norm(rs.normal(0, .75, (n, 3)) + out * sp['tilt'] + np.array([0, 0, .25])); up = _norm(out + rs.normal(0, .45, (n, 3))); side = _norm(np.cross(ax, up)); up = np.cross(side, ax); s = rs.uniform(.7, 1.25, n)[:, None] * big
    v = np.stack([P, P + ax * L * .45 * s + side * B * .5 * s + up * L * .08 * s, P + ax * L * s, P + ax * L * .45 * s - side * B * .5 * s + up * L * .08 * s], 1).reshape(-1, 3); v[:, 2] = np.maximum(v[:, 2], .01); o = np.arange(n) * 4; dep = np.clip(1.0 - r / lump, 0, .5) * 1.5; f = np.r_[np.c_[o, o + 1, o + 2], np.c_[o, o + 2, o + 3]]; tone = np.repeat(np.clip(rs.uniform(0, 1, n) * .8 + .25 - dep - .35 * (1 - P[:, 2] / H), 0, 1), 4)
    if kind in ('hedge', 'mound'):               # a dark solid core: the shade inside a real hedge, so nothing shows through
        nu, nv = 14, 8; a, e = np.meshgrid(np.arange(nu) * 2 * pi / nu, np.linspace(-pi / 2 if sp['shape'] == 'box' else 0, pi / 2, nv)); q = np.stack([np.cos(a) * np.cos(e), np.sin(a) * np.cos(e), np.sin(e)], -1).reshape(-1, 3); rr = .74 * (1 + .08 * np.sin(q[:, :1] * 5 + ph[0]) + .08 * np.sin(q[:, 1:2] * 6 + ph[1]))
        c = (q / np.abs(q).max(1)[:, None] * .72 + q * .28) * rr * np.array([W / 2, W * .36, H * .5]) + np.array([0, 0, H * .5]) if sp['shape'] == 'box' else q * rr * np.array([W / 2, W / 2, H * .92]); c[:, 2] = np.maximum(c[:, 2], .02); b = len(v); g = np.arange(nv - 1)[:, None] * nu + np.arange(nu); h = np.arange(nv - 1)[:, None] * nu + (np.arange(nu) + 1) % nu; g, h = g.ravel() + b, h.ravel() + b
        v = np.r_[v, c]; f = np.r_[f, np.c_[g, h, h + nu], np.c_[g, h + nu, g + nu]]; tone = np.r_[tone, np.zeros(len(c))]
    return NS(v=v, f=f, tone=tone, W=W, H=H)

if __name__ == '__main__':
    import time, sys
    for sp in SPECIES:
        for d in (1., .12):
            t0 = time.time(); t = grow(sp, 3, d); print(f'{sp:13s} detail {d}: {t.H:.1f} m tall, {t.W:.1f} m wide, nodes {len(t.nodes)}, wood quads {len(t.wood.f)}, twig ends {len(t.ends.p)}, leaves {0 if t.leaves is None else len(t.leaves.f) // 2}, max radius {t.wood.r.max():.2f} m, {time.time() - t0:.1f} s')
