// Objects that rest on nothing. Looks at the foot of every object marked as a prop and checks that something is under it.
// Settings (CHECK): box = [minX, minZ, maxX, maxZ] to look inside (default: everywhere),
// props = which objects count: objects with userData.prop === true (default), or a regex of names in "names",
// hangs = regex of names that may hang (default "pendant|chandelier|art|mirror|frame|clock|curtain").
(() => {
  const S = globalThis.CHECK ?? {}, e = window[S.global ?? "__scene3d"], T = e.THREE;
  if (!T) return "needs adapter.THREE";
  const v = new T.Vector3(), [x0, z0, x1, z1] = S.box ?? [-1e9, -1e9, 1e9, 1e9];
  const isProp = S.names ? ((o) => new RegExp(S.names, "i").test(o.name)) : ((o) => o.userData?.prop === true);
  const hangs = new RegExp(S.hangs ?? "pendant|chandelier|art|mirror|frame|clock|curtain", "i");
  e.scene.updateMatrixWorld(true);
  const props = [], all = [];
  e.scene.traverse((o) => { if (isProp(o) && o.position.x > x0 && o.position.x < x1 && o.position.z > z0 && o.position.z < z1 && !hangs.test(o.name)) props.push(o); });
  e.scene.traverse((o) => { if (o.isMesh && !o.isInstancedMesh && !o.isSkinnedMesh) all.push(o); });
  const tri = (o, f) => {
    const p = o.geometry.attributes.position, ix = o.geometry.index, n = ix ? ix.count : p.count, m = o.matrixWorld;
    for (let i = 0; i < n; i += 3) f([0, 1, 2].map((k) => v.fromBufferAttribute(p, ix ? ix.getX(i + k) : i + k).applyMatrix4(m).toArray()));
  };
  const boxes = new Map(all.map((o) => [o, new T.Box3().setFromObject(o)])), out = [];
  for (const g of props) {
    const own = new Set();
    g.traverse((o) => own.add(o));
    let foot = 9e9;
    const pts = [];
    g.traverse((o) => o.isMesh && o.visible && tri(o, (t) => { for (const q of t) if (q[1] < foot) foot = q[1]; }));
    g.traverse((o) => o.isMesh && tri(o, (t) => { for (const q of t) if (q[1] < foot + 0.012) pts.push(q); }));
    const pick = pts.filter((_, i) => i % Math.max(1, Math.floor(pts.length / 24)) === 0).slice(0, 26), best = pick.map(() => -9e9);
    const near = all.filter((o) => {
      if (own.has(o)) return false;
      const b = boxes.get(o);
      return b.min.y < foot + 0.05 && pick.some((q) => q[0] > b.min.x - 0.001 && q[0] < b.max.x + 0.001 && q[2] > b.min.z - 0.001 && q[2] < b.max.z + 0.001);
    });
    // the highest surface under each sample point of the foot
    for (const o of near) tri(o, ([a, b, c]) => {
      const D = (b[2] - c[2]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[2] - c[2]);
      if (Math.abs(D) < 1e-9 || Math.min(a[1], b[1], c[1]) > foot + 0.05) return;
      pick.forEach((q, i) => {
        const l = ((b[2] - c[2]) * (q[0] - c[0]) + (c[0] - b[0]) * (q[2] - c[2])) / D, m = ((c[2] - a[2]) * (q[0] - c[0]) + (a[0] - c[0]) * (q[2] - c[2])) / D;
        if (l < -0.002 || m < -0.002 || l + m > 1.002) return;
        const y = l * a[1] + m * b[1] + (1 - l - m) * c[1];
        if (y < foot + 0.05 && y > best[i]) best[i] = y;
      });
    });
    const gaps = best.map((y) => foot - y), bad = gaps.filter((x) => x > 0.015).length;
    if (gaps.length && bad / gaps.length > 0.12)
      out.push(`${g.name || g.type} at ${g.position.toArray().map((n) => n.toFixed(2)).join()} unsupported ${bad}/${gaps.length}, gap ${(Math.min(...gaps) * 100).toFixed(1)}..${(Math.min(9, Math.max(...gaps)) * 100).toFixed(0)} cm`);
  }
  return [`${props.length} props checked`, ...out];
})()
