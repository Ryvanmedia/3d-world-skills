# Checking tools

Small tools that look at a scene the way a person would: pictures from many spots, objects floating in the air,
faces seen from behind, bodies that fly through walls, and how a phone loads it.

The browser tools work with any web scene built on three.js. The Blender tool works with any .blend file.
For another engine, copy the idea (see "Other engines" below); the checks are simple on purpose.

## Setup (browser)
```
npm i -D playwright sharp
npx playwright install chromium
```

## The adapter: the only thing your page has to add
Expose one object on `window` (name `__scene3d`, or set `SCENE_GLOBAL`). Only `camera`, `render` and `loaded` are required.

```js
import * as THREE from "three";
window.__scene3d = {
  THREE,                       // floating.js, inside-out.js and crash.js use it
  scene, camera, renderer,     // your three.js objects
  get loaded() { return everythingIsIn; },   // true once the scene has streamed in
  progress: 1,                 // optional, 0..1
  render() { renderer.render(scene, camera); },
  pause() { loop.stop(); },    // optional: stop your own loop while a picture is taken
  resume() { loop.start(); },  // optional
  // optional: your own capture, returning a data URL (for post-processing or WebGPU readback)
  // still: async () => myComposer.capture(),
  // optional, for crash.js: move a body from -> to through your collision, return where it ends up (a THREE.Vector3)
  // collide: (from, to) => physics.sweep(from, to),
};
```
Only add it in development builds if you prefer (`if (import.meta.env.DEV)`).

## Use
| Tool | What it does |
|---|---|
| `bash tools/browser.sh start` / `stop` | Serves your built app and keeps one headless browser open. Set `SERVE_CMD` and `SITE_URL` for your stack |
| `node tools/open.cjs "<url of your scene>"` | Opens the scene and waits until everything is in; prints each error once |
| `node tools/look.cjs out.jpg "x,y,z>lx,ly,lz@fov" ...` | Pictures from these spots on one sheet, with brightness, triangles and draw calls |
| `node tools/ask.cjs tools/floating.js '{"box":[0,0,20,10]}'` | Lists props that rest on nothing |
| `node tools/ask.cjs tools/inside-out.js '{"groups":"house\|bridge"}'` | Shoots rays at buildings and counts faces seen from behind |
| `node tools/ask.cjs tools/crash.js` | Flies a body into every building at full speed and tells what it went through |
| `node tools/phone.cjs "<url>" phone.png` | Loads the page as a phone and prints times, failed requests and errors |
| `blender -b scene.blend --python tools/blender/look.py -- out "x,y,z>lx,ly,lz@60"` | The same spot pictures from Blender |

After every build, stop and start `browser.sh` again, or you look at the old build.

## Other engines
- **Unreal / Unity / Godot:** a small editor script or console command that takes the same spot string, places a camera,
  renders, saves the picture and prints its mean brightness. Use the engine's own line trace / raycast for the
  floating and inside-out checks (trace down from each prop's base; trace at building faces and compare the hit normal
  with the ray).
- **Custom C++:** add a command-line mode, e.g. `--shot "x,y,z>lx,ly,lz@fov" out.png`, that renders one frame
  offscreen and exits. Then the same habits apply: many spots, open every picture, warn on black.
