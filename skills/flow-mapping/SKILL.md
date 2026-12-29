---
name: flow-mapping
description: How to make water, lava, slime, smoke or energy move along a path - round bends, past rocks, fast in the middle and still at the banks - in any 3D tool or engine. Includes a tested stream recipe. Use for any river, stream, waterfall, lava, rapids, gutter, tide or flowing magic, or whenever water looks like one picture sliding in one direction.
---

# Flow mapping

*For surfaces that run along a path with their own direction and speed. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Every spot on the surface has its own direction and speed. The ripples are carried along it.

## What to use where, honestly
- **Real flow mapping** for anything that bends: in the reference build a stream in a snowy scene runs on it, ripples and foam follow every bend and part round rocks.
- **Plain sliding** is fine for still water (a lake) and for a straight channel, such as a mill race: nobody can tell.

## Recipe
1. Describe the river as points, a width and a speed in the scene data. Turn the points into a smooth curve. Water never turns a corner.
2. Build a strip of water along it with the current and the depth written into every point. A point every 50 cm along and 26 across (80 cm and 18 on phones).
3. The direction at any spot: a mix of all stretches, near ones most. Speed falls to 0 at the banks. Rocks turn it aside.
4. Drag a picture along the current for 1.4 seconds, then start over. Two copies run half a period apart and each is hidden while the other jumps, so nobody sees the restart.
5. Shift the start by cloudy noise, or the whole river pulses in time.
6. Put the look together: two sizes of ripples, torn foam where it hurries or runs thin, pebbles showing through, ice at the banks. Hand it to the planar mirror, which adds the reflection (planar-reflection, water).

For lava: use the same with a glowing colour, 0.05 to 0.2 m a second, a period of 6 seconds, and a dark crust in place of foam.
For a waterfall: lay the sheet down the fall and let speed grow with the height fallen.

## Speeds
Slow river 0.3 to 0.6 metres a second, stream 0.8, rapids 1.5 to 2.5.

## Traps
- Taking only the nearest stretch of river leaves a crease at each bend. That was the first version.
- Foam from speed alone turns the whole river white. Multiply it with torn noise.
- A period above 2.5 seconds at high speed stretches the picture into streaks.

## Biggest problem found, and the fix
**The stream stood still.** The method was written down but no scene used it. A skill that is not in a scene is not done. Now the stream runs on it at 1.3 m a second. On the way: the first foam covered half the water, because its amount was judged on a test sheet and not in the dusk of the real place.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): flow direction and depth stored as vertex attributes on a strip mesh; two-phase offset of the ripple and foam textures in a node material.
- **Blender**: paint or bake a flow map into vertex colours or an image, then offset Noise/normal textures by it with two Mapping nodes blended on a sawtooth of time; or a Geometry Nodes curve-to-mesh strip that stores the direction.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the classic two-phase flow-map shader (direction texture or vertex data, frac(time), triangle-weight blend) in GLSL/HLSL.
- **Game engines**: Unreal Water plugin rivers (spline-based flow) or a material with a two-phase flow-map setup; Unity Shader Graph with a flow-map subgraph (HDRP Water has current maps); Godot a spatial shader with a flow texture.

## Check
Take two pictures 0.12 seconds apart and see which way the pattern moved on each stretch. It must point downstream everywhere.
