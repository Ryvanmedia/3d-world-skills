# 3D world skills for Claude

59 skills that teach Claude how to build realistic 3D worlds: land, sky and light, water, trees, buildings, rooms, film shots, speed, and how to check the result. They were learned the hard way, building walkable, filmable worlds in a real-time engine, and are written so they work with **any** 3D tool: three.js or Babylon, Blender, a custom C++ engine (OpenGL, Vulkan, DirectX), Unreal, Unity or Godot.

Each skill is one folder with a `SKILL.md`: when to use it, the steps, the numbers that work, the mistakes already made, how to adapt it to your tool, and how to check it.

**New here? Read [START-HERE.md](START-HERE.md) first.** It gives the order to build a world in and which skill to open at each step.

## Install

**Claude Code** (one project or every project):
```
git clone <this repo> 3d-world-skills
# for one project:
mkdir -p your-project/.claude/skills && cp -r 3d-world-skills/skills/* your-project/.claude/skills/
# or for all your projects:
mkdir -p ~/.claude/skills && cp -r 3d-world-skills/skills/* ~/.claude/skills/
```
Claude picks a skill by its description, so you do not have to name it. Copy `START-HERE.md` next to your project's CLAUDE.md, or point to it there.

**Claude apps (web, desktop):** run `bash tools/zip-skills.sh`, then upload the zips from `dist/` where the app lets you add skills (in Settings, when skills are turned on for your account). Upload only the ones you need if you prefer: each skill stands on its own.

**Any other agent:** the files are plain Markdown. Put the folder where your agent reads instructions.

## The skills

| Area | Skills |
|---|---|
| The whole order | new-world (with `scene-spec-template.md`) |
| Surfaces | surface-textures, normal-mapping, roughness, procedural-noise, fabric-leather-wood, weathering, subsurface-scattering |
| Water | water, swimming-pools, flow-mapping, planar-reflection, water-caustics |
| Nature | fills-in-as-you-walk, growing-trees, trees-at-a-distance, palms, hedges-and-planting, lawns, boulders, leaves-and-wind, ground-cover, terrain-and-erosion, mountain-resort, real-mountains, snow |
| Town | city-buildings, streets-and-parking, realistic-cars, stone-paving, storefront-glass, coloured-facade-light, city-distance-and-haze, outdoor-furniture |
| Building | building-kit, stone-and-timber, modern-interiors, mid-century-modern, tufted-leather, fur-rugs, boats-and-vehicles, seeded-randomness |
| Light | sky-and-light, soft-shadows, volumetric-mist, fresnel-rim-light, baked-light, ambient-occlusion, lamps-and-reflections |
| Film | film-look, movie-shots, fire-smoke-effects |
| Finishing | speed-and-loading, check-the-work (with ready checking tools), steady-video, render-on-a-desktop-gpu |
| Ready tools and assets | blender-kit (working Python), asset-library, licensed-models |

**Ten realism layers belong in every world from the first minute:** procedural noise, normal mapping, roughness, ambient occlusion, soft directional shadows, subsurface scattering, planar reflection, water caustics, Fresnel rim light and volumetric mist. Give each a strength you can turn per scene (1 as tuned, 0 off), so a new scene starts with all of them on.

## What is and is not here
- **Here:** techniques, numbers, traps and fixes, plus notes on how to do each one in three.js, Blender, custom C++ and the big game engines. `check-the-work/tools` has working checking tools for three.js web scenes and a Blender render script.
- `blender-kit/tools` has working Blender Python: tree grower, planting, palms, car paint and glass, lawn, paving, pool water, haze, furniture, fire pit and a video steadier.
- **Not here:** an engine, assets or textures. Bring your own. Where a skill says "your asset library", any source works, including free CC0 libraries.
- The numbers came from one real-time engine working in metres and centimetres. Treat them as a strong starting point and tune them to your scale and renderer.

## Grow them for your own use
These are templates. They get better each time they are used, if you let them.

**After every use, do this for each skill you used:**
1. Look at that one layer in the finished picture: near, far, in low sun and in shade.
2. Name its single biggest problem. "Looks good" is not an answer.
3. Fix the cause, not the picture.
4. Write the problem, the cause and the fix into the skill, under "Biggest problem found, and the fix". If it could not be fixed, say so there.

**Make them yours:**
- Replace the examples in "Adapting to your tool" with your own engine's real file and function names, so Claude goes straight to the right place.
- Add your project's taste rules (style, era, what never to show) to START-HERE.md or your CLAUDE.md, not to each skill.
- Add a new skill as a new folder with a `SKILL.md`: frontmatter with `name` (same as the folder) and a `description` that says what it does and "Use when ...". Copy the sections of any skill here.
- Keep them true: when a skill turns out wrong, change it in the same change as the code. `node tools/check-skills.mjs` checks the frontmatter of every skill.

## License
MIT, see [LICENSE](LICENSE). Use them, change them, share them.
