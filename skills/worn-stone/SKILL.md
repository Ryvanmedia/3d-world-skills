---
name: worn-stone
description: How to make stone look ancient and used - cracks here and there, moss in the joints, lichen, uneven and sunken stones, chipped corners, hollows worn by feet - in any 3D tool or engine. Use for old bridges, walkways, flagstones, steps, castles, ruins, temples, garden walls, wells, cobbled streets, and whenever stonework looks new, flat, too even or like a picture of stone on a box. For walls and houses of clean stone use stone-and-timber.
---

# Worn stone

*For masonry that should look centuries old. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Two halves that need each other: **the shape is worn** and **the surface is aged**. A flat box with an old picture on it still looks new, and a worn shape with a clean surface looks like clay.

## The shape
Write one builder that fills a flat field with stones fitted by eye (Voronoi cells from jittered rows), and hand it a function that says where a spot of that field lies in the world. One call then paves a curved path, a humped bridge or a leaning wall.

| Setting | Path | Bridge road | Wall face |
|---|---|---|---|
| Stone size, metres | 0.56 × 0.47 | 0.5 × 0.42 | 0.4 × 0.2 |
| Gap | 0.034 | 0.022 | 0.016 |
| How different in size and place (0 to 1) | 0.36 | 0.42 | 0.9 |
| Share broken in two | 0.17 | 0.14 | 0.05 |
| Share that is gone | 0.025 | 0 | 0 |
| How far the outer edge jumps in and out | 0.16 | 0 | 0 |
| How much each one leans (slope) | 0.05 | 0.035 | 0.14 |
| How far feet wore the middle down | 0.016 | 0.014 | 0.02 |
| Holes wider than twice this get a small stone | off: earth and moss | 0.027 (phone 0.042) | 0.03 (phone 0.046) |

**No open holes.** Do last what a mason does last: look for every gap that is left, cut a small stone to its shape and push it in. Between the slabs on top of a wall leave gaps from 1 to 9 cm, no two alike, packed with small stones on a bed of earth. An empty notch in a wall top shows the sky, and the wall looks like loose blocks.

What wears in what order: corners go first (a nick, not a round), then the edge bulges in and out by 2 to 3.5 cm, then the shoulder rounds off (2 to 4 cm), last the middle gets a hollow.

About a third of long top slabs have cracked right through: two outlines with a crooked line between them, one 8 mm lower. Throw away splinters: anything whose middle is closer to its edge than a seventh of a stone.

## Facing a bridge or an arched wall
1. Dark earth first, a few centimetres behind the stones, over the whole face. Nobody may look through a joint.
2. The ring round the arch: long stones on edge, 17 to 33 cm thick, no two alike, standing out 1 to 6 cm further than the wall.
3. The wall between: the same builder with one more step, a function that gets every outline and gives back the part that may stay. Each stone near an arch is cut along the ring where it comes closest to it, and the top row along the slope of the road.
4. The underside: the same stones laid round the arch, a little lower or higher each.
5. Rain leaves dark runs that start under the edge and fade out about 4 m down. Colour differs by a third from stone to stone.
Walls lie in **beds**: flat stones in rough rows, about twice as wide as high, and one in seven has taken the place of its neighbour. Cells without beds look like crazy paving standing upright.

## The surface
1. **Cracks in patches.** One crack picture lies on twice, at two sizes, and only where a slow noise says the stone was weak. Whole stretches have none. A crack is dark **and** has a slope to each side.
2. **Grey first.** Old stone loses 45% of its colour and goes dark where water lingers.
3. **Lichen**: pale round crusts on what sees the sky. Ochre only as a hint, on a few. Real lichen can be bright orange, but over whole stones it reads as rust.
4. **Moss on a few stones only.** Roll the dice per stone: 28% have any on a road, 9% on a wall, 30% just above water. Six in ten of those have a little, four are covered. Store that share on the corners of the stone. It starts at the foot of each stone, creeps over the edge, goes further in shade and on what lies flat, and never reaches the middle where people walk. Store on every corner how close to the foot it is; the material reads that.
5. **Between the stones**: dark earth, grit and moss, 2.6 cm below the crowns. Never pale mortar.

Moss runs from (0.026, 0.032, 0.012) to (0.1, 0.108, 0.04) in linear colour. Brighter is paint.

## Traps
- **Small stones cost as much as big ones** if they get the same rounding. Give them one shoulder and 5 to 7 sides. The first try had 290,000 extra triangles on a phone and made the view 6% slower; a quarter of that looks the same.
- Age stone outdoors only. Indoors nothing is rained on. And do not wear everything: a new house has clean stone.
- **Fur on the sides.** The side of a stone must not borrow its picture from the top, or it is combed into streaks. Give it a strip of its own, wound once round the stone, and keep the light on the shoulder smooth across the seam.
- A crack picture used a second time, turned by 90 degrees, needs its slopes turned back as well, or its cracks stand up like veins.

## Biggest problem found, and the fix
**The bridge and the paths were pictures of stone.** From two steps away the road was one flat photograph of cobbles, and the path was made of eight-sided tiles of one height. No surface could save that. Now every stone you can walk up to is a real one.
**Then nothing was aged at all**, and nothing said so: a material whose picture was already loaded was finished before it knew that it stood outdoors. If an effect does not show, first ask whether it is on.
Third: **the moss was a bright even green** on every stone and looked sprayed on. Darker, with softer ends, and most stones have none.
**The outside of the bridge stayed a photograph** when everything you walk on was already real. The far side of a thing is seen as often as the near one: walk round it before you call it done.

## What it costs
A 128 m bridge with both faces and eleven arches: 300,000 triangles for a phone, 1.27 million for a computer. Save on the walls nobody stands in front of: larger stones, no finest edge.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): stones built once on the CPU and merged per material, with "closeness to the foot" as a vertex attribute; cracks, lichen and moss in a node material.
- **Blender**: Geometry Nodes (points, Voronoi cells or Cell Fracture, extrude, random tilt), Bevel with a noise-driven width; moss from an Ambient Occlusion or Pointiness mask times the up direction.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same generator on the CPU, one extra vertex value for the moss, one wear texture (slope, crack, moss) sampled twice in the fragment shader.
- **Game engines**: Unreal PCG or Geometry Script with a layered material and vertex paint; Unity Shader Graph with vertex colour; Godot ArrayMesh with a ShaderMaterial.

## Check
Stand on the bridge and look down at your feet, then along the wall, then at the top slabs from the side, 60 cm away. You should find, without searching: a cracked stone, a mossy one, a clean one, one that sank and one that tilts. If every stone has a bit of everything, it is wallpaper again.
