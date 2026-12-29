---
name: stone-and-timber
description: How to build convincing stone walls, arches, bridges, paths, roofs, log cabins and timber houses, stone by stone and board by board, in any 3D tool or engine. Use for any house, cabin, castle, bridge, wall, chimney, village, mill, ruin, temple or path, and whenever masonry or wood looks like wallpaper.
---

# Stone and timber

*For masonry and woodwork built from real pieces; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

Built from real pieces with building-kit, not from a picture on a flat wall. Pictures only cover the surface of each piece.

## Field stone
1. Scatter points in rows, every second row shifted, each moved at random by up to 37% of a stone.
2. Every point owns the area closest to it (Voronoi cells). That gives stones that fit together with even gaps.
3. Cut round doors and windows.
4. Each stone stands out 4 to 9 cm, with rounded edges, its own lean, one of 9 shades and its own spot of the scan. Its foot is at 55% brightness: that is the mortar joint.
5. Usual stone: 37 cm wide, 24 cm high.

The same builder makes pillars, low garden walls and dry stone walls.

## Arches and bridges
- Half circles standing in the water, so with the reflection they close into rings. They get smaller toward the banks.
- Long thin stones on edge round the arch, 10 to 23 cm thick, no two alike.
- Faces, road and top slabs are single worn stones (worn-stone), some standing out by a few cm. Without that the wall is flat when you look along it.
- Darker and greener within 1.6 m of the water. Real boulders round each pier, never boxes: see boulders.
- Even steps round the arch, not along its width, or its foot is square.
- Test all sides, also from below.

## Paths
Real stones fitted to each other along a smooth curve, see **worn-stone**. Everything old (bridges, paths, garden walls, ruins) is best built that way.

## Timber
- Board walls: boards 20 cm high, 2.2 to 4.2 m long, a gap of 4 mm, each with its own shade. Boards close the corners. Every opening gets a frame 13 cm wide.
- Logs: a log with a wobble of 0.02 to 0.04 and a taper. Notched and crossing at the corners, with cut ends showing rings.
- Roofs: overhang 0.3 to 0.6 m, visible rafters, a ridge. Snow or moss on top.

## Style
- Decide the style of each building before you build it, and keep it. For example: a modern main house in field stone, warm timber, low metal roofs and large glass, and the rustic log look kept for a cabin. Mixing both on one building reads as a mistake.
- Windows: see **windows**.
- What only counts close up (gutters, barrels, firewood, ivy) is built as you walk up, by a close-up layer that adds it near the camera.

## Traps
- Stones all the same size look like tiles. Vary by a factor of 2.
- Mortar brighter than stone looks painted. Keep it darker: tint 0.38, and look at it in low sun, not only in shade. At 0.62 it was fine in shade and shone like chalk at six in the evening.
- A thin wall at a door: walls are 30 to 45 cm thick.

## Boards
Floors, walls, ceilings and trims use a sanded wood surface, such as clean pine. A scan of old cracked timber is for beams and logs only.
- The beam call tells every thin wide piece where its edges are, and a procedural board shader draws from that: a dark joint, rounded edges, knots with rings round them, at any size and without a picture.
- Each board has its own shade and is a little warmer or cooler than its neighbour.
- Boards are 12 to 24 cm wide and 2 to 5.5 m long, and their ends do not line up.
- **Lay them edge to edge, or 3 mm over each other**, and let the surface draw the joint. A cabin had 4 mm gaps in its ceiling, and white daylight shone through every one.
- Log ends are paler than the bark around them, not darker. They were nearly black.

## Biggest problem found, and the fix

**Every room was panelled in driftwood.** One scan of cracked wood lay on floors, walls and ceilings alike, without a joint, so nothing said "board". A plank is recognised by its joints and knots, not by its grain.
**Stones had fur.** On the sides of each stone the picture was pulled into long streaks, plain to see at a window or beside the hearth. The side borrowed its place in the picture from the front. Now the picture is folded round the edge: the further back a point lies, the further out it is looked up. Do this for every bulging shape, or lay the picture on from three sides (triplanar mapping), as a rock material does.
**Stone in full sun looked like cream plaster**, and from the air every wall was a row of white dots. Stone that stands in the rain is a third darker than a clean sample: darken it outdoors only. The same goes for bare steel: a bright rail in low sun is a white line across the picture, so make rails outside dark bronze.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): stones and boards are separate kit pieces merged per material; joints, knots and edge darkening come from a node material reading each board's edge positions.
- **Blender**: a Voronoi Texture or Geometry Nodes (Distribute Points on Faces plus instancing) for field stone; Bevel modifier on each stone; Box projection on the Image Texture node for triplanar; Noise and Wave textures for board knots and grain.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: generate the Voronoi stones on the CPU once, pass per-instance shade and edge data, and write triplanar sampling and the board joint in GLSL/HLSL.
- **Game engines**: Unreal PCG or Geometry Script for the walls, a material with world-aligned (triplanar) textures; Unity with the Shader Graph Triplanar node and GPU instancing; Godot with StandardMaterial3D triplanar and MultiMeshInstance3D.

## Check
Stand 1 m from the wall and look along it. The outline must be uneven.
