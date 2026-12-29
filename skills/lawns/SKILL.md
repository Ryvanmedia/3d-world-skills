---
name: lawns
description: How to make a kept lawn that looks mown and healthy near, far and in motion - colour, mower lanes, clumps, edges and how to stop it shimmering or looking like a carpet - in any 3D tool. Use for gardens, parks, golf, sports, hotels, plazas and verges, and whenever grass looks like felt, plastic, a repeating photo, or flickers in a video.
---

# Lawns

*For grass that somebody looks after. For wild ground see ground-cover. Numbers from an offline scene seen from 2 m to 1 km.*

## Steps
1. **Colour first.** Lawn is much darker than people think: linear (.033, .053, .021) to (.052, .074, .029), with patches of (.072, .085, .039). Bright green is what makes it fake.
2. **Three sizes of change:** broad tone over 30 to 80 m, clumps of 0.6 m, blades. Each with its own noise. Never one photo repeated.
3. **Mower lanes** 1.3 m wide, 7% lighter and darker in turn. Faint: you notice them on the second look.
4. **Let detail go before it shimmers.** Blade detail fades out between 90 and 420 m, clumps and lanes between 250 and 900 m. What remains is the mean colour, not a blur.
5. **No shine.** Roughness 1.0, specular 0.12, a touch of sheen (0.12, yellow-green) for low light.
6. **Real blades only near the camera:** to about 25 m, 3 to 5 cm high, leaning all ways, thinner outward so there is no edge where they stop.
7. **Edges.** A lawn ends in a cut line, 2 to 3 cm above or below the paving, with a few blades over it. Trees get a ring of mulch, beds get a border.
8. **Small faults:** a slightly dry patch, a worn corner. Two for each lawn, not twenty.

`blender-kit/tools/materials.py` has it as `lawn(name, lane, angle, photo=None)`.

## Traps
- A ground photo tiled every 2 m shows as a grid from 40 m up. Use it for light and dark only, multiplied over noise.
- Dead grass clumps from a scan pack make a kept lawn look poor. Leave them out.
- Blades up to a hard limit, then flat colour: a circle that moves with the camera.

## Biggest problem found, and the fix
**The far lawns flickered and looked like felt.** The texture was finer than a pixel from 100 m on, so each frame picked different blades. More samples only slowed it. Fading each layer by distance to its own mean colour made it steady, and the same fade took away the felt look. Measured on the same spot between frames, the change fell from 3.7 to 2.2 (steady-video).

## Adapting to your tool
- **three.js / WebGL / WebGPU**: noise and lanes in world space in the fragment shader, fade by view distance, instanced blades near.
- **Blender** (the reference build): node material on world position with Camera Data > View Distance; Geometry Nodes blades near the camera.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same shader; blades in a mesh or compute shader ring round the camera.
- **Game engines**: Unreal landscape material with grass output, Unity Terrain with detail meshes, Godot shader plus MultiMesh.

## Check
Three pictures: from 1.7 m, from 60 m up, from 400 m. Then play ten frames in a loop and look only at the grass.
