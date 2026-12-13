"""Young kids (about 5-10): same kid body drawn smaller, with a bigger head, bigger eyes and shorter legs."""
import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import kid, STYLES, hexc

BASE = STYLES["A  Bold cartoon"]
YOUNG = dict(head=124, leg=250, torso=185, eye=0.2, arm_ext=34, tilt=-4, ol=8.5)
SCALE = 0.7

def young_kid(ctx, st, exp="idle", foot=(300, 850)):
    """Draw a young kid with feet at `foot` (canvas coords)."""
    ctx.save(); ctx.translate(*foot); ctx.scale(SCALE, SCALE); ctx.translate(-300, -850)
    kid(ctx, st, exp); ctx.restore()

def v(**k):
    d = dict(BASE); d.update(YOUNG)
    for kk, vv in k.items():
        d[kk] = hexc(vv) if isinstance(vv, str) and vv.startswith("#") and kk not in ("string", "logo", "bg") else vv
    return d

KIDS = [
    ("Messy + hoodie", v(hair="#7a4a24", top="#3fa7ff", top2="#ffd23f", pants="#3a3f58", shoe="#ff3b5c")),
    ("Long hair + tee", v(hstyle="long", hair="#2a1d16", skin="#8d5a3b", outfit="tee", top="#ff7ab6", logo="#ffffff", pants="#7b5cff", shoe="#ffd23f")),
    ("Curly + tee", v(hstyle="curly", hair="#e0a03a", skin="#f8d2b0", outfit="tee", top="#2fbf71", logo="#ffd23f", pants="#2e6fe0", shoe="#ffffff", sole="#ff6b6b")),
    ("Spiky + jacket", v(hstyle="spiky", hair="#1e1e24", skin="#c98d62", outfit="jacket", top="#ff7a1a", top2="#ffffff", pants="#222639", shoe="#3a86ff")),
]

if __name__ == "__main__":
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * 300, 760); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (lab, st) in enumerate(KIDS):
        young_kid(c, st, "idle", (i * 300 + 150, 690))
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(24)
        e = c.text_extents(lab); c.move_to(i * 300 + 150 - e[2] / 2, 740); c.show_text(lab)
    out.write_to_png("/home/claude/Young Kids.png")
