---
name: movie-shots
description: How to write a scene with cast, acting, events and film camera angles, check it, and export clips and prompts for AI video tools, in any 3D tool or engine. Use whenever someone asks for a shot, scene, camera angle, storyboard, shot list, drone view, close-up, reference clip or video of something happening, even in a few casual words.
---

# Movie shots

*For describing shots in words and letting the camera position be worked out. The numbers came from a real-time engine; tune them to your own scale and renderer.*

A scene is one small data file. You say who, where, what happens and the kind of shot. The camera position is worked out. Keep a full guide of every word the scene file accepts, printed by one help command.

## The maker's own scene, no presets
Someone who asks for a film tool wants **their** scene. Do not ship ready-made scenes, and do not turn an example they give into one. Give them people to put down, plain lines for what those people do, and their own camera views. An AI writes the same lines, nothing else.

## Steps
1. If the place does not exist, build it first (new-world).
2. Put the people where the scene starts and give them names.
3. Write what happens as lines, in order (below), and choose the shots.
4. Run your scene checker, then render one picture per shot, and **look at the pictures**.
5. Share a link or the clip.

For a person at a screen: a list of lines with three choices each (who, does what, to whom), a button "use the view I have now as a shot", and a button that copies everything an AI needs to know (who is there, which words exist, the format) with a box to paste its answer. When the answer is wrong, say in plain words which line and why, so it can be pasted back to the AI.

## Lines: what happens, in order
`{"who": "Man 1", "do": "shake hands with", "to": "Man 2"}`
- Lines follow each other. Nobody works out seconds or positions: the walk takes as long as it takes, and a path finder goes round walls and trees.
- A shot says which lines it shows, so when a line gets longer the cut moves with it.
- What someone holds stays in the hand until it is put away or handed over. Who is held by the shoulder walks along, side by side, 50 cm apart.

## Hands that really touch
A recorded movement never meets the other person. After it is played, bend the arm to the target: upper arm, forearm, then hand (two-bone inverse kinematics), blended in and out over about a third of a second.
- Both hands of a handshake aim for one point halfway between the two people.
- Not every body has finger bones. Work the palm out from wrist and forearm, never ask for a finger.
- At arm's length an aimed arm goes through the other person. Shorten the reach to the space there is, and lower the arm before the next touch.

## Choosing shots
Keep a fixed vocabulary of shot sizes, angles, sides and moves.
- **Start wide, go closer, end on what it means.** 3 to 6 shots, 2 to 5 seconds each.
- Change the size *and* the angle by at least 30 degrees between shots, or the cut looks like a mistake.
- Stay on one side of two people who talk.
- One movement per shot, slow. "push in" for tension, "pull out" for being alone, "orbit" for a hero, "handheld" for trouble, "still" more often than you think.
- Low makes strong, high makes small.
- Put something close to the lens in wide shots: branches, a door frame.
- Light from the side or behind.

## Acting
Keep a list of actions: stand, look, walk, run, sit, talk, wave, point and more. Give times. People with a path walk or run by their speed: 130 cm a second is an easy walk. Let someone react half a second after the event. If your people have no faces yet, film them from behind, wide or as outlines.

## For AI video tools
- Export looks: full colour, **only the subject in colour** ("focus"), or plain grey. Blurred copies the camera without the 3D look.
- Write the text prompt that goes with the clip from the scene file itself. A second prompt can turn one frame into a photo first; that photo with the clip usually works best.
- Give each cast member a description of how they look and each shot a line of what it says. That is where the real look comes from.
- Clear outlines and slow moves work better than fine detail.
- **Not known yet:** which export works best in which tool. No result has been reported. Do not claim one is best.

## Rules
- On-screen controls (buttons, joysticks, a crosshair or lock dot) never appear in a clip.
- While filming, show the picture in the shape of the film. What you see is what is saved.
- Hide the people that were put down while their doubles act. Afterwards they come back, and so does the maker's own place in the world.

## Biggest problem found, and the fix
**The camera did not know there was ground between it and the actor.** In a snowy walking scene the low full shot of the traveller lost both legs behind a snowbank, and the shot "over the shoulder" showed a hat and no shoulder. Now the camera is lifted until the feet are free, and shoulder shots stand further back with a lens of 35 mm or wider.
The price: on hilly ground a "low" shot can end up high. In that shot "front left" needed 168 cm of lift, "left" only 38. So when a low shot looks down on someone, try another side first, and stay on the same side of the walking line.
**Two people who stand close hid each other.** "Front" of one is the back of the other, so in a handshake only one man was visible. Swing the camera to at least 48 degrees off the line between them.
**The first picture after a cut was nearly black**, because the light around a new place takes a few frames to settle and the exposure was set only once. Measure it again with every frame drawn.
Still open: faces are blank, fingers do not close around things, and trees and branches between the camera and the actor are not avoided. Only your eyes catch that.

## Adapting to your tool
- **three.js / WebGL / WebGPU** (the reference build): a JSON scene file; shot words resolve to a camera position, lens and move over the cast's bounding box, then frames are rendered and encoded.
- **Blender**: one camera per shot bound to timeline markers, Track To / Damped Track constraints on the subject, focal length and DoF f-stop per camera, NLA strips for actions; a Python script can build this from the scene file.
- **Custom C++ (OpenGL / Vulkan / DirectX)**: parse the scene file, place cameras from size/angle/side rules, raycast from subject to camera to lift it out of terrain, render fixed-timestep frames to images or an encoder.
- **Game engines**: Unreal Sequencer with Cine Camera Actors and the Movie Render Queue; Unity Timeline with Cinemachine and the Recorder; Godot AnimationPlayer on Camera3D and Movie Maker mode.

## Check
Every shot: is the subject in it, is nothing in front of it, does the camera pass through a wall? Then watch it once from start to end.
