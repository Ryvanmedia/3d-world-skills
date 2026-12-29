// Flies a moving body into every building at 24 units/s, 40 times each, and tells what it went through.
// Every surface counts from both sides. Needs the adapter's THREE and collide(from, to) -> where the body ends up.
// Settings (CHECK): groups = regex of top-level object names to test (default "house|cabin|bridge|building"),
// skip = regex of mesh names that are not solid (default "water|smoke|flame|leaves|glass").
(() => {
  const S = globalThis.CHECK ?? {}, e = window[S.global ?? "__scene3d"], T = e.THREE;
  if (!T || !e.collide) return "needs adapter.THREE and adapter.collide(from, to)";
  const V = T.Vector3, out = [], began = performance.now(), ray = new T.Raycaster();
  const groups = new RegExp(`^(${S.groups ?? "house|cabin|bridge|building"})`, "i"), skip = new RegExp(S.skip ?? "water|smoke|flame|leaves|glass", "i");
  let seed = 7;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  e.pause?.();
  e.scene.updateMatrixWorld(true);
  const names = [...new Set(e.scene.children.map((o) => o.name))].filter((n) => groups.test(n));
  for (const name of names) {
    const all = [], box = new T.Box3();
    for (const g of e.scene.children) if (g.name === name) g.traverse((m) => {
      if (!m.isMesh || skip.test(m.name)) return;
      box.expandByObject(m);
      all.push(m);
    });
    if (!all.length) continue;
    const mid = box.getCenter(new V()), half = box.getSize(new V()).multiplyScalar(0.5), sides = new Map(all.map((m) => [m.material, m.material.side])), where = {};
    let flights = 0, through = 0;
    for (let k = 0; k < 40 && performance.now() - began < 45000; k++, flights++) {
      const aim = new V(mid.x + (rnd() * 2 - 1) * half.x * 0.8, mid.y + (rnd() * 1.6 - 0.6) * half.y, mid.z + (rnd() * 2 - 1) * half.z * 0.8);
      const way = new V(rnd() * 2 - 1, rnd() * 1.2 - 0.25, rnd() * 2 - 1).normalize();
      const from = aim.clone().addScaledVector(way, half.length() + 8), dt = [1 / 60, 1 / 20, 0.1][k % 3]; // slow frames too: big steps tunnel
      from.y = Math.max(box.min.y + 4, from.y);
      const go = aim.clone().sub(from).normalize().multiplyScalar(24);
      let at = from.clone();
      for (let i = 0; i < 4 / dt; i++) {
        const next = e.collide(at.clone(), at.clone().addScaledVector(go, dt)), step = next.clone().sub(at), long = step.length();
        if (long < 1e-5) { at = next; continue; }
        ray.set(at, step.divideScalar(long));
        ray.far = long;
        for (const m of sides.keys()) m.side = T.DoubleSide;
        const hit = ray.intersectObjects(all, false)[0];
        for (const [m, side] of sides) m.side = side;
        if (hit) { through++; where[hit.object.name] = (where[hit.object.name] ?? 0) + 1; break; }
        at = next;
      }
    }
    out.push(`${name}: ${flights} flights, went through ${through} ${through ? JSON.stringify(where) : ""}`);
  }
  e.resume?.();
  return out.length ? out : "no object matched groups";
})()
