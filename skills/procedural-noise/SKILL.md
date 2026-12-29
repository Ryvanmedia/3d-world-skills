---
name: procedural-noise
description: How to make seamless cloudy and grainy noise in code and use it for surfaces, land, clouds, stains, patches and wear, in any 3D tool or engine. Use whenever a surface, ground, sky, forest or colour looks flat, uniform or repeated, whenever something needs patches or natural variation, and before inventing any new noise function, because a project should share a few noise sources.
---

# Noise made in code

*For making and using seamless noise across a whole project. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Noise is the base of nearly every layer: it breaks up flat colour, raises hills, places forests, stains walls and shapes flames.

## Build these once and share them
- A seamless noise function, e.g. `tileNoise(seed, base, octaves)`, giving 0 to 1. "base" is how many blobs fit across one repeat. Every finer layer has twice the blobs and 0.55 of the strength.
- Two ready ones for land: big (large soft shapes) and fine (small ones).
- One shared grain picture for the graphics card. Red is clouds, green is specks, blue and alpha are the lean of the specks, ready to add to a surface. Every material uses this one picture, so noise costs no extra download or memory.
- Ridged noise for mountains. Fold the noise (1 - |2n - 1|), square it, and let each finer layer show only where the one before is high.

## Recipe
1. Decide the real size. Divide the position in metres by the size of one repeat: 6.3 m for stains you see across a room, 1.4 to 2 m for patches, 0.3 to 0.4 m for grain at arm's length, 0.09 m for fingers on a table.
2. Use at least two sizes at once. One size always looks like camouflage.
3. Turn soft noise into patches with smoothstep around the middle: 0.4 to 0.6 for soft patches, 0.5 to 0.72 for torn ones.
4. Use odd sizes that do not divide into each other (6.3 and 1.7, not 6 and 2), so the repeats never line up.
5. For things that are not squares, use cells: find the nearest and second nearest of scattered points. The difference is the seam between leather pebbles, stones or scales.

## Strengths that look right
- Colour: times 0.82 to 1.18 with clouds. More looks dirty, less looks like plastic.
- Fine tone: plus or minus 7% up close.
- Roughness: times 0.9 to 1.08 with the same clouds. Skipping this is why things look computer-made.

## Traps
- Noise that averages to 0.5 hardly ever reaches 0 or 1. Stretch it: (n - 0.5) × 1.9 + 0.5, then clip. Bake this into the shared grain picture.
- Working noise out in the shader per dot is slow on phones. Look it up from the shared picture.
- Fine noise far away sparkles. Fade it out with distance (4 m to 0.8 m for fine grain).

## Biggest problem found, and the fix
**The same scuffs came back on every board, every 80 cm.** Wood was never mixed with a shifted copy, because that would break the joints between planks. But a scan of one single board has no joints. Those are now mixed, with patches that are long along the grain and narrow across it. Not solved: a rough wood scan with bright scuffs of its own still makes a whole wall look busy (see surface-textures for the brightness knee).

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): noise worked out once on the CPU into one seamless data texture, sampled by every node material; land noise stays on the CPU.
- **Blender**: Noise Texture (Detail for octaves, Roughness near 0.55, Lacunarity 2), Voronoi Texture with F2 or Distance to Edge for cells, Map Range or Color Ramp as the smoothstep; bake to an image to export.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: tileable value or gradient noise (wrap the lattice index by the period), fBm, Worley F2 minus F1 for cells; precompute into a mipmapped texture.
- **Game engines**: Unreal Noise material node (several functions, Voronoi among them) or a baked texture; Unity Shader Graph Gradient Noise, Simple Noise and Voronoi nodes; Godot NoiseTexture2D with FastNoiseLite and its Seamless option.

## Check
Look at the surface from 0.5 m, 3 m and 30 m. You should see something new at each distance, and no pattern at 30 m.
