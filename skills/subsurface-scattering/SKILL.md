---
name: subsurface-scattering
description: How to make light go into and through things - leaves, skin, ears, candle wax, snow, marble, petals, jellyfish, milk glass - with a tested fast soft-light material, in any 3D tool or engine. Use whenever skin looks like plastic or rubber, leaves look like paper, wax or snow looks like painted plaster, or for any character, creature, candle, plant, ice, fruit or underwater life.
---

# Light that goes through things

*For skin, wax, leaves, snow and other materials that let light in. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Skin, wax, leaves and snow let light in and send it out somewhere else. Two things show it: the edge of the shadow is soft and coloured, and thin parts glow when the light is behind them.

## What the reference build has, honestly
- **Leaves: everywhere.** One shared leaf material lets light through.
- **Snow on the ground: in a snowy test scene.** The land there uses the soft material of kind "snow", with a mask that limits it to where snow lies.
- **Skin, wax, marble: one soft material.** Tested on spheres only, front and back lit. The library people did not use it yet, and had no faces.
- It is a fast imitation. It does not follow light through the inside of a shape. An offline path tracer has to model it separately.

## Leaves
One step turns a scanned plant into one that lets light through. Settings in use: "through" 0.6 for broad leaves, 0.32 for needles, 0.3 for library plants, 0.5 for grass. Light coming through is tinted yellow-green (1.05, 1.1, 0.55). The glow is strongest looking straight at the light through the leaf (power 4), with a small constant part of 0.12 so a crown never goes black.

A leaf right in front of you lets light through between its veins and in a deeper colour: see leaves.

## Everything else
0. One strength per scene: "glow" 1, from 0 to 2.
1. Make the soft material with a kind (skin, wax, snow, marble), a colour map and a normal map. Keep the numbers per kind in one table.
2. "creep" is how far red, green and blue go past the shadow's edge. For skin red goes furthest (0.30, 0.17, 0.13). That thin red rim is what reads as alive.
3. Set a thickness value (0 thick, 1 thin) from a painted or baked map, so that ears, nostrils and fingers glow and the skull does not.
4. Skin also needs: roughness 0.35 on nose and forehead, 0.55 on cheeks, and pores in the normal map. Without them soft light alone looks like wax.

## Traps
- Too much is worse than none. The first try had skin creep of 0.42 and gave a bright red ring. Keep the largest and smallest creep within 0.2 of each other.
- Spreading light makes a thing brighter overall. The sum here is divided by (1 + creep) squared to keep it honest. Keep that.
- Sun shadows are soft (soft-shadows); hard-edged lamp shadows break the effect.

## Biggest problem found, and the fix
**It existed only on test spheres.** Then the snow of a snowy scene started using it, so the shaded side of a drift keeps a cold glow and does not drop to grey. Honest size of the gain: small at dusk, clear in low sun. Mixed surfaces need the snow mask, or the soil between the snow turns soft as well.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a node material with per-channel wrap lighting (creep), energy divided back down, and a back-light term from a thickness value.
- **Blender**: Principled BSDF Subsurface Weight, Radius (per RGB, red largest for skin) and Scale, in Cycles and EEVEE; Translucent BSDF mixed in for leaves.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: per-channel wrap diffuse or a pre-integrated skin lookup, optional screen-space subsurface blur, and transmission from a thickness map; keep the energy normalised.
- **Game engines**: Unreal Subsurface Profile and Two Sided Foliage shading models; Unity HDRP Diffusion Profiles with Subsurface Scattering and Translucent materials; Godot StandardMaterial3D Subsurface Scattering with Transmittance and Back Lighting.

## Check
Light it from behind and from the side. From behind, thin parts glow. From the side, the shadow edge has a warm, narrow band. From the front it should look almost the same as before.
