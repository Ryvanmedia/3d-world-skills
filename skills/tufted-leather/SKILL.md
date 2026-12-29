---
name: tufted-leather
description: How to build buttoned leather furniture in code - couches, armchairs, headboards, benches, padded doors, car seats - with real diamond pleats, buttons, nail heads, sagging cushions and creases, in any 3D tool or engine. Use whenever a scene needs a couch, chair, bar bench, club, office, lounge or luxury interior, and whenever upholstery looks like a smooth plastic block.
---

# Tufted leather

*For buttoned leather upholstery built as real shape; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

A buttoned couch with nail heads, black in the example here. A scene file can ask for one in a single line, for example:

`{"type": "chesterfield", "at": [x, floor, z], "turn": 90, "wide": 220, "seats": 3}`

Centimetres. The middle of its **back** stands at "at", you sit facing +z. One seat, 104 wide and 90 deep, makes the matching armchair. Tell it whether it stands outdoors (a terrace) or in a dim cabin, so it takes the right light.

Chairs in the same leather, pleats and nail heads come in four kinds: table (turned walnut legs, for kitchens and dining rooms), dining (thin black legs), stool (for a bar 92 cm high, with a brass foot rail) or desk (on wheels, with arms). For chairs "at" is the middle of the **seat**.

**All leather in one house matches.** Black tufted couches beside orange armchairs look like two houses. If your baked light is keyed on the room's furniture, leave loose chairs out of that key, so changing them does not cost a new light calculation.

## How it is made
1. **The way round.** One line from the front of the right arm, round the back, to the front of the left arm, with rounded corners.
2. **The slice.** A leaning inside, then a roll that goes over and under. Slice swept along the way = the whole body in one piece, as real ones are sewn.
3. **Diamonds.** Two sets of slanting lines cross. A pillow value is 0 on a line and 1 in the middle, raised to the power 0.4: full cushions with sharp pleats. Diamonds 15.8 cm wide, 21.4 cm high, 2.6 cm deep.
4. **Buttons** where the lines cross, sunk 11 mm. Each pleat is darker than the cushion.
5. **After the last row** the pleats run out as straight folds under the roll.
6. **Seat cushions**: a crown in the middle, a hollow where people sit, short creases at the front corners, a cord along the front edge.
7. **Nail heads** every 18.5 mm round the arm fronts and along the bottom.
8. **The leather**: a leather material whose grain and creases come from a procedural leather shader.

It must be real shape. A picture of pleats is flat from the side and catches no light at the edges.

## Other pieces from the same parts
Loose buttoned cushions: the cushion builder with buttons on, as in the lounge chair of mid-century-modern. Headboard or wall panel: the pillow value on a flat sheet. Round bench: change the way round. Brown or green: another colour beside the black leather, same recipe.

## Biggest problem found, and the fix
**White lines in the seams between the cushions.** The cord ran all round each cushion, also deep in the seams, where it caught window light that never gets there. Now it runs along the front only. Lesson: in a narrow gap leave out anything shiny.
**A board stuck out of the back of every couch and armchair.** The rail under the seat started at the wall, but the leather leans in by 4 cm there. Nobody had looked from behind, because in the first house the couches stood at walls. In a loft they stood free. Now the rail starts inside the leather. Lesson: walk round every new piece once, whatever wall it is meant for.
Also: throws and pillows made for the old couches hung in the air afterwards. When a piece of furniture changes, look at everything that lay on it.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): the body is one swept mesh whose vertices are pushed by the diamond pillow function; buttons and nail heads are instanced; leather grain is a node material.
- **Blender**: sweep a profile along a curve (Curve bevel or Geometry Nodes Curve to Mesh), displace with a Displace modifier or Geometry Nodes driven by the diamond math, instance buttons on the crossings; Principled BSDF with a Noise/Voronoi bump for grain.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: generate the sweep and displacement on the CPU (or a compute shader), instanced draws for buttons and nails, a leather shader with procedural grain and crease normals.
- **Game engines**: build it in a DCC tool or Unreal Geometry Script, then Nanite in Unreal for the dense pleats; in Unity and Godot bake the pleats into the mesh and use instanced meshes for the nail heads.

## Check
From the front at knee height with a lamp to the side: each diamond has a light and a dark half. Then from behind: the back is closed.
