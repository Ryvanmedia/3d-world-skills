// look.cjs out.jpg "x,y,z>lx,ly,lz[@fov]" ... : one sheet with a picture from each spot, looking at the second point.
// Units are your scene's units (metres in the reference build). FRAMES (default 5) frames are drawn before each picture,
// so anything that settles over frames (temporal smoothing, streaming, exposure) has settled.
const page = require("./page.cjs"), sharp = require("sharp");
const G = process.env.SCENE_GLOBAL ?? "__scene3d";
(async () => {
  const [, , out, ...spots] = process.argv, p = await page(), shots = [];
  if (!out || !spots.length) { console.log('look.cjs out.jpg "x,y,z>lx,ly,lz@fov" ...'); process.exit(1); }
  for (const s of spots) {
    const [data, triangles, calls] = await p.evaluate(async ([g, s, frames]) => {
      const e = window[g], c = e.camera;
      const [way, fov] = s.split("@"), [from, to] = way.split(">").map((q) => q.split(",").map(Number));
      e.pause?.();
      c.position.set(...from);
      c.fov = +(fov ?? 62);
      c.updateProjectionMatrix();
      c.lookAt(...to);
      c.updateMatrixWorld();
      let last = [0, 0];
      const info = e.renderer?.info;
      for (let i = 0; i < frames; i++) {
        if (info) info.reset?.();
        e.render();
        if (info?.render) last = [info.render.triangles, info.render.calls ?? info.render.drawCalls ?? 0];
        await new Promise((r) => setTimeout(r, 2));
      }
      // Read the canvas right after a render, in the same task, or it may come back empty.
      const url = e.still ? await e.still() : (e.render(), e.renderer.domElement.toDataURL("image/jpeg", 0.92));
      return [url, ...last];
    }, [G, s, +(process.env.FRAMES ?? 5)]);
    shots.push(Buffer.from(data.split(",")[1], "base64"));
    // A broken shader or a missing texture can give a black picture without any error message.
    const st = await sharp(shots.at(-1)).stats(), light = st.channels.slice(0, 3).reduce((a, c) => a + c.mean / 3, 0), spread = st.channels[1].stdev;
    console.log(s, `${(triangles / 1e6).toFixed(2)} million triangles, ${calls} draw calls, brightness ${light.toFixed(0)}`,
      light < 8 ? "TOO DARK: is something broken?" : light > 235 ? "TOO BRIGHT" : spread < 4 ? "EMPTY?" : "");
  }
  const m = await sharp(shots[0]).metadata(), W = Math.min(960, m.width), H = Math.round((W * m.height) / m.width), C = Math.min(2, shots.length);
  const parts = await Promise.all(shots.map(async (s, i) => ({ input: await sharp(s).resize(W, H).toBuffer(), left: (i % C) * W, top: Math.floor(i / C) * H })));
  await sharp({ create: { width: W * C, height: H * Math.ceil(shots.length / C), channels: 3, background: "#000" } }).composite(parts).jpeg({ quality: 88 }).toFile(out);
  await p.evaluate((g) => window[g].resume?.(), G);
  process.exit(0);
})().catch((e) => { console.log("FAILED", e.message.slice(0, 500)); process.exit(1); });
