---
name: stone-paving
description: How to pave plazas, terraces and lobbies so stone looks laid by people - slab sizes, bond, joints, tone, wear and how it behaves from far away - in any 3D tool. Use for any plaza, terrace, pool deck, courtyard or hotel entrance, and whenever paving looks like a repeating pattern, bathroom tiles or a blank sheet.
---

# Stone paving

*Large honed slabs outdoors, seen from 1.7 m to 150 m. For walls see stone-and-timber; for old, cracked and mossy stone see worn-stone.*

## Steps
1. **Pick a real size and bond.** 120 × 60 cm in running bond is the safe modern choice. 90 × 90 stacked, 60 × 40 in thirds, or random lengths in courses of one width also exist. Do not mix.
2. **Joints 6 mm wide, 3 mm deep,** a warm grey-brown, darker than the stone.
3. **Each slab a little different:** 6% in brightness, not more. Tint hardly changes.
4. **Broad wash** over several metres, 10%, with a slightly different roughness (0.50 to 0.66), so reflections move as you walk.
5. **Fine vein** inside the slab at low contrast. A photo of concrete or limestone may add the grain, for light and dark only.
6. **Turn the lines to the building.** The long side runs along the main facade or straight to the door. The pattern starts from a wall or the middle of the door, and cut slabs are at the far edge.
7. **Edges:** a border slab, a kerb, a gravel strip or a planter. Never slab against lawn with nothing between.
8. **Fade.** From 60 to 190 m the grain and the depth of the joints go; the lines stay as a faint third of their strength.
9. **Use:** a slight darker path to the door, a few stains by planters, drains every 8 to 12 m.

`blender-kit/tools/materials.py` has it as `limestone(name, length, width, photo=None)`.

## Traps
- Slabs that differ by 20% make a chessboard from the air.
- A photo of tiles stretched over a plaza gives slabs 3 m wide. Measure one against a person.
- White paving in full sun burns out. Stay under 0.48 for limestone.

## Biggest problem found, and the fix
**The plaza looked like a pattern, not a floor.** It was a small tile photo repeated hundreds of times, with every tile a different shade. Drawing the bond from arithmetic, with real slab sizes and a few percent of difference, fixed it, and the joints no longer sparkled in motion.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: joints from world position in the shader, with derivatives to widen and fade lines far off.
- **Blender** (the reference build): node maths on world position, White Noise per slab, Bump for the joints.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same function in the fragment shader; keep line width at least one pixel and lower its contrast instead.
- **Game engines**: a world-aligned material function; decals for stains.

## Check
Stand at the door and look out, then look from above. Count slabs between two columns and work out if that is the real size.
