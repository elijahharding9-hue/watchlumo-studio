import sys, subprocess, math
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cairocffi as cairo, cv2
from bro import W, H, ME, label, zoomto, ease
from doors import hallway_home, portal_door, kid
from locations import loc, GY
from anim import actor, shadow
from fx import sparkles, dust
from polish import floor_ao, new_layer, composite_chars, finish
import side
END = 5.2
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); layer = []
    c.save()
    if t < 1.7:      # A: behind him, the door swings open onto a beach
        k = t / 1.7; z = 1.0 + 0.12 * ease(k); zoomto(c, z, 540, min(1250, 1920 - 960 / z))
        hallway_home(c, t); floor_ao(c, GY)
        portal_door(c, 540, GY + 30, 1.05, lambda cc, tt: loc(cc, "beach", tt), open_k=ease(min(1, max(0, (t - 0.3) / 0.9))), t=t)
        sparkles(c, 540, 1100, t, 6, 260)
        w = ease(min(1, max(0, (t - 1.0) / 0.7))); fy = 1900 - 150 * w; sc = 1.05 - 0.2 * w; bob = 10 * abs(math.sin(t * 9)) * w
        layer.append(lambda cc: (shadow(cc, 540, fy, 150 * sc), actor(cc, "kid", ME, 540, fy - bob, sc, [(0, dict(exp="idle", view="back"))], t)))
        lbl = ("YOU OPEN YOUR BEDROOM DOOR...", "DOOR...")
    elif t < 3.4:    # B: side on, he walks through the doorway and out onto the sand
        k = (t - 1.7) / 1.7
        loc(c, "beach", t)
        portal_door(c, 330, 1700, 0.9, lambda cc, tt: loc(cc, "bedroom", tt), 1.0, t=t, glow=False)
        x = 330 + 520 * k
        def walker(cc, x=x):
            sc = 0.82; cc.save(); cc.translate(x, 1700); cc.scale(sc, sc); cc.translate(-x, -1700)
            side.draw(cc, "kid", ME, x, t * 1.15, "walk", "happy", 1700); cc.restore()
        layer.append(lambda cc: (shadow(cc, x, 1700, 120), walker(cc)))
        layer.append(lambda cc: dust(cc, x - 40, 1700, ((t * 2.3) % 1), 90, seed=int(t * 2.3)))
        lbl = ("...AND WALK STRAIGHT ONTO A BEACH", "BEACH")
    else:            # C: front on, he lands in Hawaii, door behind him
        k = (t - 3.4) / 1.8; z = 1.25 - 0.15 * ease(k); zoomto(c, z, 540, min(1240, 1920 - 960 / z))
        loc(c, "beach", t)
        portal_door(c, 260, 1600, 0.8, lambda cc, tt: loc(cc, "bedroom", tt), 1.0, t=t, glow=False)
        layer.append(lambda cc: (shadow(cc, 640, 1800, 150), actor(cc, "kid", ME, 640, 1800, 0.95, [(3.4, dict(exp="happy", pose=dict(L=(150, 165, False), R=(150, 165, False)), jump=120))], t)))
        lbl = ("HAWAII!", "HAWAII!")
    m = c.get_matrix(); c.restore(); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    ls, lc = new_layer(); lc.set_matrix(m)
    for d in layer: d(lc)
    img = finish(composite_chars(img, ls))
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    lt = 0 if t < 1.7 else (1.7 if t < 3.4 else 3.4); label(c2, lbl[0], lbl[1], (t - lt) / 0.25 if lt > 0 else 1.0); s2.flush()
    return img
cv2.imwrite("/tmp/dt.png", np.hstack([cv2.resize(frame(t)[:, :, :3], (270, 480)) for t in (0.4, 1.3, 2.0, 2.9, 3.7, 4.6)]))
if len(sys.argv) > 1:
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/Door Walk Test.mp4"], stdin=subprocess.PIPE)
    for f in range(int(END * 30)): p.stdin.write(frame(f / 30).tobytes())
    p.stdin.close(); p.wait()
