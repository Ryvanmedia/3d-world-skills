---
name: lamps-and-reflections
description: How to light houses with many lamps without slowing down, and how to make polished floors, tables, glass and metal mirror their room, in any 3D tool or engine. Use for any interior or night scene, lit windows, lanterns, neon, hidden light strips, fireplaces, or whenever shiny things look black, dull or mirror the wrong place.
---

# Lamps and reflections

*For many lamps at a low price, and shiny indoor surfaces that mirror the right room. The numbers came from a real-time engine; tune them to your own scale and renderer.*

## Lamps (a shared lamp pool)
A graphics card cannot light every surface with 100 lamps. A few real lights are shared: 10 lamps and 8 ceiling spots on computers, 4 and 4 on phones. They go to the lamps nearest to you and fade as they change hands. A lamp on another floor counts as three times as far.

- A lamp in a built object: colour #ffc890, power 5 to 6, reach 8 to 9 m. Fire: #ff9440, power 16.
- Ceiling spots come from the floor plan: power 11.
- Everything that gives light must also glow: a glow material for lampshades and light strips, another for bulbs. A glowing thing without a lamp nearby lights nothing, and the other way round looks haunted.
- Hidden strips of light do the most for a modern room: glow material, and one lamp per 1.5 m in front.

## Reflections, three kinds
1. **The room:** the room is photographed once in all directions. Each reflection is looked up where the ray meets the walls (a box-projected cube map), so windows land in the right place. All polished indoor materials get it.
2. **On screen**, computers only: reflections of what is in the picture. Up to 40 m, stronger at flat angles.
3. **Water** draws the world a second time (water skill).

A path-traced still does real reflections by itself.

## Glass
Window glass is a mirror at 10% strength, drawn on one pass, and marked as see-through so what is behind it does not smear (film-look). Bottles and drinking glasses use tinted glass at 22%.

## Windows from outside
A fake room behind the glass, worked out per dot, with curtains, a lamp and furniture (interior mapping). A per-pane value says whether the light is on. The dusk window setting (sky-and-light) sets how much they stand out.

## Traps
- Adding lights later makes all shaders build again: a freeze of seconds. The pool grows once per world.
- Lamps with shadows are too slow. None of them cast one. A room box keeps their light in the room instead, see below.
- White light looks like an office. 2700 K is #ffc890.

## Biggest problem found, and the fix
**Lamps shone through walls.** The joints of the stone outside glowed orange from a lamp in the living room. Shadows for 10 lamps are too dear, so send 9 rays to each of the 6 sides of a lamp and take the middle distance as the wall. The lamp then lights only that box. A door or a beam does not fool it, because the middle of 9 counts and not the first.
Ceiling spots use the same box, so they stop at the floor. They are point lights with a cone worked out in the lamp shader: the reference engine read the colour of its built-in spot light another way, and using it turned every picture black without one error message. Check that your engine's spot lights read colour the way you think.
Second: **the fire lit the chimney above its own opening**, so the whole upper wall glowed orange. A fire under a chimney gets a "hood" flag on its lamp; it lights the floor and the room, not what is steeply above it. Not solved: an L-shaped room counts as a box.
Third: **light near a flame or bulb grew without end**, because it came from one dot. Give a bulb 10 cm and a fire 65 cm of size, so the light close by stops growing.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a fixed pool of PointLights reassigned to the nearest lamps each frame, box-projected env maps, screen-space reflections on desktop.
- **Blender**: real lamps are cheap in Cycles; set Point light Radius for soft size, emission shaders for shades; EEVEE uses Reflection Cubemap probes (box-shaped) and Screen Space Reflections.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: clustered or tiled forward lighting, light radius and range culling, box-projected parallax-corrected cube maps, an SSR pass.
- **Game engines**: Unreal Rect/Point lights with Source Radius, Lumen or Sphere/Box Reflection Captures; Unity HDRP Reflection Probes with box projection and SSR; Godot OmniLight3D and ReflectionProbe with Box Projection.

## Check
Turn the sun off in thought: does the room still work? Look at a table from a low angle: you should see the window in it.
