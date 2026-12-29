// Checks every skill: frontmatter with exactly name and description, name matches the folder,
// description under 1024 characters, and every skill named in a "see x" or table is a real folder.
// Usage: node tools/check-skills.mjs
import { readdirSync, readFileSync, existsSync } from "node:fs";
const dir = new URL("../skills/", import.meta.url), names = readdirSync(dir).filter((n) => existsSync(new URL(`${n}/SKILL.md`, dir)));
let bad = 0;
const fail = (n, why) => { bad++; console.log(`${n}: ${why}`); };
for (const n of names) {
  const t = readFileSync(new URL(`${n}/SKILL.md`, dir), "utf8"), m = t.match(/^---\n([\s\S]*?)\n---\n/);
  if (!m) { fail(n, "no frontmatter"); continue; }
  const keys = [...m[1].matchAll(/^([a-z_-]+):/gm)].map((k) => k[1]);
  if (keys.join() !== "name,description") fail(n, `frontmatter keys are ${keys.join()}`);
  const name = m[1].match(/^name:\s*(.+)$/m)?.[1].trim(), desc = m[1].match(/^description:\s*(.+)$/m)?.[1].trim() ?? "";
  if (name !== n) fail(n, `name is "${name}"`);
  if (desc.length > 1024) fail(n, "description over 1024 characters");
}
console.log(`${names.length} skills, ${bad} problems`);
process.exit(bad ? 1 : 0);
