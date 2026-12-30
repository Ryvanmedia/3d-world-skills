---
name: fresnel-rim-light
description: How to give people, animals, trunks, stones and other round things a thin bright edge when the light is behind them, so they stand out from the background like in a film, in any 3D tool or engine. Use for every shot with a subject, whenever a figure melts into a dark background or looks pasted in, for backlit, sunset, night and hero shots, and to turn the edge up or down.
---

# Fresnel rim light

*For a thin backlit edge that lifts subjects off the background. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Every surface mirrors more when you see it from the side. With the sun behind a person, that edge catches it: a thin bright line round head and shoulders. Film crews put a lamp there on purpose, because it lifts the subject off the background.

**On for every surface in every scene:** the rim term lives in the one shared lighting and haze function. One place, so new objects have it without doing anything. More or less: one strength per scene, default 1, from 0 to 3.

## The parts, multiplied
| Part | What | Number |
|---|---|---|
| Edge | 1 minus how much the surface faces you, to a power | 2.6 |
| Round | is the thing round at all? ("roundness") | 0 to 1 |
| From behind | camera looks toward the sun | fades in from 20 degrees past sideways |
| Sun side | that side of the edge faces the sun | wrapped a little round |
| Sun gets there | shade worked out before | 0 to 1 |
| Colour | the sun, times 0.62, tinted by the surface | |
| Sky | a weak cool edge from the sky, 8% of it left where the sky is hidden | 0.3 |

It fades out between 25 and 90 m.

## For a shot
Put the sun behind the subject and to one side, 30 to 60 degrees off the line of sight. Dark background behind the bright edge. That does more than any strength setting.

## Traps
- Flat walls and floors seen at a flat angle are "edge" everywhere. Without the test for roundness every floor turns white in the distance.
- White edges on everything looks like a video game. If you notice the rim before the person, it is too strong.
- Leaves and needles get none. A needle is nothing but edge, and with this line round it a spruce turns steel blue. Trunks deep in a wood had a pale outline from it as well.
- It goes under the haze, not on top, or far trunks shine through the mist.

## Biggest problem found, and the fix
**Dark triangles on shoulders and stones.** How round a thing is was first measured dot by dot in the shader. Between two flat triangles that jumps, and each one showed. Now it is measured once per object, on up to 240 of its triangles, and kept. The very first version had the opposite problem: at full strength nobody could see it. Always make a picture at 0, 1 and 3 side by side.
Not solved: an object that is half flat, half round gets one value for all of it.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): one rim term in the shared lighting function, added before fog, with roundness worked out per object at load and passed as a uniform.
- **Blender**: Layer Weight (Facing or Fresnel) or Fresnel node masking a sun-coloured emission or Sheen; for a render, a real rim lamp behind the subject.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: pow(1 - N·V, 2.6) times the backlight, sun-side, shadow and roundness factors, in the lighting shader before fog; roundness precomputed per mesh offline.
- **Game engines**: Unreal Fresnel material node (Exponent input); Unity Shader Graph Fresnel Effect node; Godot StandardMaterial3D Rim with Rim Tint.

## Check
A person between you and a low sun, at strength 0, 1 and 3. At 1 you miss it when it is gone, and do not notice it when it is there. The floor must look the same in all three.
