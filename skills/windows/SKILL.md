---
name: windows
description: How to make real windows and glass doors - see-through, mirroring the true surroundings, letting sun in and lamplight out - for houses you can enter and houses you only pass, in any 3D tool or engine. Use for every building with glass, cabins, shop fronts, skyscrapers, conservatories, glass walls, car windows, and whenever windows look like flat blue, grey or milky paper.
---

# Windows

*For glass in buildings, near and far. The numbers came from a real-time engine; tune them to your own scale and renderer.*

A pane is three things at once: what is behind it, what it mirrors, and how much of each. It reads as paper when one is missing or the sum is wrong.

## How much of each
- Straight on, double glazing mirrors about **a tenth**. That is all. The rest is the room.
- The flatter you look along the wall, the more: (1 − cosine) to the fifth power, up to 92%.
- Through the glass comes 88% of what the mirror leaves, from inside 97%.
- From inside by day it mirrors almost nothing, because the room is darker than the land. Fade the mirror out as the camera walks in.

## What it mirrors
The real surroundings of that world, not only the sky and not something made up.
1. Photograph the land once in all directions, offline, without the buildings and without the sky, and store where the land ends. One picture of 1024 × 512 is enough; the page only loads that.
2. Put the live sky over it, so it stays right when the hour changes, and light the land in it by that hour.
3. A picture taken by a lake is wrong on a hill: more than about 6 m above the water, show a forest floor below the horizon instead.
4. Let the picture swim by under a hundredth: no pane is dead flat.

Take the picture again after changing the woods or the land. A made-up line of trees is good enough far away, not for a window you stand in front of.

## Which glass
| | |
|---|---|
| A house you can enter | clear glass: you see the real room |
| A house you only pass | a whole room worked out per dot (interior mapping): walls, picture, lamp, armchair, curtains. It moves as you pass by. One number per pane says who is home. **Put the same mirror in front of it as on real glass** |
| High gables with nothing behind | dark glass with the mirror |

## Light through it
- A pane never throws a shadow, so the sun falls through it onto the floor.
- In the evening the lit room is seen through the pane. The pane itself does not glow.
- By day an empty room still gets a little light near the glass. A black hole is as wrong as a blue sheet.
- Baked room light must have the daylight from the windows in it (baked-light).

## Cost
Glass can stay out of the sum of all lamps: what it mirrors is all the light it has. Then it is cheaper than a plain wall. No second drawing of the scene, no refraction copy: at 6 mm nobody sees it bend.

## Biggest problem found, and the fix
**The cabins had blue paper for windows.** Three faults on top of each other. The glass covered 64% of the room behind it. What it covered it with was a blurry, invented row of trees. And the panes with a painted room behind them mirrored the average colour of the sky on top, a flat blue. Now a tenth is mirrored, it is the real land, and the painted room uses the same glass as all the others.
**Then the painted room was a cartoon**: striped wallpaper, a ball for a lamp, no dark corners. Now the lamp has a shade and a foot, its light falls off within a metre or two, and corners are dark. A room is recognised by its light, not by its furniture.
**Black frames were blue.** Bare metal in the shade is nothing but mirrored sky. Paint frames dark bronze.
The heavy cover had once been a trick against rooms that were lit too brightly. The rooms were fixed later; the trick stayed and became the fault. **When you fix a cause, take the old workaround out.**

## Not solved
All windows of a world mirror one picture taken from one spot. Things that move or stand close to the glass are not in it.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): an unlit transparent node material; colour is the mirrored picture, opacity follows from the mirror share; a cube camera unrolled to a latitude-longitude picture offline.
- **Blender**: Principled BSDF with Transmission 1, IOR 1.45, thin panes as single planes; Light Path (Is Shadow Ray) mixed with Transparent so sun passes; Cycles mirrors the true scene by itself.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: an alpha-blended pass after the opaque one with a Schlick term, sampling a stored panorama; ray-traced reflections where the hardware has them.
- **Game engines**: Unreal Thin Translucent shading model with Lumen or reflection captures; Unity HDRP Lit, Transparent, Thin refraction, with reflection probes; Godot StandardMaterial3D with alpha and a ReflectionProbe.

## Check
Stand 3 m in front of a lit window: you must be able to say what is in the room. Then look along the wall: the same window must be a mirror with trees in it. Then go in and look out: you should not notice the glass.
