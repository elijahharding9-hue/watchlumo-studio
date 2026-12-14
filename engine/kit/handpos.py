"""Find where a character's hands land (so props can be held exactly). Renders once with marker gloves."""
import numpy as np, cairocffi as cairo, cv2
from anim import actor
_cache = {}
def hands(kind, st, x, fy, sc, pose, exp="happy", view="front"):
    """Returns {'L': (x,y), 'R': (x,y)}: L = viewer-left hand, R = viewer-right hand."""
    key = (kind, id(st), x, fy, sc, repr(pose), view)
    if key in _cache: return _cache[key]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    actor(c, kind, dict(st, gloves=(0, 1, 0)), x, fy, sc, [(0, dict(exp=exp, view=view, pose=pose))], 0.0)
    s.flush(); a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())
    m = ((a[:, :, 1] > 220) & (a[:, :, 0] < 40) & (a[:, :, 2] < 40)).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(m)
    blobs = sorted([tuple(cent[i]) for i in range(1, n) if stats[i, 4] > 50], key=lambda p: p[0])
    out = dict(L=blobs[0], R=blobs[-1]) if blobs else dict(L=None, R=None)
    _cache[key] = out; return out
