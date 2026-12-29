---
name: surface-textures
description: How to turn a photo scan into a wall, floor, roof or ground that looks real - correct size in metres, no visible repeats, tinting, extra grain, joints and stains - and how to add a new material, in any 3D tool or engine. Use whenever adding or fixing any wall, floor, ground, stone, wood, plaster, concrete or tile surface, or when a pattern visibly repeats, looks blurry, stretched or the wrong size.
---

# Surfaces from scans

*For building real-looking surfaces from scanned textures. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Everything is measured in metres. That one habit prevents most mistakes: a brick is the same size on every wall.

## Add a material
One entry in your material table: the scan it uses (photo), a tint, its real width in metres (size), a plain colour and roughness to show until the scan is in, and its kind. The kind (concrete, plaster, boards, tiles, marble, weave, soil, flat) picks how its grain behaves.

Then make sure the scan is in your asset library (any CC0 source works) and make the smaller copy for phones and low-end devices.

## How the layers go on (one shared surface shader)
1. The scan, at its real size.
2. The same scan again, 1.31 times larger and shifted by (0.37, 0.71), shown in cloudy patches. This hides the repeat. Not for boards, tiles or anything with straight lines: they would cross.
3. The tint, then clouds: times 0.82 to 1.18.
4. Fine grain at arm's length, in tone and in relief.
5. Cavities from the scan at 70%.
6. What was done to it: the same shader can draw panel joints, tie holes and rain runs on cast concrete.
7. Weather, outdoors only (see weathering).

Ground is a mix of three scans in its own ground shader: soil with moss, old leaves, river stones. A mask per point says how much of each, broken up with noise so the borders are ragged.

## Tint instead of a new download
The same scan becomes several materials with a tint: one rough wood scan tinted honey, then again for cladding, timber, logs and grey weathered wood. Tints above 1 are fine. Pull bright scans down: autumn leaves are toned to 42% of their colour, because real litter is brown and grey.

## Texture coordinates
- Box and bevelled-box builders should give coordinates in metres that carry on from piece to piece.
- Give each board or stone its own random offset, or they all show the same spot.
- Wood grain must run along the wood. A beam builder should turn it for you. For a box you may have to swap the two.

## Traps
- Scan too bright: outdoors everything ends up between 0.05 and 0.5. White above 0.8 only for snow and paint.
- Blurry close up: phones load 512 or 1024. Add grain instead of a bigger picture.
- New numbers written into a shader make a new shader. Use uniforms.
- No picture has loaded yet: draw a procedural stand-in from code, so nothing is ever blank.

## Biggest problem found, and the fix
**One wood scan is on five materials, and its white scuffs gave it away on every wall.** 5% of that scan is almost twice as bright as the rest, 1% two and a half times. Those few dots are what the eye finds again. Now everything above a "knee" of 0.14 keeps only a quarter of its extra brightness, in the surface shader. Measure a new scan before use: if its brightest 1% is more than twice its middle, give it a knee.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): one node material samples the scan twice at world-metre coordinates and mixes by a shared noise texture; tint, size and knee are uniforms.
- **Blender**: Texture Coordinate (Object) into a Mapping node scaled in metres, two Image Texture nodes (Box projection where there are no good UVs) mixed by a Noise Texture mask, Multiply for the tint.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: one surface shader that reads world position in metres, takes two samples plus a noise mask, with per-material values in a uniform or constant buffer; use mipmaps and anisotropic filtering.
- **Game engines**: Unreal's WorldAlignedTexture material function, Unity Shader Graph's Triplanar node, Godot StandardMaterial3D's UV1 Triplanar and World Triplanar options.

## Check
From 30 m: no pattern. From 3 m: right size next to a door (2.1 m). From 0.5 m: still sharp.
