---
name: fur-rugs
description: How to make real-looking fur in code - bear, polar bear, fox, wolf, cowhide, reindeer, sheepskin and more - as rugs, with hairs that stand up, lie the way they grew and make a ragged edge, in any 3D tool or engine. Use whenever a room, cabin, tent or throne needs a rug or a pelt, when a rug looks like a flat printed picture, and as the start for any other fur, such as throws, collars, moss or thick carpet.
---

# Fur

*For fur rugs and pelts drawn as standing hair with shell layers; the numbers came from a real-time engine and should be tuned to your own scale and renderer.*

A photo of fur on a flat box stays a photo. Here every hair stands. A scene file can ask for a rug in one line, for example:

`{"type": "furrug", "at": [x, floor, z], "turn": 90, "fur": "brownbear", "wide": 195, "deep": 235, "seed": 4}`

Centimetres, "at" is the middle, the neck points to -z. In a dim cabin tell it so, so it takes the right light.

| Kind | What it is |
|---|---|
| black bear, brown bear, polar bear, bison, cowhide, black cow, reindeer, whitetail, sheepskin | One whole hide in the shape of the animal, without a head. Leave the size out for its natural size |
| red fox, silver fox, arctic fox, wolf, coyote, lynx, beaver, raccoon | Sewn from many pelts, as furriers do it. Any size: these are the ones for under a sofa group or a dining table |

**When a house has several rugs, give each another animal and another seed**: the seed moves the patches, the outline and the shades. Two identical rugs are what the eye catches first.

## How it is made (shell texturing)
1. **Layers.** The rug is drawn 9 times on a phone and 17 times on a computer, each a little higher. A layer keeps only the hairs that reach that far (an alpha mask per layer). Short hair such as cow needs 4 to 6.
2. **One picture of strands**, 512 dots for 70 cm. Each strand lies down: low at the root, high at the tip, 2 to 5 cm long. Long strands are what makes it fur. Round dots make it carpet.
3. **The same picture again, 4.3 times larger**, for the locks that hairs stand together in, with partings between them.
4. **The way it grew.** On a hide the picture is laid out in rays from the neck, so hair runs down the back and out over the legs. It is worked out once with the shape and costs nothing later.
5. **Dark at the root, light at the tip**, and at the edge measured against the shorter hairs there. Otherwise a dark line runs round the whole rug.
6. **Edge.** Hairs get shorter toward it, each by its own amount.
7. **Pelts:** each has its own shade, a dark band down the back that fades at both ends, and a thin shadow at the seams. Neighbouring rows are moved by half a pelt.
8. **Patches** of a cow have a hairy border, worked out per dot, however few corners the shape has.

## A new fur
Keep a table of furs and copy the closest line: hide or width of a pelt, colour of the back, colour of the sides, length of the hair in metres. For another outline add half of it to a table of hide outlines, from the neck round to the tail; the other half is mirrored.

## Biggest problem found, and the fix
**It looked like carpet.** The first hairs were cones seen from above, so the rug was full of dots and the pelts were stripes. Strands that lie down, and locks, made it fur in one step.
**White cow patches came out brown, brown bears red, the polar bear grey.** The material had vertex colours turned on while its own recipe already used the colour, so every colour was multiplied by itself. When all colours are too dark and too strong at once, look for that.
**Lynx spots stood in rows, black as ink.** The noise repeated every 28 cm, and each spot was at full strength. A pattern has to be larger than the thing it is on, and hair softens every edge: half strength is enough.
**A hide disappeared under a sofa.** A hide needs a free spot of 2 x 2.4 m. Under furniture use sewn pelts, which stick out all round.
Not solved: from a height of 20 cm, straight along the floor, you can see the layers.

## Seen along the floor
From a low camera the layers showed as steps. There every spot now reaches a little higher or lower, by more than one layer, and the smoothing over time (temporal anti-aliasing) blends them into hair. Only at a flat angle: from above, the noise would be seen.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): the rug mesh drawn as instanced shells, each with a height uniform; a node material masks strands and shades root to tip.
- **Blender**: Hair curves (Geometry Nodes hair assets) on the rug mesh, combed from the neck, with the Principled Hair BSDF; or shells with Solidify/Array and an alpha-masked texture for a cheap look.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: shell rendering with instanced layers and a per-layer offset in the vertex shader, a strand mask and a flow-direction texture in the fragment shader; jitter layers per pixel and resolve with TAA.
- **Game engines**: Unreal Groom for real strands, or a shell material; Unity and Godot have no ready fur system, so write a shell shader (Shader Graph or a Godot shader with multiple passes or MultiMesh layers).

## Check
From standing height at 2 m, then crouched at 60 cm: you look into the hair, the edge is ragged, light runs along the strands. Then all rugs of the house one after another: no two the same.
