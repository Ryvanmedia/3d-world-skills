---
name: leaves
description: How to make leaves and needles that hold up in a close-up - veins you can see, sun shining through them, bites, tears and holes, yellow, brown and scorched ones, curled uneven shapes, pale undersides, needles made one by one. Belongs to the trees skill (growing-trees) and is used together with it. Works in any engine or renderer. Use for every tree, bush, hedge, house plant, fern or fallen leaf a camera comes near, for each new tree species, and whenever leaves look flat, plastic, like paper, like cloth, all the same, too perfect, or steel blue.
---

# Leaves

*Close-up foliage for real-time worlds and rendered films. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

**Tied to the trees skill.** growing-trees grows the trunk, the branches and the shoots, and says where every leaf sits. This skill makes the leaf itself. Never do one without the other: a new species needs both. Around them: leaves-and-wind (soft edges, movement), trees-at-a-distance (the same leaves from 15 m on), subsurface-scattering (light through other things).

## The rule: four forms, one leaf
| How near it looks | What is drawn |
|---|---|
| within reach, 2.2 m on a phone, 3.8 m on a computer | every leaf bent, veined and hurt in its own way; every needle a shape |
| to 15 or 30 m | folded leaves with a flat picture |
| to 100 or 230 m | boughs, see trees-at-a-distance |
| beyond | pictures of whole trees, see trees-at-a-distance |

Each form stands exactly where the last one stood, in the same colour, and they change over in single dots (a dither the two forms share, so each dot belongs to exactly one of them), never at once. Only the few shoots nearest to you get the first form, with a fixed number of triangles to spend, so it costs the same in a garden and in a wood. A long lens brings them out further away, only inside the picture. That is what makes film close-ups work.

## What a real leaf has (look at scans, not at memory)
1. **Veins.** With the sun behind a green leaf the thin net of veins glows lighter, and the thick middle vein and the stalk stay dark. In a red or gold autumn leaf the veins are dark. Seen from the front they are a little lighter and stand out from the skin; on the back more so.
2. **Light through it.** What comes through a leaf went through the green twice, so it is deeper and yellower than what it throws back: colour times colour, divided by its brightness. Only where the sun really is on the other side.
3. **A back that differs.** Paler, duller, with stronger veins.
4. **A bent shape.** Curled along the middle, twisted at the tip, wavy at the rim. Give each its own, on a grid of about 6 by 4 points. A flat leaf reads as a sticker, whatever is drawn on it.
5. **A life.** About half are whole. The rest are bitten from the edge, have small holes, or are torn between two side veins; a bite follows the veins. Where it was hurt: brown and dry, then a yellow border.
6. **An age.** Every leaf a little lighter or darker; one in eight begins to yellow; one in forty is brown. Yellow starts between the veins, scorch at the rim, spots in groups.

One number between 0 and 1 for each leaf decides all of that, taken from its place on the shoot and the number of the shoot. The plain form further off uses the same number for its tone, so a brown leaf was brown all along.

## Broad leaves: two pictures
Make them from free scans (ambientCG has CC0 leaf sets with colour, normal, opacity and scattering), on the layout of the leaf picture the tree already has. Find each leaf again in the scan by its outline. Veins are the ridges in brightness and in the relief; the thick ones are those still there after a wide blur: one with sharper colours, one that packs lean (red, green), light that comes through (blue) and distance to the edge (alpha). The distance keeps an outline crisp at any size and lets bites start at the rim. Colours are pulled to those of the old picture, or the leaf changes as you come near. They load only when you walk up to that kind of tree.

## Needles: no picture at all
Make each one: two triangles, as wide at the foot as almost to the tip, one side lighter so that it looks round. Pine 1.6 mm wide, in tufts all round the twig; spruce 1.7 cm long, turned to the upper side. 7 in 100 missing, 3 in 100 dried out, younger ones lighter.
The picture for further off is a photograph of the very same twig, taken from above in flat light. Then photograph the boughs and far trees again too. Near and far can only match when they are the same thing.

## Library plants, hedges, house plants, young trees
They come as files with one flat colour. One shared step in the material can give any of them patches of tone, some yellow, brown spots, bites (not for needles, ferns and grass) and light that comes through between the ribs, worked out from their own picture (each dot divided by a blurred copy of it). Indoors half as much, petals a quarter.

## Traps
- **Leaves looked like woven cloth.** Not the picture: the soft shadow. It looks for things in the way in a circle that turns from dot to dot, and among leaves it finds something everywhere. Leaves now get four looks that never turn, 9 cm nearer to the sun Cheaper as well.
- **Green needles turned steel blue.** The bright line that goes round every trunk and shoulder (fresnel-rim-light) sees a needle as nothing but edge. Leaves have none now.
- **Milky leaves in the shade.** They mirrored too much sky. 30% for broad leaves, 8% for needles.
- **A whole tree in brown camouflage.** First try of the shared step. Damage is an exception: look at the tree from 5 m, and if you notice brown before green it is far too much.
- **Pink light through red maples, neon through green ones.** Set a ceiling for what comes through, and hardly any blue.
- **Needles as flat blades like bamboo.** Diamond shapes, too wide. Same width along the needle, and narrow.
- **Needle pictures turn into lobed leaves** when cut off hard. Their edge must stay soft right in front of you too.
- Spots must be fixed to the plant, in metres, not to the world, or they swim over it in the wind.

## Not solved
Some library trees come with pictures of a few hundred dots for a whole twig. At a hand's length they are still soft. A tree that is meant for a close-up should be a grown one.

## Check
Half a metre away, three pictures of each species: sun behind you, from below, and against the sun. Can you count the side veins? Is there one torn and one discoloured leaf in the picture, and are most of them fine? Then 5 m away: green first, spots only when you look for them. Then walk up to a branch and watch one leaf: no jump in place, size or colour.
