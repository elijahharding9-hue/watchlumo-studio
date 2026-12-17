"""Why Doesn't Your Stomach Digest Itself? Clean + simple nightly look (17 Dec 2026). High-motion version.
python3 stomach.py still t1 t2 ... | sheet <out> | <f0> <f1> <out.mp4> | sfx <out.wav>"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, H_, OLC, ME, back, ease, bubble
from anim import actor, shadow
from styles import Art, dark
from fx import outline_text, react, sparkles, confetti, burst, speedlines

FPS = 30
END = 40.0
OUT = "/home/claude/2026-12-17-stomach"
PINK = H_("#ff8fa8"); PINK2 = H_("#e25a7c"); CAV = H_("#7a1f3d")
ACID = H_("#9bee3a"); ACID2 = H_("#5fc21e"); SLIME = H_("#bfe9ff"); STEEL = H_("#b9c3cf")

# ---------------- basics ----------------
def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot))
    c.rectangle(-300, -300, W + 600, H + 600); c.set_source(g); c.fill()

def ground(c, y, w=470):
    c.save(); c.translate(540, y); c.scale(1, 0.16); c.arc(0, 0, w, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.08); c.fill()

def kid(c, st, x, fy, sc, lt, keys, seed=0):
    shadow(c, x, fy, 130 * sc); actor(c, "kid", st, x, fy, sc, keys, lt, seed)

def popk(lt, t0=0.0, d=0.35):
    return back(min(1, (lt - t0) / d)) if lt > t0 else 0.0

def clamp(x): return max(0.0, min(1.0, x))

def floaters(c, lt, col=(1, 1, 1), n=14, seed=5, a=0.35):
    """Soft background bubbles always drifting up (keeps every frame moving)."""
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(0, W); r = rnd.uniform(14, 46); sp = rnd.uniform(140, 320)
        y = (rnd.uniform(0, H + 200) - lt * sp) % (H + 200) - 100
        c.arc(x + 20 * math.sin(lt * 2 + i), y, r, 0, 6.3); c.set_source_rgba(*col, a); c.fill()

# ---------------- stomach ----------------
def stomach_path(c):
    c.move_to(-170, -420)                                   # oesophagus top
    c.curve_to(-170, -330, -200, -280, -230, -220)
    c.curve_to(-380, -60, -330, 230, -120, 300)             # big left belly
    c.curve_to(60, 360, 250, 300, 310, 170)                 # bottom
    c.curve_to(340, 110, 380, 110, 420, 150)                # exit tube
    c.line_to(470, 60)
    c.curve_to(400, -10, 320, 0, 260, 60)
    c.curve_to(200, 120, 60, 130, -20, 30)                  # inner curve
    c.curve_to(-70, -40, -60, -220, -60, -420)
    c.close_path()

def stomach(c, x, y, s, lt, exp="happy", acid=0.55, cross=True, arms=0, metal=False, fade=0.0, bubbles=True):
    """J-shaped cartoon stomach. cross=True shows a cut-away with bubbling acid inside."""
    c.save(); c.translate(x, y); c.scale(s, s)
    br = 1 + 0.06 * math.sin(lt * 7); c.scale(br, 1 / br)
    A = Art(c, 10, OLC)
    body = STEEL if metal else (PINK if fade <= 0 else tuple(p * (1 - fade) + 0.72 * fade for p in PINK))
    if arms:                                               # flexing arms behind
        for sg in (-1, 1):
            fl = math.sin(lt * 6) * 0.15
            ax = -60 if sg < 0 else 300
            A.limb([(ax, 60), (ax + sg * 230, -20), (ax + sg * 200, -200 - 40 * fl)], 60, body)
            A.ell(ax + sg * 200, -230 - 40 * fl, 50, 50, body)
    A.shape(stomach_path, body)
    if cross and not metal:
        c.save(); stomach_path(c); c.clip()
        c.save(); c.translate(-40, 60); c.scale(0.8, 0.8); c.translate(40, -60); stomach_path(c); c.restore()
        c.set_source_rgb(*CAV); c.fill()
        lvl = 260 - 420 * acid
        c.move_to(-500, 600)
        for i in range(0, 1001, 25):
            xx = -500 + i; c.line_to(xx, lvl + 14 * math.sin(xx / 45 + lt * 5))
        c.line_to(500, 600); c.close_path(); c.set_source_rgb(*ACID); c.fill()
        if bubbles:
            rnd = random.Random(2)
            for i in range(22):
                bx = rnd.uniform(-300, 300); sp = rnd.uniform(90, 200); ph = rnd.uniform(0, 1)
                by = 300 - ((lt * sp / 300 + ph) % 1) * (300 - lvl)
                c.arc(bx, by, rnd.uniform(8, 20), 0, 6.3); c.set_source_rgba(*ACID2, 1); c.fill_preserve()
                c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3); c.stroke()
        c.restore()
        c.set_source_rgb(*OLC); c.set_line_width(10); stomach_path(c); c.stroke()
    if metal:
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(22); c.set_line_cap(1)
        c.move_to(-250, -100); c.curve_to(-260, 50, -200, 150, -120, 200); c.stroke()
        for (rx, ry) in ((-200, 0), (0, 230), (200, 200), (-120, -200)):
            A.ell(rx, ry, 14, 14, dark(STEEL, 0.7))
    if exp:                                                 # face on the belly
        fx, fy = -150, -40
        blink = (lt % 3.1) < 0.1
        for sg in (-1, 1):
            if exp == "scared":
                A.ell(fx + sg * 55, fy, 30, 34, H_("#ffffff")); A.ell(fx + sg * 55, fy + 4, 11, 13, OLC, ol=False)
            else:
                A.ell(fx + sg * 55, fy, 24, 4 if blink else 28, H_("#ffffff")); A.ell(fx + sg * 55 + 4, fy + 4, 12, 3 if blink else 14, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(8); c.set_line_cap(1)
        if exp == "happy": c.move_to(fx - 45, fy + 60); c.curve_to(fx - 15, fy + 95, fx + 15, fy + 95, fx + 45, fy + 60); c.stroke()
        elif exp == "smug": c.move_to(fx - 45, fy + 70); c.curve_to(fx, fy + 90, fx + 30, fy + 80, fx + 50, fy + 55); c.stroke()
        elif exp == "scared":
            c.save(); c.translate(fx, fy + 85); c.scale(28, 20 + 6 * math.sin(lt * 12)); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgb(*OLC); c.fill()
        elif exp == "tired": c.move_to(fx - 40, fy + 80); c.line_to(fx + 40, fy + 80); c.stroke()
    c.restore()

def bolt(c, x, y, s, rot, melt=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8, OLC)
    L = 260 * (1 - 0.75 * melt)
    A.poly([(-28, -L / 2), (28, -L / 2), (28, L / 2), (-28, L / 2)], STEEL)
    c.set_source_rgb(*dark(STEEL, 0.7)); c.set_line_width(6)
    for i in range(int(L / 30)):
        yy = -L / 2 + 15 + i * 30; c.move_to(-28, yy); c.line_to(28, yy + 12); c.stroke()
    A.poly([(-70, -L / 2 - 50), (70, -L / 2 - 50), (70, -L / 2), (-70, -L / 2)], dark(STEEL, 0.85))
    c.restore()

def fizz(c, x, y, lt, w=160, n=12, seed=3, col=(1, 1, 1)):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (lt * rnd.uniform(1.2, 2.4) + rnd.random()) % 1
        bx = x + rnd.uniform(-w, w) + 10 * math.sin(lt * 9 + i); by = y - ph * 260
        c.arc(bx, by, 6 + 16 * ph, 0, 6.3); c.set_source_rgba(*col, 0.9 * (1 - ph)); c.fill()

def steam(c, x, y, lt, n=4):
    c.set_line_cap(1)
    for i in range(n):
        ph = (lt * 0.9 + i / n) % 1
        c.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); c.set_line_width(22)
        xx = x + (i - n / 2) * 70; yy = y - ph * 300
        c.move_to(xx, yy); c.curve_to(xx + 40, yy - 40, xx - 40, yy - 80, xx, yy - 120); c.stroke()

def cell(c, x, y, r, lt, col="#ffb3c7", exp="happy", hat=False, seed=0):
    c.save(); c.translate(x, y); A = Art(c, 7, OLC)
    sq = 1 + 0.06 * math.sin(lt * 6 + seed)
    c.scale(sq, 1 / sq)
    A.ell(0, 0, r, r * 0.9, H_(col))
    A.ell(r * 0.25, -r * 0.2, r * 0.22, r * 0.2, dark(H_(col), 0.8), ol=False)       # nucleus
    blink = ((lt + seed * 0.7) % 2.7) < 0.1
    for sg in (-1, 1):
        A.ell(-r * 0.3 + sg * r * 0.28, r * 0.05, r * 0.12, 2 if blink else r * 0.14, OLC, ol=False)
    c.set_source_rgb(*OLC); c.set_line_width(5); c.set_line_cap(1)
    if exp == "happy": c.move_to(-r * 0.5, r * 0.35); c.curve_to(-r * 0.35, r * 0.55, -r * 0.1, r * 0.55, 0, r * 0.35); c.stroke()
    else: c.move_to(-r * 0.5, r * 0.45); c.line_to(-r * 0.05, r * 0.45); c.stroke()
    if hat:
        A.poly([(-r * 0.8, -r * 0.65), (r * 0.8, -r * 0.65), (r * 0.6, -r * 1.2), (-r * 0.6, -r * 1.2)], H_("#ffd23f"))
        A.poly([(-r * 1.0, -r * 0.65), (r * 1.0, -r * 0.65), (r * 1.0, -r * 0.55), (-r * 1.0, -r * 0.55)], H_("#ffd23f"))
    c.restore()

def wall_section(c, lt, slime=1.0, acid_on=True, wear=0.0, shield=False, top=1150):
    """Close-up cross-section: pink wall + cells at the bottom, slime layer, acid on top."""
    c.set_source_rgb(*CAV); c.rectangle(-300, -300, W + 600, H + 600); c.fill()
    floaters(c, lt, (1, 0.6, 0.75), 16, 12, 0.22)
    if acid_on:
        c.move_to(-300, -300); c.line_to(W + 300, -300)
        sy = top - 240 * slime
        c.line_to(W + 300, sy)
        for i in range(W + 300, -301, -30): c.line_to(i, sy - 10 + 14 * math.sin(i / 50 + lt * 4))
        c.close_path(); c.set_source_rgb(*ACID); c.fill()
        rnd = random.Random(8)
        for i in range(30):
            bx = rnd.uniform(-100, W + 100); sp = rnd.uniform(150, 320)
            by = sy - ((lt * sp + rnd.uniform(0, 2000)) % (sy + 200))
            c.arc(bx, by, rnd.uniform(10, 28), 0, 6.3); c.set_source_rgba(*ACID2, 1); c.fill()
    sy = top - 240 * slime
    if slime > 0.02:
        c.move_to(-300, top + 10)
        for i in range(-300, W + 301, 30):
            nib = wear * 60 * max(0, math.sin(i / 37 + lt * 3)) if wear > 0 else 0
            c.line_to(i, sy + nib + 10 * math.sin(i / 70 + lt * 2))
        c.line_to(W + 300, top + 10); c.close_path()
        c.set_source_rgba(*SLIME, 0.95); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
        for i in range(10):
            px = (i * 130 + lt * 40) % (W + 100) - 50; c.arc(px, (sy + top) / 2 + 25 * math.sin(i), 14, 0, 6.3)
            c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    c.set_source_rgb(*PINK2); c.rectangle(-300, top, W + 600, H); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(10); c.move_to(-300, top); c.line_to(W + 300, top); c.stroke()
    if shield:
        k = clamp(lt / 0.4)
        c.save(); c.translate(540, sy + 120 * slime); c.scale(back(k) * 0.9 + 0.01, back(k) * 0.9 + 0.01); A = Art(c, 9, OLC)
        A.shape(lambda q: (q.move_to(0, -150), q.curve_to(90, -110, 130, -120, 140, -120), q.curve_to(140, 30, 90, 120, 0, 170),
                           q.curve_to(-90, 120, -140, 30, -140, -120), q.curve_to(-130, -120, -90, -110, 0, -150)), H_("#3fa7ff"))
        c.set_source_rgb(1, 1, 1); c.set_line_width(20); c.set_line_cap(1); c.move_to(-50, 10); c.line_to(-10, 50); c.line_to(60, -40); c.stroke()
        c.restore()

def tablet(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.ell(0, 0, 80, 80, H_("#ffffff")); c.set_source_rgb(*dark(H_("#ffffff"), 0.8)); c.set_line_width(6)
    c.move_to(-55, 0); c.line_to(55, 0); c.stroke(); c.restore()

def calendar(c, x, y, s, page, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-300, -300), (300, -300), (300, 330), (-300, 330)], H_("#ffffff"))
    A.poly([(-300, -300), (300, -300), (300, -170), (-300, -170)], H_("#e23b3b"))
    for sg in (-1, 1): A.limb([(sg * 160, -340), (sg * 160, -260)], 26, H_("#8a95a8"))
    days = ["MON", "TUE", "WED", "THU", "FRI"]
    outline_text(c, days[min(4, int(page))], 0, -205, 80, "#ffffff", 8)
    outline_text(c, str(int(page) + 1), 0, 150, 300, "#1d1b33", 0)
    fr = page - int(page)
    if fr > 0 and page < 4.9:                               # page flipping up
        c.save(); c.translate(0, -170); c.scale(1, max(0.02, 1 - fr * 1.4))
        A.poly([(-300, 0), (300, 0), (300, 500), (-300, 500)], H_("#f4f4f4")); c.restore()
    c.restore()

# ---------------- shots: f(c, lt, k) -> (keyword, show-at) ----------------
def hook_img(c, lt):
    bg(c, "#2a2350", "#0f0c24"); floaters(c, lt, (0.6, 1, 0.3), 12, 3, 0.18)
    stomach(c, 470, 1180, 1.3, lt, "scared", 0.36)
    # bolt plunging into the acid, fizzing and shrinking
    by = 1170 + 90 * ease(clamp(lt / 0.8))
    bolt(c, 600 + 18 * math.sin(lt * 31), by - 40 + 14 * math.cos(lt * 27), 1.8, 0.5 + 0.25 * math.sin(lt * 9), melt=clamp(lt / 1.1))
    fizz(c, 600, 1330, lt, 200, 22, 4, (0.85, 1, 0.6)); steam(c, 600, 1050, lt)
    for i in range(3): burst(c, 600 + 60 * math.sin(lt * 7 + i), 1300, (lt * 2.2 + i / 3) % 1, 150, "#ffd23f", 10, i)

def S_hook(c, lt, k):                      # Your stomach is full of acid strong enough to eat through some metals.
    hook_img(c, lt); return (None, 0)

def title_hook(c, lt):
    outline_text(c, "YOUR STOMACH", 540, 330, 112, "#ffffff", 16)
    outline_text(c, "EATS METAL", 540, 490, 160, "#b6ff4a", 20)

def S_metal(c, lt, k):                     # ...some metals.
    bg(c, "#d8ffb0", "#7ad13a")
    c.set_source_rgb(*ACID); c.rectangle(-300, 1350 + 14 * math.sin(lt * 4), W + 600, H); c.fill()
    m = clamp(lt / 1.5)
    bolt(c, 540, 1000 + 260 * ease(m), 2.6, 0.25 + 0.05 * math.sin(lt * 6), melt=m)
    fizz(c, 540, 1380, lt, 260, 26, 2, (1, 1, 1)); steam(c, 540, 1150, lt, 5)
    for i in range(4):                                     # molten drips
        ph = (lt * 1.5 + i / 4) % 1; c.arc(440 + i * 70, 1200 + ph * 200, 18 * (1 - ph) + 4, 0, 6.3); c.set_source_rgb(*STEEL); c.fill()
    return ("SOME METALS", 0.1)

def S_why(c, lt, k):                       # So why doesn't it eat through you?
    bg(c, "#fff1a8", "#ffb84a"); ground(c, 1820); floaters(c, lt, (1, 1, 1), 10, 7, 0.3)
    kid(c, ME, 540, 1960, 1.5, lt, [(0, dict(exp="shocked", pose=dict(L=(25, -150, True), R=(25, -150, True)), hop=30, shake=6))])
    g = popk(lt, 0.2, 0.4)
    if g > 0:
        for rr, al in ((230, 0.25), (170, 0.35)): c.arc(540, 1420, rr * g, 0, 6.3); c.set_source_rgba(0.7, 1, 0.3, al); c.fill()
        stomach(c, 530, 1420, 0.26 * g, lt, None, 0.36)
    react(c, 840, 760, "?", popk(lt, 0.3), 1.2); react(c, 260, 820, "!", popk(lt, 0.6), 1.0)
    return ("WHY NOT YOU?", 0.1)

def S_tough(c, lt, k):                     # Most people think the stomach wall is just really tough.
    bg(c, "#e4f6ff", "#8fd0ff"); floaters(c, lt, (1, 1, 1), 10, 9, 0.3)
    stomach(c, 490, 1250 - 30 * abs(math.sin(lt * 3)), 0.78, lt, "smug", 0.4, cross=False, arms=1)
    if lt > 1.5: sparkles(c, 540, 1100, lt, 8, 400, 1.2, 3)
    return ("REALLY TOUGH?", 0.1)

def S_isnt(c, lt, k):                      # It isn't.
    bg(c, "#e4f6ff", "#8fd0ff")
    stomach(c, 490, 1200, 1.05, lt, "scared", 0.4, cross=False, arms=0)
    kx = popk(lt, 0.05, 0.25)
    if kx > 0:
        c.save(); c.translate(800, 820); c.scale(kx * 0.55, kx * 0.55)
        for col, w in ((OLC, 80), (H_("#e23b3b"), 56)):
            c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
            c.move_to(-260, -260); c.line_to(260, 260); c.move_to(260, -260); c.line_to(-260, 260); c.stroke()
        c.restore()
    return ("NOPE", 0.05)

def S_itself(c, lt, k):                    # In a way, your stomach is always trying to digest itself.
    bg(c, "#3a1030", "#16061a"); floaters(c, lt, (0.6, 1, 0.3), 14, 11, 0.2)
    st = 1.05 + 0.1 * ease(clamp(lt / 3.6))
    stomach(c, 490, 1200, st, lt, "scared", 0.3 + 0.12 * clamp(lt / 3), True)
    rnd = random.Random(5)                                  # bits of wall flaking off into the acid
    for i in range(10):
        ph = (lt * 0.8 + rnd.random()) % 1
        ang = rnd.uniform(0, 6.3); rr = 300 * st / 1.1
        x = 520 + math.cos(ang) * rr * 0.7 * (1 - 0.5 * ph); y = 1250 + math.sin(ang) * rr * 0.5 + ph * 160
        c.save(); c.translate(x, y); c.rotate(lt * 3 + i); A = Art(c, 5, OLC); A.ell(0, 0, 22, 14, PINK); c.restore()
    return ("DIGESTS ITSELF", 2.3)

def S_survive(c, lt, k):                   # Here's how you survive.
    bg(c, "#e9f8e9", "#8fe0a0"); ground(c, 1820)
    kid(c, ME, 540, 1980, 1.45, lt, [(0, dict(exp="happy", pose=dict(L=(118, 160, False), R=(118, 160, False)), jump=80))])
    burst(c, 540, 900, clamp(lt / 0.6), 420, "#ffd23f"); confetti(c, W, H, lt, 0.0, 40)
    return ("HOW YOU SURVIVE", 0.1)

def S_cells(c, lt, k):                     # The cells lining your stomach
    wall_section(c, lt, slime=0.0, acid_on=False, top=1250)
    for i in range(4):
        x = 150 + i * 260; kk = popk(lt, 0.1 * i, 0.3)
        if kk > 0: cell(c, x, 1250 - 110 * kk + 14 * math.sin(lt * 5 + i), 125 * kk, lt, seed=i)
    return ("CELLS", 0.1)

def S_mucus(c, lt, k):                     # make a thick layer of slimy mucus,
    sl = ease(clamp((lt - 0.2) / 2.0))
    wall_section(c, lt, slime=sl * 1.6, acid_on=False, top=1350)
    for i in range(4):
        x = 150 + i * 260; cell(c, x, 1300 + 10 * math.sin(lt * 5 + i), 110, lt, seed=i)
        ph = (lt * 1.6 + i * 0.3) % 1                       # slime squirts upward
        c.arc(x, 1170 - ph * 380 * (1 - sl * 0.5), 32 * (1 - ph * 0.5), 0, 6.3); c.set_source_rgba(*SLIME, 1); c.fill_preserve()
        c.set_source_rgb(*OLC); c.set_line_width(5); c.stroke()
    return ("SLIMY MUCUS", 1.3)

def S_antacid(c, lt, k):                   # packed with a natural antacid.
    wall_section(c, lt, slime=1.6, acid_on=False, top=1350)
    rnd = random.Random(3)
    for i in range(7):
        t0 = 0.15 * i; kk = clamp((lt - t0) / 0.7)
        if lt > t0:
            x = 140 + i * 135; y = 600 + (500 - 40 * (i % 2)) * ease(kk)
            tablet(c, x, y, 1.0, lt * 2 + i)
            if kk >= 1: burst(c, x, y, clamp((lt - t0 - 0.7) / 0.4), 120, "#ffffff", 8, i)
    for i in range(4): cell(c, 150 + i * 260, 1420, 105, lt, seed=i)
    return ("ANTACID", 0.1)

def S_shield(c, lt, k):                    # It sits like a shield between the acid and the wall.
    wall_section(c, lt, slime=1.0, acid_on=True, shield=True, top=1350)
    rnd = random.Random(4)
    for i in range(6):                                     # acid drops bounce off the shield layer
        ph = (lt * 0.9 + rnd.random()) % 1; x = 120 + i * 170
        y = 300 + 760 * (ph * 2 if ph < 0.5 else (1 - ph) * 2)
        c.arc(x, y, 26, 0, 6.3); c.set_source_rgb(*ACID2); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    for i in range(6): cell(c, 120 + i * 168, 1420, 66, lt, seed=i)
    outline_text(c, "ACID", 540, 700, 110, "#ffffff", 14) if lt > 1.0 else None
    return ("SHIELD", 0.4)

def S_wear(c, lt, k):                      # But the acid keeps wearing that shield down,
    sl = 1.0 - 0.75 * ease(clamp(lt / 2.2))
    wall_section(c, lt, slime=sl, acid_on=True, wear=1.0, top=1350)
    fizz(c, 540, 1350 - 240 * sl, lt, 500, 26, 9, (1, 1, 1)); steam(c, 540, 1300 - 240 * sl, lt, 6)
    for i in range(6): cell(c, 120 + i * 168, 1420, 66, lt, "#ffb3c7", "tired" if lt > 1.2 else "happy", seed=i)
    return ("WEARING DOWN", 0.1)

def S_rebuild(c, lt, k):                   # so your body never stops rebuilding it.
    sl = 0.25 + 0.75 * ease(clamp(lt / 2.0))
    wall_section(c, lt, slime=sl, acid_on=True, top=1350)
    for i in range(6):
        x = 120 + i * 168; hop = abs(math.sin(lt * 7 + i)) * 40
        cell(c, x, 1420 - hop, 66, lt, seed=i, hat=True)
        c.save(); c.translate(x + 60, 1330 - hop); c.rotate(-0.8 + 0.9 * abs(math.sin(lt * 7 + i))); A = Art(c, 5, OLC)
        A.limb([(0, 0), (0, -80)], 12, H_("#8a5a2b")); A.poly([(-28, -80), (28, -80), (28, -110), (-28, -110)], STEEL); c.restore()
    return ("REBUILDING", 0.1)

def S_replaced(c, lt, k):                  # The cells on the surface get replaced
    wall_section(c, lt, slime=0.0, acid_on=False, top=1350)
    for i in range(4):
        x = 150 + i * 260; t0 = 0.25 * i
        old = clamp((lt - t0) / 0.5); new = popk(lt, t0 + 0.35, 0.35)
        if old < 1:                                         # old grey cell flies off
            cell(c, x + 120 * old, 1240 - 600 * old * old, 115 * (1 - 0.3 * old), lt, "#b9b9c4", "tired", seed=i)
        if new > 0: cell(c, x, 1240, 115 * new, lt, "#ff9fbf", "happy", seed=i)
    return ("REPLACED", 0.1)

def S_days(c, lt, k):                      # every three to five days.
    bg(c, "#fff3dc", "#ffc070"); floaters(c, lt, (1, 1, 1), 10, 2, 0.35)
    page = min(4.0, lt * 2.4)
    calendar(c, 540, 1150, 1.25, page, lt)
    return ("3-5 DAYS", 0.1)

def S_thisweek(c, lt, k):                  # So the stomach lining you have this week
    bg(c, "#e9f8e9", "#a8e0b6"); ground(c, 1820)
    kid(c, ME, 540, 1980, 1.5, lt, [(0, dict(exp="happy", pose=dict(L=(25, -150, True), R=(118, 160, False)), hop=16))])
    g = 0.5 + 0.5 * math.sin(lt * 6)
    for rr, al in ((220, 0.15), (160, 0.25)):
        c.arc(540, 1480, rr + 20 * g, 0, 6.3); c.set_source_rgba(1, 0.85, 0.2, al); c.fill()
    sparkles(c, 540, 1480, lt, 8, 260, 1.0, 4)
    return ("THIS WEEK", 0.1)

def S_lastweek(c, lt, k):                  # isn't the one you had last week.
    bg(c, "#f2e8ff", "#c7b2ff")
    sl = 420 * ease(clamp(lt / 0.6))
    stomach(c, 255, 1150, 0.5, lt, "tired", 0.4, cross=False, fade=0.85)
    stomach(c, 775, 1150 + 20 * math.sin(lt * 5), 0.5, lt, "happy", 0.4, cross=False)
    outline_text(c, "LAST WEEK", 280, 1520, 64, "#ffffff", 10); outline_text(c, "THIS WEEK", 800, 1520, 64, "#ffd23f", 10)
    sparkles(c, 800, 1150, lt, 6, 220, 0.9, 8)
    return ("NOT THE SAME", 0.1)

def S_trade(c, lt, k):                     # Would you trade it for one that never wears out?
    bg(c, "#2a2350", "#0f0c24"); floaters(c, lt, (0.6, 1, 0.3), 12, 3, 0.18)
    stomach(c, 255, 1200 + 25 * math.sin(lt * 4), 0.48, lt, "happy", 0.33, cross=True)
    stomach(c, 790, 1200 + 25 * math.sin(lt * 4 + 2), 0.48, lt, "smug", 0.5, cross=False, metal=True)
    sparkles(c, 800, 1150, lt, 8, 240, 1.0, 5)
    outline_text(c, "OR", 540, 1600, 120, "#ffffff", 14)
    return (None, 0)

def title_ask(c, lt):
    q = back(min(1, lt / 0.3)); c.save(); c.translate(540, 360); c.scale(q, q)
    outline_text(c, "WOULD YOU", 0, -70, 100, "#ffffff", 14); outline_text(c, "TRADE IT?", 0, 75, 140, "#b6ff4a", 18); c.restore()

# (start, fn, camera move, flash)
SHOTS = [
    (0.00, S_hook, "crash", False), (1.28, S_metal, "pan_r", True), (4.08, S_why, "push", True),
    (6.40, S_tough, "tilt_up", False), (9.68, S_isnt, "crash", True), (10.62, S_itself, "push", False),
    (14.48, S_survive, "pull", True), (16.00, S_cells, "pan_l", False), (17.36, S_mucus, "tilt_up", False),
    (20.00, S_antacid, "push", False), (21.84, S_shield, "pull", True), (24.88, S_wear, "tilt_down", False),
    (27.44, S_rebuild, "pan_r", False), (29.79, S_replaced, "push", False), (31.52, S_days, "pan_l", False),
    (33.28, S_thisweek, "pull", True), (35.36, S_lastweek, "tilt_up", False), (37.26, S_trade, "push", False),
]

TEMPO = 1.08
SHOTS = [(round(t0 / TEMPO, 3), f, m, fl) for (t0, f, m, fl) in SHOTS]
END = round(39.6 / TEMPO + 0.25, 2)

def shot_at(t):
    for i in range(len(SHOTS) - 1, -1, -1):
        if t >= SHOTS[i][0]:
            t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            return i, SHOTS[i], (t - SHOTS[i][0]) / (t1 - SHOTS[i][0]), t - SHOTS[i][0]
    return 0, SHOTS[0], 0, 0

MOVES = ["push", "pan_r", "tilt_up", "pull", "pan_l", "tilt_down", "push", "crash"]

def camera(img, move, k, lt, idx=0):
    """v2: every shot is chopped into ~1.1s beats; each beat gets its own fast move + a zoom jump (vidIQ flagged static frames)."""
    seg = int(lt / 1.1); kk = (lt % 1.1) / 1.1
    if seg > 0: move = MOVES[(MOVES.index(move) + seg * 3 + idx) % len(MOVES)] if move in MOVES else "push"
    base = 1.0 + (0.14 if seg % 2 else 0.0)
    e = ease(kk); z, dx, dy = base, 0.0, 0.0
    if move == "push": z = base + 0.2 * e
    elif move == "pull": z = base + 0.22 - 0.2 * e
    elif move == "crash": z = base + 0.32 * (kk ** 0.5)
    elif move == "pan_r": z = base + 0.16; dx = 110 - 220 * e
    elif move == "pan_l": z = base + 0.16; dx = -110 + 220 * e
    elif move == "tilt_up": z = base + 0.16; dy = -160 + 320 * e
    elif move == "tilt_down": z = base + 0.16; dy = 160 - 320 * e
    z += 0.02 * math.sin(lt * 3.1); rot = 2.5 * math.sin(lt * 2.2 + idx)
    if idx >= 16: z = 1.0 + (z - 1.0) * 0.35; dx *= 0.3; dy *= 0.3
    if idx == 0:                                       # hook: violent shake while the bolt melts
        dx += 14 * math.sin(lt * 37); dy += 12 * math.cos(lt * 29); rot += 1.5 * math.sin(lt * 23)
    M = cv2.getRotationMatrix2D((W / 2 - dx, H / 2 - dy), rot, z)
    M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def keyword(c, s, k):
    sc = 0.5 + 0.5 * back(min(1, k)); c.save(); c.translate(540, 330); c.scale(sc, sc)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(120); wid = c.text_extents(s)[2]
    size = min(120, int(120 * 900 / max(1, wid)))
    outline_text(c, s, 0, 0, size, "#ffffff", 20); c.restore()

def frame(i):
    t = i / FPS
    idx, (t0, fn, move, flash), k, lt = shot_at(t)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if idx == 0: lt += 0.3                       # frame 1 already mid-action
    kw = fn(c, lt, k); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    img = np.ascontiguousarray(camera(img, move, k, lt, idx))
    if kw and kw[0] and lt >= kw[1]:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        keyword(cairo.Context(s2), kw[0], (lt - kw[1]) / 0.25); s2.flush()
    if fn in (S_hook, S_trade):
        s3 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        (title_hook if fn is S_hook else title_ask)(cairo.Context(s3), lt if fn is S_trade else 1.0); s3.flush()
    if flash and lt < 0.2:
        a = 1 - lt / 0.2; img = cv2.addWeighted(img, 1 - a * 0.85, np.full_like(img, 255), a * 0.85, 0)
    return img

def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, fn, mv, fl in SHOTS[1:]: place(buf, t0 - 0.12, whoosh(0.35), 0.10)
    for t0, fn, mv, fl in SHOTS:
        if fl: place(buf, t0, ding(1760, 0.7), 0.3)
        else: place(buf, t0 + 0.05, pop(), 0.2)
    place(buf, 9.7 / TEMPO, thud(), 0.35); place(buf, 0.3, thud(), 0.25)
    for i in range(7): place(buf, (20.0 + 0.15 * i + 0.7) / TEMPO, pop(), 0.18)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    if sys.argv[1] == "sfx":
        from bro import write_wav; write_wav(sys.argv[2], make_sfx()); sys.exit()
    if sys.argv[1] == "sheet":
        out = sys.argv[2]; tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in (t0 + 0.0 if j == 0 else t0 + 0.3, t0 + (t1 - t0) * 0.8):
                im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480))
                cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        rows = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        cv2.imwrite(out, np.vstack(rows)); sys.exit()
    if sys.argv[1] == "still":
        for a in sys.argv[2:]: cv2.imwrite(f"{OUT}/st_{a}.png", cv2.resize(frame(int(float(a) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
