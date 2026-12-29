---
name: mid-century-modern
description: How to build and furnish a mid-century modern room in code - walnut sideboard on splayed legs, wall unit on poles, lounge chair with paddle arms, arc lamp, cone lamps, star clock, rug of big shapes, thrown vases, printed art - with real sizes, colours and a floor plan that works on camera, in any 3D tool or engine. Use for any loft, apartment, 1950s to 1970s set, designer home, office or hotel lounge, and whenever a room looks bare, cold or without a style.
---

# Mid-century modern

*For building and laying out a mid-century modern room; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

Warm walnut, thin legs, one strong shape per piece, three accent colours. Everything floats a little above the floor. Every device in the room is still from the scene's own year: see modern-interiors.

## The pieces
All are worth building in code, so they cost no download. Centimetres. They face +z before turning. The type names are examples.

| Type | "at" is | Sizes that look right |
|---|---|---|
| `credenza` | middle of its back | wide 240, 70 high, 45 deep |
| `wallunit` | middle of its back | wide 240, high 225. Comes filled with books and vases |
| `coffeetable` | middle of its foot | 140 × 66 × 42. Wide and deep 48, high 50 makes a round side table |
| `loungechair` | middle of the seat | brings its footstool, 86 in front, unless you leave it out |
| `arclamp` | the marble block | reach 190, high 210. Turn it so the bow points at the table |
| `globelamp` | table top | 37 high |
| `conelamp` | the ceiling | drop 168 from a 360 ceiling: the rim is 190 up |
| `starclock` | its middle on the wall | wide 78, 190 up |
| `shaperug` | its middle on the floor | 300 × 220 |
| `vases` | table top | three, 45 wide together |
| `desk` | middle of its foot | 150 × 72 × 75. You sit on the side away from +z, so its good back faces the room |
| `divider` | middle of its foot | wide 180, high 205. Slats on a planter box; put two small ferns in it, 36 up |

From the modern set: the television (only the screen, 70 inch), throw pillows and printed art in a warm mood. Couch and armchairs: see tufted-leather.

## Colours
- Wood: one walnut or teak tone for every piece in the room.
- Accents, the same three everywhere: rust, ochre, teal. On the rug, in the picture, on two pillows, on the vases and the book backs. A colour that shows up once looks like a mistake; three times looks designed.
- Black leather and one pale thing (rug or lampshade) hold it together.

## The floor plan
1. Pick the wall with the television. **The couch faces it.** Check this first: in a loft test the couch sat with its back to the only free wall.
2. Rug in the middle, front feet of the couch and both armchairs at its edge.
3. Armchairs face each other across the table, 40 between knee and table.
4. Arc lamp behind one end of the couch, its dome over the table.
5. A second small place in the best light: lounge chair, side table, lamp, plant.
6. **A long room is two or three rooms.** Give each its own rug and lamp, and stand something in between that you can see through: a slatted screen, a desk. An empty strip of more than 3 m reads as unfinished.
7. Tall thing on the side wall (wall unit), flat things on the long wall (sideboard, screen, one big picture). Leave brick between them.

## How they are made
- Leg: a turned leg, thinner toward the floor, with a brass shoe. It leans out about 7 cm. Straight legs look like an office.
- Board: a shape between oval and rectangle for table tops.
- Pottery: vases from a few profile points, through a smooth curve, with a wall and an inside.
- Cushions: a cushion builder with a buttoned option gets buttons in diamonds.
- Shapes in the rug are cut from the same carpet and lie a millimetre or so higher, so they have an edge. A painted rug looks like a sticker.
- Shapes of the time in general. Do not copy one famous maker's chair, lamp or clock, and put no names on them.

## Biggest problem found, and the fix
**The buttoned cushions had slanting ripples instead of diamonds.** Points were crowded at the edges of the cushion, so in the middle they stood 4 cm apart, too few for a 15 cm diamond. Now they are spread nearly even, about 2 cm apart. Lesson: a pattern needs at least 7 points per repeat, also in the light version for phones. Look at that version, not only at the fine one.
Also: a curve through few points swings out between them. A vase became a lump and a cone lamp a bell. Put points closer where the shape should be straight.

**The ceiling was orange.** Not the paint and not the lamps: the sun fell on 120 square metres of orange oak and the floor threw that colour up. Tinting the ceiling alone hides it badly. A first try with a slightly paler floor changed almost nothing, because the scans themselves were off: this oak had four times as much red as blue, and the "white" plaster and concrete scans were yellow. **Measure the average colour of a scan before you trust its name.** Correct the oak floor, the pale ceiling and the plaster, then bake the light again (baked-light). In a large room the floor is a lamp: choose its colour like one.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): pieces are code builders from lathe profiles, extruded outlines and kit boxes; the rug shapes are separate thin slabs.
- **Blender**: Screw modifier or a Curve with bevel for turned legs and vases, Array for wall-unit slats, Bevel everywhere; check a texture's average colour by scaling the image to 1 pixel or with the Image editor's sample tool.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a lathe mesh generator and a Catmull-Rom or Bezier curve for profiles; compute each texture's mean colour offline and warn when a "white" scan is not neutral.
- **Game engines**: Unreal Geometry Script (revolve, extrude) or modelled assets with Lumen bounce; Unity ProBuilder or imported meshes with the Progressive Lightmapper; Godot CSG or imported meshes with LightmapGI.

## Check
From the door, from the couch toward the screen, from above onto the rug, and behind every seat. Then walk between the pieces: 80 free.
