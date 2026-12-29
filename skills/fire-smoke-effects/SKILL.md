---
name: fire-smoke-effects
description: How to make fire, embers, smoke, explosions, sparks, lasers, rocket flames and lightning that light their surroundings and play the same every time, in any 3D tool or engine. Use for any campfire, fireplace, burning thing, crash, battle, launch, magic or storm in a scene or a shot.
---

# Fire, smoke and effects

*For fire that burns all the time and effects that happen at a given second. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Two kinds. In a world, fire burns all the time. In a shot, an effect happens at a given second.

## Always burning
- A flame: three crossed planes, noise moving up at two speeds, narrow at the top, hot yellow inside and red at the edge. Brighter than white (4.6), so it glows through the film look. Added over the picture, so it needs no sorting.
- Embers: noise in place, dark red to orange.
- Always with a lamp of its own: #ff9440, power 16, reach 10 m (lamps-and-reflections).
- Smoke: soft rising sprites, as below.

Good first pieces to build and reuse: campfire, fireplace.

### A fire pit close up, offline
`blender-kit/tools/fire_pit.py`, without a fluid simulation: a cast ring (radius 1.05 m, opening 0.52, 0.44 high) lined with dark steel; 260 lava rocks; seven split logs leaning together that char toward the middle, with glowing cracks; and a **volume** shaped by warped noise inside a tapering envelope 1.05 m high, orange to yellow, emission 40. It throws no shadow, and a warm lamp of 160 W stands in it. By day it is pale: let the logs and embers do the work.

## In a shot (timed effects)
laser, explosion, beam, fire, smoke, flame, lightning. List them under the shot's events with the second, and where they start and end. See movie-shots.

- **Every effect is worked out from the time alone.** Frame 120 always looks the same, so a video can be drawn slowly and shots can be repeated.
- Smoke and fire: soft pictures that face the camera, sorted from far to near, colour by heat.
- Sparks: thrown out, slowed by air, pulled down by gravity, drawn as streaks as long as they moved.
- Laser: a white core in a coloured glow. No visible end.
- Each hit lights its surroundings for a moment.

## Recipe for a new effect
1. What is the first instant? Mostly a flash, 0.05 to 0.1 s.
2. What is thrown, and how does it fall?
3. What stays: smoke, glow, scorch?
4. What does it light?
Write each as a function of the time since the start.

## Traps
- Glow without light on the ground looks pasted in.
- Things you see through must not leave movement traces: mark them see-through (film-look).
- Too even: a fire must flicker, by 10 to 20%, irregularly.
- For AI video, large slow smoke reads better than many small sparks.

## Limits
There is no fluid simulation. Smoke does not flow round things, and close up you can see it is made of soft pictures.

## Biggest problem found, and the fix
**The fire in a cabin burned in front of a flat board, and the board glowed orange.** The stone was solid and the "hole" was a black plate on its face, lit from 30 cm by the fire's own lamp. A fire needs a room: the stone is now hollow, lined with sooty fire bricks that get darker toward the top, and the lamp stands in the mouth. Rule for all fires: something real behind and beside it that catches the light.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): additive shader planes and camera-facing instanced sprites whose state is a pure function of time, plus a pooled point light.
- **Blender**: Quick Smoke / Mantaflow for real fluid fire and smoke rendered with Principled Volume; or emission planes with animated Noise for cheap flames; particle or Geometry Nodes sparks with a fixed seed.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a GPU particle system (compute shader) seeded per effect and evaluated from time, sorted soft particles reading depth, a short-lived light per hit.
- **Game engines**: Unreal Niagara (with fixed seeds for repeatable shots); Unity VFX Graph or the Particle System; Godot GPUParticles3D with a fixed seed; add a flickering point light in each.

## Check
Step through frame by frame, at 0, 0.1, 0.5, 1 and 3 seconds.
