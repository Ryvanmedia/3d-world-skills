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
4. **Bubbles that pop.** Half domes, 3 to 14 cm wide, most of them small, up to 50 cm from a jet. Each swells for two thirds of its life (about 1.2 s), trembles, bursts, and comes up again somewhere else. Clear in the middle, bright round the edge, one glint. 420 on a computer, 200 on a phone, all drawn in one go.
5. **What a burst leaves**: a ring that runs outward to four times the size and fades, and four drops, 2 to 5 mm in radius, that jump 5 to 20 cm. Bubble, ring and drops ask the same clock, or they never look like one thing.
6. **Splashes.** About once a second each jet breaks through: the water heaves up by two thirds and a handful of drops flies 10 to 40 cm high and falls back into the tub. Heavy ones go straight up, light ones wide. Drops are long when they are fast and round where they turn. Keep them under 1 cm in radius, or they hang together like beads.
7. **Steam**, only when the air is cold: a few soft wisps that rise 1.7 m and lean with the wind. Never fog over the whole tub.

## Looking down into it
The tub needs no hole and no second picture. Bend the look at the surface (1.33) and follow it to the wall, the bench (40 cm down) or the floor (86 cm down) of a box, all worked out per dot. There it finds pale speckled acrylic, steel jets, dancing light and the lamps under the bench. A hot spring uses the same with rock for acrylic.

## Colour
Water in a pale tub is only **slightly** green-blue: take out red at 0.62 per metre, green at 0.13, blue at 0.12. Froth is white, not blue, **also in the shade**: light bounces from bubble to bubble and comes out everywhere. So part of its brightness does not depend on the sun. Give it about two thirds of the light a sheet of white paper would get there, strongest where it is thick. In the evening the tub's own lamps light the froth from below.

## Traps
- Foam that follows a round noise looks like clouds. Lace comes from the thin line where a noise crosses its middle.
- Sliding one sheet of bubbles stretches it. Two sheets take turns, each fading in and out, and spread by only a few per cent, or the froth is combed into streaks.
- Take the slopes of the waves from a stored slope picture, not from differences between heights: those show the dots of the picture as little blocks.
- Everything that lies on the water has to ask the same height function as the water, or bubbles sink into the waves or float over them.
- **A picture built from several earlier ones** (how phones get a sharp picture out of small ones) holds on to old detail on whatever stands still. Froth stands still and changes all the time, so old froth sticks to new froth in little squares. Mark such water (one spare number next to its motion vector) and let the new picture count for more than half there.
- **Bubbles finer than a dot of the screen.** A hard yes or no for each gives stairs. Where one dot covers more than about 2 mm of water, go over to how thick the froth is on average.
- All jets in step look like a machine. Different speeds, different sizes.
- The froth is as rough as snow (0.7), the water between as smooth as glass (0.045). One value for both is plastic.

## Biggest problem found, and the fix
**The first tub was a turquoise sheet with white patches.** It had one colour, no depth, and the patches were clouds. It was called done because it moved. Now you look into it.
**The second was all milk.** The clouds over the jets reached from wall to wall, so nothing was clear and nothing looked wet. Their reach came down from 44 to 27 cm.
**Then it foamed but did not boil.** The bubbles were part of a picture and lay flat, and the drops were too few and too fine to see from a chair. Bubbles and splashes are now real shapes that stand on the moving water.

**The froth on a phone was made of little squares, in one flat grey.** Sharper bubbles made it worse, because the fault was not in the water at all: the step that joins several pictures into one glued old froth to new. When a pattern lines up with the screen and not with the thing, look at how the picture is put together. Then the froth got a body: cooler where it is thin, white where it is heaped, grey in the hollows, darker inside each bubble ring.
**Then it was soft and grey.** Whiter paint did not help, because the tub lies under a roof and white paint in the shade is grey. What helped was light from within the froth.
One line of that repair did nothing at first: a value changed outside a shader function is left out, with no more than a warning in the console. The picture looked a little better, so it passed. Read the console after every change to a shader, and turn a repair off once to see that it does something.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): one mesh of 5 cm squares moved in the vertex stage, a node material that follows the look into a box, instanced drops and steam cards.
- **Blender**: a small Mantaflow or FLIP bake with foam and bubble particles for a hero shot; else Displace with animated Noise, Transmission, Volume Scatter columns over the jets.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the box walk in the fragment shader, froth from two scrolling noises with alternating fade, drops as GPU particles.
- **Game engines**: Unreal Single Layer Water or a translucent material plus Niagara for drops and steam; Unity Shader Graph plus VFX Graph; Godot ShaderMaterial plus GPUParticles3D.

## Check
Two pictures half a second apart: the froth must have moved **and** changed its shape. Look straight down between two jets: you must see the bench. Look from 10 m away: the tub must be the calmest bright thing in the picture, not a lamp.
