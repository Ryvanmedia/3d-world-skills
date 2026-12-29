---
name: snow
description: How to cover a world in snow, frost, falling flakes and chimney smoke - thick on roofs and rails, dry under roofs, caught in branches, trodden on paths. Works in any engine or 3D tool. Use for winter, snow, ice, frost, ash, sand or dust that settles on things, or any weather that falls from the sky.
---

# Snow, and anything else that settles

*Lying snow, falling flakes and smoke, driven by a sky-occlusion map. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

Keep it in one weather module. In the scene description: weather with snow (0 to 1), falling (0 to 1) and haze.

## What makes it look real
1. **It knows what the sky can reach.** Take one depth picture of all solid things from straight above (a cover map). Under a roof it stays dry, both for lying snow and for flakes.
2. **It has thickness.** Lay a real layer of up to 26 cm on roofs, rails, steps and walls, rounded at the edges, settled by averaging with its neighbours.
3. **It depends on slope.** A snow function added to any finished material: full on flat, none on steep, with a ragged edge from noise.
4. **Trees catch it** where twigs lie flat and are seen from above.
5. **Hollows hold more, crests are blown bare** (the same relief term as the land colour).
6. **Paths are trodden:** darker, with dents.
7. **Cold takes colour away** from bark and leaves: frost, up to 62%.
8. **Sparkle** close up only, and it changes as you move.

## Colour
White snow in shade is blue, in evening sun it is orange. Its own colour is (0.83, 0.86, 0.90), never 1. Let sky and sun do the rest.

## Falling
9,000 flakes (2,600 on phones) in a box of 26 × 15 × 26 m that moves with the camera and wraps round. Each has its own speed and sway. Flakes closer than half a metre disappear, or they look like bugs on the lens.

Chimney smoke in the same module: 70 soft puffs that rise, spread and thin out over 17 seconds.

## The same for other things
- **Ash or dust:** other colour, less thick, snow at 0.4.
- **Sand:** let wind direction decide instead of "up": more on one side.
- **Rain:** not built. It needs streaks for drops, wet surfaces (lower roughness, darker colour) and rings on the water.

## Light passes into snow
Snow on the ground uses the "snow" kind of subsurface-scattering. Snow on roofs and rails is still plain.

## Traps
- New objects added later have no snow until the cover picture is taken again.
- Snow over lamps and glowing windows: keep it off them.
- Exposure: snow is bright, so go down to about 0.56 at dusk.

## Biggest problem found, and the fix

**It snowed inside the cabin.** Flakes were kept out by a picture of the roofs from above, and thin gaps between roof parts let some through. Now they also ask whether they are inside a room, from each building's room volumes. Look up at the ceiling of every room in a snowy world.
**A brown speckled band, up to 1 m wide, ran along the water.** Snow was faded out over 40 cm of height with fine noise, which on a flat bank is a metre of pepper. Real snow ends in a clean lip just above the water. Now it fades over 5 cm with noise as large as a hand. The rule: fade by the width you want to see on the ground, not by height.
Second: snow on needles close up was flat white cut-outs. Caught snow now breaks it up along each twig within 26 m.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): an orthographic depth render from above as the cover map, a snow term added to node materials by normal Y, and instanced flakes in a wrapping box.
- **Blender**: Geometry Nodes on faces with Normal Z above a threshold, Extrude Mesh and smoothing for thickness; Raycast up to find cover; particles or Geometry Nodes for flakes.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a top-down shadow-map-style depth pass, a shader function on normal and cover, and a GPU particle system in a camera-relative box.
- **Game engines**: Unreal world-aligned snow material with a SceneCapture2D from above and Niagara flakes; Unity VFX Graph and a top-down depth camera; Godot GPUParticles3D with GPUParticlesCollisionHeightField3D.

## Check
Look under the porch: dry. Look at a railing from the side: a round cushion of snow. Stand in falling snow inside the cabin: none.
