"""The 5th Person - lift riddle. Shots built from the kit."""
import sys, math; sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from styles import Art, hexc, dark, kid, STYLES
from woman import mom, MOM
from man import man, MAN
from young import young_kid, YOUNG
from moods import mood

W, H = 1080, 1920
OLC = hexc("#1d1b33")
H_ = hexc
FLOOR = 1640            # where people stand
MIR = (150, 500, 930, 1560)   # mirror on the back wall (x0, y0, x1, y1)
CS = 1.12               # character scale in the wide shot (world scale: adults ~85% of the lift doorway height)

# ---- cast ----
LADY = dict(MOM, whair="ponytail", hair=H_("#2a1d16"), skin=H_("#c98d62"), woutfit="jacket", top=H_("#2b7bd6"), top2=H_("#ffffff"), pants=H_("#22232b"), shoe=H_("#22232b"), look=(0, 8))
SUIT = dict(MAN, hstyle="slick", hair=H_("#3b2416"), moutfit="shirt", top=H_("#2a3142"), top2=H_("#ffffff"), pants=H_("#2a3142"), shoe=H_("#22232b"), sole=H_("#22232b"), stubble=False)
GIRL = dict(STYLES["A  Bold cartoon"]); GIRL.update(YOUNG); GIRL.update(hstyle="bun", hair=H_("#e0a03a"), skin=H_("#f8d2b0"), outfit="hoodie", top=H_("#ffd23f"), top2=H_("#ffffff"), pants=H_("#7b5cff"), shoe=H_("#ff6fb0"))
ME = dict(STYLES["A  Bold cartoon"])
PALE = dict(MAN, hstyle="slick", hair=H_("#111114"), skin=H_("#b8c0c6"), moutfit="jacket", top=H_("#26272e"), top2=H_("#3a3b44"), pants=H_("#1c1d22"), shoe=H_("#111114"), stubble=False)

def lift_bg(c, floor_no="7", count="5", lights_on=True):
    A = Art(c, 6, OLC)
    steel, steel_d = H_("#b9c2cb"), H_("#8e99a5")
    c.set_source_rgb(*H_("#cfd6dc")); c.paint()                                                     # back wall
    A.poly([(0, 0), (MIR[0] - 20, MIR[1] - 60), (MIR[0] - 20, MIR[3] + 40), (0, H)], steel_d)          # left wall
    A.poly([(W, 0), (MIR[2] + 20, MIR[1] - 60), (MIR[2] + 20, MIR[3] + 40), (W, H)], steel_d)          # right wall
    for x0, sg in ((0, 1), (W, -1)):                                                                    # handrails
        A.limb([(x0 + sg * 10, 1210), (x0 + sg * (MIR[0] - 30) if sg > 0 else MIR[2] + 30, 1150)], 16, H_("#e9eef2"))
    A.poly([(0, H), (MIR[0] - 20, MIR[3] + 40), (MIR[2] + 20, MIR[3] + 40), (W, H)], H_("#5a5f6a"))     # floor
    c.set_source_rgb(*H_("#4a4f5a")); c.set_line_width(4)
    for k in range(1, 6):
        t = k / 6; c.move_to(t * W, H); c.line_to(MIR[0] - 20 + t * (MIR[2] - MIR[0] + 40), MIR[3] + 40)
    c.stroke(); c.new_path()
    A.poly([(MIR[0] - 20, MIR[1] - 60), (MIR[2] + 20, MIR[1] - 60), (W, 0), (0, 0)], H_("#e9eef2"))     # ceiling
    A.poly([(330, 60), (750, 60), (700, 150), (380, 150)], H_("#fffbe0") if lights_on else H_("#6b6f78"))  # light panel
    # display above the mirror
    A.poly([(300, 330), (780, 330), (780, 460), (300, 460)], H_("#141418"))
    c.select_font_face("Poppins", 0, 1); c.set_font_size(74); c.set_source_rgb(*H_("#ff3b3b"))
    c.set_font_size(70); txt = f"{count} PEOPLE" if count else f"FLOOR {floor_no}"
    e = c.text_extents(txt); c.move_to(540 - e[2] / 2 - e[0], 422); c.show_text(txt); c.new_path()

def mirror_scene(c, people_back, pale_at=None, alpha=0.32):
    """Mirror on the back wall showing the backs of everyone (reflected), plus the 5th man ONLY in here."""
    x0, y0, x1, y1 = MIR
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_rgb(*H_("#a9bccb")); c.paint()
    # the reflected lift: doors behind the camera
    A = Art(c, 6, OLC)
    A.poly([(380, 520), (700, 520), (700, y1), (380, y1)], H_("#8e99a5")); c.set_source_rgb(*OLC); c.set_line_width(5); c.move_to(540, 520); c.line_to(540, y1); c.stroke(); c.new_path()
    if pale_at:   # the 5th person, facing out of the mirror at you
        px, py, ps = pale_at
        c.save(); c.translate(px, py); c.scale(ps, ps); c.translate(-300, -960); man(c, PALE, "idle", "front", dict(L="hide", R="hide")); c.restore()
    for (fn, st, x, scale) in people_back:
        c.save(); c.translate(x, y1 - 30); c.scale(scale, scale); c.translate(-300, -(960 if fn in (man, mom) else 850))
        fn(c, st, "idle", "back"); c.restore()
    c.set_source_rgba(0.75, 0.85, 0.95, alpha); c.paint()                                       # glass sheen (fades the reflection)
    c.set_source_rgba(1, 1, 1, 0.18); c.move_to(x0 + 60, y0); c.line_to(x0 + 200, y0); c.line_to(x0 + 20, y1); c.line_to(x0 - 120, y1); c.fill()
    c.restore()
    c.set_source_rgb(*OLC); c.set_line_width(10); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.stroke()
    c.set_source_rgb(*H_("#e9eef2")); c.set_line_width(6); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.stroke(); c.new_path()

def balloon(c, hand, top, col="#e23b3b"):
    A = Art(c, 6, OLC)
    c.set_source_rgb(*OLC); c.set_line_width(3); c.move_to(*hand); c.curve_to(hand[0] + 20, hand[1] - 120, top[0] - 20, top[1] + 120, top[0], top[1] + 70); c.stroke(); c.new_path()
    A.ell(top[0], top[1], 62, 74, H_(col)); A.poly([(top[0] - 10, top[1] + 74), (top[0] + 10, top[1] + 74), (top[0], top[1] + 62)], H_(col))
    c.set_source_rgba(1, 1, 1, 0.6); c.arc(top[0] - 22, top[1] - 26, 12, 0, 6.3); c.fill()

def label(c, words, key, y=230):
    """Kinetic label: navy box, white words, red keyword."""
    c.select_font_face("Poppins", 0, 1); c.set_font_size(76)
    parts = words.split(); widths = [c.text_extents(p + " ")[4] for p in parts]; tw = sum(widths)
    x = W / 2 - tw / 2
    A = Art(c, 6, OLC); A.poly([(x - 30, y - 70), (x + tw + 10, y - 70), (x + tw + 10, y + 30), (x - 30, y + 30)], H_("#1f2a5a"))
    for p, w in zip(parts, widths):
        c.set_source_rgb(*(H_("#ff3b3b") if p.strip("?.!,") == key else (1, 1, 1))); c.move_to(x, y); c.show_text(p); x += w
    c.new_path()

def wide(c, me_exp="unsure", lady_exp="unsure", suit_exp="unsure", girl_exp="unsure", count="5", floor_no="7", lights_on=True, pale=True, show_label=None):
    lift_bg(c, floor_no, count, lights_on)
    xs = dict(lady=250, suit=830, me=470, girl=790)
    mirror_scene(c, [(mom, LADY, 250, 0.82), (man, SUIT, 830, 0.82), (kid, ME, 470, 0.82), (young_kid_back, GIRL, 790, 0.82)],
                 pale_at=(548, 1556, 0.72) if pale else None)
    # back row
    for fn, st, x, exp, pose in ((mom, LADY, xs["lady"], lady_exp, dict(L=(22, -74, True), R=(22, -74, True, "phone_text"))),
                                 (man, SUIT, xs["suit"], suit_exp, dict(R=(10, -100, True, "watch")))):
        c.save(); c.translate(x, FLOOR - 40); c.scale(CS * 0.92, CS * 0.92); c.translate(-300, -960); fn(c, st, exp, "front", pose); c.restore()
    # front row: me + the girl with the balloon
    me_st = dict(ME, look=(3, -14))   # glancing up at the sign
    c.save(); c.translate(xs["me"], FLOOR + 40); c.scale(CS, CS); c.translate(-300, -850); kid(c, me_st, me_exp, "front"); c.restore()
    gx = xs["girl"]
    c.save(); c.translate(gx, FLOOR + 60); c.scale(CS, CS); c.translate(-300, -850); young_kid(c, GIRL, girl_exp, (300, 850)); c.restore()
    hand = (gx - 0.7 * CS * 88, FLOOR + 60 - CS * 0.7 * 205)       # balloon in her other hand, string clear of her face
    balloon(c, hand, (gx - 150, FLOOR - 560))
    if show_label: label(c, *show_label)

def young_kid_back(c, st, exp, view):
    from young import SCALE
    c.save(); c.translate(300, 850); c.scale(SCALE, SCALE); c.translate(-300, -850); kid(c, st, exp, view); c.restore()

def still(fn, path, small=3):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); fn(c); s.flush()
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    cv2.imwrite(path, cv2.resize(a[:, :, :3], (W // small, H // small)) if small > 1 else a[:, :, :3])
    return a

if __name__ == "__main__":
    still(lambda c: wide(c, show_label=("ONLY 4 OF US", "4")), "/tmp/hook.png", 1)
