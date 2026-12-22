"""Hook kit: frame 1 must SHOW the impossible claim, not just say it.

Split-screen contrast (the 2027 video): the two halves of the claim side by side, the title as the seam.

    from hookkit import make_view, split_hook
    view = make_view(world, people, before=BUBS.clear)            # renders the world from any camera
    hook = split_hook(view, top=(ISX, 1150, .72), bottom=(TBX + 20, 1260, 1.0),
                      title=("SOMEONE IS ALREADY", "LIVING IN 2027"), top_tag=("KIRITIMATI", "#ffd23f"),
                      bottom_tag=("YOU: STILL 2026", "#ff8a8a"))
    # in frame(i):  if t < HOOK_T: return hook(t)     and for the loop:  if t >= END - .65: return hook(t - END)

Other hook patterns to reach for (pick the one that makes the claim visible in frame 1):
  before/after split, a giant number filling the screen, the impossible moment already happening (mid-action),
  a phone/screen showing the shocking line, a close-up reaction with the cause visible behind.
"""
import types
import numpy as np
from y3026 import cairo, OLC, H_, outline_text
from earth import tag

W, H = 1080, 1920

def make_view(world, people, before=None):
    def view(t, cx, cy, z, sy=960):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
        c.translate(540, sy); c.scale(z, z); c.translate(-cx, -cy); V = types.SimpleNamespace(x=cx, y=cy, z=z, rot=0)
        if before: before()
        world(c, t, V); people(c, t, V); s.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    return view

def _rr(c, x0, y0, x1, y1, r):
    import math
    c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2); c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()

def split_hook(view, top, bottom, title, top_tag=None, bottom_tag=None, seam=905, overlay=None):
    """top/bottom = (cam_x, cam_y, zoom) for each half. Returns f(t) -> BGRA frame."""
    def f(t):
        img = view(t, top[0], top[1], top[2], seam // 2 + 18); img[seam:] = view(t, bottom[0], bottom[1], bottom[2], (seam + H) // 2)[seam:]
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        c.set_source_rgb(*OLC); c.rectangle(0, seam - 9, W, 18); c.fill()
        _rr(c, 30, seam - 115, 1050, seam + 125, 40); c.set_source_rgba(*H_("#10142e"), .96); c.fill()
        outline_text(c, title[0], 540, seam - 20, 70, "#ffffff", 12); outline_text(c, title[1], 540, seam + 85, 84, "#ffd23f", 16)
        if bottom_tag: tag(c, 540, seam + 173, bottom_tag[0], 1.0, 44, bottom_tag[1])
        if top_tag: tag(c, 540, 56, top_tag[0], 1.0, 40, top_tag[1])
        if overlay: overlay(c, t)
        s.flush(); return img
    return f
