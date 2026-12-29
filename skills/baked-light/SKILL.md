---
name: baked-light
description: How to work out sky shade and bounced light once, offline, and look it up while drawing, so even phones get soft real shade under roofs and trees and natural light in rooms, in any 3D tool or engine. Use when a room or shaded place looks flat, too dark, too blue or evenly lit, after moving walls or furniture, after changing a scene's buildings or trees, or when a phone shows worse light than a computer.
---

# Baked light

*For baking sky shade and bounced light into a lookup that is cheap to read. The numbers came from a real-time engine with its own offline baker; tune them to your own scale and renderer.*

Bounced light is what separates a photo from a game. It is too slow to work out live on a phone, so it is worked out once and stored.

## Rooms
Light in a room is what makes it a room: bright near the window, dim in the corner, warm above a lamp, a little of the floor's colour on the ceiling.
- A small offline baker (in the reference build, a C++ program) follows light from the sun, the sky and every lamp through the furnished world, seven bounces, and stores it **every 40 cm** in each room: how much, and how far it leans to each side.
- A main house: one box round all its rooms. Cabins, mills and other huts: each building you can enter describes its own rooms, up to 6 kinds in a world. Buildings of one design share one bake, and the four nearest are lit.
- The lookup in the shader takes three reads for every dot. The old way needed seven and had a sample every 1.3 m.
- Files stay small: about 415 KB for a house and two huts, 85 for a cabin, 37 for a loft. Brightness in steps of 3.5%, and only the difference to the spot before is stored.
- **To make it:** export the finished scene and run the baker. One to six minutes for a world, without a graphics card. 512 rays per sample for publishing, 128 for a look. Record which bake belongs to which scene; remove old bakes and their files.
- Make the bake's key from the plan, the furniture and the hour. Move a wall, a rug or the sun and it has to be made again. Chairs are left out, they may move.
- **Without it** a world falls back to a plain even light. That looks clean and dead. So: do it for every new world, last.

## Outdoors
- **To make it:** re-bake after every change to land or buildings.
- An export step writes the world as triangles with their colour, and the sky.
- The baker follows light rays through it: how much sky each spot sees, the light that bounces there, and from which side it comes.
- The result is a small box of numbers, fine near buildings and coarse far off. The shader looks it up for every dot.
- Beyond the sharp shadows, 34 m out, the baked shadows take over.
- The scene names which bake it uses.

## Use it for more than light
- Weathering: moss where little sky is seen and silver wood where a lot is (weathering).
- Exposure: it tells the camera how dark a place is.

## Traps
- Rooms must not leak outside. The baker copies outside values into walls, so a dark room does not bleed through.
- The hour is part of it. At another hour the far shadows are left out.
- A new world without baked light works, but looks flatter.

## Biggest problem found, and the fix
**Rooms were flat.** One sample every 1.3 m cannot show a corner, and some huts had none at all. Now 40 cm, in every building.
**The new light did nothing in the huts, and no error said so.** The question "is this dot inside the room?" was asked after its answer had been used, so the answer was always no and black sofas mirrored the open sky. In a node-based shader, a branch has to sit inside the function that uses its result. How it was found: turn one light off at a time and see whether the picture changes. If it does not, that light never arrived.
**Then the cabins were red like a darkroom.** Brown wood lit by lamps really does have sixteen times more red than blue, but an eye gets used to it. Ease the tint: pull a strong tint in toward neutral and leave a mild one alone.
**Every room had the same brightness setting.** A kitchen was too dark while a loft was fine. The camera now reads how bright the room is it stands in and opens or closes halfway toward it.

**The outside of the cabin was black.** Every part of a hut took the light of a room, its outer walls too. A hut now tells where its rooms are, and each wall gets the light of the side it faces: sky outside, lamps inside. Every new building you can enter needs this.
A snowy scene had no baked sky light at all. It took 98 seconds to make: export, bake, compress, one line in the scene. Snow throws light up, so the ground colour in the export has to be snow. Do this for every new world.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): offline baker writes 3D textures (light plus direction), read in a node material per pixel.
- **Blender**: Cycles Bake (Combined or Diffuse) to lightmap UVs for export; inside Blender, EEVEE Irradiance Volumes and Reflection Cubemaps (Light Probes) do the same job.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: an offline path tracer (CPU or compute) that writes irradiance probes or spherical-harmonic volumes; sample them in the lighting pass.
- **Game engines**: Unreal Lightmass or Lumen; Unity Progressive Lightmapper and Adaptive Probe Volumes; Godot LightmapGI (or VoxelGI/SDFGI when live).

## Check
Turn the room light off and on: the picture must change. Compare a corner, the ceiling and the space under a table before and after. The bake's key must match the scene, and a test that reads the bake must pass.
