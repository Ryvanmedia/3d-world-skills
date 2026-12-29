---
name: coloured-facade-light
description: How to light a facade, podium, bridge or wall with coloured LED so it reads as light and not as paint, stays subtle, and does not flicker or slide when the camera moves. Works in any 3D tool. Use for LED washes, uplights, signs, hotel and club fronts, fountains, and whenever coloured light looks like painted walls or glitches in a video.
---

# Coloured facade light

*For any wall washed with coloured light, seen by day from a moving camera.*

## Light, not paint
1. **Keep the wall its own colour,** pale and neutral. All colour comes from the light.
2. **The light has a source and falls off.** Brightest at the lamps along the foot, 60% halfway up, a hint under the ledge above. A flat even colour is paint.
3. **Stripes of light and shade.** On ribs or folds the side toward the lamp is coloured and the far side stays wall. That contrast is the proof that it is light.
4. **By day it is weak.** Start at a third of what looks good at night. In full sun it nearly disappears; in the building's own shade it shows.
5. **It touches things nearby:** a trace on the pavement, a plant, the underside of the ledge.
6. **Lamps every 1 to 1.5 m,** hidden by a kerb or ledge, 40 W for each metre as area lights in an offline render as a first try.

## Steady in motion: bake it
Many small lamps and a shiny ribbed wall are the worst case for a moving camera: each rib mirrors each lamp, and the highlights race along the wall.
1. Make the wall mesh fine enough, about 0.7 m between points along it and one or more points for each side of a rib.
2. Work out the light at each point once: for each lamp, power × cosine at the wall × cosine at the lamp ÷ distance², blocked by the neighbouring rib.
3. Store it as a colour on the points. Feed it to the material as emission, multiplied by the wall's own colour.
4. Turn the lamps off, or remove them. Make the wall matte: metallic 0, roughness 0.5 or more.
5. Turn the emission strength down until it is light again. Ours ended at 0.37.

## Traps
- Strong baked light looks like paint too. Compare with the unlit side of the same rib.
- Saturated pink, blue and red clip in one channel and lose all shape. Mix in 20% white.
- A bloom effect over it turns the wall into fog.

## Biggest problem found, and the fix
**The wall flickered in the video while every still looked fine.** The ribs were metallic and mirrored dozens of lamps, so highlights jumped between ribs with each frame. More samples did not help, because it was not noise. Baking the light into the wall and making the wall matte brought the change per frame from 6.1 to 2.3 (steady-video).

## Adapting to your tool
- **three.js / WebGL / WebGPU**: a vertex colour or small lightmap as emissive, no real lamps.
- **Blender** (the reference build): compute per vertex in numpy, write a colour attribute, use it as Emission Color.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: bake at load on the CPU, one extra vertex colour.
- **Game engines**: static baked lights with lightmaps; emissive only for the lamp lenses.

## Check
Show a still to someone and ask what colour the wall is. If they name the colour of the light, it is still paint. Then play three seconds of video and look only at the ribs.
