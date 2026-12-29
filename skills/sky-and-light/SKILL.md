---
name: sky-and-light
description: How to set sun, sky, haze and exposure for any time of day or mood - golden hour, noon, dusk, night, overcast, alien skies - so the light tells the story, in any 3D tool or engine. Use whenever choosing a time of day, when a scene looks flat, washed out, too dark or without mood, for fog and depth, or when the sun, shadows and sky do not match.
---

# Sky, sun and air

*For setting the sun, sky, air and exposure of a scene. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Light decides more than detail does. A simple world in good light beats a detailed one at noon.

## Pick the hour first
- **Low sun, 10 to 20 degrees:** long shadows, warm light and blue shade. The safest choice for a beautiful picture.
- **Dusk with lamps on:** lamps and sky equally bright. Best for houses.
- **Overcast:** soft, good for faces and AI video references, but needs strong colours.
- **Afternoon, about 30 degrees:** for a clearing in a wood. A lower sun never gets over the trees and the picture stays grey. Pick a photographed sky whose sun sits at that height; it is a good default for a new scene.
- **Noon:** avoid.
- Light from the side or behind the subject, not from behind the camera.

Keep a small set of named light presets for shots: morning, noon, day, sunset, dusk, night and overcast.

## How it works
- **A photographed sky.** The sun is cut out of the picture and handed back as a real light with the same strength, so shadows match. How soft they are: soft-shadows. The whole sky is turned until the sun sits where it should.
- **A sky from code** for any hour, with clouds that bunch up at the horizon. Change its zenith, horizon and glow colours for another planet.
- **A sun angle per hour:** one small function that turns a time of day into a sun direction.
- One 4096 shadow picture over 68 × 52 m that follows you. It is only drawn again when something moves.

## Air (haze)
Without air there is no distance. Thicker near the ground, the colour of the horizon, and brighter toward the sun. Density 0.0009 on a clear evening (0.00055 left hills looking like a flat carpet); a "haze" weather setting per scene makes it thicker. Each further metre adds a little less, or a mountain at 2 km becomes a white shape. Mist that lies in banks over water and between trees is its own layer: volumetric-mist.

## Exposure
- Toward an open sun the lens closes to 0.4 of its width (a "squint" factor). Before that, looking toward the sun over a lake gave a white page.
- Inside and outside get different exposure and colour balance; the camera changes over slowly, as an eye does.
- Per scene, keep three settings: exposure (a snowy cabin scene used 0.56), balance for red, green and blue (0.93, 1, 1.12 is cold), and how much lit windows stand out at dusk (4.5 worked).
- Keep detail in the brightest and the darkest part. If you must choose, let the dark go.

## Mountains
Mountains take the sun away from a valley early. Work out, per spot, when the ridges hide the sun, and darken it from then on.

## Traps
- Sun and photo from different sides. Always let the photo set the sun.
- Blue shade everywhere indoors: rooms must not be lit by the open sky (baked-light).
- Haze over the sky itself makes a grey band at the horizon. The haze colour must come from the sky.

## Biggest problem found, and the fix
**The woods beside a sunny lake were a black hole.** Two causes: too much contrast at the end (film-look), and contact darkening laid over light that was already missing (ambient-occlusion). Both are fixed; trunks and ground in the shade can be read now. Look there first in every new world: the darkest place that still matters for a shot must show what it is.
**Distant hills looked like a flat carpet.** Every tree got the same light from the sky, however deep it stood. Three things gave them shape: less sky light below the tops of the neighbours (trees-at-a-distance), more air, and stands of trees that differ in tone.
**The view into the sun was a white page.** Nobody had taken a picture that way. Always take one straight toward the sun, at eye height, over water.
Not solved: far woods get no light from below, so under dense trees it is still a little darker than in nature.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): an HDR sky texture as environment plus one DirectionalLight placed at the sun found in it; height fog in the shader; exposure on the tone mapper.
- **Blender**: World with an HDRI (Environment Texture) or the Sky Texture node (Nishita) and a Sun lamp aimed to match; Volume Scatter in the World or a cube for haze; Film > Exposure and the Filmic/AgX view transform.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: cubemap or analytic sky shader, cascaded shadow maps, a height-fog term in the lighting pass, auto exposure from a luminance histogram or downsampled average.
- **Game engines**: Unreal Sky Atmosphere, Directional Light, Exponential Height Fog and Post Process exposure; Unity HDRP Physically Based Sky, Fog and Exposure volumes; Godot WorldEnvironment with PhysicalSkyMaterial, fog and auto exposure.

## Check
Look at the picture in grey. If you cannot tell near, middle and far apart, fix light and air before adding detail.
