---
name: planar-reflection
description: How to make a flat surface show a true mirror image of the world - lakes, pools, canals, wet streets, polished marble floors, ice, mirrors, black glass - with ripples, at a price a phone can pay, in any 3D tool or engine. Use whenever something flat should reflect what stands around it, when a reflection only shows sky, slides, doubles, is too bright or misses things, and together with water for every body of water.
---

# Planar reflection

*For flat surfaces that must mirror the real scene around them. The numbers came from a real-time engine; tune them to your own scale and renderer.*

A flat mirror needs the world drawn a second time from under the floor. It is the only way to see the house, the trees and the underside of a bridge in the right place. A sky picture shows only sky, and reflections worked out from the screen lose everything that is not on the screen.

**On for all water in every world** in the reference build, with a per-scene mirror strength from 0 to 1.2 (1 is normal).

## Steps for a new flat mirror
1. One flat mesh, facing up. Slopes and waves in the shape do not work, only in the shading.
2. Choose how sharp the mirrored picture is, as a share of screen size: 0.5 on computers, 0.36 for a lake on phones, 0.3 for a pool.
3. Tell the mirror which mesh it belongs to, and let it share the main picture's materials and setup, or every surface compiles a second time.
4. Mix by angle: 2% looking down, nearly everything looking along it, with the fifth power (Fresnel). Polished marble 4%, mirror glass 90% from everywhere.
5. Darken what lies under the mirror by the same share. Otherwise the surface gives more light than it gets.
6. Bend it with the ripples: 0.012 sideways, 0.045 up and down. Real reflections stretch downward. Calm that with distance.
7. **Air counts too.** Run the mirrored line of sight through the same mist (volumetric-mist).

## Price
The whole world again. So: half size or less, every other picture on phones, every eighth for a pool more than 22 m away (40 on computers), rooms and grass left out (put them on a layer the mirror skips). One mirror must never draw another.

## Traps
- Give the mirror no sky light of its own. The sky is in the mirror already.
- Keep reflections worked out from the screen off it, or everything shows twice.
- The far shore must not be cut off by the edge of the world.

## Biggest problem found, and the fix
**The mirror knew nothing of the mist.** The far shore stood in white air while its reflection was clear to the last leaf. Now the mirrored line of sight goes through the same mist: the flatter it runs, the longer it stays in it. Look for the same mistake with everything that is laid over the finished picture: a mirror never sees it by itself.
Not solved: near things mirrored at a very flat angle get slightly too much mist, because the mirror does not know how far away they are.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a second camera mirrored under the plane renders to a render target with a clip plane; the water material reads it with ripple-offset screen coordinates.
- **Blender**: Cycles reflects for real; EEVEE needs a Reflection Plane light probe (Planar probe in EEVEE Next) placed on the surface, plus low Roughness in the Principled BSDF.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: reflect the view matrix about the plane, use an oblique near clip plane, render at reduced size to an offscreen target, sample it with projective coordinates plus a normal-map offset.
- **Game engines**: Unreal Planar Reflection actor (needs the project setting for global clip plane) or Lumen reflections; Unity HDRP Planar Reflection Probe; Godot has no planar probe built in, so use a mirrored Camera3D into a SubViewport.

## Check
Stand 1.6 m above the water and look along it. Whatever stands at the edge must touch its own reflection, upside down, no gap. Then look straight down: almost no reflection left.
