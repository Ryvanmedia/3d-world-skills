---
name: streets-and-parking
description: How to build believable streets, junctions, sidewalks and car parks - kerbs, lane paint, stop bars, arrows, crossings, asphalt wear, signals, lamps, signs, bins, benches - in any 3D tool. Use for any town or city scene, and whenever a road is a flat grey strip, junctions look empty or cars seem to float on a plain.
---

# Streets and parking

*Streets seen from eye height to 150 m up. Numbers follow North American streets; change paint and signs for other countries.*

## Steps
1. **Centre lines and widths** from map data. Lane 3.0 to 3.6 m, parking lane 2.3 m, kerb 15 cm high and 15 cm wide, verge 1.5 to 3 m, sidewalk 1.5 to 2.4 m.
2. **Join roads into one surface per height.** Cut the sidewalks where they cross. Overlapping strips flicker or turn black.
3. **Kerbs are real steps** with rounded corners of 4 to 8 m at junctions and ramps at crossings. A road without a kerb has no edge from the air.
4. **Paint,** 5 mm above the road: double yellow in the middle of two-way streets, white dashes 3 m long every 12 m, stop bars 45 to 60 cm, crossings with bars 60 cm wide and 60 cm apart, turn arrows 2.5 to 3 m. Worn: 10 to 30% rubbed away where tyres run.
5. **Asphalt** is not black: 0.09 to 0.14. Tyre lanes darker and smoother, the middle lighter, patches, sealed cracks, manholes, an oil line down the centre of parking bays.
6. **Sidewalk** joints every 1.5 m, each slab a percent or two different.
7. **Parking.** Bays 2.6 to 2.75 × 5.5 m, aisle 7.3 m, lines 10 cm wide. Real lots have hedges round them, a few islands with trees, wheel stops, and bays left empty.
8. **Street furniture on every block:** lamps every 30 to 45 m, signals with arms over the lanes at big junctions, signs, hydrants, bins, benches, utility boxes. A dozen licensed models placed by rule are enough.
9. **Trees in the verge** and shade on the road. A street lit from end to end looks new and empty.
10. **Traffic in lanes,** nose to the right way, 8 to 40 m apart, bunched at lights.

## Traps
- Cracks drawn too strong look like a dry lake from the air. Fade them out by 200 m.
- Lamp posts copied in step with parking bays make a pattern. Shift them.
- Repeated crossings with perfect white paint shine brighter than anything else in the picture.

## Biggest problem found, and the fix
**The car parks looked like a game level.** The cars were good by then, but they stood on one flat grey sheet that ended in one flat green sheet. A hedge round the lot, trees along it, lighter wear in the bays and cars turned by one degree made it a place. The edge between two grounds is where realism is won.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: road mesh with a wear mask, paint as decals, furniture instanced.
- **Blender** (the reference build): outlines joined with Shapely, meshes written from Python, paint as its own mesh 5 mm up.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: spline roads with a decal pass for paint, cracks and manholes.
- **Game engines**: Unreal landscape splines or PCG with decals, Unity spline packages, Godot Path3D with CSG or meshes.

## Check
Look straight down from 60 m: you can tell which side people drive on, where they stop, and where a person would cross.
