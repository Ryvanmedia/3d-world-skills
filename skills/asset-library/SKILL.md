---
name: asset-library
description: How to save every finished 3D asset so the next scene starts from it - one folder per asset with a clean model, preview, facts and licence, one index a person or an AI can search, and rules for size and versions in git. Use when a scene is finished, when an asset turned out well, and at the start of a new scene before building anything.
---

# Asset library

*Skills say how to make a thing. The library holds the thing.*

## One asset, one folder
```
cars/electric-fastback/
  model.glb        opens anywhere: web, engines, Blender
  model.blend      the same with its full node materials, for Blender
  preview.jpg      800 × 600, three-quarter view, same light for all
  asset.json       the facts below
```
`asset.json`: name, kind, size in metres, faces, what +x means (the nose), where it came from, licence, credit line, which skill made it, version, notes on what is still weak.

## Rules for the model
1. Metres. Origin on the ground, in the middle of the base. z up in Blender, y up in glTF. Front toward +x.
2. Clean: one or few objects, no lamps or cameras, no unused materials, no links to files elsewhere.
3. Colour that should vary is a parameter (instance attribute `icol`), with a sensible default.
4. Seeds are saved. For a grown tree the seed and species are the real asset; the mesh is a copy.
5. A material can be an asset too: lawn, water, paving. Save it on a sample plane.

## One index
`index.json` lists every asset with folder, kind, tags, faces, size and licence. `README.md` shows the previews in a table. Both are written by a script, never by hand, so they cannot be wrong.

## Git and size
- Every new version of a model stays in the git history for ever. Below about 1 GB plain git is fine if assets are saved when they are finished, not while they change. Beyond that use Git LFS for `*.glb` and `*.blend`.
- Keep one asset under 50 MB. Compress .blend files, use JPEG for colour textures, 2k is enough for props.
- Do not keep shop-licensed files in a repo that others can read.

## Working with it
- **Start of a scene:** search the index first. Use what is there, even if it is only 80% right, and improve it.
- **End of a scene:** go through the scene list. Save what is new or better. If it replaces something, raise the version and say what changed.
- **Never delete an asset that a delivered scene used.** Mark it as old.

## Biggest problem found, and the fix
**The best assets lived inside one 400 MB scene file.** They had names like Mesh_42 and positions of that place. Getting one out took longer than making it again. Saving each at the origin, with a name and a preview, on the day it is approved costs five minutes.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: load `model.glb` directly; run it through a compressor for the web.
- **Blender** (the reference build): append from `model.blend`, or mark the objects as assets and add the folder as an asset library.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: import glTF, read `asset.json` for size and front.
- **Game engines**: import the glTF or FBX and rebuild the material from the skill it names.

## Check
Give the library to someone who was not there. They can find a car, know its size and licence, and put it into an empty scene in five minutes.
