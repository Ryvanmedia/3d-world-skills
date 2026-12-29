---
name: roughness
description: How to choose and vary how matt or shiny each surface is (roughness and metal), with real values per material, wet spots, polish, dust and wear, in any 3D tool or engine. Use whenever something looks like plastic, too shiny, too dull, wet, sparkly or fake, when making any new material, and when adding rain, damp, varnish, metal or glass.
---

# Roughness

*For setting how matt or shiny each surface is. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Roughness says how blurred the reflection is: 0 is a mirror, 1 is chalk. After light, it is what the eye uses most to tell what a thing is made of. One flat value over a whole object is the clearest sign of a computer picture.

## Values in use
| Surface | Roughness |
|---|---|
| Screen, bottle glass, dark window | 0.06 to 0.07 |
| Water | 0.055 to 0.12 |
| Porcelain | 0.12 |
| Polished marble | 0.18 |
| Steel, brass, copper (metal 1) | 0.25 to 0.36 |
| Oiled or varnished wood | 0.42 to 0.52 |
| Painted wood | 0.45 to 0.5 |
| Outdoor timber | 0.84 and up, whatever your material table says |
| Painted wall | 0.85 to 0.88 |
| Stone outside | 0.85 to 0.95 |
| Mortar, soot, cloth | 0.95 |

## Recipe
1. Start from the table. If there is a scan, its roughness picture (green channel of the ARM picture) says where it is duller and shinier; the table still says how shiny the whole is. Keep the scan's own average next to the material, and add only the difference.
2. Vary it with clouds: times 0.9 to 1.08 over some 6 m, and a little at 1.7 m for furniture.
3. Tie it to the relief: dents and pores are rougher, tops are polished by hands. Store this in the alpha of the relief map; leather runs from 0.72 in the seams to 0.30 on the pebbles.
4. Then history: damp lowers it by 0.12, wet stones at the water by 0.55, dust on top faces adds 0.16.
5. Metal is 0 or 1. In between only for coated sheet metal (the roof uses 0.55). Metals have a coloured reflection and no other colour.

## Traps
- A rough scan of raw wood shines like varnish outdoors: keep it at 0.84 or higher.
- Shiny needs something to mirror. Without a reflection probe or a sky, a polished table goes black. Add reflections before lowering roughness.
- Very smooth surfaces with fine relief sparkle from afar. Fade the relief or raise the roughness with distance.
- Whole trees must not shine like one big leaf: give the leaf material a "dull" setting that keeps 6% of the shine.
- Do not write numbers straight into a shader. Pass them as uniforms so all surfaces share one shader; otherwise each needs its own and loading stalls.

## Biggest problem found, and the fix
**Every painted wall and every stone shone like varnish.** The table asked for 0.85 to 0.95, but as soon as a scan was in, its own values took over, and those were 0.52 to 0.66. Nobody noticed, because the number in the code looked right. A lamp near a wall gave a wet white patch, and stone looked like plastic. Now the average comes from the table and only the variation from the scan. After adding a scan: measure the average of its green channel, and if it is more than 0.1 off the table, store that offset with the material.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): roughness and metalness on a standard material, roughness map from the green channel, offset as a uniform, and an environment map so shine has something to mirror.
- **Blender**: Principled BSDF Roughness and Metallic; Separate Color on the ARM image (Non-Color), green into a Math Add for the offset.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: GGX microfacet lighting, roughness map plus per-material offset in a constant buffer, prefiltered environment maps or reflection probes, and specular anti-aliasing for distant sparkle.
- **Game engines**: Unreal Roughness pin with reflection captures or Lumen reflections; Unity Lit uses Smoothness, which is 1 minus roughness, so flip the table; Godot StandardMaterial3D roughness with a texture channel picker and ReflectionProbe.

## Check
Move the camera sideways past it: the highlight must slide and break up, not stay one clean shape.
