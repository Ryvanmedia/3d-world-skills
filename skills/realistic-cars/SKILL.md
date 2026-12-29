---
name: realistic-cars
description: How to get cars that look real close up and from the air - where to get good base models legally, how to normalise and mix them, clear-coat paint, glass with a cabin behind it, parking, colours and traffic - in any 3D tool. Use for any street, car park, driveway or city scene, and whenever cars look boxy, like clay, like toys or like copies of one another.
---

# Realistic cars

*Cars as part of a place, not as a product shot. Numbers from an offline city scene with 6,600 cars.*

Everybody knows cars, so everybody sees a wrong one. Hand-building a believable car takes days. Start from a good licensed model, and spend the time on paint, glass, mix and parking.

## Steps
1. **Get models you may use** (licensed-models). Generic, unbranded, 80,000 to 120,000 faces for the types you see most. Skip anything that copies a real make, even with the badge removed.
2. **Normalise every model once.** Metres, nose toward +x, wheels on z = 0, centre at 0. Real sizes: hatchback 4.1 m, saloon 4.8, crossover 4.7, pickup 5.6, van 5.4, bus 12.
3. **Weld the vertices** and recompute normals. Wrinkled doors are nearly always doubled vertices.
4. **One shared set of materials for all models**: paint, glass, trim, gloss black, tyre, rim, chrome, headlamp, tail lamp, plate. Then one change improves every car.
5. **Paint.** Clear coat 1.0, coat IOR 1.62, coat roughness 0.03. Under it roughness 0.21. Silver and grey are about 0.8 metal, white and black hardly any. Add road dust on the lowest 30 cm.
6. **Glass.** Not a black plate. Give it an IOR of 1.85 so it holds the sky, a dark cabin with lighter seat shapes, an interior tone of its own per car, and a silver sunshade behind one windscreen in six.
7. **Colours as in life:** about a quarter white, a fifth black, a fifth grey, an eighth silver, then blue and red; everything else together under a tenth.
8. **Mix.** At least eight types. Never the same type and colour side by side.
9. **Park like people.** Turn each by about 1 degree and move it by 7 cm. Leave 15 to 35% of the bays empty, more at the far end.
10. **Wheels stand on the road.** Look at one from the side at ground level.

`blender-kit/tools/materials.py` has `car_paint` (colour from the instance, optional black glass roof) and `car_glass`.

## From a distance
- What makes a car read from 150 m is, in this order: the shadow under it, the dark band of glass, the roof lighter than the sides, one hot glint. Check those four before adding faces.
- **Resolution.** At 1280 × 720 a car 150 m away is 20 dots long, and noise removal turns it into a bar of soap. At 1920 × 1080 the same model looks right. Judge cars at the final size.
- Old low-detail models (under 20,000 faces) are fine beyond 300 m only.

## Traps
- Paint without clear coat is clay. So is paint without anything to reflect: give the scene a real sky and buildings.
- Models from different makers have different glass. One tinted blue and one clear side by side looks wrong; share the material.
- Half-real cars are worse than simple ones. Do not mix a hand-made block with a detailed model in one row.

## Biggest problem found, and the fix
**"The cars look like clay" came back four times.** The first answers were more polygons in hand-lofted bodies, and each was still a toy, because a car's surface is thousands of small designed curves. What worked: licensed detailed base models, one shared paint and glass, then a sharper picture. Lesson: for things everybody knows, do not model from scratch.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: MeshPhysicalMaterial with clearcoat 1; three levels of detail (100,000, 15,000, 2,000 faces); InstancedMesh per type with instance colour.
- **Blender** (the reference build): Principled BSDF with Coat; instance on points with a colour attribute.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: two specular lobes in the paint shader, environment reflection, instanced draws with a colour per car.
- **Game engines**: Unreal's clear coat shading model, Unity HDRP Lit coat mask, Godot StandardMaterial3D clearcoat; all with LODs.

## Check
Four pictures: a front corner at 6 m, the side at ground level, a full car park from 40 m up, a street from 150 m. In the last two nobody should notice the cars at all.
