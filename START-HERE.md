# Start here: how to build a new world with these skills

For any AI or person starting a scene. Read this page once, then open the skills it names when you reach their step. Nothing here needs knowledge from an earlier conversation.

## What this is
These skills were written while building a browser 3D engine (three.js, WebGPU with WebGL2 for phones) whose goal was a "movie set" a day: someone describes a place (a cabin in snow, an alien jungle, a village under a volcano), you build it as a world to walk through, then play acted scenes in it with film camera angles, and save the clips as references for AI video tools. So light, big shapes and clean camera moves matter more than any single object.

The lessons hold in any tool. Each skill keeps the reference build as one example and adds notes for Blender, custom C++ and game engines.

## What you need
- Your engine or tool, and a way to describe one scene in one place (a JSON file, a .blend, a level). `skills/new-world/scene-spec-template.md` lists what that description should pin down.
- A way to look at pictures from chosen spots without a person clicking around. `skills/check-the-work/tools` has one for three.js web scenes and one for Blender.
- An asset library of your own, or none. Nothing here depends on a particular one.

## First ten minutes
1. Write the scene's one sentence and fill in `scene-spec-template.md` (new-world).
2. Get one picture from eye height out of your tool, automatically (check-the-work).
3. Open the picture and look at it. From here on you change the scene, render, look, and repeat.

## Build a world, step by step
Do them in this order. Each needs the one before. Do not start on small things while a large one is wrong.

| | Do | Done when | Skills |
|---|---|---|---|
| 1 | Write down: hour, weather, three things people will remember, where the camera goes | You can say it in one sentence | new-world |
| 2 | Shape the land | From eye height two ridges stand behind each other, and no mountain fills the sky | terrain-and-erosion, real-mountains, mountain-resort |
| 3 | Sky, hour, exposure, colour balance, haze | A grey copy of the picture still shows near, middle and far | sky-and-light, volumetric-mist, soft-shadows |
| 4 | Ground: scans, grass, stones, plants | No bare patch larger than a room where a camera goes | ground-cover, fills-in-as-you-walk, boulders, surface-textures |
| 5 | Trees and planting | The wood is dark inside and bright on top; no naked trunks; no bare soil in a garden | growing-trees, trees-at-a-distance, leaves-and-wind, palms, hedges-and-planting |
| 6 | Water | It mirrors more than the sky, and has a wet edge | water, swimming-pools, planar-reflection, water-caustics, flow-mapping |
| 7 | Buildings: reuse a finished one, or build a new one from single stones and boards | It stands flat, a door is 2 m high, nobody can walk or fly through it | building-kit, stone-and-timber, seeded-randomness, weathering |
| 7b | A town round it, if there is one | Covered with your thumb, the main subject is not missed: the rest still looks like a place | city-buildings, streets-and-parking, realistic-cars, lawns, stone-paving, storefront-glass, coloured-facade-light, outdoor-furniture, city-distance-and-haze |
| 8 | Rooms, if you can go in | Furnished, lit by its own lamps and fire. Bake the light last: the largest step in realism indoors | modern-interiors, mid-century-modern, tufted-leather, fur-rugs, fabric-leather-wood, baked-light, lamps-and-reflections |
| 9 | Weather and effects | | snow, fire-smoke-effects |
| 10 | Named camera spots, then the scene | Your shot checker finds nothing, and you looked at every shot | movie-shots, film-look, fresnel-rim-light |
| 11 | Speed, checks, publish | Everything under "Before publishing" in check-the-work | speed-and-loading, check-the-work, steady-video, render-on-a-desktop-gpu |
| 12 | Keep what is good | Every new asset is in the library with its licence | asset-library, licensed-models |

The other layers (normal-mapping, roughness, procedural-noise, ambient-occlusion, subsurface-scattering) belong in every material from the start. Open those skills to make a new material or when that layer looks wrong. Vehicles: realistic-cars, boats-and-vehicles. In Blender start from the working tools in blender-kit.

## Ideas that made the difference
1. **Light before detail.** Most of what looked "fake" was missing shade, not missing detail. Before adding anything ask: is it dark where light cannot reach?
2. **One rule for light, near and far.** The same tree is drawn three ways by distance. All three must use the same code for sun and sky, or you see it change.
3. **Everything is grown or built from parts, each from its own random seed.** Leaves, stones, planks. Repetition is what the eye catches first.
4. **Cover and dark wood.** Bark in a crown is dark, and leaves lie across it. Pale bare limbs look like a model.
5. **Air separates.** Hills 200 m apart need air between them, or they become one carpet.
6. **A camera adapts.** It opens in a room and closes toward the sun. If a picture is white or black, ask that first.
7. **Size gives it away.** A fern as large as a table ruins a whole hillside from the air. Compare everything with a door or a person.
8. **What is solid is solid for everyone.** Walking and flying use the same collision bodies.
9. **Look for the cause.** What looked like badly shaped rocks was badly shaped land. Fix the cause in the engine or the skill, never in one scene's file, so every scene gets it.
10. **Fallbacks are what people see.** Many people watch on a phone, upright, often on the lightest quality setting. Look at that one first.

11. **The edge between two things is where it looks real.** Hedge between wall and lawn, kerb between road and grass, wheel stop, mulch ring, cut edge. Add edges before adding objects.
12. **Do not model what everybody knows.** Cars, bicycles, hands: take a licensed model and spend the time on light, material and mix.
13. **Judge at the final size and in motion.** Small stills make good models look bad and hide flicker completely.

## Decide your rules up front
Write your project's taste rules where every helper can see them (a project CLAUDE.md works well), for example:
- How you want reports: worst news first, what is good, then a clear verdict, and what was not tested.
- Whether everything must be your own code, or hosted generators and bought assets are fine.
- Whether people appear in scenes, and how far they may go (faces, touching, holding things).
- The year and style of interiors, so nothing old-fashioned turns up in a modern room.
- "Leave it out rather than put in a bad one." Realism of the whole picture first; no polishing of tiny things.
- What the controls and loading screen look like, and that no control may show in a saved clip.

## Rules for the work
- When you learn something, write it into the skill it belongs to in the same change: problem, cause, fix.
- A test that fails when a skill names something that no longer exists in your code keeps the skills true.
- Never put keys or passwords in code or in a skill.

## Things the reference build had not solved yet
Plan time for these if you need them; the skills say little about them.
- Main towers seen close up. (Streets and the town round them: city-buildings, streets-and-parking.)
- Life under water: light shafts, fish, drifting particles.
- A crater, glowing lava and a tall smoke column.
- Dunes, sea waves, rain.
- Smooth far-to-near changes for tree kinds beyond a few common temperate species.
- Faces, and people who touch each other or hold things convincingly.

## This guide was tried
A "volcano village" was built with nothing but these pages. The first try was ugly, and what went wrong is why the advice changed:
- The volcano stood 1.5 km away and was 2.3 km wide: a grey wall without a top, with the village in its shade. Check how far away a peak has to stand for its size.
- Palms came apart, trunks in one place and leaves in another. Check that every part of a reused piece moves together.
- A village placed by its corner landed 85 m from where it was asked for, on sloping ground. Place by the middle, and give each house a level pad.
- Air that suited nearby hills turned the far mountain white. Tune haze by distance.
- Still weak: the ground between the houses. One scan of sand and some grass is not enough. Plan paths, walls, plants and stones there from the start.
The second round was a place you could recognise, not one worth filming. Plan several more rounds of looking and changing.
