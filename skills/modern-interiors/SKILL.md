---
name: modern-interiors
description: How to furnish rooms that look like a current high-end home - media walls, wardrobes, beds, bars, desks, lights, art, cushions - with real sizes, placement rules and fitted pieces built in code, in any 3D tool or engine. Use for any room, house, hotel, office, shop or set interior, for any furniture request, and whenever an interior looks dated, empty, cluttered or badly scaled.
---

# Modern interiors

*For furnishing present-day interiors with real sizes and placement; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

Decide the style of the whole building first. The example here is a modern house: calm, warm, few pieces, hidden light. No grandfather clocks, carved dressers, box televisions or gold frames.

**Set the year of the scene and keep every device to it.** For a present-day home, every device must be one you could buy today: ask it of each computer, television, phone, speaker and kitchen machine. A scan from a free library is often thirty years old. Build those things in code instead; they are plain boxes with good edges. For buttoned leather seats see tufted-leather.

## Fitted pieces
Worth building in code once, as a set: media wall, tv wall, television, throw pillow, dresser, nightstand, wardrobe, headboard, pillows, slat wall, veneer wall, ring lights, light bar, pencil lamp, bar, counter, pool table, desk, art. Older fittings: bookcase (with a lit option), curtains, panelling, planks, beams, cornice, boarding, bathroom, towels.

In a scene file each needs: type, at (cm), turn (degrees), then its sizes. The back stands at the wall and it faces +z before turning.

For walnut, splayed legs and warm colours use mid-century-modern: same rules, another set of pieces.

## Screens and computers
- Use one shape for every television: a thin dark sheet, a hair of metal round it, black glass. A 70 inch screen is a safe default for a living-room media wall.
- A laptop is a small detail piece placed on a table top: at [x, table top, z], a turn, and a lid lean of about 20 degrees. You sit at +z before turning. No maker's sign on it. Its screen picture is drawn by formula (colour ribbons, a menu bar, a dock), no download.
- A screen that is on is a weak light. Too bright and its colours go to pastel: deepen the colours, don't raise the light.

## Sizes that must be right
| Thing | cm |
|---|---|
| Door | 210 high, 80 to 90 wide |
| Seat height / table / counter / bar | 43 / 74 / 91 / 104 |
| Bed | 160 to 190 wide, top of mattress 55 |
| Nightstand | 60 high, level with the mattress |
| Television, 70 inch | 155 × 87 screen, 0.8 thick, flat on the wall, middle at 105 to 130 |
| Laptop, 16 inch | 35.6 × 24.8, 1.7 thick shut |
| Picture | 40 to 90 wide, middle at 150. Never wider than two thirds of the furniture below it |
| Pendant over a table | 75 above the top |
| Way to walk | at least 80 |

## How to dress a room
1. One main piece per room (media wall, bed wall, bar), then only what serves it.
2. Two or three materials: dark veneer or oak, one stone, one cloth. Repeat them.
3. Light in layers: a line of light under or behind the main piece, one hanging lamp, small lamps. No single bright ceiling.
4. A rug that reaches under the front legs of the seats.
5. Life: a stack of books, a throw, a glass, a plant. Three things, not ten.
6. Shadow lines between fronts (4 mm), no handles.

## Before placing anything
- Its foot must rest on something: the floor is at the room's base height, a table top at its own height. Bottles have floated beside a barrel because the model was wider than the barrel.
- Check it does not block a door or window, and leave 2 to 4 mm to the wall.
- Library models: look at them alone first. Many are old-fashioned. One you reject should leave your library too, or it comes back in the next scene.
- After using a new model, make its packed and lighter copies (see speed-and-loading).

## The room's light is baked
If baked light is stored under a key made from the room's walls and furniture, moving a wall or a piece changes the key and the saved light no longer fits. Re-bake (see baked-light), or rooms fall back to flat light on phones.

## Biggest problem found, and the fix
**The ground floor was orange.** Floor, wall, ceiling, beams and curtains were all the same varnished wood, so the eye had nowhere to rest. Now: wood on two surfaces at most, and not the same wood. A natural oak parquet floor, a pale oak ceiling, calm lime-washed walls, one wall in oak veneer, black couches as the dark weight. The grandfather clock, the carved console and the brass chandelier went out.
Lesson: choose the style for the whole building first, then furnish.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): fitted pieces are code builders placed from a scene file in centimetres; screens are emissive materials with a procedurally drawn texture.
- **Blender**: model fitted pieces with modifiers (Bevel, Array, Solidify) or Geometry Nodes; screens use an Emission input on the Principled BSDF; check sizes with the Measure tool and real-unit scene settings.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a furniture builder table keyed by type, a placement check that rays down to find the surface a piece rests on, and an emissive screen shader.
- **Game engines**: Unreal Blueprints or Geometry Script per fitted piece, emissive materials and Lumen for screen light; Unity prefabs with HDRP or URP emissive materials; Godot scenes per piece with an emission-enabled StandardMaterial3D.

## Check
A picture from each corner at 1.6 m height, then the floating check in check-the-work.
