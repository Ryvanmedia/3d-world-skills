---
name: ambient-occlusion
description: How to darken corners, cracks and places where things touch so objects sit on the ground instead of floating, in any 3D tool or engine. Covers screen-space occlusion, cavities from scans, dark roots and seams built into the shape, and baked sky shade. Use whenever things look pasted on, floating, weightless or evenly lit, whenever corners look too bright, and for every new object that touches another.
---

# Ambient occlusion

*For grounding objects with contact shade at every size. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Light from the sky and the room reaches corners less. Without that darkening everything seems to float. Four layers at four sizes work together. Use all of them.

| Size | Layer | Where |
|---|---|---|
| Under 5 mm | Cavities in the scan (red channel of ARM), 70% on walls, 80% on ground | surface and ground shaders |
| 1 to 10 cm | Dark tones built into the shape | building-kit tints, grass tufts, fieldstones |
| 5 to 55 cm | Worked out from the picture, every frame | post-processing pass |
| Over 1 m | Sky shade and bounced light, worked out once | baked-light skill |

## The live layer
- Uses GTAO. Radius 0.55 m, strength 1.15, drawn at half size and smoothed over time.
- On phones: worked out from depth only, 8 samples, strength 0.85, and only when the phone can spare it.
- It darkens the finished colour, less so where the spot is bright (see below). Do not go higher than 1.2.

## Built into the shape
- Grass is 0.34 as bright at its root and 1.49 at the tip.
- Each fieldstone has a ring at its foot at 55% of its colour, where the mortar is.
- Leaves deep in a crown get 38% of the light of those outside. Work out the depth when the tree is grown.
- The gap between drawers is a black strip 4 mm wide, not a line drawn on.

## Recipe for a new object
1. Make it really touch. Sink it 5 to 20 mm into soft ground, 0 on hard floors.
2. Darken the lowest few centimetres if it stands outside.
3. Put a dark strip behind every joint.
4. Let the live layer do the rest. If it still floats, the shadow is missing, not the occlusion: check that it casts one.

## Traps
- A dark halo around an object in front of a far wall means the radius is too large.
- Occlusion over glowing things looks dirty. Keep flames and lamps out of depth.
- Two kinds of darkening at the same size add up to dirt. One layer per size.

## Biggest problem found, and the fix
**Corners in full sun were as dirty as corners in shade.** The darkening was laid over the finished colour, sun included. But only light from all round is missing in a corner; the sun still falls straight in, and snow throws light back. Now it fades by up to 65% where the spot is bright on screen ("dim"). Shade keeps the full strength.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): the three.js GTAO pass at half size with temporal smoothing, mixed into the final colour with the brightness fade.
- **Blender**: Cycles gives contact shade by itself; use the Ambient Occlusion shader node or a Cycles AO bake for cavity masks; EEVEE's screen-space settings (horizon scan in newer versions) cover the live layer.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: an SSAO, HBAO or GTAO pass at half resolution with a depth-aware blur and temporal accumulation, applied to ambient and indirect light only; bake sky visibility offline for the over-1 m layer.
- **Game engines**: Unreal post-process Ambient Occlusion plus Lumen or distance field AO; Unity HDRP Ambient Occlusion override or URP Screen Space Ambient Occlusion renderer feature; Godot Environment SSAO and SSIL.

## Check
Give each scene one strength setting, 0 to 1.5, and expose it live (a uniform you can set from a debug panel or console). Turn it to 0 and compare. You should miss it, but you should not notice it when it is on.
