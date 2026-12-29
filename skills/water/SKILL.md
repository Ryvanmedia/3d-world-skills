---
name: water
description: Everything about water in one place - reflections, light in and under it, movement, depth, colour, foam, ice and wet edges - for pools, lakes, ponds, streams, rivers, harbours, puddles, fountains and sea, in any 3D tool or engine. Use whenever a scene has any water at all, and whenever water looks like blue plastic, glows by itself, does not move, mirrors wrongly, has grass growing in it or slows a phone. Use flow-mapping with it for water that runs.
---

# Water

*For any body of water, still or running. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Water has almost no colour of its own. Every dot of it is four things added up. If one is missing it looks fake.

1. **What it mirrors.** Little looking down (2%), nearly all looking along it.
2. **What you see through it.** The floor, bent by the ripples, fading with depth: red goes first, then green, blue last.
3. **What the light does in it.** Ripples are lenses: they gather the sun into a net of bright lines on the floor.
4. **How it moves.** The same ripples must bend the mirror, the floor and the light. Three separate animations look like three stickers.

For a lake, bay or pond with land around it read **shorelines** first: shape of the shore, shallows, wet stones, sedge. For water that bubbles, foams or steams: **hot-water**.

## Choose by kind
| Water | Use | Notes |
|---|---|---|
| Pool, fountain, clear basin | a basin look (floor and walls traced per dot, see below) under the planar mirror | build one test pool and reuse it |
| Lake, pond, harbour | the planar mirror alone | near black (0.012, 0.026, 0.024), plus a little daylight from below where you look down into it, or it is a black hole |
| Stream, river | a flow-mapped stream sheet and look | read flow-mapping too |
| A scene that asks for no mirror at all | plain water | the sky and a dark line of woods; no house, no bridge |
| The mirror alone, also for wet floors | the planar mirror | planar-reflection |
| The light net alone, also under water | caustics | water-caustics |
| Sea with waves, underwater view, rain rings | not covered here | say so; sea needs waves in the shape, not only in the shading |

## Reflections
- The planar mirror draws the world a second time, upside down. That is a true reflection: house, trees and sky land in the right place. A sky picture alone does not do it, because water by a house must show the house.
- The ripples or the normal map bend that picture, more up and down than sideways.
- What is not mirrored must be darkened by the same share, or the water gives more light than it gets.
- Keep screen reflections off it. It has its own.
- One mirror must not draw another: a small pool goes on a layer the lake's mirror skips.
- Hide what stands indoors while the mirror is drawn.

## Light
- Caustics are worked out from the ripples themselves: follow the light back to where it passed the surface and measure how far the waves squeeze it there. On average it adds nothing (1.01 measured), so the pool does not glow.
- The net belongs to **sunlight only**. Multiply the sun by it and leave sky light alone, so in the shade there is no net. A net in the shade was what looked fake before.
- Lamps under water: a bright disc on the wall, light that falls off with distance and is swallowed on the way, times the dusk window setting. Never a glow over the whole sheet.
- Depth takes colour away per metre: red 0.34, green 0.066, blue 0.05. Count the way down and the way back up.

## Movement
- Seven waves, 0.41 to 1.73 m long, no two lengths that divide each other. Fewer show a grid.
- Short waves run slower than long ones, by the square root of their length. The factor 0.42 is a quiet evening; 1 is a breeze.
- Slow clouds of calm and ruffled water (5 m wide) drift over it. An evenly rough sheet looks like glass from a bathroom door.
- Calm it with distance, or it glitters.
- Flowing water: see flow-mapping. Sliding a picture over a bend makes ripples cross the bank.

## The floor without digging
The basin look follows each bent ray to the floor or a wall of a box and shows the 5 cm mosaic there. No hole in the ground is needed, corners and the waterline tile come out right, and it costs no shapes. Tiles melt into one colour far off, before they can flicker. A stream shows a scan of pebbles by depth instead.

## The edge sells it
- Stones and mud darker and shinier in the last 20 to 30 cm above the water: in the rock and ground materials.
- Break the line with stones of many sizes. Only a pool may have a straight edge.
- In frost, ice grows out from the banks where it is under 25 cm deep and slow.
- **Nothing may grow in it.** Every pool, pond and river goes into the ground-cover keep-out list before grass is planted. In a scene of its own a pool needs a flat pad in the terrain, 1.4 m wider and 14 cm lower than the pool; let a scene helper cut it.
- Nobody walks on it: put an invisible wall round a pool.

## Speed
A mirror costs the whole scene again. Half size on computers, a third on phones, drawn every second picture there. Beyond 40 m (22 on phones) a pool's mirror is refreshed every eighth picture.

**A phone always keeps a real mirror.** It is made cheap instead:
- Trees stand in it as flat pictures (impostors), and whatever looks smaller than a thumbnail is left out.
- A new mirror every second picture, every fourth when the phone struggles.
- In between, each spot of water looks up the last mirror **by direction**, with the camera it was drawn with. Without that the reflection swims when you turn.
- It is drawn 18% wider than you see, so a turn uncovers no empty edge. Past the edge a painted skyline fills in.

## Biggest problems found, and the fix
- **A huge black wedge lay on the lake beside the shore.** Only slow phones showed it, because only they dropped the mirror. The water they fell back on asked the baked box of sky light how much sky it sees. Far out the cells of that box are many metres wide, so water near a bank counted as under the ground: no sky, pure black, with a dead straight edge where the next cell began. Open water always sees the whole sky, so never let water read that box. It was missed for weeks because every check used the full mirror: **look at every fallback too**.
- **The first new fallback had icicles hanging from the shore.** The line of woods was read from too fine a noise. Blurred noise and a soft edge made it a treeline.
- **The pool looked like a glowing blue sticker.** It had one flat colour, a noise net that shone by itself even in the shade, no mirror, no floor and no depth. Rebuilt as above.
- **The first true light net was invisible.** With waves of real height the net came out 5 times too weak. The strength of 5 in the caustics was found by drawing the pattern alone, four versions side by side. Do that for every pattern: it takes a second, a build takes two minutes.
- **Grass stood in the pool.** Its rectangle was never in the keep-out list.
- **The stream was black.** The mirror material threw away the light of the sky, so nothing under water was ever lit. Clear water needs sky light on its floor.

- **Someone saw only trees in the lake, no house.** Their phone was slow, and slow phones got water without a mirror. A lake without the house in it is not a lake. Now the mirror got cheaper instead of being dropped.
- **White specks sat on the reflection.** A 2 cm steel bridge rail is finer than a dot of a phone's mirror. Thin bright things go on the layer the mirror skips there.

## Still not solved
Seen from very close the pool's walls have no real edge at the waterline. Nothing makes rings or splashes. A slow path-traced still shows plain blue-green water.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): one flat mesh with a node material; a render target for the mirror, sum-of-sines ripples, per-pixel ray to a box floor.
- **Blender**: Principled BSDF with Transmission 1 and IOR 1.33, Volume Absorption for depth colour; Ocean modifier or Wave/Noise into Bump for ripples; Cycles gives true reflection and caustics (enable caustics options), EEVEE needs Screen Space Refraction and a Reflection Plane probe.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a planar reflection pass to an offscreen target with an oblique clip plane, a refraction copy of the scene, Beer-Lambert absorption per channel, Gerstner or FFT waves for sea.
- **Game engines**: Unreal Water plugin (lakes, rivers, ocean) with Single Layer Water material; Unity HDRP Water System; Godot has no built-in water, so build a ShaderMaterial on a plane with screen textures.

## Check
Switch the engine to its slow-phone state and look again from low over the lake, near and far along the shore, upright like a phone. From 1.6 m along the water: what stands behind it hangs upside down in it. Straight down: floor visible, tiles or stones bent. In sun: a net of bright joined lines. In shade: none. Two pictures 0.2 s apart: mirror, floor and net have moved together. At the edge: no grass.
