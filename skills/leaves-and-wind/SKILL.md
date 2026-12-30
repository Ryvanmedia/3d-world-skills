---
name: leaves-and-wind
description: How to draw leaves, needles and grass so they have soft edges, let light through, are lit evenly on both sides and move in the wind without smearing under temporal anti-aliasing or motion blur. Works in any engine or renderer. Use whenever plants shimmer, show dots or hard cut edges, look black on one side, stand frozen, or blur when moving, and for every plant, tree, flag, hanging cloth or reed that should move.
---

# Leaves and wind

*Foliage shading and layered vertex wind. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

How the leaf itself looks (veins, damage, colour, light through it) is in the leaves skill; this one is about its edges and its movement.

Keep all of it in one foliage module, so scanned plants, library plants and grown trees share it.

## Soft edges
A needle thinner than a dot on the screen should cover part of it. A hard cut-off turns it into a blob or drops it. Let the alpha cut-off change from dot to dot and frame to frame, and the smoothing over time averages it out.
- Near (under 1.5 m): a clean cut. Far (over 34 m): lower the cut-off, so crowns close up again.
- Needles: spread 0.8, middle 0.46, and soft right in front of you too: cut off hard, a twig turns into a lobed leaf. Leaves: 0.4 and 0.45. Library plants: 0.2.

## Light on both sides
- Draw both sides. Turn the normal with the face direction, or half of all leaves go black.
- Normals of a crown point outward, away from its middle, not off each flat leaf. That makes a crown look round.
- Grass is lit as if every blade pointed straight up.
- Light coming through: see subsurface-scattering.

## Wind, in layers
1. A slow lean of the whole plant, growing with height (more than in step with it, so the foot stays still).
2. Gusts: slow waves that cross the land, so neighbours move one after the other.
3. Long branches nod on their own.
4. Leaves tremble: 6 mm for needles, 12 mm for leaves.

Have one wind function for a tree standing at its own origin, one for things merged together, and one for packed files that carry a sway weight. Sway in use: trees 0.22 m at 18 m height, grass 0.035 m at 0.3 m. One global control sets the time and strength for everything.

## Movement and smoothing
The picture is built from many frames. Anything that moves in the shader must also say where it was in the last frame, or it smears. Evaluate the wind a second time with the previous frame's time and write that into the motion vectors. Any new moving thing must too.

## Traps
- Wood with other wind than its leaves: leaves tear off. Same function, same numbers.
- Alpha pictures get thinner with distance. Compare the crown at 5 m and 50 m.
- Rain and snow must stop the tremble, not the lean.
- Indoors: no wind.

## Biggest problem found, and the fix
**Snow on nearby needles looked cut from paper.** Whole leaf pictures went white at once, because the pattern was 11 and 23 m wide. Something seen from 2 m needs a pattern of 2 to 50 cm. A pattern 42 cm wide now breaks it up, fading out by 26 m.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): node materials with stochastic alpha test under TAA, two-sided normals, wind in the vertex stage that also outputs the previous position.
- **Blender**: Translucent BSDF or Subsurface for light through; animate with a Displace modifier driven by moving noise; EEVEE dithered transparency and Cycles motion blur handle the rest.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: alpha-to-coverage or hashed alpha test, `gl_FrontFacing` / `SV_IsFrontFace` normal flip, and a velocity buffer written from current and previous-time wind.
- **Game engines**: Unreal Pivot Painter or SimpleGrassWind with "output velocities due to vertex deformation" on; Unity SpeedTree wind or Shader Graph vertex offset with motion vectors enabled; Godot alpha antialiasing (alpha to coverage) and vertex shader wind.

## Check
A 3 second clip, not a still. Then stop the wind: it must settle without dots.
