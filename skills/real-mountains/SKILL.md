---
name: real-mountains
description: How to put real mountain ranges on the horizon from elevation surveys and satellite colours (the Smokies, Santa Cruz, or any place on Earth), with blue haze per colour and correct live light. Works in any engine or renderer. Use when someone names a real place for the background, wants believable distant mountains or a skyline, or when a horizon looks fake or flat.
---

# Real mountains on the horizon

*A baked panorama of real terrain, lit live, with per-colour aerial haze. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

For land you walk on, use terrain-and-erosion. This is for what stands kilometres away and never comes closer: it is a picture of the real ground, lit live.

## What is there
One far-ranges layer, with its baked files per place. The reference build has two ranges: the Smokies and Santa Cruz. Let a scene choose its range by name at the top level of its description. Do not mix this up with the mountains in the land description, which describe land made in code.

## How it is made
1. Heights from free public elevation tiles (Terrarium-format terrain tiles work), 10 m apart up to 9 km, 50 m apart up to 48 km.
2. Colours from satellite pictures.
3. Look from one spot in every direction and note for each dot the ground's colour, which way it faces and how far it is.
4. Write them as three strips, plus the skyline as exact numbers, so the edge stays sharp.

Steps 1 to 4 are offline scripts. To add a place: name, latitude and longitude of the viewpoint, and the direction that should lie straight ahead. Stand on a pass or by a lake, not in a hole. Look for a view with 3 or more ridges.

## Why it looks real
- **Lit live.** The picture holds the colour and slope, not the light. Any time of day works.
- **Woods glow a little** against the sun: light passes through leaves.
- **Air by distance, per colour.** Blue is scattered first: 0.036, 0.053 and 0.084 per km for red, green and blue. So near ridges stay green, the next are blue, the last melt into the sky. This does more than anything else.
- The air takes the colour of the sky just above the horizon in that direction, and glows toward the sun.

## Traps
- The skyline must be stored as numbers. An edge in a picture becomes a ragged line.
- They do not move as you walk. Anything closer than about 800 m must be real land.
- Keep nearby hills low, or they hide the mountains.
- Check the licence of new satellite pictures before using them.

## Biggest problem found, and the fix
**Too blue.** Seen through a long lens the first ridge was a flat blue cut-out. Blue is now taken out by 0.084 per km and not 0.098, so more of the woods' own colour is left. Not solved: at a 14 degree lens the trees on the far shore are visibly pictures. Keep long lenses off them, or put grown trees there.
**From a summit the far woods dripped like wet paint.** Two causes. The picture of the slopes was laid out as seen from the valley, so from the mountain its crowns were pulled long: lay it out from between the places people look from. And the nearest slopes of the survey hold crowns as big as houses: close by, use only their colour and draw crowns of the right size on it.
**Far autumn was pink confetti.** Bright red seen through blue air turns pink. Far off, use a third less red, half the brightness, fewer turned trees, and deeper shade between crowns.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a cylinder of strips with baked colour, normal and distance, lit in a node material, with per-channel extinction by distance and a numeric skyline.
- **Blender**: real terrain from a GIS add-on (e.g. BlenderGIS) or a DEM as Displace; haze from World Volume Scatter/Absorption or the Mist pass in compositing.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: an offline baker from DEM and satellite tiles, then a far-field pass with `exp(-k * distance)` per RGB channel mixed toward the sky colour in that direction.
- **Game engines**: Unreal Sky Atmosphere aerial perspective with Exponential Height Fog on a far landscape or mesh; Unity HDRP Physically Based Sky and Fog; Godot Environment fog with aerial perspective.

## Check
Compare with a photo of the real place from the same side. Look at sunrise, noon and dusk.
