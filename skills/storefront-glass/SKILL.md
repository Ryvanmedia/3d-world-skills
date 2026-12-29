---
name: storefront-glass
description: How to make ground-floor windows, shopfronts, lobbies and glass walls that look real by day - thin clear panes, slight bends, frames, and a lit room behind - in any 3D tool. Use for shops, hotels, lobbies, restaurants, showrooms and glass towers at street level, and whenever windows look gold, black, painted on or like mirrors.
---

# Storefront glass

*Street-level glass seen from 3 to 80 m in daylight.*

A real shop window shows three things at once: the room, the street in the pane, and the frame. If one is missing it looks painted.

## Steps
1. **Panes as separate thin sheets,** 1.5 to 1.8 m wide, with a horizontal bar near 3.9 m if the floor is taller. No thick glass blocks.
2. **Clear glass, not tinted:** let 60 to 64% through with a trace of green. Mirror by angle with an IOR of about 1.95 (two surfaces and a coating), so about 10% straight on and much more along the street.
3. **Every pane sits a hair out of line:** tilt up to 2 mm at the edges and a bow of 1 to 3 mm. Reflections then break from pane to pane, which is the strongest sign of real glass.
4. **Frames** 5.5 cm wide and 13 to 15 cm deep in dark bronze, black or aluminium. A sill of 14 cm, a head of 10.
5. **A real room behind,** at least 6 m deep: floor, back wall, ceiling with small lights, a few groups of furniture, plants. Simple shapes are enough.
6. **Light the room for daytime.** It must be darker than the street, about a third of what looks right at night. Warm, and hidden from reflections.
7. **Shadow rays pass** through at 70%, so sun falls on the lobby floor.
8. **Doors** with handles, a mat, a sign at eye height if you own the name.

`blender-kit/tools/materials.py` has `shop_glass`.

## Traps
- An image of a lit window on a flat wall is right for one hour of the night, and gold plastic at noon.
- Room lights as strong as the sun turn the glass into a lamp.
- The room is your invention unless you have its plans. Say so.

## Biggest problem found, and the fix
**The ground floor had gold windows.** An emissive texture stood in for a lobby. In daylight it glowed. Replacing it with clear panes was not enough, because behind them was nothing, and they turned black. Glass, room and room light have to be built together.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: transparent MeshPhysicalMaterial or interior mapping, environment reflection with a normal nudge per pane.
- **Blender** (the reference build): Transparent mixed with Glossy by Fresnel, pane bend in the mesh.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: interior mapping far off, real room near, reflection probe per street.
- **Game engines**: Unreal interior cubemaps, Unity interior mapping shaders, Godot parallax interior shader.

## Check
Walk past at 3 m. The street should slide over the glass, and the room should move behind it at another speed.
