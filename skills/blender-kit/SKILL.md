---
name: blender-kit
description: Ready Blender Python tools to start a realistic scene from instead of from zero - trees and hedges grown from a seed, palms, car paint and car glass, lawns, stone paving, pool water, shop glass, distance haze, a fire pit, outdoor furniture, mass instancing and a flicker remover for video. Use at the start of any Blender scene, and whenever a skill in this set names a tool file.
---

# Blender kit

*Working Python for Blender 4.2 and newer (tested in 5.3 with Cycles). Metres, z up. Everything is generic: no real makes, no real places.*

Do not rebuild what is here. Copy `tools/` into your project, import what you need, and put improvements back.

## What is in `tools/`
| File | Gives you | Skill that explains it |
|---|---|---|
| `nodekit.py` | short way to write node materials; `instancer()` for thousands of copies in one object | this one |
| `grow_tree.py` | trees, hedges, mounds, grasses, groundcover as plain numbers; needs only numpy and scipy, so it works outside Blender too | growing-trees, hedges-and-planting |
| `plants.py` | the same as Blender objects with bark, leaf and petal materials | growing-trees |
| `palms.py` | coconut and royal palms, every leaflet folded | palms |
| `materials.py` | car paint, car glass, lawn, limestone, pool water, mosaic, pool light, shop glass, haze | realistic-cars, lawns, stone-paving, swimming-pools, storefront-glass, city-distance-and-haze |
| `furniture.py` | umbrella, sun lounger, cushions, fabric, piping, wrinkles | outdoor-furniture |
| `fire_pit.py` | ring, lava rock, logs, flame | fire-smoke-effects |
| `steady_video.py` | flicker score and flicker removal for a rendered fly-through | steady-video |
| `demo.py` | one small scene with all of it | |

## Steps
1. Run `demo.py` once. If the picture looks right, the kit works on your machine.
2. Build in **modules that each do one thing** to an open file (ground, buildings, streets, cars, trees, light) and a small runner that opens a file, runs the modules you name, and saves under a new name. Any step can then be redone alone, and a mistake never costs the whole scene.
3. Put things you repeat on points with `instancer(name, protos, points, rot, scale, colour, pick, collection, proto_collection)`. Colour goes to the material as the instance attribute `icol`. 7,000 cars cost the memory of 14.
4. Photo textures are optional. Set `KIT_TEXTURES` to a folder with your CC0 scans.
5. Render a crop at the final size, not the whole frame small. A small frame hides exactly the faults people will see.

## Traps
- `materials.clear()` on a mesh sets every face back to slot 0. Swap a slot instead.
- Two flat faces at the same height render black or flicker. Merge them, or keep 5 mm between them.
- Imported models bring materials with the same names as yours. Remove or rename them after each import, or the second car wears the first car's paint.
- An 8 GB machine that dies without a message ran out of memory. Run one render at a time and leave out what the crop does not show.
- Blender's fluid simulation is missing or broken in some builds. `fire_pit.py` does not need it.

## Biggest problem found, and the fix
**Every new round started from zero.** Each asset was built inside one project's scene, tied to its positions. The next scene could not use it. Now builders make a thing at the origin in its own frame, and a separate module places it. Only builders belong in this kit.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: run `grow_tree.py` offline and export the arrays, or port it: it is plain vector maths. The materials are recipes of numbers you can copy into a shader.
- **Blender** (the reference build): import the files as they are, in the bpy module or in Blender's own Python.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: bake the grower's output to vertex buffers; read `materials.py` as pseudocode.
- **Game engines**: export the objects as glTF or FBX with their colour attribute; rebuild leaf materials with a two-sided foliage shader.

## Check
`demo.py` renders without errors, and you can name every tree in it.
