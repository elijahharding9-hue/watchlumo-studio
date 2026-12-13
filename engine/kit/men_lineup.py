import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from man import man, MAN
from styles import hexc
def v(**k):
    d = dict(MAN)
    for kk, vv in k.items():
        d[kk] = hexc(vv) if isinstance(vv, str) and vv.startswith("#") and kk not in ("tie", "glasses_col") else vv
    return d
MEN = [
    ("Base man", v()),
    ("Bald + beard + shirt", v(hstyle="bald", hair="#2a1d16", beard="full", skin="#c98d62", moutfit="shirt", top="#e9f1ff", top2="#ffffff", tie="#c0392b", pants="#2e3a66", shoe="#2a2a30")),
    ("Curly + tee", v(hstyle="curly", hair="#1b1210", skin="#7a4a30", stubble=False, moutfit="tee", top="#ffb020", pants="#3a4150", shoe="#ffffff", sole="#e23b3b")),
    ("Glasses + hoodie", v(hstyle="slick", hair="#c27a2c", skin="#f6d6bd", stubble=False, glasses=True, moutfit="hoodie", top="#2b7bd6", pants="#262b38", shoe="#f2f2f2", sole="#888888")),
    ("Tache + jacket", v(hstyle="short", hair="#4a2e1a", beard="tache", skin="#e7b48a", stubble=False, moutfit="jacket", top="#8a5a2b", top2="#f2e6c8", pants="#34503c", shoe="#3b2a1a")),
    ("Man bun + jumper", v(hstyle="manbun", hair="#1e1e24", skin="#d9a27a", beard="full", moutfit="jumper", top="#c0392b", pants="#3d3d4f", shoe="#2b2b36", sole="#ffffff")),
]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 6 * 340, 1000); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
for i, (lab, st) in enumerate(MEN):
    one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 1000); oc = cairo.Context(one); man(oc, st, "idle")
    c.save(); c.translate(i * 340 + 170 - 300 * 0.92, 0); c.scale(0.92, 0.92); c.set_source_surface(one, 0, 0); c.paint(); c.restore()
    c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(26)
    e = c.text_extents(lab); c.move_to(i * 340 + 170 - e[2] / 2, 985); c.show_text(lab)
out.write_to_png("/home/claude/Men Lineup.png")
