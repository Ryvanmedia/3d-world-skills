// Faces of buildings that you see from behind, so they are missing in the picture. Shoots rays from outside; both sides count.
// Settings (CHECK): groups = regex of object names to test (default "house|cabin|bridge|building"),
// skip = regex of mesh or material names to leave out (default "leaves|water|glass|pane").
// Faces under the ground or water also count: look at where they are before you fix anything.
(() => {
  const S = globalThis.CHECK ?? {}, e = window[S.global ?? "__scene3d"], T = e.THREE;
  if (!T) return "needs adapter.THREE";
  const V = T.Vector3, R = new T.Raycaster(), out = [];
  const groupRe = new RegExp(`^(${S.groups ?? "house|cabin|bridge|building"})`, "i"), skip = new RegExp(S.skip ?? "leaves|water|glass|pane", "i");
  R.near = 0; R.far = 400;
  e.scene.updateMatrixWorld(true);
  const groups = [];
  e.scene.traverse((g) => { if (groupRe.test(g.name)) groups.push(g); });
  for (const g of groups) {
    const ms = [];
    g.traverse((o) => { if (o.isMesh && !o.material.transparent && !skip.test(o.material.name + o.name)) ms.push(o); });
    if (!ms.length) continue;
    const box = new T.Box3();
    ms.forEach((m) => box.expandByObject(m));
    const olds = ms.map((m) => m.material), twin = new Map();
    ms.forEach((m) => { if (!twin.has(m.material)) { const c = m.material.clone(); c.side = T.DoubleSide; twin.set(m.material, c); } m.material = twin.get(m.material); });
    let n = 0, bad = 0, s = 7;
    const where = {}, r = () => (s = (s * 16807) % 2147483647) / 2147483647, t = Date.now();
    while (n < 260 && Date.now() - t < 9000) {
      const a = r() * 6.283, up = r() < 0.25 ? -0.3 : r() * 0.6;
      const to = new V(box.min.x + (box.max.x - box.min.x) * r(), box.min.y + (box.max.y - box.min.y) * r(), box.min.z + (box.max.z - box.min.z) * r());
      const dir = new V(Math.cos(a), -up, Math.sin(a)).normalize();
      R.set(to.clone().addScaledVector(dir, -300), dir);
      const h = R.intersectObjects(ms, false)[0];
      if (!h) continue;
      n++;
      const normal = h.face.normal.clone().transformDirection(h.object.matrixWorld);
      if (normal.dot(dir) > 0.02) {
        bad++;
        (where[h.object.name || h.object.material.name] ??= []).push([h.point.x, h.point.y, h.point.z].map((q) => +q.toFixed(1)).join());
      }
    }
    ms.forEach((m, i) => (m.material = olds[i]));
    out.push(`${g.name}: ${n} rays, ${bad} inside-out ${JSON.stringify(where)}`);
  }
  return out.length ? out : "no object matched groups";
})()
