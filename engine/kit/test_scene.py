"""Step 6: test scene using the whole kit (cast, views, walk, actions, faces, set pieces, moods). Silent, ~8s, 1080x1920."""
import sys, subprocess, math; sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from pieces import wall, floor, window, sofa, floor_lamp, tv, plant, picture, drawers, wall_clock
from styles import kid, STYLES
from woman import mom, MOM
from side import draw as side_draw
from moods import mood

W, H, FPS = 1080, 1920, 30
FLOOR = 1560
KID = dict(STYLES["A  Bold cartoon"])

def set_layer(tv_state):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    wall(c, 0, 0, W, FLOOR, "stripes", "#f3e3c8", "#ead6b4"); floor(c, 0, FLOOR, W, H, "wood")
    window(c, 820, 600, 1.1, "night", "#e85d8a"); picture(c, 560, 470, 0.9, "family"); wall_clock(c, 560, 300, 1.0, 11, 50)
    tv(c, 290, FLOOR - 20, 0.75, tv_state, wall_mount=True); drawers(c, 290, FLOOR - 20, 1.0, n=2, w=380, h=150)
    floor_lamp(c, 60, FLOOR + 10, 0.95, on=True); plant(c, 1020, FLOOR + 20, 0.9)
    s.flush(); return s

def to_np(s):
    s.flush(); return np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()

LIGHTS = [(60, FLOOR + 10 - 400, 190), (820, 600, 170), (290, FLOOR - 20 - 0.75 * 400, 160)]

def frame(t, base_cosy, base_static):
    if t < 3.2:     # shot 1: cosy night, kid walks in, mom waves
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        z = 1.0 + 0.03 * t / 3.2; c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        c.set_source_surface(base_cosy, 0, 0); c.paint()
        sofa(c, 600, FLOOR + 30, 1.0)
        c.save(); c.translate(560, FLOOR + 60 - 960); mom(c, MOM, "happy", "front", ) if False else mom(c, MOM, "happy"); c.restore()
        kx = -160 + 600 * min(1, t / 2.6)
        mode_t = t if t < 2.6 else 2.6
        c.save(); c.translate(kx, FLOOR + 70); c.translate(0, -1250); side_draw(c, "kid", KID, 0, mode_t, "walk", ground=1250); c.restore()
        return mood(to_np(surf), "cosy", LIGHTS)
    if t < 5.6:     # shot 2: TV goes to static, lights turn scary, both freeze
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        sh = 10 * math.sin(t * 60) * max(0, 1 - (t - 3.2) / 0.6)
        c.translate(sh, 0); c.set_source_surface(base_static, 0, 0); c.paint(); sofa(c, 600, FLOOR + 30, 1.0)
        c.save(); c.translate(560, FLOOR + 60 - 960); mom(c, MOM, "shocked"); c.restore()
        c.save(); c.translate(160, FLOOR + 70 - 850); kid(c, KID, "shocked", "front", dict(L=(130, 175, False), R=(130, 175, False))); c.restore()
        return mood(to_np(surf), "scary", LIGHTS[2:])
    # shot 3: close-up on the kid, scared
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    k = (t - 5.6) / 2.4; z = 2.6 + 0.5 * k; jx = 4 * math.sin(t * 47); jy = 3 * math.cos(t * 39)
    c.translate(W / 2 + jx, H * 0.42 + jy); c.scale(z, z); c.translate(-(160 + 304), -(FLOOR + 70 - 850 + 350 - 80))
    c.set_source_surface(base_static, 0, 0); c.paint()
    c.save(); c.translate(160, FLOOR + 70 - 850); kid(c, KID, "scared", "front"); c.restore()
    return mood(to_np(surf), "scary", [])

if __name__ == "__main__":
    cosy, static = set_layer("on"), set_layer("static")
    dur = 8.0
    if len(sys.argv) > 1:
        for tt in map(float, sys.argv[1:]):
            cv2.imwrite(f"/tmp/ts_{tt}.png", cv2.resize(frame(tt, cosy, static)[:, :, :3], (W // 3, H // 3)))
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/Kit Test Scene.mp4"], stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)):
        p.stdin.write(frame(f / FPS, cosy, static).tobytes())
    p.stdin.close(); p.wait()
