---
name: speed-and-loading
description: How to keep a detailed 3D world fast and loading in seconds on phones and weak hardware - what to load first, lighter copies, shared shaders, drawing less far away, memory limits - in any 3D tool or engine. Use before adding many objects or large textures, whenever loading is slow, the first steps freeze, the phone crashes or gets hot, the picture stutters, or something pops in late.
---

# Speed and loading

*For keeping a real-time world fast and quick to open; the numbers came from a browser engine and should be tuned to your own scale and renderer.*

Targets: buttons in 0.3 s, a world you can walk in within 3 s on a phone, no freeze over 0.2 s, 60 pictures a second on a computer and 30 on a phone.

## Loading
1. The page or app shows its buttons at once. Never wait for the world.
2. First the ground, the walls and a small plain picture, so walking starts. Then the rest, nearest first.
3. Surfaces begin as plain colours and get their scans later.
4. Heavy steps are cut into pieces with a pause between (yield to the frame), so taps keep working.
5. Draw things once out of sight before they are needed (a warm-up pass), so their shaders are compiled before you see them.
6. Models and scans used in worlds have packed copies, and smaller ones for phones. Make them after using anything new, and have a test fail if you forget.
7. Do not show names of what is loading. A small percentage at most.

## Shaders
Each different shader costs up to a second on a phone. So: numbers as uniforms, one material per kind (a material library hands out shared ones), no lights added later.

Numbers that are the same for everything in a picture (wind, sun, fog, time) go through one shared uniform block: they are sent once instead of once per object. That took 900 uploads per picture down to 90.

Fly 40 m through every new wood and count the shaders built on the way: it must be none. The warm-up should show one tree of every kind and what grows around it. Without it the first oak you flew past held up the picture for up to 0.3 s.

## Drawing
- Merge pieces of the same material (see building-kit). Repeat with instancing: grass, leaves, stones.
- Lighter shapes far away, chosen so that the loss is smaller than one dot on screen.
- Trees far off are pictures (impostors), one draw per kind.
- Leave out parts smaller than a dot and a half: door knobs across the lake. Never in films.
- Questions like "how far is the nearest path" get a search limit, so they stop looking early. The ground asks them thousands of times.
- **Leave out what stands behind the walls of a house.** From outside you see a room only through its windows, and the next room only through the door between. Give the engine the rooms, walls and openings, and let it work that out. Never indoors, on the doorstep or in films.
- The sun looks in by the same windows: furniture it cannot reach throws no shadow, so it stays out of the shadow picture too.
- Shadows are drawn only when something moved.
- Lower the inner picture size when a device is slow (dynamic resolution); smoothing hides it.
- A drone camera sees far: small things thin out with height.

## How much is drawn
Measured in a lakeside house test scene in the light mode, on a 960 × 540 screen, everything counted (mirror and depth included):

| View | Triangles per picture | Draw calls |
|---|---|---|
| House from the bridge | 2.4 to 4.2 million | 1,000 to 1,500 |
| Study | 1.8 to 3.3 million | 490 to 820 |
| Living room | 2.5 to 4.2 million | 670 to 990 |

The lower number is a picture without the lake's mirror. This is already a lot for a phone. A new world should stay **below** these. Draw calls are the first thing to bring down: merge or repeat pieces. Pictures (scans) are limited to 512 on phones, 1024 in the light mode and 4096 on strong computers.

A renderer's own counters can reset in the middle of a picture (three.js `renderer.info` does) and may say 0. Count over the whole frame, mirror and shadow passes included; the picture tool in check-the-work should do that.

## Traps
- A test machine without a graphics card says nothing about a real phone with its times; count triangles and draw calls instead.
- A phone crashes from memory, not from speed. Many 4096 pictures are the usual cause.
- Do not build and run browsers at the same time on 16 GB.

## Biggest problem found, and the fix
**A small pool cost as much as the lake.** Its mirror draws the whole world a second time, also when it is a strip on the horizon. Beyond 40 m (22 on phones) it is now drawn again only every eighth picture, and the lake does not mirror the pool at all. Measured with a frame counter in the light mode: 3.0 million triangles and 348 draw calls standing at the pool, against 4.3 million and 1,654 for the house from the lake.
**Seen from the lawn, the kitchen and every bedroom were drawn behind solid walls.** Leaving them out took a fifth off the draw calls and an eighth off the triangles, and drawing the shadows takes 14 to 18% less time. Counting windows alone brought almost nothing, because the front is mostly glass; the inner walls made the difference.
**The first version hid 306 things for good**, window glass among them: a test gave "nothing" where "no" was needed. The before and after pictures were the same, because both had the fault. Compare with the published version, not only with your own switch turned off, and count what is hidden without anyone knowing why.
Not solved: the house view is still the heaviest of all.
**Every leaf paid for snow in a world without any.** Four looks into a picture and then times nothing: a wood is the last place to waste work. Skip the whole step when its switch is off (a branch on a uniform). The switch must be the same for the whole draw. With that, and by never looking up the same picture twice in one material, the leaves got real shade on them and the woods still draw as fast as before.
**A timing said 19% slower, then 4%, then 20% for the same build.** Two runs one after the other compare the mood of the machine. Open both versions side by side, take one picture of each in turns, and compare the middle and the fastest of twelve.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): progressive loading, shared materials and uniforms, InstancedMesh, LOD objects and billboard impostors; `renderer.compile` or an off-screen draw for warm-up.
- **Blender**: for real-time preview use instancing (collection instances, Geometry Nodes Realize off), Decimate for far copies, Simplify in render settings; for exports, glTF with Draco or Meshopt compression and smaller textures.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: streaming by distance, a pipeline cache (or pre-built PSOs) to avoid shader stalls, uniform/constant buffers per frame, GPU instancing, mesh LODs, texture mip and size limits per device.
- **Game engines**: Unreal World Partition, Nanite, HLODs and PSO caching; Unity Addressables, LOD Groups, GPU instancing and the SRP Batcher; Godot visibility ranges (HLOD), MultiMeshInstance3D and its shader cache.

## Check
A phone check in check-the-work should give the time to the buttons and to the world on an emulated phone. A test on a real phone is still worth more.
