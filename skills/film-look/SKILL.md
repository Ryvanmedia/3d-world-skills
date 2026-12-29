---
name: film-look
description: How to turn the raw 3D picture into something that looks filmed - smooth edges without shimmer, film colour curve, glow, sharpening, depth of field, grain - and how to fix jagged edges, flicker, smearing and dots, in any 3D tool or engine. Use whenever the picture looks like a video game, edges crawl or look like stairs, colours are too harsh, or something flickers or smears when moving.
---

# The film look

*For the post-processing chain that makes a render look filmed. The numbers came from a real-time engine; tune them to your own scale and renderer.*

All in one post-processing chain after the scene is drawn. The order matters.

1. **Draw** colour, depth, facing, roughness and movement in one go.
2. **Contact shade and screen reflections** (computers).
3. **Smoothing over time** (temporal anti-aliasing): each frame is taken a hair to the side, and all are laid over each other at full screen sharpness. This is what removes stairs on edges, and lets a slow device draw fewer dots.
4. **Depth of field**, only in shots with an f-stop.
5. **Glow:** strength 0.1, radius 0.5, only what is brighter than 1.2. More looks like fog.
6. **Colour balance**, for warm or cold.
7. **AgX curve:** bright things go soft and pale as on film, instead of burning out in colour.
8. **Print:** contrast 1.06, then 42% of an S-curve, colour 1.16. AgX alone looks grey.
9. **Sharpen** 0.12, corners 12% darker, grain 1.8%.

Keep sharpness, contrast and colour as one small grade setting per scene.

## Fixing pictures that move badly
| You see | Cause | Fix |
|---|---|---|
| Smearing behind a moving thing | It does not say where it was | Give the last position, as wind-moved leaves do |
| Smearing seen through glass or fire | They write their own movement | Mark them see-through so they write none |
| Dots in tree crowns | Leaves far behind each other mix | Depth difference 0.0001 |
| Flicker on a floor or wall | Two faces in one plane | 2 to 4 mm apart |
| Sparkle far off | Fine relief on shiny things | Fade it with distance |
| Black flash | The picture was resized in the middle | Resize just before drawing |
| Stairs on a curve | Too few sides | See building-kit |

## Camera feel
Real lenses: 24 to 85 mm on a 36 mm sensor. Focus on the subject. f/2.8 for close, f/8 for wide. 24 frames a second.

## Do not
- No lens flares, no strong dark corners, no colour fringes. They shout "game".
- Do not hide bad light with a filter.

## Best quality
In the reference build a still can be path traced on a computer, but only with plain materials, without the extra shading layers. A slow high-quality mode for exported shots did not exist yet; it would be the next large step. If your tool has an offline renderer, use it for stills and finals.

## Biggest problem found, and the fix
**Shade was black.** Contrast 1.14 on top of an S-curve pushed the woods beside a lake to nothing while a bridge in the sun was fine. A camera would show trunks there, and an AI video tool cannot use what it cannot see. Contrast is 1.06 now. Judge contrast in a picture that has full sun and deep shade together, never in an evenly lit one.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a post-processing node pipeline with TRAA, bloom, depth of field, AgX tone mapping, then a custom grade, sharpen, vignette and grain pass.
- **Blender**: Color Management view transform AgX (or Filmic) with Look for contrast; camera Depth of Field with an f-stop; Cycles adaptive sampling and denoise; glare, lens distortion and grain in the Compositor; EEVEE Bloom/Glare.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a motion-vector buffer, TAA with history clamping, a bloom mip chain, AgX or ACES as a LUT or fitted curve, then grade and sharpen in one final pass.
- **Game engines**: Unreal TSR, Bloom, Depth of Field, Film tonemapper and Post Process Volume grading; Unity HDRP/URP Volume with TAA, Bloom, Depth of Field, Tonemapping and Color Adjustments; Godot TAA/FSR, Glow, DOF and AgX tonemap in Environment.

## Check
Always judge in motion as well: a 3 second pan. Then freeze and zoom to 200%.
