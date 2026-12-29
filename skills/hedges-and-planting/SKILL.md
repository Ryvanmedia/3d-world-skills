---
name: hedges-and-planting
description: How to fill planters, beds, building edges and car parks with believable low planting - clipped hedges, shrubs, ornamental grasses, red-leaf plants, flowering mounds and groundcover - in any 3D tool. Use for any garden, plaza, hotel, street or housing scene, and whenever there is bare brown soil, a wall that meets lawn with nothing in between, or shrubs that look like dark blobs.
---

# Hedges and planting

*Low planting for places people look after. Numbers from an offline Blender scene; thin them out for real time.*

Real architecture photographs hardly ever show bare soil, and a building hardly ever meets the ground without plants. This layer costs little and changes a street more than another round on the buildings.

## Steps
1. **Five kinds are enough.** Grow each from a seed, two versions per kind (`blender-kit/tools/grow_tree.py`, function `shrub`):

| Kind | Size | Leaves | Where |
|---|---|---|---|
| hedge | 1.1 × 0.8 × 1.05 m, square | 4,200 of 6 cm | along walls and car parks |
| mound | 1.2 m round, 0.95 high | 3,000 of 7 cm, some with 26 to 34 flower heads | middle of a bed |
| cover | 0.6 m round, 0.26 high | 760 of 5 cm, yellow-green | the edge of every bed |
| grass | 0.9 m round, 0.6 high | 260 arching blades | drifts |
| strap | 0.7 m, 0.85 high | 70 broad red blades | drifts, never everywhere |

2. **Fill a bed.** Points every 36 cm, each moved up to 13 cm, 10 cm in from the kerb. Within 38 cm of the edge always groundcover. Inside, choose the kind with slow noise, so plants stand in **drifts** of one kind, as gardeners plant.
   Two thirds of the leaves make the skin of a plant, one third fills a darker inside. A dark solid core at three quarters of the size closes the last gaps. Without it you look straight through a hedge.
3. **Turn, tilt and size each one**: any angle, 3 degrees of lean, 0.85 to 1.3 in size.
4. **Hedges along buildings.** 0.95 m out from the wall, one plant every 0.92 m, with gaps of 1.4 to 4.5 m for doors and meters. Not every wall: give each building its own share between 25 and 95%.
5. **Hedges round car parks**, 0.85 m outside the edge, on about 85% of the sides. Test every plant against roads, paths, buildings and the car park itself, and drop it if it touches.
6. **Street trees** 1.5 to 2.1 m from the kerb, every 8 to 14 m, a third of the places empty, none closer than 5.5 m to another.

## Colours that work in midday sun (linear)
Hedge from (.036, .066, .015) in the shade to (.19, .225, .068) at the tips. Groundcover (.13, .18, .025) to (.46, .49, .12). Grass (.08, .115, .03) to (.36, .35, .175). Red foliage (.075, .018, .022) to (.40, .13, .135). Leaves shade each other, so the leaf itself must be about 1.6 times brighter than the colour you want to see.

## Traps
- Plants in rows of one size look like a model railway. Vary size before you vary kind.
- A scanned shrub used thirty times is recognised at once.
- Scans are often shot in the shade: they turn nearly black in a sunny scene. Lift them, or grow your own.

## Biggest problem found, and the fix
**The beds were black holes.** First they held a few dark scanned shrubs on brown soil, then thousands of new plants with leaf colours picked from photographs, and both looked black. A photograph shows a leaf after its neighbours have shaded it. Raise the leaf colour until the *bed* matches the photograph, not the leaf.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: instanced meshes with 60 to 200 leaves per plant near, cards beyond 30 m.
- **Blender** (the reference build): `plants.low(kind, seed)` for the mesh, `nodekit.instancer` to place them.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: one instanced draw per kind, sorted by distance, alpha-tested cards far off.
- **Game engines**: Unreal foliage tool or PCG, Unity Terrain Details or a scatter tool, Godot MultiMesh.

## Check
From above and from eye height: no soil larger than a dinner plate, no plant in a road, and the edge of the bed is a different plant from the middle.
