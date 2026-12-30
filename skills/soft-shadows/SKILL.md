---
name: soft-shadows
description: How to make sun shadows that are sharp where a thing touches the ground and get softer the further the shadow falls, on phones too, in any 3D tool or engine. Use whenever shadows look cut out with scissors, all equally blurred, striped, dotted or detached from what casts them, for every outdoor scene with a sun, and for any new directional light.
---

# Soft directional shadows

*For sun shadows that harden at contact and soften with distance. The numbers came from a real-time engine; tune them to your own scale and renderer.*

The sun is a disc, not a point. A post is sharp at its foot and its top is a blur on the ground. A shadow with the same edge everywhere says "computer" at once.

**In the reference build it is on in every scene without doing anything:** a custom filter hangs on the sun's shadow. More or less of it: one strength per scene, default 1, from 0 to 3.

## How it works
1. **How far is what blocks the sun?** Five looks along the way to the sun: is there something at least 0.35, 1.2, 3.5, 9, 22 m away? The answers together give a distance. The usual way (PCSS) reads raw depth, which a shadow map with a compare function does not allow in the browser.
2. **Blur by that distance:** 2.1 cm for every metre. The bare sun does 0.5 cm; a hazy film sky about this. Never less than one dot of the shadow map, never more than 0.5 m outdoors and 9 cm in a room ("widest"): there the window frame draws the edge, not the wood behind it.
3. **6 looks on a phone, 10 on a computer**, on a spiral that turns for every dot and every picture. The pictures laid over each other smooth it.
4. Nothing found in step 1: one look is enough. Most of a sunny picture is like that, and it halves the price.

## Traps
- Leaves showed a pattern like woven cloth. Among leaves a wide search finds something everywhere, and with a circle that turns from dot to dot only noise is left. They get four fixed looks and nothing else. See leaves.
- **Slanting ground shadows itself** when the blur is wide. Every look has to follow the slope it starts from: how much depth changes per metre sideways, worked out from the surface direction, held at 7. More bias instead makes shadows float.
- The shadow map's second coordinate runs the other way round. Forgetting it moves the shadow against the blur.
- A shadow map covers 68 x 52 m. Beyond that the shade worked out before takes over (sky-and-light).
- Never judge it in low sun on grass. Grass hides it. Use a smooth floor or snow and a pole.

## Biggest problem found, and the fix
**It cost up to half as much again per picture.** The first version always took all 11 looks. With step 4 the whole set of new layers costs 7 to 14% more on a machine without a graphics card. Before that, the biggest problem was the look itself: one blur for everything, 1 dot wide on phones.
**Sand along the ceiling, and sun patches with a grainy rim.** A tree 20 m outside gave a blur of half a metre on a wall behind a window. That reached past the roof, and the sun came in as white specks. Fixed by "widest".
**A bright jagged line where wall and ceiling meet.** Only the far side of a thing throws its shadow, and the underside of a thin ceiling is closer to the top of the wall than the 8 cm of play a shadow needs. Floors and ceilings now throw it with both sides (double-sided shadow casting).
Not solved: a thin branch high up can be missed by the five looks and keeps a sharp edge.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a custom shadow filter on the directional light, blocker search with compare-only lookups, rotated spiral taps and temporal smoothing.
- **Blender**: the Sun light's Angle (about 0.5 degrees for the real sun) gives contact hardening by itself in Cycles; in EEVEE the same Angle with soft shadows or shadow jitter, depending on version.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: PCSS on cascaded shadow maps (native APIs can read raw depth for the blocker search), rotated Poisson PCF, a clamp on the widest blur, and receiver-plane depth bias.
- **Game engines**: Unreal Virtual Shadow Maps with the directional light's Source Angle; Unity HDRP High shadow filtering (PCSS) with Angular Diameter; Godot DirectionalLight3D Angular Distance.

## Check
A lamp post or trunk in the sun: follow its shadow from the foot to the top. Then a sun patch on an indoor wall, and the line under the ceiling above a sunny window. The edge must go from a line to a blur without a step, dots or a light gap at the foot.
