---
name: fabric-leather-wood
description: How to give furniture, clothes and rugs real close-up material - pebbled leather, woven cloth with threads, brushed velvet, wool loops, wood pores - on any model without new textures, in any 3D tool or engine. Use whenever a sofa, chair, bed, cushion, curtain, rug, coat, table or any furniture looks plastic, blurry or flat from close by, or when adding any furniture model.
---

# Leather, cloth, velvet, wool and wood

*For close-up detail on furniture, cloth and rugs, made in code. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Scanned furniture runs out of detail at about 1 mm. These covers carry on from there. They are made in code, so there is nothing to download.

## Use one
1. Keep a list of models and their covers: which cover, from what height in cm (so the legs stay wood), and whether only pale parts count.
2. That is all. When the model loads, the cover is put on its existing material, turned with the object.
3. For something built in code, call the cover function with the kind directly, as linen curtains do.

Boards of floors, walls and ceilings are another matter: see "Boards" in stone-and-timber.

Rugs get wool and most wooden pieces get wood by their name. Metal, glass and pottery get none, only general wear.

## How each is made
- **Leather:** scattered cells 2.6 mm wide with seams between them, plus larger creases. Seams dull, tops shiny.
- **Cloth:** 60 threads each way over 7.5 cm, over and under in turn. Every thread has its own width and dye.
- **Velvet:** hardly any relief, but cloudy strokes where it was brushed, and a strong soft glow at the edges (1.3).
- **Wool:** rows of loops that are never quite straight, each twisted from two threads.
- **Wood:** short dark pores along the grain, only in 55% of places.

Each has: width of one repeat, relief, tone, gloss, edge glow, and "again": the same picture once more, 5 to 6 times larger, which breaks up the repeat and gives folds.

## Add a new cover
Write a function that gives height, tone and gloss for a spot, and add its settings to the list of kinds. It must repeat: wrap every cell number. Useful next ones: denim (diagonal steps), corduroy (ridges), knit (V shapes). Fur is made another way, see fur-rugs.

## Cloth needs shape too
Folds and dents are geometry, not texture. Dent every cushion differently, and hang curtains in uneven folds. A flat cushion with perfect threads still looks fake.

## Traps
- Real thread size matters. Cloth at double size looks like a doll's house.
- Relief must fade between 1.2 and 5 m, or it shimmers.
- Phones share the same pictures, so do not raise them above 512.

## Biggest problem found, and the fix
**Linen looked like a printed grid.** Each thread had its own shade, 24% apart, and the pattern repeats every 7.5 cm, so from 1 m you saw squares and no cloth. Now threads differ by 9%, and the weave is laid on a second time 3.7 times larger to hide the repeat. Rule: difference between threads belongs in the relief, hardly in the colour.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): each cover is a node-material function returning height, tone and gloss, laid on from three sides in the object's own space and mixed into the model's loaded material.
- **Blender**: Voronoi Texture (Distance to Edge) for leather seams, Wave or Brick Texture and math on coordinates for weave, Bump node for relief, Principled BSDF Sheen for velvet edge glow.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: one detail function per kind in the surface shader, or generated tileable 512 height, tone and gloss textures, in object space, faded by distance.
- **Game engines**: Unreal DetailTexturing material function and the Cloth shading model; Unity HDRP Fabric shader and Lit detail maps; Godot StandardMaterial3D detail texture with Rim for velvet.

## Check
Camera at 40 cm, light from the side. Then at 3 m: the material must still be recognisable by its shine alone.
