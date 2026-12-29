---
name: ground-cover
description: How to cover the ground with grass, pebbles, fallen leaves, ferns, rocks and logs that follow the visitor and stay fast. Works in any engine or 3D tool. Use whenever ground looks empty, swept, painted or like a carpet, when planting grass, flowers, debris, rubble or shells, or when a field makes the world slow.
---

# Ground cover

*Layered instanced ground detail around the viewer. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

Bare ground is the first thing that gives a world away. It needs four sizes at once: the surface, small litter (1 to 5 cm), grass and plants (10 to 60 cm), rocks and logs (0.3 to 3 m).

## Grass (the meadow layer)
- A tuft has 22 blades, each a curved strip of 3 pieces: 2 to 4 mm wide, 9 to 25 cm tall, one in six up to 40 cm.
- Dark at the root, bright at the tip. A quarter of the blades are straw.
- Planted in squares of 5 m as you come near, up to 36 m away. Beyond 9 m a lighter tuft with 9 wider blades.
- Thinner on stones, under leaves and in bare patches from noise.
- From a drone it thins out, because nobody sees blades from 30 m up.

## The turf under the grass
Tufts end at 36 m, and between them you see the ground. So the ground itself has to be grass:
1. **A picture of 11,000 blades** lying every way over each other, 1.3 m wide, drawn in code. Blades laid later lie higher and are lighter; between them it is dark. Green, yellow-green and straw grow in lots.
2. **Laid askew to the land**, one repeat every 1.75 m. The clumps below hide the repeat.
3. **From afar a picture of blades is one flat green.** So clumps at 40 cm, 2 m and 9 m are laid over it, and hollows stay green while humps go to straw. Far off read a blurred copy, or the tile shows as a weave from a drone.
4. **Tussocks**: the ground rolls a little at the length of a stride. A low sun finds every one.
5. **Bare spots** where soil and old straw look through. Gravel away from water is brown and full of soil, never clean and grey.

## Litter (the litter layer)
Pebbles 0.8 to 5 cm, mostly small, where the ground is stony. Fallen leaves 3 to 7.5 cm, curled, thick under trees that have turned. A few leaves blow onto the terrace, mostly along its edges. Small touches like that sell the place.

## Your own cover (a carpet helper)
Build one helper that takes the size of a square, how far to go, and a function that fills one square with instanced meshes. It handles making, hiding, thinning and throwing away. Use it for shells, bones, coins, crystals, mushrooms.

## Rocks and logs
List them in the scene description: model, count, near river or woods, size range, sink (0.1 to 0.4 of the height), tilt. A scatter step places them; a sort step shows the full shape near and a lighter one far.

## Rules
- Sink things. A rock that rests on one point looks dropped by a computer.
- Keep off paths, floors and water: always ask the "blocked" test first.
- Everything small goes on its own render layer, so the water's reflection pass skips it. This halves the cost.
- Clump with noise. Never spread evenly.

## Traps
- Grass coming up while you look at it: plant from the nearest square outward, a few squares per frame.
- Grass poking through a floor: test the pad around each building.
- One colour for all: vary each tuft by slow noise between dry and green.

## Biggest problem found, and the fix
**Grass grew out of the swimming pool.** The "blocked" test knew the house, the paths and the bridge, but not the pool. Whatever is added to a world later (pool, terrace, boat ramp) must go into the blocked test in the same change.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): instanced meshes per ground square, built a few squares per frame, small things on a layer the reflection camera does not render.
- **Blender**: Geometry Nodes Distribute Points on Faces with density from a vertex group or noise, Instance on Points from a collection, Hair curves for grass; exclude masks for paths.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a cell grid with GPU instancing (or a compute pass that writes instance buffers), a blocked-area query per point, and a cull mask for the reflection pass.
- **Game engines**: Unreal Landscape Grass Type, Foliage tool or PCG; Unity Terrain detail and tree layers; Godot MultiMeshInstance3D, with visual layers and camera cull masks to keep it out of reflections.

## Check
Look straight down, at 45 degrees, and along the ground from 30 cm. Then walk 50 m and watch for things appearing.
