import sys; sys.path.insert(0, "/home/claude/kit")
import numpy as np, cairocffi as cairo, cv2
from bro import W, H, ME, label
from locations import loc, FG, LOCS
from anim import actor, shadow
tiles = []
for i, name in enumerate(LOCS):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    loc(c, name, 1.0)
    shadow(c, 540, 1820, 150); actor(c, "kid", ME, 540, 1820, 0.95, [(0, dict(exp="happy"))], 1.0)
    FG(c, name, 1.0); label(c, name.upper(), "", 1.0)
    s.flush(); tiles.append(cv2.resize(np.ndarray((H, W, 4), np.uint8, buffer=s.get_data())[:, :, :3].copy(), (270, 480)))
cv2.imwrite("/home/claude/Locations.png", np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:])]))
