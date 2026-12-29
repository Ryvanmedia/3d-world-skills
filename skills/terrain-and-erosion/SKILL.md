---
name: terrain-and-erosion
description: How to make land from a short description - valleys, rivers, paths, building sites and mountains worn down by a million raindrops (hydraulic erosion). Works in any engine or 3D tool. Use for any new outdoor world, hills, canyon, island, desert, crater, alien ground or river, and whenever mountains look like cones, lumps or smooth noise.
---

# Land

*Heightfield terrain from a short description, with ridges and droplet erosion. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

## Describe it
Keep a small "land" section in your scene description, in metres. Give your tool a help command that lists every field.
- **seed**: another number, another land of the same kind
- **calm**, **reach**: how far the gentle ground goes, and where the mountains take over
- **rough**, **rise**: bumps close by, and how much the ground climbs outward
- **valley**: a line and a width. Mountains stand beside it
- **mountains**: high, wide (distance between ridges), over (how far the slope runs), base
- **peaks**: at, high, wide, sides (3 or 4 flat faces), turn
- **rivers**: line, wide, deep, bank, level. The valley floor dips to them by itself
- **pads**: flat ground for a building. **paths**: line and width
- **water**: height of the water

One land function turns that into a height for any spot. Plain maths, so cameras can be planned without drawing.

## Mountains (the erosion step)
1. Crests: sharp ridges. Finer ones only where the larger are already high.
2. Bend the map with noise (domain warp) by up to 450 m each way, so ridges wander.
3. Peaks as a few flat faces that meet, not cones.
4. Slump: slopes too steep to hold slide down (thermal erosion).
5. Rain: 900,000 drops. Each runs downhill for 70 steps, picks up soil on steep ground and leaves it where it slows. This makes gullies and spurs, and is what turns noise into mountains.
6. Slump once more, and fade the edges of the map back.

Run it offline: a build step takes the description and writes the height map for computers and a smaller one for phones.

## Colour by shape
Flat ground gets soil, steep ground gets rock (set both in the scene description). Hollows are darker and hold snow, crests are blown bare (a relief term from curvature).

## Other lands
- Desert: no peaks, wide 600, base 0.6, few drops. Dunes need their own function: not built.
- Canyon: a deep river with a narrow bank and high rough ground beside it.
- Island: water above most of the map and one peak.
- Volcano: one peak with 9 or more sides; the crater is not built.

## Traps
- Heights and collisions must come from the same ground-height function. Two sources mean sinking feet.
- A peak half as wide as it is far away fills the sky like a grey wall and shades everything. Seen from the middle its top should stand 20 to 30 degrees up. Build a check command that tells you.
- Put the building on a pad before placing it, or a corner hangs in the air.
- **Level the pads of houses last, after the roads.** A road levels the land beside it too, and its bank can come up through a floor. Write a test that walks every ground floor and fails if soil stands above it, and look at every room from inside after changing any land.
- A river crossing a pad: the pad wins and the river stops. Move one.
- Change the shared erosion code and every world's mountains change.

## Biggest problem found, and the fix
**A ridge stood in the river bed, and the banks had saw teeth.** Two causes, and the first hid behind the second.
1. The ground outside the river was cut down to the bank, but inside it was only pulled toward the bed, so a hill that was there before stayed as a ridge on both sides. The cut must cover the river too. Add a test that walks the bed and fails if any of it is dry.
2. The ground net has meshes of half a metre and more, too coarse for a steep bank. Lay a fine strip of mesh along each river and push the coarse net under it.
Lesson: what looked like badly shaped rocks was the land. Ask what a thing is before replacing it.
Also: snow on far mountains ended along the grid of the height map. Gullies and ledges of noise now tear that edge.

## One steep hill in a finished world
Write it as its own layer that adds to the ground and fades out at a rim, with its own finer net, and cut the old nets away inside. The plan of roads, lots and runs is one file that ground, trees and buildings all read. See mountain-resort.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): erosion runs offline in a build script; the runtime samples the baked height map in the same function for mesh, collision and placement.
- **Blender**: the A.N.T. Landscape add-on (has an erosion option) or Geometry Nodes with Noise and Set Position; or import a height map from a terrain tool as a Displace modifier.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: droplet hydraulic erosion on the CPU or as a compute shader over a float height map, then a clipmap or chunked LOD mesh.
- **Game engines**: Unreal Landscape (sculpt Erosion and Hydro Erosion tools, height map import); Unity Terrain with the Terrain Tools package erosion brushes; Godot has no built-in terrain, so use a height map mesh or a plugin such as Terrain3D.

## Check
Fly up and look at it from above and from eye height. From eye height at least two ridges should stand behind each other.
