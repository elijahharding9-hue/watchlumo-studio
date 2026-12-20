"""16:9 version of the kit. Virtual canvas 1920 wide, floor near y=1600, visible window y 840..1920. Import this BEFORE anything else."""
import sys; sys.path.insert(0, "/home/claude/kit")
import bro; bro.W, bro.H = 1920, 1920
import numpy as np, cv2, cairocffi as cairo
import moonv as M
OY, FW, FH = 840, 1920, 1080
def lit(c, draw, mul=(.62, .52, .5), rim=None):
    L = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH); k = cairo.Context(L); k.translate(0, -OY); draw(k); L.flush()
    p = np.ndarray((FH, FW, 4), np.uint8, L.get_data()).astype(np.float32); p[:, :, :3] *= np.array(mul, np.float32); q = np.clip(p, 0, 255).astype(np.uint8).copy()
    c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(q).cast("B"), cairo.FORMAT_ARGB32, FW, FH, FW * 4), 0, OY); c.paint()
M.lit = lit
def camera(img, move, k):
    if move == "hold": return img
    e = M.ease(k); z, dx, dy = 1.0, 0., 0.
    if move == "push": z = 1 + .06 * e
    elif move == "pull": z = 1.06 - .06 * e
    elif move == "crash": z = 1 + .22 * M.ease(min(1, k * 2.2))
    elif move in ("pan_r", "pan_l"): z = 1.06; s = 1 if move == "pan_r" else -1; dx = s * (44 - 88 * e)
    mx, my = FW * (z - 1) / 2, FH * (z - 1) / 2
    return cv2.warpAffine(img, np.float32([[z, 0, -mx + dx], [0, z, -my + dy]]), (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def render(fn, lt, k, move, over=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH); c = cairo.Context(s); c.set_line_join(1); c.translate(0, -OY); fn(c, lt, k); s.flush()
    img = np.ascontiguousarray(camera(np.ndarray((FH, FW, 4), np.uint8, buffer=s.get_data()).copy(), move, k))
    if over: s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, FW, FH, FW * 4); c2 = cairo.Context(s2); c2.set_line_join(1); c2.translate(0, -OY); over(c2); s2.flush()
    return img
