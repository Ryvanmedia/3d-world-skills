---
name: volumetric-mist
description: How to make mist and fog with real depth - banks over a lake at dawn, ground fog in a forest, haze in a valley, light that shows between trees, spooky or dreamy air, underwater murk - in one cheap step that also runs on phones, in any 3D tool or engine. Use whenever a scene needs mood or depth, for morning, winter, swamp, harbour, battlefield or alien worlds, and when fog looks like a flat grey veil.
---

# Volumetric mist

*For low mist with banks, gaps and light shafts. The numbers came from a real-time engine; tune them to your own scale and renderer.*

A veil makes everything pale by distance. Mist is different: it lies low, has thick and thin places, drifts, glows toward the sun and stays dark in the shade. For that you have to look along the line of sight step by step.

**On in every world:** one full-screen mist pass, laid over the finished picture after lighting. The even haze over long distances is another layer (sky-and-light); both together give depth.

## Settings per scene
- Mist amount: 0 off, 0.5 a hint, 1 a clear morning, 1.8 a good default, 2 thick, 4 you see 30 m.
- Mist height: 1.6 m. 2.6 in a snowy forest. It lies on the water level of the scene; without water, on height 0.

## How it works
1. From every dot, a line from the camera to what is seen there, but only the part below 3.4 times the height and nearer than 220 m.
2. 4 steps on phones, 9 on computers, each from a slightly different place per dot and picture.
3. Thickness: 0.0062 per metre, times drifting banks from two noise pictures (74 and 19 m wide), times how far up it is.
4. Light: from the sky (mostly the colour overhead, not the horizon) and the sun, up to 10 times brighter looking toward it. Is there sun at that spot? Close by the sharp shadow map says so, further off the shade worked out before (baked-light). That is where the shafts between trees come from.
5. None inside a building (a box round the rooms) or where hardly any sky is seen, and none in the first metre in front of the lens.

## Traps
- **Dots.** Two causes, both fixed at the source: height is worked out exactly over each step instead of at one point, and the further the step reaches, the blurrier the noise it reads.
- **Everything white when filming into the sun.** The glow toward the sun was three times too strong. Test with the sun in the picture.
- **Black woods.** In deep shade the mist took light away and gave none back, so trees turned into cut-outs. Mist in shade is dimmer, never dark: at least 38% stays.
- **Red mist at dusk.** Coloured by the horizon alone it turns brown and pink. In the shade it is lit from above.
- Only work out light where there is mist. That saved most of the price.
- Mirrors do not see it by themselves: run the mirrored line of sight through the same mist (planar-reflection).

## Biggest problem found, and the fix
**Seen from far it was a carpet of dots, seen toward the sun a white wall.** See the first two traps. Order of work that helped: first the shape without sun, then the sun, then the dots, each on its own picture.
Not solved: it does not flow round things or follow the ground uphill. It is one flat layer.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a post pass that reads depth and the shadow map and ray-marches 4 to 9 jittered steps per pixel.
- **Blender**: a Principled Volume or Volume Scatter on a flat box at mist height, density driven by Noise Texture; EEVEE volumetrics or Cycles for the shafts.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a ray-marching fragment or compute pass at half resolution with blue-noise jitter and temporal smoothing, reading depth and the cascaded shadow maps.
- **Game engines**: Unreal Volumetric Fog with Exponential Height Fog or a Local Fog Volume; Unity HDRP Volumetric Fog and Local Volumetric Fog; Godot volumetric fog with FogVolume nodes.

## Check
Four pictures: across the water, toward the sun, in the forest, inside a room. Banks must have gaps. The far shore paler at its foot than at its top. The room perfectly clear.
