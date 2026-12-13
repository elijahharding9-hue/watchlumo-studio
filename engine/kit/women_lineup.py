import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from woman import mom, MOM
from styles import hexc
def v(**k):
    d = dict(MOM)
    for kk, vv in k.items():
        d[kk] = hexc(vv) if isinstance(vv, str) and vv.startswith("#") else vv
    return d
WOMEN = [
    ("Mom", v()),
    ("Curly + dress", v(whair="curly", hair="#1b1210", skin="#8d5a3b", woutfit="dress", top="#ffb020", top2="#2e3a66", shoe="#c0392b", sole="#ffffff")),
    ("Ponytail + tee", v(whair="ponytail", hair="#e0a03a", skin="#f8d2b0", woutfit="tee", top="#2fbf71", pants="#4a6cf0", shoe="#ffffff", sole="#e85d8a")),
    ("Bun + jacket", v(whair="bun", hair="#2a1d16", skin="#c98d62", woutfit="jacket", top="#7b3fa0", top2="#ffffff", pants="#222639", shoe="#f2f2f2", sole="#555555")),
    ("Long hair", v(whair="long", hair="#c0471c", skin="#f6d6bd", woutfit="jumper", top="#2b7bd6", pants="#3d3d4f", shoe="#ffd23f", sole="#ffffff", necklace=False)),
    ("Pixie + dress", v(whair="pixie", hair="#3b2416", skin="#e7b48a", woutfit="dress", top="#e23b6b", top2="#ffd23f", shoe="#2b2b36", sole="#ffffff")),
]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 6 * 330, 1000); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
for i, (lab, st) in enumerate(WOMEN):
    one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 1000); oc = cairo.Context(one); mom(oc, st, "idle")
    c.save(); c.translate(i * 330 + 165 - 300 * 0.95, 0); c.scale(0.95, 0.95); c.set_source_surface(one, 0, 0); c.paint(); c.restore()
    c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(28)
    e = c.text_extents(lab); c.move_to(i * 330 + 165 - e[2] / 2, 985); c.show_text(lab)
out.write_to_png("/home/claude/Women Lineup.png")
