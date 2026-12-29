// open.cjs URL : opens your scene and waits until all of it is in. Prints each error once.
// Needs the small adapter described in README.md (window.__scene3d, or the name in SCENE_GLOBAL).
const page = require("./page.cjs");
const G = process.env.SCENE_GLOBAL ?? "__scene3d";
(async () => {
  const p = await page(100), from = Date.now(), seen = new Set();
  p.on("console", (m) => {
    const t = m.text().slice(0, 400);
    if (/error|warning/.test(m.type()) && !/GPU stall|GL Driver/.test(t) && !seen.has(t)) console.log(seen.add(t) && t);
  });
  p.on("pageerror", (e) => console.log("ERROR", e.message.slice(0, 400)));
  await p.goto(process.argv[2], { waitUntil: "commit" });
  await p.waitForFunction((g) => { const s = window[g]; return s && s.loaded && (s.progress ?? 1) >= 0.95; }, G, { timeout: 95000, polling: 500 });
  console.log("all in after", (Date.now() - from) / 1000, "s");
  process.exit(0);
})().catch((e) => { console.log("FAILED", e.message.slice(0, 500)); process.exit(1); });
