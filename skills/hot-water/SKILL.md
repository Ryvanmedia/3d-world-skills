---
name: hot-water
description: How to make hot, bubbling and foaming water - hot tubs, jacuzzis, whirlpools, hot springs, geysers, boiling pots, rapids at the foot of a fall - with domes over the jets, froth that tears and drifts, milky aerated water, drops and steam, in any 3D tool or engine. Use whenever water bubbles, boils, churns, foams or steams, and whenever bubbles look painted on. For calm water use water, for running water flow-mapping.
---

# Hot water

*For water with air in it. The numbers came from a real-time engine; tune them to your own scale and renderer.*

Calm water is a mirror with a floor under it. Bubbling water is **air**: air makes it milky from inside, throws it up, and lies on it as froth. So do not paint white dots on a blue sheet; decide first where the air comes from.

## Start with the jets
List them as positions in metres. Everything below asks one question, "how close is the nearest jet?", and each jet breathes at its own pace.

1. **Domes.** Water stands 5 cm higher over a jet. On top lie lumps of three sizes (2.3 m, 0.8 m, 0.3 m); the small ones are strong only over the jets. They move at different speeds and never together.
2. **Milky water.** Over each jet the view into the depth ends in a pale cloud. Between the jets it is clear, and you see the bench and the floor. This contrast is what makes it look wet.
3. **Froth in three stages.** Thick white caps on the domes; torn lace that drifts off them; a thin rim of small bubbles along the edge. Bubbles are 3 to 20 mm wide. Two sizes of them lie over each other, or the pattern shows.
4. **Drops.** 110 on a computer, 42 on a phone, 2 to 5 mm wide, that jump 3 to 12 cm and fall back.
5. **Steam**, only when the air is cold: a few soft wisps that rise 1.7 m and lean with the wind. Never fog over the whole tub.

## Looking down into it
The tub needs no hole and no second picture. Bend the look at the surface (1.33) and follow it to the wall, the bench (40 cm down) or the floor (86 cm down) of a box, all worked out per dot. There it finds pale speckled acrylic, steel jets, dancing light and the lamps under the bench. A hot spring uses the same with rock for acrylic.

## Colour
Water in a pale tub is only **slightly** green-blue: take out red at 0.62 per metre, green at 0.13, blue at 0.12. Froth is white, not blue. In the evening the tub's own lamps light the froth from below.

## Traps
- Foam that follows a round noise looks like clouds. Lace comes from the thin line where a noise crosses its middle.
- Sliding one sheet of bubbles stretches it. Two sheets take turns, each fading in and out, and spread by only a few per cent, or the froth is combed into streaks.
- Take the slopes of the waves from a stored slope picture, not from differences between heights: those show the dots of the picture as little blocks.
- All jets in step look like a machine. Different speeds, different sizes.
- The froth is as rough as snow (0.7), the water between as smooth as glass (0.045). One value for both is plastic.

## Biggest problem found, and the fix
**The first tub was a turquoise sheet with white patches.** It had one colour, no depth, and the patches were clouds. It was called done because it moved. Now you look into it.
**The second was all milk.** The clouds over the jets reached from wall to wall, so nothing was clear and nothing looked wet. Their reach came down from 44 to 27 cm.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): one mesh of 5 cm squares moved in the vertex stage, a node material that follows the look into a box, instanced drops and steam cards.
- **Blender**: a small Mantaflow or FLIP bake with foam and bubble particles for a hero shot; else Displace with animated Noise, Transmission, Volume Scatter columns over the jets.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the box walk in the fragment shader, froth from two scrolling noises with alternating fade, drops as GPU particles.
- **Game engines**: Unreal Single Layer Water or a translucent material plus Niagara for drops and steam; Unity Shader Graph plus VFX Graph; Godot ShaderMaterial plus GPUParticles3D.

## Check
Two pictures half a second apart: the froth must have moved **and** changed its shape. Look straight down between two jets: you must see the bench. Look from 10 m away: the tub must be the calmest bright thing in the picture, not a lamp.
