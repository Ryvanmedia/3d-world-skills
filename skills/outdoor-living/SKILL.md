---
name: outdoor-living
description: How to furnish terraces, porches, decks, patios and roof gardens so they look lived in - woven wicker seats with cushions, plank tables, a hot tub on a timber deck, string lights - in any 3D tool or engine. Use for any garden, patio, balcony, roof terrace, spa, resort or beach house, and for woven or basket surfaces that look like printed plastic.
---

# Living outdoors

*For furniture and decks that stand outside. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Decide the outdoor materials once and keep them. A set that works for a modern rustic house: wicker with black cushions, weathered planks, field stone, black steel, warm bulbs. Leather and polished wood stay indoors.

## Wicker
1. **One picture of the weave**, 256 dots, made in code: cane over one stake, under the next, and the other way round in the next row. 8 stakes by 24 canes on 21 by 20 cm.
2. **Each cane its own brown.** One brown for all looks like printed plastic.
3. **Height comes with the colour**, so the relief fits exactly. Where the cane dives it is dark: that shade makes it read as woven.
4. **Shape**: thick rounded boxes, a round roll along back and arms, short timber feet. Lay the texture on in metres, so the weave has one size on every part.
5. **Cushions** crowned, with a hollow where people sit. The same cushion as your indoor couch, with another material.

A two-seat couch is 2.06 m wide, an armchair 0.92 m, a low table 1.2 by 0.66 m.

## A deck with a hot tub
- The size of a real one for eight: 3.7 by 3.1 m, 64 cm high, with a stone lip 34 cm wide to sit on. A deck of 8.6 by 6.2 m fits everything.
- Boards lie **along** the side, with dark between them. Steel corners, two steps, rolled towels, a lantern.
- Round it: grey deck boards, four posts with braces, bulbs along the beams, a low wall of field stone holding back the bank, two chairs and a stump.
- The water: hot-water.

## Land round a deck
Give the deck a flat pad that is worked out **last**, after the roads. A road beside it levels the land too, and its bank can push a hill through the floor.

## Biggest problem found, and the fix
**The cedar looked like a brick wall.** Boxes had the grain running up instead of along, and it repeated every 80 cm. Turn the grain with every board.
**Black cushions came out grey.** Black cloth outdoors mirrors the sky with 4%, more than its own colour. Cloth hardly mirrors: set the specular strength to 0.3 and the colour to 0.011. Look at black things outdoors, not in a room.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): the weave drawn into a canvas with height and colour together, furniture merged per material.
- **Blender**: a Brick or Checker pattern with Math nodes for the weave, or real strands with the Geometry Nodes curve tools for close-ups; Subdivision and a cloth sim for cushions.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: make the weave once at load into colour, normal and occlusion maps with mip levels.
- **Game engines**: any lit material with those three maps; Unreal, Unity and Godot need nothing special here.

## Check
Stand 2 m from the seats, then 15 m away, then fly over them. The weave must have the same size on every side, no hill may come through the boards, and black must stay black in the sun.
