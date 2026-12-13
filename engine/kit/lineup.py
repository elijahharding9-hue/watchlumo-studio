import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import kid, STYLES, hexc
BASE = STYLES["A  Bold cartoon"]
def v(**k):
    d = dict(BASE); d.update({kk: (hexc(vv) if isinstance(vv, str) and vv.startswith("#") and kk not in ("string", "logo", "bg") else vv) for kk, vv in k.items()}); return d
KIDS = [
    ("Main kid", v()),
    ("Curly + tee", v(hstyle="curly", hair="#1b1210", skin="#8d5a3b", outfit="tee", top="#2fbf71", logo="#ffd23f", pants="#3a3f58", shoe="#ffffff", sole="#ff6b6b")),
    ("Long hair", v(hstyle="long", hair="#e0a03a", skin="#f8d2b0", outfit="hoodie", top="#b46cf5", top2="#ffd6f0", string="#ffffff", pants="#4a6cf0", shoe="#ff8fc7")),
    ("Buzz cut + jacket", v(hstyle="buzz", hair="#2a1d16", skin="#c98d62", outfit="jacket", top="#e23b3b", top2="#ffffff", pants="#222639", shoe="#f2f2f2", sole="#333333")),
    ("Spiky", v(hstyle="spiky", hair="#1e1e24", skin="#f2c49b", outfit="tee", top="#1fb6ff", logo="#ff4d6d", pants="#f4a23a", shoe="#2b2b36", sole="#ffffff")),
    ("Bun", v(hstyle="bun", hair="#5b2a12", skin="#e7b48a", outfit="jacket", top="#ffcf3a", top2="#2e6fe0", pants="#3d3d4f", shoe="#ff3b5c")),
]
W, H = 600, 900
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 6 * 330, 840); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
for i, (lab, st) in enumerate(KIDS):
    one = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); oc = cairo.Context(one); kid(oc, st, "idle")
    c.save(); c.translate(i * 330 - 135, -110); c.scale(0.9, 0.9); c.set_source_surface(one, 0, 0); c.paint(); c.restore()
    c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(28)
    e = c.text_extents(lab); c.move_to(i * 330 + 165 - e[2] / 2, 815); c.show_text(lab)
out.write_to_png("/home/claude/Kid Lineup.png")
