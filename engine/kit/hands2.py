"""Where a y3026 character's hands land: renders once with marker-green skin and finds the two hand blobs.
hw(kind, st, x, fy, sc, pose, face=None) -> {'L': (x, y), 'R': (x, y)} in world coords (L = viewer-left)."""
import numpy as np, cairocffi as cairo, cv2
from y3026 import A_
_cache = {}
def _find(kind, st, sc, pose, view):
    key = (kind, id(st), sc, repr(pose), view)
    if key in _cache: return _cache[key]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1600, 2200); c = cairo.Context(s)
    A_(c, kind, dict(st, skin=(0, 1, 0)), 800, 2000, sc, 0.0, "idle", pose, 0, view=view)
    s.flush(); a = np.ndarray((2200, 1600, 4), np.uint8, s.get_data())
    m = ((a[:, :, 1] > 200) & (a[:, :, 0] < 70) & (a[:, :, 2] < 70)).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(m)
    lo, hi = 1100 * sc * sc, 5200 * sc * sc
    bl = sorted([tuple(cent[i]) for i in range(1, n) if lo < stats[i, 4] < hi], key=lambda p: p[0])
    out = dict(L=(bl[0][0] - 800, bl[0][1] - 2000), R=(bl[-1][0] - 800, bl[-1][1] - 2000)) if len(bl) >= 2 else None
    _cache[key] = out; return out
def hw(kind, st, x, fy, sc, pose, face=None):
    view = "3q" if face in ("left", "right") else "front"
    h = _find(kind, st, sc, pose, view)
    if h is None: return None
    out = {}
    for k, (dx, dy) in h.items():
        if face == "left": dx = -dx
        out[k] = (x + dx, fy + dy)
    if face == "left": out = dict(L=out["R"], R=out["L"])
    return out
