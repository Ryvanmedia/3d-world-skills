---
name: swimming-pools
description: How to make a swimming pool look real by day and dusk - calm reflective water, mosaic floor with moving light, underwater lamps, coping and waterline - in any 3D tool, including a version that loops for video. Use for any pool, plunge pool, fountain basin or hotel deck, and whenever pool water looks like blue plastic, a mirror, a rough sea or an empty hole.
---

# Swimming pools

*Tuned over several rounds on one pool by day. For lakes and sea see water; for bubbling or steaming tubs see hot-water; for the light net alone see water-caustics.*

## Steps
1. **A real basin.** 1.2 to 1.5 m deep, with walls, steps and a floor. Water colour comes from the tiles and the depth, not from blue paint in the water.
2. **Tiles.** 2.5 cm glass mosaic in five blues and greens, linear about (.055, .44, .58), one tile in fourteen much paler, grout between them, a grey band 15 cm high at the waterline.
3. **Water level** 8 to 10 cm below the coping, or level with it for an overflow pool.
4. **The surface.** Clear, IOR 1.333, faint aqua tint (.70, .955, .985). Three waves: a slow swell 2.4 m long that does most of the work, a ripple of 0.7 m at a quarter of its height, and fine ripple at a thirtieth. Total height under 6 cm. Hotel pools are calm.
5. **Reflection.** Plain physics looks dull in a render, because the sky and buildings round it are simpler than life. Lift the mirror part about three times (factor 3.4, floor 0.055) and keep it under full white.
6. **Let the sun in.** Shadow rays pass through the surface tinted a little. Without this the floor is black.
7. **The net of light** on the floor and lower walls: 20% on the floor, 10% on the walls, moving slowly.
8. **Underwater lamps** every 3.3 m along the walls, 60 to 70 cm down: a steel ring, a glowing lens, and an area light of 30 cm in cyan (.22, .80, 1.0), **tilted down and narrowed to 105 degrees**.
9. **Coping** in honed stone, 30 to 40 cm wide, a few wet spots. Loungers, umbrellas and a towel tell people the size.

`blender-kit/tools/materials.py` has `pool_water`, `pool_mosaic` and `pool_light`.

## A loop for video
Drive the noise in four dimensions. Move the third and fourth along a circle, once round in the length of the clip. The last frame then equals the first, with no cross-fade.

## Traps
- Faces of the deck slab lying exactly on the pool walls render as black bands. Delete them.
- Lamps that shine sideways paint the wall of the building above blue.
- Bump on the surface only, never on a thick glass block: light then bends twice.

## Biggest problem found, and the fix
**First too rippled, then too flat.** With strong ripples it looked like a pond in the wind. Turned down, the reflections went with them and it looked like blue glass. The two are separate: keep the wave height low and raise the reflection. Fine ripple at a thirtieth of the swell gives the broken edges in the mirror without the restless surface.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: planar-reflection for the mirror, screen-space refraction for the floor, light net as an animated texture.
- **Blender** (the reference build): `materials.py`; Cycles, with keyframed 4D noise.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: planar mirror pass, refraction with depth tint, one normal field from three moving waves.
- **Game engines**: Unreal single layer water, Unity HDRP water or a refraction shader, Godot screen-texture refraction.

## Check
From standing height at the edge: you see the floor near your feet and the sky at the far end. From above: tile colour, lamps and the light net.
