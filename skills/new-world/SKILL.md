---
name: new-world
description: The order in which to build a whole new 3D world or movie set (cabin, alien planet, underwater cave, city, volcano village) so it looks real and loads fast, and which other 3D skill to open at each step, in any 3D tool or engine. Use this first whenever someone asks for a new world, place, set, environment or location, or asks to make a world more realistic, even if they only name the place.
---

# Building a new world

*For planning and building a whole world or set in the right order; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

Before anything else, fill in [scene-spec-template.md](scene-spec-template.md) next to this file. It lists what a world description has to pin down, with example values.

## Start here: nothing is tuned twice
1. Start every new world from a template world that has a valley, a stream, a wood, good light and **all realism layers on**. It can be opened at once.
2. Keep a way to list what an older world has and to copy a finished piece from it into the new one, with the flat ground it needs: a pool, a furnished cabin, or the light, weather, layer strengths, woods and ground.
3. Build a check that names mistakes in the scene file in plain sentences, then lists the realism layers and which skill belongs to each.
4. Keep a help that lists every setting, piece, tree and sky, a working example of each piece, and a search of your asset library.
5. Only say what is different, for example layer strengths "mist": 2, "rim": 1.5. 1 is as tuned, 0 is off. Leave out what should stay as it is.

What is better in one world belongs in the engine or the skill, not in that world's file. Then every world has it, old and new.

## The order of work
Realism comes from many layers on top of each other, not from one trick. Skipping a layer is what makes a world look like a game from 2005. Go in this order, because each layer needs the one before it.

| Step | What | Skill to open |
|---|---|---|
| 1 | Write down the place: time of day, weather, 3 things people will remember, where the camera will go | this one |
| 2 | Ground, valley, river, mountains | terrain-and-erosion, real-mountains |
| 3 | Sky, sun, air | sky-and-light, soft-shadows, volumetric-mist |
| 4 | Buildings and rocks as separate pieces | building-kit, stone-and-timber |
| 5 | Surfaces | surface-textures, normal-mapping, roughness, procedural-noise |
| 6 | Trees and plants | growing-trees, leaves-and-wind, ground-cover |
| 7 | Water, fire, smoke | water, planar-reflection, water-caustics, flow-mapping, fire-smoke-effects |
| 8 | Rooms | modern-interiors, fabric-leather-wood |
| 9 | Age and weather | weathering, snow |
| 10 | Shade where things meet, bounced light, lamps | ambient-occlusion, baked-light, lamps-and-reflections |
| 11 | Skin, wax, snow, marble | subsurface-scattering |
| 12 | Camera look | film-look |
| 13 | Shots | movie-shots, fresnel-rim-light |
| 14 | Speed, then checks | speed-and-loading, check-the-work |

## How a world is stored
- Keep a world in one file, written from the template to start. Positions are centimetres, but everything about the land is metres.
- Separate sections: the land (ground shape), woods, structures (buildings), scattered rocks and logs, named spots a shot can refer to, and the walk start where a visitor stands.
- Grass is a share: 0.9 is a full meadow. It is not a number of blades.
- After changing the land, re-run the terrain build: it raises the mountains and refreshes the list of worlds.
- After using a library model or surface for the first time, make its packed and light copies (speed-and-loading), or phones download the big files.

## Rules to set up front
Decide your project's rules before the first world, write them down, and keep them. Two are realism lessons worth keeping in any project:
- Nothing that looks fake. Leave an object out rather than put in a bad one.
- Spend effort on what a camera sees first: big shapes, light, then close detail. Do not polish one screw while the sky is flat.
Others are choices, for example whether people appear only when a scene asks for them, and whether worlds come from your own code only or may load outside assets and generators.

## When the place is not a forest
The layers stay the same; only the ingredients change. State plainly which ones are new work.
- **Underwater cave:** no sky; thick blue-green air from the haze. A moving net of light (caustics) can be laid over rocks and sand. Light shafts, fish and drifting particles were not built in the reference engine; plan them as new work.
- **City:** a house builder is not a tower builder. Use fake rooms behind windows (interior mapping) and add a tower builder.
- **Alien planet:** new plant species, a painted procedural sky, new ground colours. The shapes of land work as they are.
- **Tropical:** palms and banana plants scattered from your library near anything. Keep each one's parts together as one object (see the volcano village below).
- **Volcano:** one raised peak of 9 or more sides, at least as far away as your check asks; a crater, lava and a tall smoke column are new work.

## Done means
Pictures from at least 6 spots, near and far, looked at by you, plus the checks in check-the-work.

## Biggest problem found, and the fix
**The snowy cabin world had an empty house.** From outside it was finished, inside were bare walls and a flat even light. A building you can enter is not done until it is furnished, has a fire or lamps that light it, and has its own baked light volume (see baked-light). Go through the door before calling a world finished.

**A brand-new world did not even open.** The steps above were tried on an empty valley with a borrowed pool and cabin. Five things were wrong that no finished world had shown: no shots meant no page, a wrong number for grass froze it, the ground covered the pool, grass grew in the water, and the sun stood behind the trees. All five were fixed for every world. So after any change to the engine, make a throwaway world from the template, copy a pool and a cabin into it, look, and delete it.

**A second kind of world showed what the first two had hidden.** A volcano village, palms and sand instead of a northern wood, was built from these pages alone. Palms came apart, the borrowed village landed 85 m off, and the mountain was a wall. A tool that was only tried on one kind of place is not finished. When you test, choose a place as unlike the others as you can.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): one JSON scene file per world loaded at run time; each realism layer is a pass or material feature with a strength uniform.
- **Blender**: one .blend per world with a collection per section; World shader with Sky Texture or an HDRI; Geometry Nodes scatter for woods and rocks; exposure and look in Color Management; named Empties for spots and cameras.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a scene file loader (JSON or TOML), a validator that prints plain sentences, and a strength value per render pass so each layer can be turned up, down or off.
- **Game engines**: Unreal levels with Landscape, PCG, Sky Atmosphere, Exponential Height Fog and a Post Process Volume; Unity scenes with Terrain, HDRP Volumes and Cinemachine; Godot scenes with WorldEnvironment (sky, fog, tonemap), FogVolume and Marker3D nodes for spots.
