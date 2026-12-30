---
name: trees-at-a-distance
description: How to make a wood 15 to 300 m away look like separate leaves with depth and shade instead of paper cut-outs, at a cost a phone can pay - trees built from pictures of their own branches, and far pictures (impostors) that know their own depth. Works in any engine or renderer. Use for every forest, park, hillside or tree line, and whenever trees in the middle or the distance look flat, papery, painted, blurry or like green blobs.
---

# Trees at a distance

*Mid-distance and far tree levels of detail that keep depth and shade. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

Close trees have every leaf (growing-trees). Hills are colour. The hard part is in between, and that is most of what a film shot shows.

## Three ways to draw one tree
| Distance | What it is made of |
|---|---|
| 0 to 15 m (30 on a computer) | every leaf its own small shape |
| to about 100 m (230) | its real limbs, with some hundred **boughs**: small pictures of its own branches, 1.5 m wide, each leaning its own way |
| beyond | one picture of the whole tree that knows how deep each spot lies |

## What makes it read as a tree and not as paper
In this order. Each one alone changes more than any amount of sharper pictures:
1. **Shade between the trees.** A wood is mostly dark, with light on the tops. Real shadows only reach some 40 m, so beyond that every tree used to be lit alike. Work out, for each tree, how high the shade of its neighbours reaches; the sun term then takes that and the metres of crown the sun has to come through.
2. **Dark wood.** A trunk that is as bright as the leaves in front of it looks like a pole stuck onto a card. Wood inside a crown gets less than half the light, and the sun rule above holds for wood too, with one more step: only flecks of sun reach it.
3. **Covered wood.** You should hardly see the trunk of a spruce, nor a bare limb of a maple in leaf. Boughs that point outward are seen edge-on when they point at you and hide nothing. So cover shoots lie across the trunk and along the big limbs.
4. **A shadow on the ground.** Lay the shadow of every tree on soil, grass and ferns. Without it trees look like stickers on a lit lawn.
5. **Many small pieces with depth**: the boughs below.
6. **Leaf on leaf.** Leaves throw shade on the leaves behind them. Real shadows are too coarse for that beyond some 10 m, so it is worked out from a picture of holes, looked up along the way the light travels, by the same rule for all three forms of a tree. The spots are 15 cm and 1.5 m wide. Without this a whole branch has one brightness, and one brightness is paper.
7. **No mirror.** A branch card must not reflect the pale sky, or whole patches turn milky grey. Keep 6% of the shine of the sun and 40% of the sky's.
8. **Shade that glows.** A leaf lets about as much light through as it throws back. So in the shade it is lit by the sky from both sides: add the light of the sky once more, times how much the leaf lets through, a little yellow-green. Leave it out and the shaded side of a wood goes black. In one hollow 41% of the dots were near black, now 17%.

## Through a long lens
A zoom brings trees closer without a step, so what counts is **how far a tree looks, not how far it is**. Work out from the field of view how many times nearer things look, and which trees are in the picture. Those get the leaves of a tree that stands that much closer. The narrow view holds fewer trees, so it costs about the same. Full leaves also mirror the sky at only 55%, or a zoomed crown turns milky.

## Light in the wood (one small shared tree-light module)
- One sun function each for the many instanced copies, for a tree with meshes of its own, and for the far photographs. **One rule for all three**, for leaves and for wood. If one form has its own idea of light, you see the change from near to far.
- **The sky is shut out too.** The same three forms do the same for the light of the sky, fed into the material's ambient occlusion input: down to about a third below the tops of the neighbours. The neighbour step gives two numbers per tree, the height of the shade and the height of the crowns around. Without this a hillside from the air is one even carpet, whatever the sun does.
- **Stands differ.** A stand tone makes one group of trees darker, the next yellower, over some 150 m. From far off that is what shows the shape of a hill.
- Treat the crown as an egg: half its width, its middle, half its height.
- Redo the shade when the sun has moved. Run it over every list of trees and the grown trees that stand on their own.
- Within 20 to 38 m of you the real shadows take over.
- It costs next to nothing: the shade is worked out once per place of the sun, not per picture.

## Boughs
- Grow a real branch of the species with real leaves, then photograph it offline: colour, the way each leaf faces (normals), and holes (alpha). Four per kind and season colour.
- Put them on the limbs of a tree you grew. Each card is folded, so it is never a flat sheet, and has its own place in the light: dark inside, bright outside.
- The bough material keeps the gaps between leaves open. Light comes through leaves when the sun is behind them. Snow lies in lumps, not on everything.
- Stand them in rings round the person, bring the ones ahead first and give way when the machine is slow.

## The far picture (impostor material)
The photograph also stores how far back each spot lies. So one side of the crown throws shade on the other, and the shade moves with the sun. That alone takes away the paper look.

## Going from one to the next without a jump
Someone flying a drone must never see a tree swap. Five things together do it, and leaving out one shows:
1. **The same tree.** The photograph is taken of the very tree this device draws near by, with as many twigs and leaves as that device's near version. So phones and computers each have their own set of photographs.
2. **The same way round.** Turn the real tree so that it shows you the side its photograph shows. That is settled when you first come near and then stays.
3. **The same shade.** Each tree keeps its own light or dark tone in all three forms. It belongs to the tree, not to its number in a list that is dealt out again as you move.
4. **Both at once for a while.** A dither dissolve lets one form come in dot by dot where the other goes out, with the same pattern, so no dot is empty and none is drawn double. Over 22 m for photograph to boughs, 6 m for the nearer ring, half a second for full leaves.
5. **The line itself moves slowly.** When the machine gets faster or slower, the LOD edge creeps to its new place.

## After changing a species
For needles, first photograph the twigs that stand there close up. Then re-bake the bough pictures, then the low and high far pictures. Do the same after changing the twig and leaf counts, the bark colour or anything in the grow step. Bump the version in the pictures' cache key, or people keep the old pictures.

## Biggest problem found, and the fix
**The woods looked like paper.** From 15 m on, each tree was one flat picture, lit as one flat thing. Sharper pictures did not help: paper with more dots is still paper. What helped was depth: many small pieces that shade each other.
**Then each bough looked like one giant leaf.** The pictures had no gaps and one brightness. Now a quarter of the leaves is left out (maple 42%, needles 12%), each leaf has its own shade, and it is darker between them.
**Pines were pale grey.** Their needle scan is far lighter than a real pine. It is now turned down near and far by the same amount, or you see the swap.
**From a drone the winter hills were green balls.** Snow was drawn along the upper edge of each branch, and far off those edges are finer than a dot. Where they get too fine, snow now lies on what stands out and dark stays in the hollows. The colour of a kind goes under the snow, never over it.
**Beyond the shore the woods were still paper.** The trees on the far hills had a list of their own that never reached the bough ring, and their pictures were turned toward the main building once and for all. Someone in a drone saw them from the side. **Every tree of a world belongs in one list**, however far off it stands, however many there are: put all pictures of a kind in one instanced draw, and let the graphics card turn them toward you itself, so 10,000 pictures cost next to nothing. The ground under them needs the same care: hills are part of the ground, with its scans, and the one ground-height function knows their height.
**Far crowns were smooth green balls**, although the stored picture is ragged even at 64 dots. The cut-off for alpha was lowered far away, which closes every gap and swells the outline. Now it is true coverage: a dot that is a third leaf shows leaf in a third of the pictures.
**One tree vanished and another jumped in.** Seen from a drone. The photograph was of a bushier tree than the real one, from another side and in another shade, and the change took one picture. See "Going from one to the next".
**At 25 to 60 m they still looked like paper.** By then the boughs were good, and what was wrong was the light: bright bare trunks and limbs on top of crowns of one even brightness, on ground without shadows. See "What makes it read as a tree". Look at the picture small and squint: dark must hold it together.
**The first cover for the trunk did nothing.** The extra boughs pointed outward like all others, so those in front of the trunk were seen edge-on. Across the trunk, not away from it.
**Every red tree was one flat neon red, and some green ones were mint.** A real tree turns branch by branch: some are still olive, some already dark, and green leaves hold almost no blue. Do that with a noise as wide as a branch, and call the same function for full leaves, boughs and far pictures, or a tree changes colour as you come nearer. Keep the hue, change how bright it is: pulling everything toward rust turned the golds to peach.
**The foot of the wood was pure black.** Under the crowns at least a quarter of the light of the sky is left. Film shows shape there, never a hole.
**In the middle distance it was paper again.** Shade between trees was right, the pictures of branches were right, but each branch was lit from edge to edge as one card and mirrored the sky. On phones it was also a third too large, so every leaf was as big as a dinner plate. Fixed with leaf on leaf shade, no mirror, a dark foot and light tips on every branch, and more, smaller branches. Folding them on phones as well showed no difference and cost 5%, so there they stay flat. The first try was too strong: black shade and emerald leaves. The grey veil had hidden how loud the green was. Green leaves are olive.
**The leaves on the boughs ran together.** At a distance only strong differences are left. The photographs now deepen the shade under each leaf and lift what stands out from its surroundings, then the whole picture is brought back to the brightness it had, so a tree does not change when its boughs take over.
What it costs: about a fifth more drawing time on a phone than flat pictures. The number of trees goes down by itself when the picture drags.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): node materials on instanced bough cards and one instanced impostor row per kind, with colour, normal and depth baked to render targets.
- **Blender**: for stills, real geometry with Geometry Nodes instancing is usually affordable; to bake cards and impostors, render a bough from many angles with Cycles (Combined, Normal, Alpha, Z/Mist passes).
- **Custom C++ (OpenGL / Vulkan / DirectX)**: an offline baker for octahedral impostors with a depth channel, a GPU-instanced billboard pass, dithered LOD cross-fade, and a per-tree occlusion value precomputed per sun position.
- **Game engines**: Unreal HLOD or Nanite foliage plus per-instance custom data for tone and shade; Unity LOD Group with cross-fade and SpeedTree billboards; Godot visibility ranges with fade on MultiMeshInstance3D.

## Check
Fly to the far edge of the world and look around there too, not only from the main building. Zoom to 20 degrees on a tree 30 m away: can you see sky through it, and single leaves at its edge? Then from a drone at 35 m: does each crown have a bright and a dark side? Can you follow a trunk from foot to top? Then it is not covered. Do the trees throw a shadow on the slope? Look at the same view in the slow-phone state (simplified materials and the easing budget turned down fourteen times), because that is what many people see. Walk 20 m and watch one tree: the change must be hard to spot. Then fly through the wood half a metre per picture and lay 8 pictures side by side: follow one tree of a loud colour through all of them.
