---
name: check-the-work
description: How to check a 3D scene or world before saying it is done - pictures from many spots, floating objects, inside-out or see-through walls, flicker, phone loading, tests, publishing. Includes ready tools for three.js web scenes and a Blender render script. Use after every change to a scene, building, furniture, material, light or shot, before publishing, and whenever someone reports a glitch.
---

# Checking the work

*How to look at a scene before calling it done. The habits work in any tool; the ready-made tools in `tools/` are for three.js web scenes and Blender, and are easy to copy for other engines.*

Most faults people found in finished scenes (floating bottles, a see-through bridge, flickering doorways) could have been found by looking from more places. Never say "done" from one nice picture.

## Tools in this folder
See `tools/README.md` for setup and the small adapter your page exposes. Build your app first, then:

| Tool | What it does |
|---|---|
| `bash tools/browser.sh start` / `stop` | Serves your built app and one browser that stays open, and stops both |
| `node tools/open.cjs "<scene url>"` | Opens a scene and waits until everything is in |
| `node tools/look.cjs out.jpg "x,y,z>lx,ly,lz@fov" ...` | Pictures from these spots, in scene units, on one sheet |
| `node tools/ask.cjs tools/floating.js` | Lists furniture and props that rest on nothing |
| `node tools/ask.cjs tools/inside-out.js` | Shoots rays at buildings and counts faces seen from behind |
| `node tools/ask.cjs tools/crash.js` | Flies a moving body into every building at full speed and tells what it went through |
| `node tools/phone.cjs URL` | Loads a page as a phone and gives times and errors |
| `blender -b scene.blend --python tools/blender/look.py -- out "spots"` | The same spot pictures, rendered in Blender |

## What to look at
1. Eye height (about 165 cm) at 6 or more spots, and every spot a camera or visitor will go.
2. **From below, behind and close up:** under bridges, tables and stairs.
3. Through every door you added or changed, in both directions.
4. 40 cm from anything new.
5. In motion for flicker. Two pictures a frame apart that differ on a still wall mean two faces in one plane.
6. Next to a door or a person, for size.

Open the pictures and look. A script that passes is not a look.

## Before publishing
- Your type check, lint and build must pass.
- Your tests must pass, including any you wrote for collision bodies, bridges, small details and baked light.
- Re-check any new model or surface on its own, close up; bake the light again if rooms changed (baked-light).
- Publish with a plain description of what changed, wait until the deploy has finished, then load the live page as a phone.

## For every glitch someone reports
Find the cause, look for the same fault elsewhere (one wrong sheet meant four), add a test that fails on the old code, then add the lesson to the skill it belongs to.

## Biggest problem found, and the fix
**A black scene passed every test.** One setting on a lamp turned all pictures black: no error, no warning, all tests green, page loads in 9 s. Only looking showed it. `tools/look.cjs` (and `tools/blender/look.py`) now print the brightness of each picture and warn when it is black, white or empty. When something breaks: put back the last changes one at a time in a copy of the project, do not guess.
Second: the first picture after loading can miss furniture that is still coming in. Take it again before reporting a fault.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): the tools here, driven through Playwright and a headless Chromium with SwiftShader, so no graphics card is needed (each picture then takes seconds).
- **Blender**: `tools/blender/look.py` renders the same spots; use `scene.ray_cast` from a script for floating and inside-out checks; Mesh Analysis overlays and Face Orientation (blue/red) show flipped faces at a glance.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: add a headless "render this spot to a file" mode and a debug command that ray-casts props and building faces; print mean brightness of every capture.
- **Game engines**: an editor script that places a camera at each spot and saves a high-resolution screenshot (Unreal `HighResShot`, Unity `ScreenCapture`, Godot `get_viewport().get_texture().get_image()`), plus line traces / raycasts for the floating and see-through checks.

## Be honest in the report
Say what was not tested. Software rendering is not a real phone or a real graphics card. "inside-out" also counts faces under ground or water; look at where they are. "floating" also names cushions, which rest on a soft seat, and lamps with a clamp that goes below the table top; look before you move anything.
