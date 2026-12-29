---
name: licensed-models
description: How to find 3D models, scans and textures you may legally use in commercial work, how to check the licence, what to refuse, and how to keep the credits - with cleaning steps after import. Use before downloading any model for a client scene, and whenever something should come from a library instead of being modelled by hand.
---

# Licensed models

*Not legal advice. It is the routine that has kept commercial scenes clean.*

Some things are faster and better downloaded: cars, signals, benches, bins, hydrants, shrubs, rock scans. Main subjects, plants in number and anything with a brand are better made.

## What you may use
| Licence | Commercial | Credit | Notes |
|---|---|---|---|
| CC0 / public domain | yes | no, but note it | first choice |
| CC BY 4.0 | yes | **yes, wherever the work is shown** | say if you changed it |
| CC BY-SA | risky | yes | your scene may have to carry the same licence: avoid |
| CC BY-NC, "editorial", "personal use" | **no** | | refuse, however good it is |
| Shop licence | by its text | by its text | usually no sharing of the file itself, not even in a repo others can read |

Extra tags count: "NoAI" means it may not go into an AI tool, also not as part of a video.

## Steps
1. **Read the licence on the maker's own page,** not on a mirror or a search result. Note page, maker, licence and date.
2. **Look at the thing itself.** A model of a real car, chair or character is not free because the file is. The shape and badge belong to the maker of the original. Take generic designs only.
3. **Prefer** CC0 libraries for scans and textures. For vehicles and props look for CC BY with a real maker's page.
4. **After import:** right size in metres, base at zero, front toward +x, doubled vertices welded, normals fixed, materials renamed or replaced by yours, textures at a sane size, plates and badges removed.
5. **Write the credit at once** into the asset's own file and into one credits list for the project. Credits written at the end have holes.
6. **Deliver the credits list with the work** and tell the client where it has to appear.

Credit line: `"Model title" by Maker, page address, CC BY 4.0, modified.`

## Traps
- "Free download" is a price, not a licence.
- A model re-uploaded by someone else under a free licence is not free. No source page, no history: leave it.
- Big mirror collections carry a licence field that can be wrong. Check a sample at the source, and every one you use.

## Biggest problem found, and the fix
**The first good-looking free car was under a non-commercial licence and copied a famous make.** Two reasons to refuse, both invisible in the picture. Reading the page first took a minute. Taking it out of a finished film would have taken a day.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: glTF, compressed, with an `extras` field for licence and credit.
- **Blender** (the reference build): glTF import; put licence and credit into the object's custom properties, so they travel with it.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: keep a JSON next to each asset.
- **Game engines**: a licence column in the asset table; engine shops have rules of their own about use outside that engine.

## Check
Take any object in the scene and name its maker and licence in under a minute. If you cannot, take it out.
