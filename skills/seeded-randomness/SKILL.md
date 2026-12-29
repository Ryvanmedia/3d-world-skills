---
name: seeded-randomness
description: How to make things look natural by varying every copy (size, turn, tint, spacing, lean) while the result stays the same on every visit, in any 3D tool or engine. Use whenever placing or building more than one of anything (trees, leaves, stones, books, boards, grass, crowds, windows), whenever something looks copied, tiled, blocky or too perfect, or when a scene must play back identically.
---

# Randomness that looks natural and never changes

*For varied but repeatable placement and building. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Real things are never twice the same. But a world that is different on each visit breaks saved light, videos and tests. So all chance comes from a seed.

## Recipe
1. Use one small seeded generator, e.g. `rng(seed)`: a function that gives numbers from 0 to 1, always the same row for the same seed. Never use the language's unseeded random in a scene.
2. Give every object its own seed, made from what it is: its place in the list times a large odd number. A meadow uses one seed per 5 m square, so a square looks the same when you walk back to it.
3. Vary everything a maker or nature would vary. Pick from this list, small amounts each:
   - size: 0.8 to 1.2 for made things, 0.6 to 1.6 for grown things
   - turn: any angle for grown things, 1 to 5 degrees for laid things such as stones and books
   - tint: 0.875 to 1.125 by default; use a spread of 0.4 to 0.5 for stone
   - spacing: place at (i + chance × 0.7) / n, not at i / n
   - which part of the picture it shows: shift the texture by a random few metres, or neighbouring boards show the same knot
   - now and then leave one out (a path skips 3% of its stones)
4. Clump. Even scattering looks planted. Multiply the chance by slow noise (see procedural-noise) so there are thick and bare patches.

## Spirals, not circles
Things that grow round a stem turn by about 2.4 radians (137.5 degrees) each time, plus or minus 0.35. That is the sunflower angle: no two end up in line. Use it for branches (see growing-trees).

## Shapes that vary well
- Most small, few large: use chance to the power 3 for pebbles and debris.
- Two kinds: 16% of grass blades are tall, the rest short. One average size looks like a brush.
- No two neighbours the same: take the shade from a list of 7 to 9 real colours, then darken or lighten it.

## Traps
- Adding one new random call in the middle shifts everything after it. Add new calls at the end or give the new part its own seed, or a finished forest rearranges itself.
- Random turn on something people build straight (door frames, shelves) looks broken, not natural.
- Give each builder its own seeded generator, so the same building comes out every time whatever else changed.

## Biggest problem found, and the fix
**The stream had the same two scanned stones, 42 times.** A stone builder now makes its own: a ball, squashed, with 5 to 9 flat breaks and worn round again. Nine shapes, sizes by chance to the power 2.4 from 12 cm to 1.15 m. With the power at 5 nearly all were pebbles that vanished in the snow: pick the power by what can still be seen from where the camera stands.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a small seeded generator shared by all builders, and instanced meshes with a matrix and colour per copy.
- **Blender**: Geometry Nodes Random Value with Seed and ID, Distribute Points on Faces (Seed, Poisson Disk), Rotate and Scale Instances; in Python, a seeded random.Random, never the bare module.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: your own PCG, xorshift or splitmix generator, seeded by a hash of the index; std::rand and the standard distributions can differ between compilers, so write the 0-to-1 step yourself.
- **Game engines**: Unreal FRandomStream and the seeds in the PCG framework; Unity System.Random(seed) or Unity.Mathematics.Random; Godot RandomNumberGenerator with its seed set.

## Check
Build it twice and compare the points: they must be equal. Look at a row of ten side by side: if you can spot the copy, add variation.
