---
name: city-distance-and-haze
description: How to build the last kilometres of a view - far town, tree canopy, coast, water and the haze that ties it together - so the horizon looks endless, real and calm in motion. Works in any 3D tool. Use for drone shots, roof terraces, balconies, skylines and any view beyond 500 m, and whenever the world ends in an edge, a grey sheet or a buzzing carpet of blocks.
---

# City distance and haze

*For views from 20 to 150 m up over a flat or coastal town. For mountains see real-mountains.*

## Steps
1. **Know what is really there.** Coast, rivers, parks and big landmarks come from map data to 25 km. Everyone who lives there knows where the water is.
2. **Rings.** To 750 m real buildings (city-buildings). To 2.4 km simple blocks and separate light trees. To 7.5 km tree clumps 60 to 100 m wide and pitched-roof houses. Beyond: one ground with broad tone, and the haze.
3. **Trees are the far town.** From 100 m up a leafy town is more canopy than roof. 14,000 trees and 13,000 clumps did more than any building.
4. **Middle tones only.** Far roofs near white and far walls near black flicker. From 1.5 km let every far material drift to a middle tone of its own.
5. **Water.** Cut the land along the coast and put water 1.2 m lower. Shallow water is greener, deep water bluer; the change takes about 250 m. Bright near the horizon by reflection.
6. **Haze in the materials, not as fog in the air.** Mix toward the haze colour with distance: nothing before 240 m, then 1 − e^(−(d − 240)/7500), at most 90%. Seen by the camera only. It costs nothing, edges stay clean, and near things get no glow.
7. **The sky must meet it.** Give the sky the same colour at the horizon: a narrow bright band and a broad soft one. If you can see where land ends, one of the two is wrong.
8. **Haze colour by the hour.** Midday slightly blue-white (1.02, 1.045, 1.09). Late sun warmer. Brown haze by day looks like smog.

`blender-kit/tools/materials.py` has `haze(materials, colour, start, length)`. Call it for everything outside, last.

## Traps
- A ground plane under everything can hide the sea you modelled. Look from above without haze once.
- Haze on the main subject takes its contrast away. Start it behind the subject.
- Several flat layers at the same height turn black or flicker far off, where depth is least exact. Make them one surface.

## Biggest problem found, and the fix
**There was a bay in the scene that nobody had seen.** The water lay 1.2 m under a solid sheet of land 52 km wide. All earlier rounds had tuned the grey sheet. Turn layers off one by one before tuning what you think you see.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: a fog function in one shared shader chunk with a start distance; instanced clumps; logarithmic depth.
- **Blender** (the reference build): a node group before every Material Output, using Camera Data > View Distance and Is Camera Ray.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same formula at the end of every fragment shader; reversed depth.
- **Game engines**: exponential height fog with a start distance and sky light matched to it.

## Check
Make the picture grey. Near, middle and far should be three clear steps, and the line between land and sky should be soft.
