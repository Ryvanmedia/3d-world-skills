---
name: boats-and-vehicles
description: How to build smooth machines in code from a few long lines - jet skis, boats, cars, spaceships, submarines, motorbikes, planes - with body panels, trim stripes, gaps, seats and handlebars, in any 3D tool or engine. Use when a scene needs a vehicle or any streamlined body your asset library does not have, and when a machine looks like stacked boxes.
---

# Boats and vehicles

*For streamlined machines lofted from a few long lines; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

A body like this is drawn as shipbuilders do: a few long lines from back to front, and panels stretched between two of them. The example jet ski has ten lines and ten places along its length.

A scene file can ask for one in a line, for example `{"type": "jetski", "at": [x, z], "turn": 6, "tie": [-122, 72, 118]}` in centimetres. It floats by itself and is grey; a tint gives another colour. "tie" is where the mooring line is made fast, seen from the jet ski.

For cars in a street or car park see realistic-cars: there a licensed base model beats a lofted one.

## Steps
1. **Real measurements first.** Length, width, height, seat height. Look them up, do not guess. A full-size touring jet ski: 3.45 × 1.25 × 1.14 m.
2. **The lines**: keel, chine, bumper low and high, deck, well, hood, crown. For each: half width and height at ten places.
3. **Smooth between the places** with a curve that keeps equal neighbouring numbers straight and does not overshoot (a monotone spline).
4. **A panel** between two lines, on both sides. A little puff makes it bulge 1 to 2 cm: no body panel is flat.
5. **Colour stripes** are the same panel again, a part of its width, lifted 2.5 mm. They follow the shape by themselves.
6. **Gaps.** Dark lines where the hood meets the hull. Without them it is one lump of soap.
7. **Things people touch:** ribbed grips, foot mats, stitched seat, mirrors, a screen.
8. **Materials:** metallic flake paint (a third metal), plain gloss gelcoat (roughness 0.13), rubber (0.82), seat vinyl (0.52). The difference between them does half the work.
9. **It lies in the water**, not on it: 25 cm deep, the nose a little up, one degree to the side.

No brand names or logos.

## Biggest problem found, and the fix
**Half of the hull was see-through.** The panels faced inward, so from outside you looked through them to the far side. The flip was the wrong way round. Lesson: walk once all the way round every new thing.

**It looked like any jet ski.** People know a model by three or four big shapes, not by its details. For a touring one: a long flat bathing deck behind the seat, a seat in two steps, a tall windshield that wraps round, and a broad blunt bow. The first one had a short deck and a bow like a spear. Write down those shapes before drawing the first line.
**Grey paint looked like chrome.** Half metal at low roughness mirrors the sky and turns silver. Grey car paint is about 0.3 metal, 0.27 rough, and a colour darker than you think (0.11).

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): lines are arrays of half width and height, panels are generated BufferGeometry between two lines, mirrored for the other side, with standard PBR materials.
- **Blender**: draw the lines as curves and loft panels between them (Geometry Nodes Curve to Mesh or a lofting add-on), Mirror modifier for the other side, Subdivision Surface for smoothness; Principled BSDF Metallic, Roughness and Coat for paint.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a loft between two sampled splines into an indexed mesh, normals from the cross product, and the same metal/roughness values in your PBR shader.
- **Game engines**: Unreal with the Water plugin's buoyancy for floating and a clear-coat material; Unity HDRP Lit with coat mask for paint; Godot StandardMaterial3D with clearcoat. Model the hull in a DCC tool or with each engine's mesh API.

## Check
Four pictures: front corner, back corner, from above, at water level.
