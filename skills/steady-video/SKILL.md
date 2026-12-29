---
name: steady-video
description: How to find and remove flicker, shimmer, crawling and boiling in a rendered fly-through - what causes each kind, what to change in the scene, how to measure it, and a tool that averages every surface with itself across frames using depth and the camera path. Use before delivering any rendered animation, and whenever a video glitters, buzzes or looks alive in the distance although every still looks fine.
---

# Steady video

*For offline fly-throughs. A still hides this problem completely: always judge a clip by playing it.*

## Know which kind you have
| You see | Cause | Fix in the scene |
|---|---|---|
| Sparkle on far roofs, trees, roads | things smaller than a pixel, bright next to dark | fade far materials to a middle tone; merge or thin far objects; pixel filter 1.6 |
| Highlights that run along ribs, rails, fins | shiny surface mirrors many small lamps | bake the light, make the surface matte (coloured-facade-light) |
| Boiling patches in shade | too few samples, and noise removal guesses anew each frame | more samples; a new random seed for every frame, then the tool below |
| A pattern that stays on the screen while the world moves | the same random seed on every frame | animate the seed |
| Two surfaces fighting | faces at the same height | merge, or 5 mm apart |
| Paving or grass that crawls | texture finer than a pixel | fade the detail with distance (lawns, stone-paving) |

Do the scene fixes first. No filter repairs a mirror full of lamps.

## Then hold every surface still
1. Render the clip with a **depth file for each frame** (32-bit EXR, one channel) and write the camera of each frame to JSON. `blender-kit/tools/steady_video.py` has `camera_json()`.
2. `python3 steady_video.py score CLIP.mp4 DEPTH CAMERA.json` tells how much the same spot changes from one frame to the next, on a scale of 0 to 255. Under 2 looks calm. Over 4 people notice.
3. `python3 steady_video.py hold IN.mp4 DEPTH CAMERA.json OUT.mp4` looks up each pixel's 3D place in the three frames before and after and averages them. Texture stays where it is and noise goes.
4. Score again, by region if you can: ground, main subject, far city.

It keeps moving things and real changes of light from the current frame, softens nothing at outlines, and works round the join of a looping clip.

## Traps
- Ordinary temporal denoisers do not know the camera and leave trails behind edges.
- Averaging outlines makes them jagged. The tool gives them half the weight and keeps them inside the colours of this frame.
- Depth at half precision runs out far away. Use 32-bit when the view is longer than 1 km.
- Glass and water have the depth of their surface, not of what you see in them. They gain little. Keep their waves slow.

## Biggest problem found, and the fix
**The distance buzzed and every still looked fine.** 39,000 far buildings, each smaller than a pixel, white roofs against dark walls, 16 samples. Changing the far scene (city-distance-and-haze) took the score from 4.7 to 1.8. Holding surfaces took it to 1.6 and the main facade from 6.1 to 2.3, together with baked light. Over the whole picture the tool alone went from 3.9 to 1.9, in two and a half minutes for 241 frames.

## Adapting to your tool
- **three.js / WebGL / WebGPU**: temporal anti-aliasing with motion vectors does the same live; specular anti-aliasing from normal variance for shiny ribs.
- **Blender** (the reference build): Depth pass to a File Output node, then the tool.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: write depth and camera from the offline capture and use the same tool.
- **Game engines**: Unreal Movie Render Queue with temporal samples and warm-up frames; Unity Recorder with accumulation.

## Check
Play the clip at full size three times, looking once at the far third, once at the main subject, once at the ground. Then at quarter speed.
