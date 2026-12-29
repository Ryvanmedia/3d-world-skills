---
name: normal-mapping
description: How to give flat surfaces fine relief (grain, pebbles, mortar, threads, ripples, dents) with normal maps made from heights or scans, at the right strength and on any shape, in any 3D tool or engine. Use whenever a wall, floor, bark, leather, cloth, stone, snow or water looks flat or painted on, when relief looks inside out, or when adding close-up detail without more geometry.
---

# Normal mapping

*For adding fine relief to surfaces without more geometry. The numbers came from a real-time engine; tune them to your own scale and renderer.*

A normal map changes which way each dot of a surface faces, so light and shine react to bumps that are not there. It is right for relief under about 5 mm. Anything bigger that you see from the side has to be real shape (see building-kit).

## Make one from heights
1. Make a height picture H, 512 × 512, from noise or a pattern.
2. For each dot: nx = (left - right) × strength, ny = (up - down) × strength. Wrap round at the edges or a seam shows.
3. Divide by the length of (nx, ny, 1), then store as value × 0.5 + 0.5.

Strengths used for generated maps: 2.2 for procedural stand-in textures, 1.6 for the shared grain picture, 2 for leather and cloth covers, 3 for water.

## Add layers of relief
Add the sideways part (x and y) of each map, then make the length 1 again at the end. Do not average whole normals: that flattens them. The surface shader does: scan + grain × relief. The second copy of the scan is blended in patches to hide repeats, colour and relief with the same mask, or the bumps no longer fit the picture.

## On shapes without good texture coordinates
Lay the map on from three sides and blend by which way the surface faces, to the power 4 to 6 so the blend stays narrow. The wear layer and the cloth and leather covers do this. Work in the world's directions, then turn the result to the camera with the camera's matrix.

## Strengths that work
- Fine wear on finished models: 0.22, fading out between 0.8 and 4 m
- Leather 0.62, woven cloth 0.6, wool 0.95, wood pores 0.3, velvet 0.28
- Bark 1.5, fir bark 1.6
- Lake ripples: calm them with distance, 1 / (distance × 0.022 + 1), or the water sparkles

## Traps
- Relief looks pressed in instead of raised: the green channel is upside down. Swap up and down.
- A back face lights the wrong way: multiply the normal by the face direction, as two-sided leaves must.
- Colour pictures are sRGB, normal maps are not. A normal map loaded as colour makes everything look tilted.
- Compressing a normal map too hard gives blocks on shiny things. Save at quality 88 or higher.

## Not used in the reference build
Parallax and displacement mapping. Deep relief (stone walls, roof tiles) is built from real pieces instead. That looks better from the side.

## Biggest problem found, and the fix
**Trunks in low sun were smooth and beige.** Relief only shows where light grazes it; sun from the front wipes it out. So grooves must also be dark in the colour: the bark now takes 62% of its colour's strength from how flat the relief is at that spot. The same trick helps brick joints, planks and stitching. Keep it under 65% or it looks drawn with a pen.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): normal maps generated into data textures with no colour space, x/y parts added in a node material and normalised once.
- **Blender**: Bump node from a Noise or Voronoi height (chain Bump nodes through their Normal input), or Normal Map node with the image set to Non-Color; Box projection for three-sided mapping.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: central differences in a compute or offline pass, MikkTSpace tangents, two-channel compression (BC5) with z rebuilt in the shader, and a partial-derivative or whiteout blend for layers.
- **Game engines**: Unreal NormalFromHeightmap and BlendAngleCorrectedNormals; Unity texture type Normal map, Shader Graph Normal From Height and Normal Blend; Godot imports with normal map detection. Green runs up in Blender, Unity and Godot, down in Unreal: flip when moving maps between them.

## Check
Put a low light along the surface. Bumps must be lit on the side the light comes from. Then look along the wall: if it looks flat there, it needs real shape.
