# Pictures from many spots, for Blender. Same spot format as look.cjs, in Blender units (Z is up).
#   blender -b your_scene.blend --python look.py -- out_folder "x,y,z>lx,ly,lz@fov" ...
# Prints the brightness of each picture and warns when one is black, white or empty.
import bpy, sys, math, os
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
out, spots = args[0], args[1:]
os.makedirs(out, exist_ok=True)
scn = bpy.context.scene
data = bpy.data.cameras.new("check_cam")
cam = bpy.data.objects.new("check_cam", data)
scn.collection.objects.link(cam)
scn.camera = cam
data.sensor_fit = "VERTICAL"

for i, s in enumerate(spots):
    way, _, fov = s.partition("@")
    a, b = [Vector([float(n) for n in p.split(",")]) for p in way.split(">")]
    cam.location = a
    cam.rotation_euler = (b - a).to_track_quat("-Z", "Y").to_euler()
    data.angle = math.radians(float(fov or 62))
    path = os.path.join(out, f"spot_{i:02d}.png")
    scn.render.filepath = path
    bpy.ops.render.render(write_still=True)
    img = bpy.data.images.load(path)
    px = img.pixels[:]
    light = sum(px[j] + px[j + 1] + px[j + 2] for j in range(0, len(px), 4 * 97)) / (3 * len(range(0, len(px), 4 * 97))) * 255
    note = "TOO DARK: is something broken?" if light < 8 else "TOO BRIGHT" if light > 235 else ""
    print(f"{s} -> {path} brightness {light:.0f} {note}")
    bpy.data.images.remove(img)

bpy.data.objects.remove(cam)
