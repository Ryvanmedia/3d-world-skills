---
name: growing-trees
description: How to grow real trees in code or nodes, each from its own seed - trunk, limbs, branches, twigs and separate leaves following how that species grows - and how to add new species or stand a forest of them. Works in any engine or 3D tool. Use for any tree, bush, vine, coral, root, alien plant or anything that branches, and whenever trees look like cones, balls, cardboard or copies of each other.
---

# Growing trees

*Procedural trees grown from species rules and a seed. The numbers came from a real-time browser engine; tune them to your own scale and renderer.*

A tree is not modelled, it is grown. Every tree gets a seed and follows the rules of its species. Same seed, same tree. Different seed, a different tree of the same kind.

**Tied to the leaves skill.** This one grows the wood and says where each leaf sits; leaves makes the leaf itself: veins, light through it, bites, colour, and needles one by one. Open both for every species.

## The steps (one grow function, plain maths in metres)
1. **Size.** Height from the species' range; crown width and trunk from the height.
2. **The crown's edge.** An outline per species with lumps from noise, so no two sides are alike. Branches stop there, which is what makes a tree recognisable from far off.
3. **Trunk.** Either one leader to the top (spruce, pine, birch) or a short trunk that forks into 3 to 6 limbs (oak, maple, beech), and the limbs fork again.
4. **Branches.** Round the trunk in whorls (spruce 6, pine 4) or in a spiral of 2.4 radians. Their angle changes from the foot to the top.
5. **Bending.** Make each branch a row of points: sag near the trunk, rise at the tip, crook for how gnarled it is (spruce 0.05, oak 0.36).
6. **Twigs** left and right in turn, thinner and shorter toward the tip.
7. **Shoots of leaves.** Build every leaf as its own small shape: folded along the middle, curled at the tip, facing the light.
8. **Light.** Leaves deep inside get 38% of the light, outer ones all of it. Wood inside the crown gets 45%.
9. **Bark.** A tube mesh wraps bark measured in metres, with roots spreading at the foot and an old trunk that is never quite round. Birch twigs are brown, only the trunk is white.
10. **Dead stubs** where low branches used to be.
11. **Cover.** Short shoots that lie across the trunk of a dense tree and along the big limbs of a broad one. In a species, the number is the metres of trunk for each shoot (spruce 0.17); trees with forks get them by themselves. A pine and a birch show their trunk in life too, so they have none. When a phone leaves out half of the sprays, the ones that cover wood must be kept: put them first in the list.
12. **Sun on wood comes in flecks.** Inside a crown light only gets through the holes between leaves. The shared tree-light code must give trunks and limbs that, for single trees and for instanced copies. Without it a limb is lit from end to end and shines like a pole, close by most of all.
13. **Bark is darker than you think.** A bark tint of 0.55 to 0.72 for maple, beech and oak. At 0.8 to 0.95 every limb in the sun shone like a bare pole from the drone.

## Add a species
Copy the closest entry in your species table and change: tall, wide, bare (trunk without branches), leader or forks, up (branch angles), sag, lift, crook, whorl, gap, hang, and the spray (needles or leaves, leaf length in metres, how many, in pairs or not). Look at photos of the real tree in winter first: the bare shape matters more than the leaves. It needs a leaf picture (4 leaves in a 2 × 2 grid with a strip of bark under them) and two bark pictures; list them with the species. For the close-up form of its leaves or needles see leaves.

Ideas: palm (leader, no branches, one crown of long fronds), willow (hang above 1.5), dead tree (no sprays), alien (leader, whorl 3, lift 1.5), coral (forks, no hang, no wind).

## Many trees without slowing down
- Draw all leaves of a tree in one go and thin them with distance. Shuffle the leaves, so drawing half gives a thinner crown, not half a tree.
- Four versions of a shoot, from every leaf folded to a few larger flat ones.
- Further away the same tree is built from pictures of its own branches: see trees-at-a-distance.
- Far trees are pictures of your own grown trees. The nearest are swapped for the real one as you walk, those ahead of you first. See fills-in-as-you-walk.
- A placement step stands them: in clumps, not on paths, not in water, at least 3.1 m apart.

## Traps
- Leaves too large make a toy. Birch 8.5 cm, beech 12, oak 13.5, maple 20.
- All leaves the same brightness makes a green ball. The light by depth is essential.
- Wood and leaves must use the same wind function or leaves come off.
- Crowns full of holes: raise "full" (leaf count), not the leaf size.

## Biggest problem found, and the fix
**Round green balls stood between the snowy spruces.** They were young pines: the picture of a grown pine, scaled down to a third. A pine has its crown on top, so a small one is a ball on the ground. Now only spruces are used as young trees. Scaling a grown thing never makes a young one; grow a young one.

**Trunks were black and crowns looked painted.** The bark scans were twice as dark as real bark; they are now lifted by 1.32 (1.75 was too much: pale poles close up). The far pictures had 13 dots for a metre of tree; they now have 51, and each spot knows how deep it lies in the crown, so a tree shades itself. Bake the far pictures again after changing a species.

**Bare poles stuck through the leaves.** Twigs grow outward, so between two of them you looked straight at a trunk as bright as the leaves. Cover it and darken it: together that did more than twice as many leaves. After a change here take the photographs again, see trees-at-a-distance.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a plain JS grow function emits tube meshes for wood and one merged or instanced leaf mesh per tree; light by depth goes into vertex colours or an AO input.
- **Blender**: Geometry Nodes (Curve Line, Resample, Instance on Points, Curve to Mesh) or the Sapling Tree Gen add-on; put crown depth in a colour attribute and feed it to the Principled BSDF and Translucent mix.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: the same recursive generator on the CPU, writing one vertex buffer for bark and one instanced leaf buffer, with depth-in-crown as a vertex attribute.
- **Game engines**: Unreal and Unity both import SpeedTree, or run your generator as an editor tool (Unreal PCG / Procedural Mesh, Unity Mesh API with LOD Group); Godot via ArrayMesh or SurfaceTool in a tool script.

## Check
Grow 6 seeds in a row and look at them black against the sky. You should be able to name the species and not find a copy.
