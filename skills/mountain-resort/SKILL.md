---
name: mountain-resort
description: How to build a mountain you can walk, drive and fly on, with a winding paved road, guard rails, log cabins on tall stilts, a running chairlift, a lodge and mown ski runs, from a real height survey. Works in any engine or 3D tool. Use for any ski resort, hillside village, cabins on posts, mountain road, serpentine, cable car or steep slope with buildings.
---

# A mountain with cabins on stilts

*Building a walkable resort hillside from survey heights and one shared plan. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

The reference build was made after Ober Gatlinburg in Tennessee: Mount Harrison, 160 m above its base. One file holds the plan, the others only read it.

| Part | What is in it |
|---|---|
| Mountain shape | Heights from a free public elevation survey |
| The plan | Roads, runs, the lift, trails, lots and pads |
| Cabins | The stilt cabins, four designs |
| Resort pieces | Road, rails, steps, chairlift, lodge |

## Order of work
1. **Land first.** Add the survey to the ground that was there and fade to nothing at the rim.
2. **Roads next.** Let a route finder look for a way that never climbs more than 1 in 7, write its points down as [x, z, height]. A grading function cuts and fills the land to them. Everything stands on that same function, so feet, wheels and trees agree.
3. **Lots.** A cabin belongs beside a road with its back to the uphill side: back door level with the road, front 5 to 13 m in the air. That is what makes it look like the Smokies.
4. **Then trees**, which keep off the clearing, the mown runs and roads.

## A cabin on stilts
- Posts of 30 cm on a grid, crossed braces on every bay, posts cut to the ground under each one.
- Decks on two sides, log rails, rocking chairs, hot tub.
- A gable full of glass toward the valley, two floors, metal roof in green, brown, red or grey.
- Inside: decide your project's interior style up front and keep it for every cabin; for example stone hearth, leather sofa, rug, kitchen, stair, loft with a log bed.

## Eighteen cabins for the price of one
One full cabin per design, with rooms, stands wherever the nearest cabin of that design is, up to 40 m away on a phone and 62 on a computer. All others are simple ones, merged into one mesh per material. Each frame, a follow step on the building group gets the place of the eye and does the swap. The baked light of a room is shared the same way: worked out once per design, lent to the four nearest cabins.

## Road
A strip with a crown, a worn double yellow line painted as vertex colours (no texture needed), dusty edges and a skirt that goes 30 cm down. Rails stand only where the hill drops more than 2 m, and never across a drive.

## Chairlift
Towers grow until no chair touches the ground in between. All chairs are one instanced mesh whose places are worked out from the time, so they never drift apart.

## Biggest problem found, and the fix
**The ground came through the road.** The ground is a net with corners 2 to 3 m apart, so a road that is level only to its own edge is cut by it. The land is levelled 2.6 m past the asphalt on each side and only then slopes away. Lodge and stations need the same: they first hung in the air at one corner, because a hillside is never flat where you want to build. Give every building a pad before placing it.

Second: a post of the loft rail stuck out through the roof, seen only from the air. Fly over each roof.

Third, and only measured, never seen in a picture: **the first cabin you came near stopped the picture for 1.2 seconds**, because the graphics chip met it there for the first time (shader and buffer upload). One shared cabin instead of eighteen, drawn once behind the loading screen to warm it up, brought that down to 85 ms. Measure with a real start, not with a debug shortcut that skips loading.

Fourth: **three systems had their own idea of the ground.** Buildings, drone and shadows used a net that ended 178 m behind the main building. Now one ground-height function serves all of them. Ask a new land for heights in one place only.

Fifth, and the largest: **built from descriptions, it was half as wooded as the real one.** Seen next to the real place on a satellite map with 3D trees, the runs were twice too wide and the slopes stood open, with pines on them. In truth a closed, leafy wood covers all of it, the runs are lanes of 14 to 19 m, a brown service track winds up them, and the cabins look out of the crowns. More than twice as many far trees cost no measurable time, because a far tree is 4 to 12 triangles. Compare with the real place from the air before you call a landscape done.

## What nearly every rental up there has
Seen in real listings, so a cabin without them looks like a model: strings of warm bulbs along the rail and under the upper deck, a hot tub, black window frames, a metal roof (one row of them all teal green), orange pine on walls and ceiling, a loft with a rail over the living room, a black leather sofa by a river stone hearth, old skis crossed on the wall.

## Traps
- When the full cabin moves, the drone must forget where the walls were, or it flies through them: 94 of 120 flights did.
- The box of sharp shadows has to climb with you, or a mountain has none.
- A stair needs 80 cm in front of its foot and a landing at its top. Walk it, do not only look at it.
- People rent such cabins for the view: fell the trees in front of the deck.
- Trees and high bushes at the foot hide the whole mountain. Leave the base open, as a real resort does.
- Far mountain pictures end in stripes when you look down on them from a summit. Fade them into mist at their lower edge.
- If your plan scales lengths, keep the numbers that are not lengths (look, speed, turn) in a separate list so they are not scaled.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): survey heights added to the procedural ground in one height function, merged meshes per material, an instanced chairlift and a pre-warm draw behind the loading screen.
- **Blender**: import survey heights as a Displace map, build the road with a Curve and Curve to Mesh (or Geometry Nodes), and conform the land with a Shrinkwrap or a grading mask.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a road spline that writes a grade mask into the height map, mesh merging per material, and pipeline/shader pre-warm at load.
- **Game engines**: Unreal Landscape Splines for road and grading, HLOD for the cabins, PSO precaching; Unity Splines package with Terrain, LOD Group; Godot Path3D with CSGPolygon3D in path mode, and HeightMapShape3D for collision.

## Check
Stand at the base, at the lodge, on a cabin deck, on the road at a rail and at the summit looking back. Then walk through a cabin's back door, up the stair and out on the deck.
