// ask.cjs check.js ['{"json":"settings"}'] : runs a check inside the open scene and prints what it finds.
// The settings, if given, are available to the check as globalThis.CHECK.
const page = require("./page.cjs"), { readFileSync } = require("node:fs");
(async () => {
  const p = await page(60), settings = JSON.parse(process.argv[3] ?? "{}");
  settings.global ??= process.env.SCENE_GLOBAL ?? "__scene3d";
  await p.evaluate((s) => { globalThis.CHECK = s; }, settings);
  console.log(JSON.stringify(await p.evaluate(readFileSync(process.argv[2], "utf8")), null, 1));
  process.exit(0);
})().catch((e) => { console.log("FAILED", e.message.slice(0, 900)); process.exit(1); });
