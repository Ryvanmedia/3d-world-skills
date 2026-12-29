// phone.cjs URL [picture.png] : loads a page as a phone and prints times, failed requests and errors.
// DEVICE picks any Playwright device name (default "Pixel 7"; "iPhone 14" works too, but it is still Chromium).
const { chromium, devices } = require("playwright");
const G = process.env.SCENE_GLOBAL ?? "__scene3d";
(async () => {
  setTimeout(() => { console.log("LIMIT"); process.exit(2); }, +process.env.LIMIT * 1000 || 85000);
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--disable-gpu-watchdog"] });
  const c = await b.newContext({ ...devices[process.env.DEVICE ?? "Pixel 7"], ignoreHTTPSErrors: true }), p = await c.newPage();
  p.on("pageerror", (e) => console.log("ERR", e.message.slice(0, 200)));
  p.on("requestfailed", (r) => console.log("FAILED REQUEST", r.url().slice(0, 120), r.failure()?.errorText));
  p.on("response", (r) => r.status() >= 400 && console.log(r.status(), r.url()));
  const t = Date.now(), s = () => ((Date.now() - t) / 1000).toFixed(1) + "s";
  await p.goto(process.argv[2], { waitUntil: "commit" });
  console.log(s(), "answered");
  await p.waitForFunction((g) => window[g], G, { timeout: 50000 });
  console.log(s(), "scene there");
  await p.waitForFunction((g) => window[g].loaded, G, { timeout: 50000 }).then(() => console.log(s(), "loaded"), () => console.log(s(), "NOT loaded"));
  await p.waitForTimeout(+(process.env.SETTLE ?? 8000));
  await p.screenshot({ path: process.argv[3] || "phone.png" });
  console.log(s(), "picture");
  await b.close();
  process.exit();
})().catch((e) => { console.log("FAIL", e.message.slice(0, 200)); process.exit(1); });
