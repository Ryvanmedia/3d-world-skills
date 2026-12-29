---
name: boulders
description: How to make real-looking boulders, cliffs, river stones and rubble in code or nodes - broken shapes with flat faces, layers and chips, grain at its true size, cracks, lichen, moss, a wet line at the water and soil at the foot. Works in any engine or 3D tool. Use for any rock on a shore, in a river, on a mountain, round a bridge, in a cave or on an alien planet, and whenever stones look like potatoes, pillows, eggs or grey blobs.
---

# Boulders

*Procedural rock shapes and a world-space rock material. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

A rock is not a lump with bumps. It is a block that broke, and then weather rounded only its edges.

## The shape (one stone generator)
1. Start from a ball with even points.
2. **Cut it with 7 to 20 planes**, more for a rougher rock: six deep breaks first, then chips off the edges they left. This is what makes it a rock; noise alone makes a potato.
3. Layers in one slanted direction, 9 to 18 cm apart on a rock of 1 m, so it looks split.
4. Large and small dents from noise.
5. Mark every dent (a "hollow" value per vertex), so it gets darker there without extra light work.
6. Edges stay sharp on a broken rock and soft on a pebble. It brings a lighter version for further away. A "rough" of 0 is a pebble from a stream, 1 fell off a cliff last year.

Seven shapes, turned and sized at random, fill a whole lake without a copy you would notice.

## The surface (the rock material)
Everything is measured in the world, not on the stone, so grain has its true size on a pebble and on a rock of 3 m.

| Layer | Where |
|---|---|
| Grain from a scan, at two sizes | everywhere, laid on from three sides (triplanar) so it never stretches |
| Large light and dark clouds | across the whole rock, about 2 m wide |
| Cracks | thin and dark, not on every rock |
| Lichen, pale and rust | dry, facing the sky |
| Moss | on top and in hollows. Moss 0.3 in sun, 0.9 in shade |
| Wet line | the last 10 to 30 cm above the water: a third as bright, and shiny |
| Soil | the foot, where it stands in the ground |

A "shade" control makes the whole rock darker. Scans of pale stone in low sun need about 0.6. Any CC0 rock scan works for the grain.

## Where they lie
- In families: one large, two or three half its size leaning on it, small ones that rolled off. Never one by one at even distances.
- A quarter to a third of it is under the ground. On snow nearly half (sink 0.42), or it looks like an egg.
- Round the feet of a bridge: large ones against the wall, smaller ones further out.

## Biggest problem found, and the fix
**The boulders were smooth blobs with a blurry picture on them.** One picture was stretched once round the whole stone, so on a rock of 2 m each grain was as big as a hand. More dots in the picture did not help. Measuring the grain in the world did.
**The boulders at the bridge were rounded boxes.** From above nobody saw it; from the water everybody did. Boxes are for things people make.
**Stones sat on the snow like bowls.** Their depth in the ground was worked out from a guessed height. Use the real height of the shape, and sink it 0.42 on snow, up to its widest part.
When a stone seems to float, first check that the camera is not under the ground: from below, land is see-through.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): plane cuts and noise on an icosphere in plain JS, and a node material with world-space triplanar grain, masks from normal and height.
- **Blender**: cut a subdivided ico sphere with Boolean or Bisect, add Displace with Voronoi/Noise; in shaders use Image Texture with Box projection on Object/Generated coords, Geometry Normal for moss and lichen, Bump for grain.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a CPU mesh generator with plane clipping, and a GLSL/HLSL triplanar shader in world space with masks from normal Z, AO attribute and height above the water.
- **Game engines**: Unreal World Aligned Texture/Blend material functions and Nanite for scans; Unity Shader Graph Triplanar node; Godot StandardMaterial3D with World Triplanar.

## Check
Stand 2 m away with the sun from the side: you should see flat faces, one crack and grain. Then from the water: is the lower edge dark and wet?
