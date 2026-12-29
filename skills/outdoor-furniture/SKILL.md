---
name: outdoor-furniture
description: How to furnish terraces, pool decks and gardens with loungers, umbrellas, sofas, cushions, rugs, planters and a fire pit that look used and soft, in any 3D tool. Use for hotel, rooftop, garden and resort scenes, and whenever cushions look like blocks of plastic, umbrellas like cones or a terrace looks empty.
---

# Outdoor furniture

*Seen from 2 to 40 m on a sunny roof terrace.*

## Steps
1. **Softness is in three things:** a rounded, slightly swollen shape; a seam cord (piping, 7 mm thick) round every edge; and wrinkles. Without the cord a cushion is a block.
2. **Shape** from a rounded box (superellipsoid), 1 to 2 cm fuller in the middle. **Wrinkles:** two steps of subdivision and a cloud displacement of 4 to 6 mm at 10 cm size.
3. **Fabric:** roughness 0.85, sheen 0.6, a weave bump, a little darker in the creases, slightly different colour for each piece.
4. **Loungers** 0.75 × 1.95 m, seat 0.35 m high, back up at 25 to 35 degrees, thin metal frame, a pillow, a rolled or thrown towel on one in three.
5. **Umbrellas** 3 to 3.2 m wide, 2.6 to 3.2 m high, 8 or 16 ribs, cloth sagging between the ribs, a scalloped edge, a heavy foot. Light comes through the cloth.
6. **Groups.** People sit facing each other or the view. 60 to 90 cm to walk between pieces. Turn each a few degrees off the grid.
7. **Two or three main colours,** repeated across the terrace, and one accent.
8. **Planters** in cast stone or metal, full of plants to the rim (hedges-and-planting).
9. **Fire pit:** a ring 1 m in radius and 0.45 m high, lava rock, charred logs, a flame of 1 m, seats in an arc 2.6 m from the middle with one opening to walk in (fire-smoke-effects).

`blender-kit/tools/furniture.py` and `fire_pit.py` have the builders.

## Traps
- Every cushion with the same wrinkles. Move the noise for each piece.
- Copying a known designer's chair. Take its proportions as a lesson and make your own.
- White cloth in full sun burns out: stay at 0.75.

## Biggest problem found, and the fix
**The furniture looked fake although the shapes were right.** It had no edges people know from touching it: seams, piping, folds, the shadow line between seat and frame. Adding only those, with the same shapes, was enough.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: bake wrinkles and weave to normal maps, piping as a thin tube.
- **Blender** (the reference build): `furniture.py`, Subdivision and Displace, or the Cloth brush for one hero piece.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: sheen lobe in the fabric shader, normal maps.
- **Game engines**: Unreal cloth shading model, Unity HDRP Fabric, Godot sheen through a custom shader.

## Check
One picture at 2 m, one of the whole terrace. In the first you want to sit down; in the second you know where people would.
