---
name: building-kit
description: How to build any solid object or structure in code from real pieces - boxes with rounded edges, beams, logs, curved sheets, slabs - with correct size, varied pieces, collisions and lamps, in any 3D tool or engine. Use whenever making furniture, buildings, props, machines, bridges, walls, vehicles or fixing things that look blocky, stepped, inside out, see-through or that you can walk through.
---

# The building kit

*For building solid things from separate pieces in code; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

Give yourself a small kit of calls and build the way a carpenter or mason does: separate pieces, each with its own shade. Everything is in metres, y is up, the front faces +z. The names below are example names for the calls worth having.

| Call (example) | For |
|---|---|
| `box(mat, [w,h,d], [x,y,z], {ease, turn, tilt, roll, spread, tint})` | Stones, boards, panels. The place is the middle |
| `beam(mat, a, b, w, h)` | Timber from a to b, grain along it |
| `log(mat, a, b, r, {taper, wobble})` | Poles, logs, legs, rails. Rings on the ends |
| `sheet(mat, nu, nv, at, {flip})` | Any curved surface from a function |
| `slab(mat, outline, deep, matrix, {ease, holes})` | A flat shape with thickness |
| `add(mat, geometry, matrix)` | Anything else, such as a turned vase |
| `within({at, turn, tilt}, work)` | Moves and turns all that is made inside |
| `lamp(at, {color, power, far})` | Light that belongs to it |
| `ghost(geometry)` | Something you bump into but do not see |
| `turning(at, axis, speed, work)` | A wheel or fan |

## Rounded edges
Nothing real has a perfectly sharp edge; the thin line of light on an edge is what makes it solid. Always round edges ("ease"): 2 to 4 mm for furniture, 7% of the width for timber, 1 to 4 cm for stone. Fine edges can be shaded as a curve in the material alone; thick ones should really be curved in the mesh.

## Which way a sheet faces
A generated sheet shows one side only. Without flip the visible side is (direction of u) × (direction of v). With flip it is the other one. **Work it out for every sheet.** A bridge had its road, arches and side walls inside out: see-through from below, and nobody noticed from above.

## Add it to your engine
1. Write each builder as a function (kit, options, {quality, ground}) and register it in one table of builders by type name, so a scene file can ask for it. Keep furniture in its own table.
2. In scene files sizes are centimetres. A converter turns every number into metres except those that are not lengths (turn, count, seats, steps). **A new option that is not a length must be added to that list**, or a count of 5 becomes 0.05.
3. Pass a quality factor: 1 on computers, less on phones. Use it to drop pieces.
4. One build call returns the finished group.

## Traps
- A "soft" flag that lets people walk through: do not set it on walls and floors. It should still stop a flying camera: roofs, beams and railings are often soft.
- Two faces in the same plane flicker. Keep 2 to 4 mm between them. This was the doorway glitch.
- Large flat faces of two triangles get wrong depth on some devices: cut them into tiles.
- A round thing with too few sides looks cut: 22 sides above 10 cm radius, 16 above 3 cm.
- Skins without a ghost (invisible collider) behind them let people fall through.

## Nothing may be flown through
A drone camera at full speed covers 2.4 m in one slow frame, more than any roof is thick. Use a collision ball of 38 cm that moves in steps shorter than itself, is pushed out of whatever it touches and slides along it.
- It looks for the nearest point on a surface, not with a ray ahead. A ray misses sheets seen from behind and everything beside it.
- It counts everything you can see, ornaments too. Only water, smoke, fire, leaves and fallen leaves let it pass.
- A ball that starts inside something may move freely until it is out. Otherwise the cure for flying in keeps you in.
- Rescue: pushing for 1.5 s without getting anywhere, or being shut in on all sides, puts you back at the last open spot.
- Try each new building with an automatic test that flies into it 40 times (see check-the-work). Before this, 73 of 240 flights went through a roof, wall or bridge. After it none.

## Biggest problem found, and the fix
**Parts that are right on their own and wrong together.** The bridge was inside out, doorways flickered, a stone lay with its picture smeared over the edge: each time a piece was checked alone, from the front, in even light. Now every new piece is looked at from 1 m, along the wall, in low sun, where two parts meet. Corners and window surrounds of a finished house pass that look.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): builders write BufferGeometry, merged per material; collision is a sphere against nearest points on the meshes, sped up with a BVH.
- **Blender**: Geometry Nodes or a Python (bpy) script for the pieces; Bevel modifier for real rounded edges, the Bevel shader node (Cycles) for fine ones; turn on the Face Orientation overlay to catch inside-out sheets.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a mesh builder that emits indexed vertex buffers per material, a BVH of triangles, and a sphere that moves in substeps and resolves against the closest point.
- **Game engines**: Unreal Geometry Script or Procedural Mesh Component with collision; Unity Mesh API or ProBuilder with a MeshCollider and CharacterController; Godot SurfaceTool / ArrayMesh with a CharacterBody3D.

## Check
Test it without a screen: the builders should run headless with a fake asset library, and a test can shoot rays at the result from all sides to find holes and inside-out faces.
