---
name: render-on-a-desktop-gpu
description: How to build a heavy Blender scene on one machine and render it on another with a real graphics card - packing the file, keeping it small, a start script, watching progress, depth files, time estimates and pausing - so nobody has to click through settings. Use when the building machine is too weak to render, when a person's own computer has the better GPU, and before paying for a render farm.
---

# Render on a desktop GPU

*From rendering a town of 8,600 buildings and 6,600 cars on a laptop GPU while building it in a small cloud machine.*

## Steps
1. **Estimate first.** Render three frames that differ most and multiply. Say the time before starting. Double the pixels is double the time.
2. **Pack everything** into one .blend: images, fonts. Check for missing files before packing, not after.
3. **Make it small.** Save compressed. Re-encode lossless colour textures as JPEG at quality 88 to 90, but keep images with transparency. Instance, never duplicate. Our city went from 640 to under 400 MB.
4. **Put all settings in the file:** engine, GPU, samples, size, frames, output next to the file (`//name_`). Nobody should have to set anything.
5. **Send a small start script** that finds the GPU, starts Blender in the background (`-b file -S scene -a`) with a log file, and keeps the computer awake until it ends. The person runs one line.
6. **Pictures or film?** A picture per frame survives a crash and can go on where it stopped. A single film file is lost if it stops.
7. **Write depth for each frame** in the same run if you will steady the clip (steady-video).
8. **Watch the log,** not the screen. Count the saved frames and work out the end time. Tell the person the time, not the progress of each step.
9. **Changes to camera or frames** go in a script of a few lines. Do not send 400 MB again for a new camera.

## Settings that worked
48 samples with adaptive threshold 0.015 and noise removal; a new seed per frame; at most 5 bounces, 8 for transparent leaves; persistent data on. 12 to 19 s for a frame of 1280 × 720 on a 10-core laptop GPU, so 241 frames took an hour. The first frame takes a minute or two longer.

## Traps
- A laptop that sleeps stops the render. So does closing the lid.
- Free disk space: a depth file for each frame is 2 to 9 MB.
- The GPU build of a material can differ from the CPU one in rare nodes. Compare one frame from both.
- Never pay for a farm before one frame rendered there matches yours.

## Biggest problem found, and the fix
**The picture was judged at the size the weak machine could render.** Small test frames made cars look like soap and trees like moss, and rounds were spent on models that were fine. Render a crop at full size on the weak machine, and leave out what the crop does not show.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: a headless browser on the strong machine that steps time and saves a picture for each frame.
- **Blender** (the reference build): as above, with bpy to build and the desktop app to render.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: a command line flag for offline output with fixed time steps.
- **Game engines**: Unreal Movie Render Queue from the command line, Unity in batch mode with Recorder.

## Check
The first frame from the GPU next to the same frame from the building machine. Then the size of the output after 10 frames.
