---
name: palms
description: How to build convincing palms - coconut and royal - with folded drooping leaflets, twisting fronds, ringed trunks and dry tips, in any 3D tool, and how long the fronds should be. Use for any tropical, coastal, desert, resort or city scene with palms, and whenever palms look like plastic, feather dusters or star shapes.
---

# Palms

*Two species from one builder. Numbers from an offline Blender scene seen from 5 to 300 m.*

A palm is not a branching tree, so growing-trees does not help. It is one trunk, one bud, and fronds of every age.

## Steps
1. **Trunk.** Coconut: leaning, up to 0.6 m off at the top, bent like a bow, 0.17 m radius with a foot of 0.29, rings and cracks, old leaf bases under the crown. Royal: straight, smooth, grey, slightly bottle-shaped, with 1.6 m of green crownshaft on top.
2. **Fronds by age.** Number them, turn each by 137.5 degrees from the last. The youngest stands at 68 to 80 degrees, the oldest hangs below the horizon. Coconut 24 to 30, royal 18 to 22.
3. **Length.** Coconut 2.1 to 2.6 m, royal 2.2 to 2.6 m, and the oldest fronds about 20% shorter.
4. **Droop** grows with age: coconut 0.3 + 0.7 × age, royal 0.5 + 0.55 × age.
5. **Leaflets.** 62 to 78 pairs on a frond. Each is folded to a V, pointed, bent down by its own weight, and turned a little along the frond. No two at the same angle.
6. **Dry parts.** Brown tips on a quarter of the leaflets, 1 to 3 dead fronds of 1.4 to 1.8 m hanging against a coconut trunk, 6 to 11 coconuts.
7. **Leaf material.** Glossy (roughness 0.38), 22% light through it, colour a little different per leaflet.

`blender-kit/tools/palms.py` does all of this: `palm(name, 'coco' or 'royal', height, seed)`, with `crown_only=True` for instancing on trunks.

## Traps
- Flat leaflets make a star of paper. The V-fold gives each one a light and a dark side.
- All fronds the same length and angle make a feather duster.
- One crown copied over a whole city shows. Use at least three, and turn them.

## Biggest problem found, and the fix
**The fronds were too long, three times.** Botany books say 4 to 6 m for a coconut palm. At 3.4 to 4.6 m they looked wrong, at 2.5 to 3.2 m still too long, at 2.1 to 2.6 m right. Palms along streets and pools are young, trimmed and seen next to doors and cars. Match the photograph of the place, not the book.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: one frond mesh of 300 to 600 triangles, instanced by age with a bend in the vertex shader.
- **Blender** (the reference build): `palms.py`; about 40,000 faces for a crown, so instance it.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same frond instanced with age, length and droop as instance data.
- **Game engines**: SpeedTree has a palm template; or import three baked crowns and scatter them.

## Check
Stand one next to a 2.1 m door. The crown should be 4 to 5 m wide, and you should see sky between the fronds.
