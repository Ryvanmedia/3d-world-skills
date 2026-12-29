---
name: water-caustics
description: How to make the moving net of light that sun and ripples draw on the floor under water - pools, clear streams, shallow sea, underwater caves, aquariums, light through a glass - in any 3D tool or engine. Use whenever clear water has a floor that can be seen, for every underwater scene, and when the net looks like a printed pattern, glows in the shade, does not move with the waves or is missing.
---

# Water caustics

*For the net of sunlight under rippled water, worked out from the real waves. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Every ripple is a lens. Where it gathers sunlight the floor is bright, where it spreads it the floor is dim. The net is the strongest sign that water is clear and the sun is out.

**On for pools and clear streams in every world** in the reference build, with a per-scene strength from 0 to 1.5 (1 is normal).

## How it works
1. Take the same waves that bend the mirror and the floor (seven waves, 0.41 to 1.73 m, see water).
2. For a point on the floor, find where its light came through the surface: go back along the lean of the wave, twice.
3. Measure how much the wave squeezes the light there. Brightness is one divided by that, at most 5.
4. Multiply **sunlight only** by it. Sky light stays as it is.

No picture is loaded and nothing is stored, so it can be laid on any surface: a function of place, depth and time that gives one number, 1 on average.

## Using it elsewhere
- **Rocks, sand, a swimmer:** multiply the sun on that material by it, depth measured from the water level down. Fade it out over the last 10 cm under the surface.
- **Underwater cave or sea bed:** depth 3 to 8 m gives wide soft bands, 1 to 1.5 m a sharp net. Fade between 9 and 26 m from the camera, or it flickers.
- **Glass on a table:** same idea, one or two waves, a depth of 0.2.

## Traps
- A drawn pattern that slides: people see it at once, because it does not fit the waves above it.
- A net in the shade. Without sun there is none. That was the fake pool light people noticed first.
- Waves of true height give a net too weak to see on a screen. The strength of 5 makes up for that.
- Judge it in high sun. In low evening light it is faint, and that is right.

## Biggest problem found, and the fix
**It glowed by itself.** The first net was noise added on top of the colour, sun or no sun. Tying it to sunlight fixed the look; working it out from the real waves fixed the movement. After that the first true net could not be seen at all, see the strength above.
Not solved: sunlight thrown **up** from the water onto the underside of a bridge, a boat or a cave ceiling is not built.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): an analytic function in the node material of every lit surface below the water level, multiplied into the sun term only.
- **Blender**: Cycles can trace real caustics (enable refractive caustics, and shadow caustics on the light, caster and receiver); for speed or EEVEE, a Voronoi texture warped by the same waves and mixed into the floor shader, kept out of shaded areas.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same analytic term in the lighting pass, or a caustics map: refract a grid of rays from the surface, splat them into a texture seen from the sun, project it like a shadow map.
- **Game engines**: Unreal a Light Function material on the sun; Unity HDRP Water System caustics; Godot a projector-style decal or a shader term on the floor material.

## Check
High sun, camera 1.6 m above the edge: bright lines that join into cells, brighter than the floor, never a dot pattern. Walk into the shade of the house: gone. Two pictures 0.2 s apart: net and mirror have moved together.
