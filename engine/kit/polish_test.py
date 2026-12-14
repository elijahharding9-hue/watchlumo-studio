import sys, time; sys.path.insert(0, "/home/claude/kit")
import numpy as np, cairocffi as cairo, cv2
from bro import W, H, ME, MUM, label
from locations import loc, FG, GY
from anim import actor, shadow
from polish import floor_ao, new_layer, composite_chars, finish
def scene(name, polished):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    loc(c, name, 1.0)
    if polished: floor_ao(c, GY if name in ("bedroom", "kitchen", "classroom", "corridor", "supermarket") else 1350)
    if polished:
        ls, lc = new_layer(); cc = lc
    else: cc = c
    shadow(cc if not polished else c, 420, 1820, 150); actor(cc, "kid", ME, 420, 1820, 0.95, [(0, dict(exp="happy"))], 1.0)
    shadow(cc if not polished else c, 760, 1830, 150); actor(cc, "mom", MUM, 760, 1830, 0.9, [(0, dict(exp="happy"))], 1.0, seed=1)
    s.flush(); img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    if polished:
        img = composite_chars(img, ls); t0 = time.time(); img = finish(img)
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    FG(c2, name, 1.0); label(c2, "AFTER" if polished else "BEFORE", "AFTER", 1.0); s2.flush()
    return cv2.resize(img[:, :, :3], (360, 640))
t = time.time()
rows = [np.hstack([scene(n, False), scene(n, True)]) for n in ("bedroom", "park")]
print("time", time.time() - t)
cv2.imwrite("/home/claude/Polish Before After.png", np.hstack(rows))
