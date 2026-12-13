import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from woman import mom, MOM
from man import man, MAN
from styles import hexc
def v(base, **k):
    d = dict(base)
    for kk, vv in k.items():
        d[kk] = hexc(vv) if isinstance(vv, str) and vv.startswith("#") and kk not in ("tie", "glasses_col", "cap") else vv
    return d
GRAN = v(MOM, old=True, leg=370, whair="bun", hair="#d9d9de", skin="#f3cdb0", woutfit="jacket", top="#9b6fc0", top2="#f4ead8",
         pants="#5a5468", shoe="#4a3a52", sole="#ffffff", glasses=True, cane=True, necklace=False)
GRAMP = v(MAN, old=True, leg=370, hstyle="bald", hair="#e0e0e4", beard="tache", stubble=False, skin="#e9b896", moutfit="jacket",
          top="#8a6a46", top2="#e8dcc0", pants="#4f5a4a", shoe="#3b2a1a", glasses=True, cap="#6b6f5a", cane=True)
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1100, 1000); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
for i, (fn, st, lab) in enumerate(((mom, GRAN, "Grandma"), (man, GRAMP, "Grandad"))):
    one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 1000); oc = cairo.Context(one); fn(oc, st, "idle")
    c.save(); c.translate(i * 550 + 275 - 300, 0); c.set_source_surface(one, 0, 0); c.paint(); c.restore()
    c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(30)
    e = c.text_extents(lab); c.move_to(i * 550 + 275 - e[2] / 2, 1040); c.show_text(lab)
out.write_to_png("/home/claude/Old People.png")
