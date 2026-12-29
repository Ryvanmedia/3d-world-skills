"""steady_video.py - take the flicker out of a rendered fly-through without smearing it. Needs numpy, opencv-python, OpenEXR and ffmpeg.

    python3 steady_video.py hold  IN.mp4 DEPTH_DIR CAMERA.json OUT.mp4       # average every surface with itself over 7 frames
    python3 steady_video.py score CLIP.mp4 [CLIP2.mp4 ...] DEPTH_DIR CAMERA.json   # how much a surface changes from frame to frame (lower is steadier)

DEPTH_DIR holds one depth file per frame, d_0001_Depth.exr ... (Blender: compositor File Output of the Depth pass, 32-bit, black and white).
CAMERA.json is a list, one entry a frame: {"p": [x, y, z], "r": [[3x3 world rotation]], "f": focal length in pixels}. camera_json() below writes it from Blender.
Works because the true 3D place of every pixel is known: the same spot is looked up in the neighbour frames, so texture stays and only noise goes.
Limits: things that move by themselves (water, flags, cars that drive) are kept from the current frame; mirrors and glass gain little."""
import sys, json, subprocess, glob, re, numpy as np

def camera_json(path, scene=None):
    """run inside Blender: the exact camera of every frame"""
    import bpy
    sc = scene or bpy.context.scene; cam = sc.camera; W = sc.render.resolution_x; out = []
    for f in range(sc.frame_start, sc.frame_end + 1): sc.frame_set(f); m = cam.matrix_world; out.append(dict(p=list(m.translation), r=[list(r) for r in m.to_3x3().normalized()], f=cam.data.lens / cam.data.sensor_width * W))      # sensor fit horizontal
    json.dump(out, open(path, 'w'))

def main():
    import cv2, OpenEXR
    mode = sys.argv[1]; clips = sys.argv[2:-2] if mode == 'score' else [sys.argv[2]]; D, C = (sys.argv[-2], sys.argv[-1]) if mode == 'score' else (sys.argv[3], sys.argv[4])
    probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', clips[0]], capture_output=True, text=True).stdout.strip().split(','); W, H, rate = int(probe[0]), int(probe[1]), probe[2]
    CAM = [(np.array(c['p']), np.array(c['r']), float(c['f'])) for c in json.load(open(C))]; files = sorted(glob.glob(D + '/*.exr')); yy, xx = np.mgrid[0:H, 0:W].astype(np.float64); cache = {}
    def read(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
    def depth(i):
        if i not in cache:
            if len(cache) > 9: cache.pop(next(iter(cache)))
            z = list(OpenEXR.File(files[i]).channels().values())[0].pixels.astype(np.float32); cache[i] = np.minimum(z if z.ndim == 2 else z[..., 0], 2e5)
        return cache[i]
    def world(i, z): p, R, F = CAM[i]; d = np.stack([(xx + .5 - W / 2) / F, -(yy + .5 - H / 2) / F, -np.ones_like(xx)], -1); return p + (d * z[..., None]) @ R.T
    def project(X, j): q, R, F = CAM[j]; v = (X - q) @ R; z = np.minimum(v[..., 2], -1e-3); return (W / 2 - F * v[..., 0] / z - .5).astype(np.float32), (H / 2 + F * v[..., 1] / z - .5).astype(np.float32), -z
    V = [read(p) for p in clips]; N = len(V[0]); assert N == len(CAM) == len(files), f'{N} pictures, {len(CAM)} cameras, {len(files)} depth files'
    if mode == 'score':
        R = [[] for _ in V]
        for i in range(0, N - 1, 5):
            z = depth(i); u, v, ze = project(world(i, z), i + 1); zj = cv2.remap(depth(i + 1), u, v, cv2.INTER_NEAREST); ok = (np.abs(zj - ze) < .01 * ze + .1) & (u > 2) & (u < W - 3) & (v > 2) & (v < H - 3)
            for q, S in enumerate(V): R[q].append(np.abs(cv2.remap(S[i + 1], u, v, cv2.INTER_CUBIC).astype(np.float32) - S[i].astype(np.float32)).mean(2)[ok].mean())
        for p, r in zip(clips, R): print(p, 'mean change of the same spot between frames, 0 to 255:', round(float(np.mean(r)), 2))
        return
    V = V[0]; loop = np.abs(V[0].astype(int) - V[-1].astype(int)).mean() < 3; K = np.ones((3, 3), np.uint8); span, sig = 3, 30.; enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', rate, '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[5]], stdin=subprocess.PIPE)
    for i in range(N):
        z = depth(i); X = world(i, z); cur = V[i].astype(np.float32); low = cv2.GaussianBlur(cur, (0, 0), 1.8); acc = cur.copy(); ws = np.ones((H, W), np.float32); edge = cv2.dilate(((cv2.dilate(z, K) - cv2.erode(z, K)) > .03 * z + .3).astype(np.uint8), K) > 0; lo, hi = cv2.erode(cur, K), cv2.dilate(cur, K); ew = np.where(edge, .45, 1.).astype(np.float32)      # outlines keep their own smoothing
        for k in [q for q in range(-span, span + 1) if q]:
            j = i + k
            if j < 0 or j >= N:
                if not loop: continue
                j %= N - 1
            u, v, ze = project(X, j); zj = cv2.remap(depth(j), u, v, cv2.INTER_NEAREST, borderValue=0); ok = (np.abs(zj - ze) < .02 * ze + .25) & (u > 1) & (u < W - 2) & (v > 1) & (v < H - 2); J = cv2.remap(V[j], u, v, cv2.INTER_CUBIC).astype(np.float32); J = np.where(edge[..., None], np.clip(J, lo, hi), J)
            e = np.abs(cv2.GaussianBlur(J, (0, 0), 1.8) - low).max(2); w = (np.exp(-(e / sig) ** 2) * ok * (1. - .12 * (abs(k) - 1))).astype(np.float32) * ew; acc += J * w[..., None]; ws += w      # a real change of light is kept: it does not match its neighbours
        enc.stdin.write(np.clip(acc / ws[..., None] + .5, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); print('done', N, 'frames')
if __name__ == '__main__': main()
