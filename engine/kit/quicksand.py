"""What Really Happens If You Fall In Quicksand. python3 quicksand.py sheet|still|sfx|thumb|f0 f1 out (see run.py)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import run
OUT = "/home/claude/quicksand"; END = 32.4
SC = 1.12; Y0 = 1480                                  # sand surface
SAND, SAND2, SAND3 = "#e8bd6c", "#d29f4b", "#b98238"
FRI = FR; BARE = dict(ME, shoe=ME["skin"], sole=ME["skin"])
SCI = dress_as(guy(62), "scientist", "man")
UPA = dict(L=(150, 168, False), R=(150, 168, False)); WIDE = dict(L=(95, 80, False), R=(95, 80, False))

def jungle(c, y=1330):
    sky(c, (0, "#8fd6f2"), (1, "#e2f6e0"), y1=y); r = random.Random(3)
    for i in range(9): x = i * 140 - 20; c.arc(x, y - 190 - r.uniform(0, 90), 150, 0, 6.3); c.set_source_rgb(*H_("#8cc98a")); c.fill()
    c.rectangle(-200, y - 200, W + 400, 300); c.set_source_rgb(*H_("#8cc98a")); c.fill()
    P.tree(c, 90, y + 30, 1.5, "round"); P.tree(c, 1000, y + 20, 1.4, "round", "#2f9150"); P.bush(c, 330, y + 14, 1.15); P.bush(c, 770, y + 10, 1.2, "#2f9150")
    c.rectangle(-200, y - 10, W + 400, H); c.set_source(lin(y, H, (0, "#7cb65c"), (1, "#5d9a45"))); c.fill(); c.rectangle(-200, y - 14, W + 400, 10); c.set_source_rgba(0, 0, 0, .15); c.fill()
def pit(c, cx=540, cy=1560, rx=470, ry=190, t=0):
    A = Art(c, 9, OLC); A.ell(cx, cy, rx, ry, H_(SAND2)); c.save(); c.translate(cx, cy + 12); c.scale(rx - 20, ry - 18); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*H_(SAND)); c.fill()
    r = random.Random(5)
    for i in range(26): a, q = r.random() * 6.3, r.random() ** .5 * .88; c.arc(cx + rx * q * math.cos(a), cy + 10 + ry * q * math.sin(a), r.uniform(3, 8), 0, 6.3); c.set_source_rgba(*H_(SAND3), .6); c.fill()
def rings(c, x, y, t, w=150):
    for i in range(3):
        q = (t * .5 + i / 3) % 1; c.save(); c.translate(x, y); c.scale(w * (1 + q * 1.2), 34 * (1 + q * 1.3)); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*H_(SAND3), .75 * (1 - q)); c.set_line_width(8); c.stroke()
def insand(c, lt, exp, pose, x=540, y=1520, depth=312, sc=SC, st=ME, seed=1, rot=0, w=150, **kw):
    """Character stuck in the pit: everything below the sand line is hidden."""
    rings(c, x, y, lt, w); c.save(); c.rectangle(-300, -300, W + 600, y + 300); c.save(); c.translate(x, y); c.scale(w * 1.02, 30); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.clip()
    c.translate(x, y); c.rotate(rot); c.translate(-x, -y); actor(c, "kid", st, x, y + depth * sc, sc, [(0, dict(exp=exp, pose=pose, **kw))], lt, seed); c.restore()
    c.save(); c.translate(x, y); c.scale(w, 30); c.new_path(); c.arc(0, 0, 1, .12, math.pi - .12); c.restore(); c.set_source_rgb(*H_(SAND3)); c.set_line_width(12); c.set_line_cap(1); c.stroke()
def cut(c, y=1380, wet=0.0):
    """Cutaway: sky strip on top, see-through sand below."""
    sky(c, (0, "#8fd6f2"), (1, "#e2f6e0"), y1=y); P.bush(c, 110, y + 6, 1.1); P.bush(c, 985, y + 6, 1.2, "#2f9150")
    c.rectangle(-200, y, W + 400, H); c.set_source(lin(y, H, (0, SAND), (1, SAND2))); c.fill(); r = random.Random(8)
    for i in range(230): c.arc(r.random() * W, y + 24 + r.random() * 900, r.uniform(4, 11), 0, 6.3); c.set_source_rgba(*H_(r.choice((SAND3, "#f6dc9e"))), .7); c.fill()
    c.move_to(-200, y); c.line_to(W + 200, y); c.set_source_rgb(*OLC); c.set_line_width(11); c.stroke()
def veil(c, y, a=.34):
    c.rectangle(-200, y, W + 400, H); c.set_source_rgba(*H_(SAND2), a); c.fill()
def under(c, lt, exp, pose, y=1380, depth=312, sc=1.18, x=540, st=ME, a=.34, **kw):
    actor(c, "kid", st, x, y + depth * sc, sc, [(0, dict(exp=exp, pose=pose, **kw))], lt, 1); veil(c, y, a); c.move_to(-200, y); c.line_to(x - 110 * sc, y); c.move_to(x + 110 * sc, y); c.line_to(W + 200, y); c.set_source_rgb(*OLC); c.set_line_width(11); c.stroke()
def shoe(c, x, y, s, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7 / s * 1.2, OLC)
    A.shape(lambda k: (k.move_to(-70, -80), k.line_to(0, -84), k.curve_to(10, -40, 60, -40, 88, -14), k.curve_to(96, 6, 92, 16, 80, 18), k.line_to(-66, 18), k.curve_to(-82, 0, -76, -50, -70, -80)), H_(col)); A.poly([(-72, 10), (88, 10), (86, 30), (-70, 30)], (1, 1, 1), smooth=False)
    c.set_source_rgb(1, 1, 1); c.set_line_width(8)
    for i in range(3): c.move_to(-8 + i * 16, -66 + i * 13); c.line_to(16 + i * 16, -56 + i * 11); c.stroke()
    c.restore()

# ---------- shots ----------
def S_hook(c, lt, k): jungle(c); pit(c); insand(c, lt, "scared", dict(L=(150 + 10 * math.sin(lt * 14), 168, False), R=(150 - 10 * math.sin(lt * 14), 168, False)), depth=345, shake=4)
def title(c): outline_text(c, "MOVIES LIED", 540, 600, 146, "#ffd23f", 28); outline_text(c, "ABOUT QUICKSAND", 540, 735, 96, "#ffffff", 22)
def S_movie(c, lt, k):                   # And every movie you've ever seen is wrong.
    c.set_source(lin(0, H, (0, "#1b1636"), (1, "#0d0a1f"))); c.paint(); g = cairo.RadialGradient(540, 1060, 100, 540, 1060, 800); g.add_color_stop_rgba(0, .7, .8, 1, .30); g.add_color_stop_rgba(1, .7, .8, 1, 0); c.set_source(g); c.paint()
    c.save(); c.rectangle(110, 760, 860, 640); c.clip(); c.translate(540, 1080); c.scale(.80, .80); c.translate(-540, -1400); jungle(c, 1300); pit(c, 540, 1560, 480, 170); d = ease(cl(lt / 2.0)); insand(c, lt, "scared", UPA, depth=340 + 300 * d, w=150 - 60 * d, y=1500)
    c.restore(); A = Art(c, 12, OLC); c.rectangle(110, 760, 860, 640); c.set_source_rgb(*OLC); c.set_line_width(30); c.stroke()
    for x in range(-20, 1120, 158): A.shape(lambda q: rrect(q, x, 1650, x + 130, 1980, 40), H_("#a3262f")); 
    for x, st, sd in ((180, K1, 3), (520, ME, 1), (860, K3, 6)): lit(c, lambda q: person(q, "kid", st, x, 2090, .9, "idle", "back", P0), (.55, .45, .45))
    if lt > 2.08:
        q = cl((lt - 2.08) / .16); s = 2 - ease(q); c.save(); c.translate(540, 1080); c.rotate(-.16); c.scale(s, s); rrect(c, -330, -115, 330, 115, 26); c.set_source_rgba(1, 1, 1, .93 * q); c.fill_preserve(); c.set_line_width(20); c.set_source_rgb(*H_("#d8232f")); c.stroke(); c.select_font_face("Poppins", 0, 1); c.set_font_size(170); e = c.text_extents("WRONG"); c.move_to(-e[2] / 2 - e[0], 60); c.show_text("WRONG"); c.restore()
def S_cant(c, lt, k): jungle(c); pit(c); insand(c, lt, "shocked" if lt < .7 else "happy", SHR, depth=312 + 16 * math.sin(lt * 5)); tag(c, "YOU CAN'T SINK", 540, 690, 112, lt - .05, "#1d1b33", "#ffd23f")
def S_waist(c, lt, k):                   # You go down to your waist... and stop.
    cut(c); d = 302 * ease(cl(lt / 1.45)); under(c, lt, "scared" if lt < 1.5 else "unsure", WIDE if lt < 1.5 else SHR, depth=10 + d)
    if lt > 1.5: q = cl((lt - 1.5) / .2); c.set_source_rgba(1, 1, 1, .95 * q); c.set_line_width(12); c.set_dash([30, 22]); c.move_to(60, 1380); c.line_to(370, 1380); c.move_to(710, 1380); c.line_to(1020, 1380); c.stroke(); c.set_dash([]); tag(c, "STOP", 540, 680, 130, lt - 1.5, "#ffffff", "#d8232f")
def S_float(c, lt, k):                   # You're floating.
    jungle(c); pit(c); insand(c, lt, "happy", dict(L=(42, -55, False), R=(42, -55, False)), depth=305 + 12 * math.sin(lt * 4)); shades(c, "kid", 540 + 4 * math.sin((lt + 1) * .9), 1520 + (305 + 12 * math.sin(lt * 4)) * SC, SC); tag(c, "FLOATING", 540, 690, 130, lt, "#ffffff", "#1f7fd0")
def S_dense(c, lt, k):                   # Quicksand is twice as dense as you are.
    sky(c, (0, "#8fd6f2"), (1, "#e2f6e0"), y1=1640); c.rectangle(-200, 1640, W + 400, 600); c.set_source_rgb(*H_("#7cb65c")); c.fill(); A = Art(c, 10, OLC); a = .20 * back(cl(lt / .5)) + .012 * math.sin(lt * 5)
    A.poly([(540, 1420), (640, 1650), (440, 1650)], H_("#b98a5e"), smooth=False); c.save(); c.translate(540, 1410); c.rotate(a); A.poly([(-470, -20), (470, -20), (470, 20), (-470, 20)], H_("#ffd23f"), smooth=False)
    actor(c, "kid", ME, -330, -18, .82, [(0, dict(exp="shocked", pose=SHR))], lt, 1)
    A.shape(lambda q: (q.move_to(175, -18), q.curve_to(150, -230, 250, -300, 330, -300), q.curve_to(430, -300, 500, -200, 480, -18), q.close_path()), H_(SAND)); r = random.Random(4)
    for i in range(24): c.arc(330 + r.uniform(-120, 120), -60 - r.uniform(0, 190), r.uniform(4, 9), 0, 6.3); c.set_source_rgba(*H_(SAND3), .8); c.fill()
    outline_text(c, "x2", 328, -130, 150, "#ffffff", 22); c.restore(); tag(c, "TWICE AS DENSE", 540, 690, 104, lt - .7, "#1d1b33", "#ffd23f")
def S_pull(c, lt, k):                    # So you pull your leg out. Big mistake.
    cut(c); bad = lt > 1.28; y = 1380; u = 18 * math.sin(lt * 9) if not bad else 0
    under(c, lt, "angry" if not bad else "shocked", dict(L=(42, -55, False), R=(42, -55, False)) if not bad else SHR, depth=312 + u, shake=5 if not bad else 0)
    if not bad: arrow(c, 800, 1740, 800, 1500 - u, 1, 26, (1, 1, 1))
    else:
        for sg in (-1, 1): arrow(c, 540 + sg * 320, 1640, 540 + sg * 150, 1640, 1, 24, (.85, .14, .18))
        tag(c, "BIG MISTAKE", 540, 680, 122, lt - 1.28, "#ffffff", "#d8232f")
def S_sci(c, lt, k):                     # Scientists worked out that yanking one foot free
    c.set_source(lin(0, 1650, (0, "#cfe6f5"), (1, "#eef6fb"))); c.paint(); c.rectangle(-200, 1650, W + 400, 500); c.set_source_rgb(*H_("#9fb3c4")); c.fill(); A = Art(c, 10, OLC)
    A.poly([(400, 700), (1010, 700), (1010, 1260), (400, 1260)], H_("#b07a45"), smooth=False); A.poly([(430, 730), (980, 730), (980, 1230), (430, 1230)], H_("#2f6b4f"), smooth=False); c.save(); c.rectangle(430, 730, 550, 500); c.clip()
    c.rectangle(430, 960, 550, 300); c.set_source_rgb(*H_(SAND2)); c.fill(); A.limb([(660, 740), (660, 1110)], 92, ME["pants"]); shoe(c, 670, 1130, 1.1, "#e83a4e"); c.restore()
    q = (lt * 1.4) % 1; arrow(c, 850, 1130 - 20 * q, 850, 880 - 40 * q, 1, 26, (1, .85, .3)); A_(c, "man", SCI, 235, 1800, 1.02, lt, "unsure", dict(L=(42, -55, False), R=(118, 130, False)), 3); tag(c, "1 FOOT", 700, 1330, 84, lt - 1.4, "#1d1b33", "#ffd23f")
def S_car(c, lt, k):                     # takes about as much force as lifting a car.
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1500); P.bush(c, 120, 1500, 1.1); P.bush(c, 940, 1500, 1.2); c.rectangle(-200, 1490, W + 400, 700); c.set_source_rgb(*H_("#6b7280")); c.fill(); c.rectangle(-200, 1490, W + 400, 12); c.set_source_rgb(*H_("#d8dde5")); c.fill()
    up = ease(cl((lt - .1) / .9)); j = 7 * math.sin(lt * 46); jake(c, 540, 1880, 1.05, lt, "angry" if lt < 1.9 else "scared", L=(165, 175, False), R=(165, 175, False), shake=4); c.save(); c.translate(540 + j, 1222 - 55 * up); c.rotate(.02 * math.sin(lt * 20)); P.car(c, 0, 0, 1.75, "#e23b3b"); c.restore()
    for i in range(4): q = (lt * 1.3 + i * .25) % 1; sg = -1 if i % 2 else 1; Art(c, 5, OLC).ell(540 + sg * (120 + 130 * q), 1270 + 40 * i - 120 * q + 180 * q * q, 11, 16, H_("#7fd3ff"))
    tag(c, "= 1 CAR", 540, 650, 118, lt - 1.5, "#1d1b33", "#ffd23f")
def S_friend(c, lt, k):                  # Your friend grabs your arms and pulls. Please tell him to stop.
    jungle(c); pit(c, 640, 1600, 520, 190); stop = lt > 2.0; p = .5 + .5 * math.sin(lt * 7) if not stop else 0; jx, jy = 700 - 18 * p, 1560; A = Art(c, 9, OLC)
    insand(c, lt, "scared" if not stop else "angry", dict(L=(6, 4, False), R=(42, -55, False)) if not stop else dict(L=(42, -55, False), R=(128, 165, False)), x=jx, y=jy, depth=312, sc=1.0, w=140); fx = 215 - 26 * p
    actor(c, "kid", FRI, fx, 1640, 1.0, [(0, dict(exp="angry" if not stop else "shocked", pose=P0 if not stop else SHR, lean=-12 if not stop else 0))], lt, 4)
    if not stop:
        c.set_line_cap(1)
        for dy in (0, 46):
            for w_, col in ((50, OLC), (34, ME["top"])): c.move_to(jx - 78, 1448 + dy); c.curve_to(jx - 190, 1440 + dy + 10 * p, fx + 190, 1420 + dy, fx + 150, 1415 + dy); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
            A.ell(fx + 150, 1415 + dy, 27, 25, ME["skin"])
            for w_, col in ((50, OLC), (34, FRI["top"])): c.move_to(fx + 30, 1330 + dy); c.line_to(fx + 112, 1408 + dy); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
            A.ell(fx + 128, 1412 + dy, 27, 25, FRI["skin"])
    else: bubble(c, 660, 770, "STOP!", min(1, (lt - 2.0) / .3), 120, (0, 1))
def lay(c, lt, x, y, sc, exp, rot, st=ME, pose=WIDE):
    c.save(); c.translate(x, y); c.rotate(rot); actor(c, "kid", st, 0, 290 * sc, sc, [(0, dict(exp=exp, pose=pose))], lt, 1); c.restore()
def S_trick(c, lt, k):                   # Here's the real trick.
    jungle(c); pit(c); insand(c, lt, "smug", dict(L=(42, -55, False), R=(128, 165, False))); tag(c, "THE REAL TRICK", 540, 690, 112, lt, "#ffffff", "#2f8f4f")
def S_lean(c, lt, k):                    # Lean back.
    laid(c, lt, ease(cl((lt + .05) / .45)), 0, 1, 0, "unsure"); tag(c, "1. LEAN BACK", 540, 680, 112, lt, "#1d1b33", "#ffd23f")
def laid(c, lt, back_, amp, sp, wet, exp):
    """Lying back on the sand, legs underneath, water running down."""
    y = 1380; cut(c, y); A = Art(c, 11, OLC); hx, hy = 600, y + 30; sc = 1.18
    if wet > 0:
        for i, dx in enumerate((-150, 0, 150)):
            q = cl(wet * 1.3 - i * .12)
            if q > 0: c.set_line_cap(1); c.set_source_rgba(*H_("#4db6f0"), .9); c.set_line_width(46); c.move_to(hx + dx + 60, y + 30); c.curve_to(hx + dx + 30, y + 130 * q + 30, hx + dx + 110, y + 230 * q + 30, hx + dx + 70, y + 390 * q + 30); c.stroke()
    for i, dx in enumerate((-24, 28)):
        s = amp * math.sin(lt * sp + i * math.pi); kx, ky = hx + dx + 34 * back_ + s * .6, hy + 165; fx, fy = kx + 30 * back_ + s * 1.3, ky + 150
        A.limb([(hx + dx, hy), (kx, ky), (fx, fy)], 52, ME["pants"]); shoe(c, fx + 14, fy + 30, .62, "#e83a4e", .1 + s * .004)
        if amp > 15:
            c.set_source_rgba(1, 1, 1, .95); c.set_line_width(9); c.set_line_cap(1); sg = -1 if i == 0 else 1
            for j in (0, 1): c.new_path(); c.arc(fx + 14, fy + 10, 110 + 30 * j, *((-.35, .35) if sg > 0 else (math.pi - .35, math.pi + .35))); c.stroke()
    veil(c, y, .14); c.save(); c.translate(hx, y + 14); c.rotate(-1.22 * back_); c.rectangle(-700, -900, 1400, 906 + 8); c.clip(); actor(c, "kid", ME, 0, 300 * sc, sc, [(0, dict(exp=exp, pose=dict(L=(150, 168, False), R=(95, 120, False))))], lt, 1); c.restore()
def S_wiggle(c, lt, k): laid(c, lt, 1, 46, 11 if lt < .9 else 4.5, 0, "unsure"); tag(c, "2. WIGGLE", 540, 680, 120, lt, "#1d1b33", "#ffd23f") if lt < .95 else tag(c, "SLOWLY", 540, 680, 130, lt - .95, "#ffffff", "#2f8f4f")
def S_water(c, lt, k):                   # The water gets in... and the sand lets go.
    laid(c, lt, 1, 30, 4.5, cl(lt / 1.0), "unsure" if lt < 1.6 else "happy"); tag(c, "WATER GETS IN", 540, 680, 108, lt - .1, "#ffffff", "#1f7fd0") if lt < 1.3 else tag(c, "SAND LETS GO", 540, 680, 112, lt - 1.3, "#ffffff", "#2f8f4f")
def S_out(c, lt, k):                     # You're out.
    jungle(c, 1230); pit(c, 800, 1760, 420, 150); jake_ = lt < .75; actor(c, "kid", BARE, 400, 1700, 1.08, [(0, dict(exp="happy", pose=UP, jump=70)), (.95, dict(exp="unsure", pose=SHR))], lt, 1); tag(c, "YOU'RE OUT!", 540, 690, 130, lt, "#ffffff", "#2f8f4f") if lt < .8 else None
def S_feet(c, lt, k):                    # You've lost both shoes.   (close on bare feet)
    c.set_source(lin(0, H, (0, "#8bc36a"), (1, "#5d9a45"))); c.paint(); A = Art(c, 16, OLC); r = random.Random(2)
    for i in range(22): x, y = r.random() * W, 700 + r.random() * 1200; c.set_source_rgb(*H_("#4d8a3a")); c.set_line_width(10); c.set_line_cap(1); c.move_to(x - 14, y - 34); c.line_to(x, y); c.line_to(x + 14, y - 34); c.stroke()
    for sg in (-1, 1):
        x = 540 + sg * 175; A.limb([(x, -300), (x, 1260)], 190, ME["pants"]); A.limb([(x, 1290), (x, 1400)], 110, ME["skin"]); A.ell(x + sg * 14, 1450, 128, 88, ME["skin"])
        for i in range(5): w_ = .5 * math.sin(lt * 7 + i) * 14; A.ell(x + sg * 14 + sg * (-92 + i * 46), 1520 - abs(i - 1.2) * 7 + w_, 32 - i * 3 if i else 38, 32 - i * 3 if i else 38, ME["skin"])
    for x, y, s in ((300, 1640, 26), (760, 1655, 22), (560, 1600, 18)): A.ell(x, y, s * 2, s, H_(SAND2))
    tag(c, "NO SHOES", 540, 690, 130, lt - .25, "#ffffff", "#d8232f")
def S_shoes(c, lt, k):                   # They live there now.
    y = 1000; cut(c, y); A = Art(c, 9, OLC); rrect(c, 150, 1120, 930, 1640, 60); c.set_source_rgb(*H_("#f7e2ae")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(12); c.stroke()
    P.picture(c, 330, 1250, .9); P.floor_lamp(c, 850, 1630, 1.0, True); b = 10 * abs(math.sin(lt * 5)); c.save(); c.translate(0, 0); P.sofa(c, 530, 1630, 1.12, "#7b5cff"); c.restore()
    for x, sd in ((450, 0), (640, 1)):
        yy = 1500 - (b if sd else 10 * abs(math.sin(lt * 5 + 1.2))); shoe(c, x, yy, 1.25, "#e83a4e")
        for dx in (-34, 14): A.ell(x + dx, yy - 22, 17, 19, (1, 1, 1)); A.ell(x + dx + 4, yy - 20, 7, 8, OLC, ol=False)
    tag(c, "HOME SWEET HOME", 540, 700, 92, lt - .05, "#ffffff", "#2f8f4f")
def S_ask(c, lt, k):
    jungle(c); pit(c); insand(c, lt, "scared" if lt > .6 else "unsure", UPA if lt > .6 else SHR, depth=312, shake=4 if lt > .6 else 0)
    outline_text(c, "WOULD YOU", 540, 650, 112, "#ffffff", 24); outline_text(c, "PANIC?", 540, 785, 160, "#ffd23f", 28)

SHOTS = [(0, S_hook, "push"), (1.14, S_movie, "push"), (3.92, S_cant, "pull"), (5.12, S_waist, "hold"), (7.38, S_float, "push"), (8.23, S_dense, "pull"), (10.50, S_pull, "push"), (12.87, S_sci, "pan_r"), (15.30, S_car, "pull"), (17.98, S_friend, "push"),
         (21.36, S_trick, "push"), (22.35, S_lean, "hold"), (23.06, S_wiggle, "hold"), (24.78, S_water, "push"), (27.04, S_out, "pull"), (27.95, S_feet, "push"), (29.21, S_shoes, "pull"), (30.23, S_ask, "push")]
WORDS = json.load(open(OUT + "/words.json")); CAP = run.caps(WORDS, 3); SKIP = {11, 22, 38, 78}
FX = dict(pop=(5.2, 7.4, 8.95, 14.3, 16.85, 21.4, 22.4, 23.1, 24.1, 24.9, 26.1, 28.2, 29.3), thud=(3.25, 6.65, 11.82, 20.0), ding=(3.98, 27.1))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
