---
name: weathering
description: How to make things look used and aged - rain runs, silvered wood, moss, dust, damp, wear, stains, frost - placed by real causes instead of random dirt, in any 3D tool or engine. Use whenever something looks brand new, clean, plastic or computer-made, for old buildings, ruins, outdoor furniture, vehicles and any object that has been outside or used by people.
---

# Weathering

*For ageing surfaces by the causes that age them. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Dirt has a cause: water runs down, dust lies on top, sun bleaches, damp grows moss, hands polish. Put it where the cause is. Random dirt just looks dirty.

## What the reference build has
- **Outdoors, one weathering function** (automatic on outdoor surfaces):
  - Wood turns silver where it sees the sky: up to 62%, in patches 3 to 4 m wide.
  - Moss on stone where little sky is seen and it lies flat: up to 60%. On upright faces next to none.
  - Rain runs down walls: narrow across (0.9 m), long down (11 m), up to 32% darker.
- **Up close, a wear layer** (automatic on library models): fine scratches, uneven gloss, grey dust on top faces (12%).
- **Concrete:** panel joints, tie holes, runs and a damp foot.
- **Snow and frost:** see the snow skill.

It uses the baked sky light (how much sky each point sees) to know what is sheltered. Without baked light in a scene, moss and silver stay off.

## Add a new kind of wear
1. Name the cause and where it acts: height above the ground, faces up or down, edges, sheltered or open, near water, where hands go.
2. Turn that into a value from 0 to 1 and break its edge with noise. Never a clean line.
3. Change colour, roughness **and** relief together. Rust is brown, rough and raised. Colour alone looks like paint.
4. Keep it under 60%. The original should still show.

Useful ones not built yet: rust running down from bolts, peeling paint (cells, two heights), sand blown against one side, soot above fires, algae at a waterline.

## Strengths by age
New house: 0.2. Ten years: 0.5. A hundred years: 1, plus missing and crooked pieces. For age, geometry matters more than colour: lean, sag, gaps.

## Traps
- Everything equally dirty looks like a filter. Leave some things clean.
- Dust on walls: only on faces that look up.
- Stains that ignore gravity.

## Biggest problem found, and the fix
**Green camouflage on the window surrounds.** Moss was allowed at a quarter of its strength on upright faces, and a deep window frame sees little sky, so it grew there in blotches. Damp settles on what faces up; upright faces get 5% now.
Not solved: a new scene has no baked sky yet, so the logs of a snowy cabin show no age at all beyond snow and frost.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a shared node-material function reads the baked sky-visibility map, world normal and height, masked by shared noise.
- **Blender**: Normal Z from the Geometry node for up-facing, Ambient Occlusion node or a baked map for shelter, Pointiness (Cycles) for edges, Position Z for height; drive Base Color, Roughness and Bump from the same mask.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a weathering step in the surface shader fed by baked sky visibility, world normal, height and a curvature map, or masks baked offline.
- **Game engines**: Unreal WorldAlignedBlend for up-facing moss and dust plus vertex paint; Unity normal-based masks in Shader Graph and Decal Projectors; Godot Decal nodes and vertex colour masks.

## Check
Ask of each stain: what made it? If there is no answer, remove it.
