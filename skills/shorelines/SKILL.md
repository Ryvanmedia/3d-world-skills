---
name: shorelines
description: How to make the edge between land and water look real - beaches, lake shores, coves, river mouths, ponds - in any 3D tool or engine. Use whenever a world has a lake, sea, bay or pond with land around it, and whenever the waterline shows straight cuts, sharp corners or saw teeth, the beach looks like a paper cutout, water has no shallows, or grass stops dead at gravel.
---

# Shorelines

*For any edge between land and still water. The numbers came from a real-time engine; tune them to your own scale and renderer.*

A shore is not a line. It is six bands, each running into the next, over 5 to 15 metres. If one is missing the land looks cut out with scissors.

| Band | How wide | What it is |
|---|---|---|
| Deep water | | dark, a mirror |
| Shallows | 2 to 4 m | the floor shows through, less with every hand of depth |
| Edge | 5 to 30 cm | tips of stones stand out of the water, the rest is under it |
| Wet stones | 0.5 to 2 m | same stones, dark |
| Dry gravel | 2 to 5 m | with sedge in beds, rocks in groups |
| Soil | 4 to 11 m | leaves, grass, bushes and young trees that close the edge of the wood |

## 1. The shape
Ground is a net of triangles, up to 5 m wide far out. A flat sheet of water through those gives long straight cuts. Do not make the whole net finer. Lay a fine strip along the edge only:
1. Take the height of the land on a 3 m grid and smooth it twice. Seams between two pieces of land vanish here.
2. Find where it crosses the water, as short pieces, and work out for every spot how many metres it is **from the edge**.
3. Add noise to that distance: 3 m for coves, down to 10 cm for nicks. In front of buildings only a third of it. Places somebody dug stay as they are.
4. Turn distance into height: 4 to 6 cm up per metre at the water, steeper after that, and on into the old land.
5. Take the big triangles out from under the strip, and make the function that knows the height of the ground ask the strip first, or feet, grass and stones float.

Grid 0.8 m on phones (47,000 triangles for a kilometre of shore), 0.55 m on computers.

## 2. The shallows
The strip also writes a map of how deep the water is, one small grey picture. With it the water:
- shows the **same scan of pebbles at the same spot and size as the gravel on land**. That is the whole trick: one runs into the other and there is no line to see.
- bends the floor a little with its ripples, and swallows red first, then blue. Past a metre nothing is left.
- lets the tops of bright stones stay dry: the lightness of the picture stands in for the height of the stone.
- fades its own mirror out over the last 7 cm of depth.
- comes and goes by half a centimetre.

The water stays solid. See-through water would cost a second drawing. All of this sits behind one question, "is it shallower than a metre here?", so the deep part of the lake, which is nearly all of it, pays nothing.

## 3. What stands on it
- **Sedge**: 90 to 150 thin blades a clump, 3 to 6 mm wide, that rise, arch and hang; a third lie old and pale at the foot. In beds with open shore between. Only the nearest 7 m (14 on computers) blade by blade.
- **Rocks** in groups, half with their feet in the water. See boulders.
- **Bushes and young trees** 4 to 11 m from the water, all round. Bare trunks on open ground are what makes a wood look like cutouts.
- **A wood behind every beach.** If you can look through six trunks onto bare ground, plant more.
- Leaf litter begins where the gravel ends, and is dark under trees seen from afar.

## Biggest problems found, and the fix
- **The first sedge was yellow spikes, 17 mm wide.** It looked like cut paper. Thin blades, five times as many, brown-green instead of yellow.
- **A line still showed in the shade.** The water's floor was lit as if no tree stood there, and the wet stones were so glossy that they turned grey with sky. The floor now asks for the shade of the woods, and wet stones are 60% darker with a dull shine (roughness 0.6).
- **Trees at the far beach were bleached white and the picture washed out.** The stored light only covers the land near the house. Past its edge the last cells were used for everything, and they lay in a dark wood, so the camera opened up twice as far. Outside the box land counts as open. **Always look at the picture beyond the edge of anything baked.**
- **The view of the far beach took two thirds longer.** The rocks round the lake used the close-up boulders, 1.6 million triangles in one view. Shore rocks now use light stones, one mesh for every 90 m of shore: 6,500. **Count the triangles of a view whenever you add something in groups.**
- **Grass showed a weave from the air.** The tile of blades repeated. From afar a blurrier copy of it is read, so only the clumps are left.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): marching squares over a smoothed height grid gives the strip; a small one-channel depth picture feeds the water material.
- **Blender**: Displace the land with a distance-from-edge falloff (Geometry Proximity), mix wet and dry gravel by height above the water, Volume Absorption for the shallows.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same strip built on the CPU, the depth map as an R8 texture, floor colour sampled in the water shader with the land's own scan and coordinates.
- **Game engines**: Unreal landscape splines and layer blending by height, with Runtime Virtual Textures so water and land share one floor; Unity Terrain layers with a depth fade; Godot depth texture in a ShaderMaterial.

## Check
Stand at eye height 2 m from the water and look along it. Then from a drone 12 m up and 40 m out. Then at every end and corner of the lake, where nobody looks: that is where the pieces of land meet. Draw the land as a map from above first: a straight line or a step in the edge shows there at once.
