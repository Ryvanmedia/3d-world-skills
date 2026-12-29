---
name: city-buildings
description: How to build a believable real neighbourhood from open map data - right footprints and heights, recessed windows, balconies, roofs with equipment, houses with hip roofs, shopfronts - without modelling each building by hand. Works in any 3D tool. Use when a project needs its real surroundings, a skyline or street context, and when neighbouring buildings look like grey blocks.
---

# City buildings

*The surroundings of a main subject, seen from the street and the air. Numbers from an offline scene with 8,600 buildings, 440 of them detailed.*

## Steps
1. **Real footprints and heights.** OpenStreetMap gives outlines, often heights or number of floors. Where only floors are known: 3.2 m a floor for housing, 3.7 m for offices, 4.4 to 5.2 m for the ground floor. Keep its credit line: "© OpenStreetMap contributors".
2. **Detail by distance.** Within about 380 m: real recessed windows. To 750 m: windows and roofs as geometry, simpler. To 3 km: plain blocks with a facade material. Beyond: city-distance-and-haze.
3. **Give each building a kind** from its height, area and map tags: house, small flat-roof shop, apartment block, tower, glass tower, car park, church. Each kind has its own rule set.
4. **Walls.** Bays 3 to 4.2 m wide. Windows set back 9 cm on houses and 16 cm on larger buildings, with a frame, sill and glass. A blind in some, at different heights. The set-back is what makes the facade: it puts a real shadow in every window.
5. **Balconies** on housing over 12 m, in columns, on 20 to 55% of the bays (more on expensive housing), 1.2 to 1.8 m deep, rail 1.05 m, glass or metal by building.
6. **Houses** under 8.5 m high and 450 m²: hip roof at 20 to 27 degrees, 45 cm eaves, tiles or shingle.
7. **Flat roofs are what a drone sees most.** Parapet 0.4 to 1 m with a pale cap, membrane seams, stains where water stands, walk pads, one unit of equipment for every 350 m² or so: air conditioners, ducts, hatches, vents, skylights.
8. **Ground floor different from the rest:** taller, shopfronts, awnings, doors (storefront-glass).
9. **Plants along the foot of the walls** (hedges-and-planting). Nothing ties a building to the ground better.
10. **Colour.** Take stucco, brick and trim from photographs of the town. Neighbours differ by a few percent only. Pure white burns out in sun: stay under 0.75.

## Traps
- **Map data is old.** It can still show a building that was torn down, or one that stands where your subject will be. Keep a list of areas where nothing may be built, and test every footprint against it.
- Invented fronts are not the real fronts. Say so when the picture is shown: the neighbours are generic.
- Do not copy map tiles, street photographs or 3D city data from map services into the model. Look at them, do not export them.
- Grime at full strength makes a rich town look poor. 4% is enough.

## Biggest problem found, and the fix
**The city was correct and looked like blocks.** Every height and outline was right, checked twice against the map. What was missing was depth: windows were drawn on, roofs were bare, the walls met the lawn in a clean line. Recessed windows, rooftop equipment and a hedge at the foot changed it. Correct data is not detail.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: a facade shader with interior mapping for windows, instanced rooftop units, merged geometry per block.
- **Blender** (the reference build): a Python module that writes one merged mesh per kind; instanced equipment kit of 12 pieces.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: generate facades on load from outline plus rule set; window depth by parallax beyond 100 m.
- **Game engines**: Unreal PCG or Houdini building generators, Unity ProBuilder or CityGen tools, with impostors far off.

## Check
A picture from the street, one from 60 m up, one from 150 m. Cover the main subject with your thumb: does the rest still look like a town?
