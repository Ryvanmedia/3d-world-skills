---
name: fills-in-as-you-walk
description: How to make a world of any size full of close-up detail around the person or camera moving through it - real trees, ferns, young trees, fallen branches, grass, pebbles - that arrives ahead of them and is put away behind them, so it stays fast even on a phone. Use for every outdoor world in any engine or renderer, and whenever a place looks good near the start but bare, flat or like painted scenery further away.
---

# Fills in as you walk

*Streaming close-up detail in rings around the viewer. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

Nobody can load a whole forest leaf by leaf. Nobody has to: you only see leaves close by. So the detail travels with the person.

**On in every world with trees.** Make it the default, not something to switch on.

## The rings
| Distance | What stands there |
|---|---|
| 0 to 26 m (46 on a computer) | the understory: ferns, young trees, fallen branches; meadow and litter: grass, pebbles, leaves |
| to 105 m (170) | far ferns: ferns of 36 triangles in beds, a quarter of them rust brown, so a slope is never bare from the air |
| 0 to 18 m (36) | the near trees: grown branch by branch, leaf by leaf |
| to about 100 m (230) | the grove: the same trees, their crowns built from pictures of their own branches. See trees-at-a-distance |
| to about 300 m | one picture of each tree that shades itself |
| beyond | hills and mountains |

Every tree in the far ring has a real twin, so the swap does not change the place.

## The rules
1. **Ahead first.** When ranking what to load, count a tree in the direction you walk as 35% closer and one behind you as 35% further. The ones within 9 m always stay.
2. **A little with every picture.** Two trees, one or two squares of ground per frame. A whole grove at once makes you stumble.
3. **As much as the machine has to spare.** An easing budget: 16 real trees at first on a phone, up to 34 while the picture runs smoothly, back to 8 when it drags. The woods give way before the picture gets less sharp.
4. **Same seed, same place.** Seed each square from its position. Walk back and the same fern stands there.
5. **Squares, not things.** Cut the ground in squares of 6 to 11 m and keep the last 160 in a cache.
6. **Films get everything at once**, because an offline render does not have to keep up.

## Put a new thing on the forest floor
In your understory module: write a function that gives one shape (300 triangles or fewer for a phone), make 3 versions, and add one placement rule: how many per square, how much room, how deep it sits, how it turns. A "how much of a wood is it here" value decides where it may grow, so nothing grows on lawns and paths. Cold and snowy scenes leave out ferns.

## Biggest problem found, and the fix
**Black telephone poles stood in the woods.** Between the real trees and the pictures stood a ring of old scanned firs with nearly black trunks and no low branches. They cost 7 to 14 m of the best places and could not be fixed by light. They are gone; the same grown trees now stand from your feet to the horizon. Lesson: one source for near and far. Two kinds of trees next to each other always show.

**The hillside was bare and brown.** Grass, leaves and ferns stopped 170 m from the middle of the world, and from the air ferns ended after 16 m. Now they grow wherever the ground goes, fern beds carry ferns out to 105 m, and the ground material itself takes on the colour of fallen leaves and of grass where those are no longer drawn. Lesson: what stops growing must leave its colour behind.

**From the air the hillside was covered with orange stars.** Ferns were up to 2.4 m across, with fronds as broad as a hand, and one in four was bright rust. Now they are about 0.4 to 1 m times the frond, narrow, more of them, and old ones are straw, not orange. Judge ground plants from the drone as well, next to a door or a person: too large shows there first.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): instanced meshes per ring, rebuilt per ground square from a seeded generator, with a per-frame budget that eases with frame time.
- **Blender**: offline, so render everything at once; to keep scenes light, scatter with Geometry Nodes (Distribute Points on Faces) and drop density by distance to the camera object.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a grid of cells around the camera, a job queue sorted by forward-weighted distance, a few cells built per frame, an LRU cache of cells, GPU instancing.
- **Game engines**: Unreal World Partition streaming plus PCG runtime generation or the Foliage tool with cull distances; Unity terrain details and tree distances, Addressables for streaming; Godot MultiMeshInstance3D per cell with visibility ranges and threaded resource loading.

## Check
Look at a slope from a drone at 15 m too: no bare patch larger than a house.
Stand 40 m from the start, look into the woods, wait two seconds. Then walk 20 m on: nothing may pop up in the middle of the picture. Then compare the speed with the version before.
