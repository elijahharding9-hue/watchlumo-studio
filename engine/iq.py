"""IQ 1000 (built on Freeze Time v2 engine): one shot per PHRASE (rule 25), animated characters, every phrase shown literally. Look 2.0. Daniel."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look2 as L
import sets2 as S2
from look2 import tagtext, add_light, grade, vignette, dof, blank, bigface, eyes, HEAD, WHITE, SHIRT, MINT, LOW, RIM
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, font, camera, zoom_through, debris, burst, ring_wave, title
JOB = os.environ.get("SXJOB", "/home/claude/iq")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
def wt(phrase, n=0): return at(phrase, n) + 0.06
END = WORDS[-1][2] + 2.2
ICE = (150, 210, 255); CREAM = (240, 225, 200); GOLD = (255, 200, 90)
SETS = {}
def bgset(key, fn, blur=0, frozen=False):
    k = (key, blur, frozen)
    if k not in SETS:
        if (key, 0, False) not in SETS:
            im = fn(); grade(im); vignette(im); SETS[(key, 0, False)] = im
        im = SETS[(key, 0, False)].copy()
        if frozen:
            g = ImageOps.grayscale(im.convert("RGB")).convert("RGB"); im = Image.blend(Image.blend(im.convert("RGB"), g, 0.7), Image.new("RGB", im.size, (70, 120, 190)), 0.25).convert("RGBA")
        if blur: im = dof(im, blur)
        SETS[k] = im
    return SETS[k].copy()
def street(fr=True, blur=0): return bgset("st", L.street_dusk, blur, fr)
def room(fr=True, blur=0): return bgset("bd", L.bedroom_sunset, blur, fr)
def night():
    def b():
        im = blank((14, 16, 32)); d = D(im); d.rectangle([P(330), P(300), P(900), P(980)], fill=(10, 12, 30)); d.rectangle([P(345), P(315), P(885), P(965)], fill=(24, 32, 70))
        d.ellipse([P(700), P(380), P(790), P(470)], fill=(230, 235, 255)); d.rectangle([0, P(1400), P(W), P(H)], fill=(12, 12, 24)); add_light(im, 745, 425, 300, (120, 140, 220), 0.5)
        add_light(im, 260, 1250, 300, (255, 200, 120), 0.8); return im
    return bgset("night", b)
def card_bg(col=(6, 10, 22)): return bgset(("card", col), lambda: blank(col))
# ---------------- animated stick character
def actor(im, x, fy, s, t, mood="calm", look=(0, 0), rim=ICE, walk=0.0, arms="down", jump=0.0, grey=0.0, frozen=False, flip=1):
    d = D(im); hr = 34 * s; bob = 0 if frozen else abs(math.sin(t * 7)) * 6 * s * (walk > 0)
    fy = fy - jump; hip = fy - 150 * s - bob; sh = hip - 95 * s; hy = sh - hr - 4 * s
    ph = t * 7 * (1 if walk else 0)
    for sg in (-1, 1):
        sw = math.sin(ph + (0 if sg < 0 else math.pi)) * 34 * s * walk; lift = max(0, math.cos(ph + (0 if sg < 0 else math.pi))) * 18 * s * walk
        d.line([(P(x + sg * 8 * s), P(hip)), (P(x + sg * 8 * s + sw * 0.5), P(hip + 75 * s)), (P(x + sg * 8 * s + sw), P(fy - lift))], fill=HEAD, width=P(5 * s), joint="curve")
    d.rounded_rectangle([P(x - 24 * s), P(sh), P(x + 24 * s), P(hip)], radius=P(10 * s), fill=SHIRT)
    A = {"down": ((200, 0), (-20, 0)), "shrug": ((150, 60), (30, -60)), "wave": ((200, 0), (-60, 50)), "up": ((120, 0), (60, 0)),
         "carry": ((-20, 0), (-10, 0)), "snap": ((200, 0), (-40, 30)), "point": ((200, 0), (-5, 0)), "write": ((200, 0), (10, 20))}[arms]
    for k, sg in enumerate((-1, 1)):
        base, amp = A[k]; ang = math.radians(base + amp * math.sin(t * 6)) if not frozen else math.radians(base)
        if arms == "down" and walk: ang = math.radians(base + (-25 if sg < 0 else 25) * math.sin(ph + (0 if sg < 0 else math.pi)) * 0.8)
        if arms == "down" and not walk: ang = math.radians(250 if sg < 0 else -70)
        sx0 = x + sg * 22 * s; ex = sx0 + math.cos(ang) * 75 * s * (1 if sg > 0 else 1); ey = sh + 8 * s - math.sin(ang) * 75 * s
        if arms == "down" and not walk: ex, ey = sx0 + sg * 12 * s, sh + 75 * s
        d.line([(P(sx0), P(sh + 8 * s)), (P(ex), P(ey))], fill=HEAD, width=P(5 * s))
    glow(im, lambda dd: dd.ellipse([P(x - hr - 3 * s), P(hy - hr - 3 * s), P(x + hr + 3 * s), P(hy + hr + 3 * s)], outline=rim + (220,), width=P(3 * s)), 6, 1)
    d = D(im); d.ellipse([P(x - hr), P(hy - hr), P(x + hr), P(hy + hr)], fill=HEAD)
    if grey > 0:
        c = tuple(int(lerp(14, 215, grey)) for _ in range(3)); d.chord([P(x - hr), P(hy - hr), P(x + hr), P(hy + hr * 0.1)], 180, 360, fill=c)
    eyes(d, x, hy, hr, mood, (look[0] * flip, look[1])); return (x, hy, hr)
def numtag(im, x, y, n, sz=64):
    c = MINT if n < 25 else GOLD if n < 45 else LOW; add_light(im, x, y, sz * 1.6, c, 0.35); tagtext(im, x, y, str(n), sz, c)
def flash(im, k, col=(225, 240, 255)):
    if 0 <= k < 1: im.alpha_composite(Image.new("RGBA", im.size, col + (int(230 * (1 - k)),)))
def birds(im, t, frozen, y0=520, n=9, sc=1.0):
    d = D(im); rr = random.Random(4)
    for k in range(n):
        x = 120 + k * 110 + rr.uniform(-30, 30) + (0 if frozen else t * 220); y = y0 + rr.uniform(-80, 120); wing = 0.6 if frozen else math.sin(t * 16 + k)
        d.line([(P(x - 30 * sc), P(y - 16 * wing * sc)), (P(x), P(y)), (P(x + 30 * sc), P(y - 16 * wing * sc))], fill=(20, 20, 30), width=P(6 * sc), joint="curve")
def rainfx(im, t, speed):
    d = D(im); rr = random.Random(8)
    for k in range(90):
        x, y = rr.uniform(0, W), rr.uniform(0, H); y = (y + t * speed) % H; L_ = 26 if speed > 50 else 8
        d.line([(P(x), P(y)), (P(x - 3), P(y + L_))], fill=(200, 225, 255, 160), width=P(3))
def crowd(im, t, frozen=True, rim=ICE):
    for k, (x, fy, s, w) in enumerate(((150, 1500, 0.9, 1), (380, 1480, 0.8, 1), (760, 1490, 0.85, 1), (960, 1510, 0.9, 1))):
        actor(im, x, fy, s, 1.3 + k, "calm", (1 if k % 2 else -1, 0), rim, walk=w, frozen=frozen)

GOLDN = (255, 210, 110)
def classroom():
    def b():
        im = blank((30, 26, 34)); d = D(im)
        for x in range(0, W, 140): d.rectangle([P(x), 0, P(x + 70), P(1400)], fill=(34, 29, 38))
        d.rectangle([P(80), P(380), P(1000), P(940)], fill=(60, 44, 36)); d.rectangle([P(100), P(400), P(980), P(920)], fill=(26, 52, 44))
        d.rectangle([0, P(1400), P(W), P(H)], fill=(40, 30, 30)); add_light(im, 540, 300, 500, (255, 220, 160), 0.6); return im
    return bgset("class", b)
def iq_tag(im, x, y, n, sz=64): c = GOLDN; add_light(im, x, y, sz * 1.6, c, 0.4); tagtext(im, x, y, f"IQ {n:,}", sz, c)
MF = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
from PIL import ImageFont
def mfont(sz): return ImageFont.truetype(MF, P(sz))
def scribbles(d, x0, y0, x1, y1, n, seed=1, col=(230, 240, 235)):
    rr = random.Random(seed); f = mfont(40)
    for k in range(n):
        x, y = rr.uniform(x0, x1 - 120), y0 + (k * 56) % (y1 - y0); d.text((P(x), P(y)), rr.choice(["x²+y²", "∫f(x)dx", "Σn³", "e^iπ+1", "√π", "∂ψ/∂t", "dy/dx", "lim→∞", "Δ=b²-4ac"]), font=f, fill=col)
def b_wake(im, t, u):   # frame 0: you jolt awake, IQ counter racing 100 -> 1,000 above your head
    im.paste(room(False)); d = D(im); d.rectangle([P(140), P(1260), P(700), P(1400)], fill=(26, 18, 20)); d.rounded_rectangle([P(250), P(1235), P(700), P(1290)], radius=P(14), fill=(80, 100, 150))
    x, y, r = actor(im, 330, 1300, 1.3, t, "shock", (0.4, -0.6), rim=GOLDN, arms="up")
    n = int(lerp(100, 1000, eout(min(1, t / 1.6)))); iq_tag(im, x, y - r - 110, n, 80)
    title(im, [("YOU WAKE UP WITH", 76, CREAM), ("AN IQ OF 1,000", 104, GOLDN)], 1.0, 300)
def b_card(im, t, u):
    im.paste(card_bg((14, 10, 4))); sc = 1 + 0.2 * max(0, 1 - t * 4); add_light(im, 540, 900, 650, GOLDN, 0.6); tagtext(im, 540, 820, "IQ", 140, CREAM); tagtext(im, 540, 1020, "1,000", int(280 * sc), GOLDN)
def kitchen(blur=0): return bgset("kitchen2", S2.kitchen_morning, blur)
def cls(): return bgset("class2", S2.classroom_day)
def seat(im, x, ty, s, t, mood, look, arms="down", rim=RIM, frozen=False): return actor(im, x, ty + 150 * s, s, t, mood, look, rim, arms=arms, frozen=frozen)
def eat_arm(im, x, ty, s, t):   # spoon going bowl -> mouth
    d = D(im); k = 0.5 + 0.5 * math.sin(t * 5); hx, hy = x + 40 * s, ty - 20 - k * 170 * s
    d.line([(P(x + 22 * s), P(ty - 230 * s)), (P(hx), P(hy))], fill=HEAD, width=P(6 * s)); d.line([(P(hx), P(hy)), (P(hx + 10 * s), P(hy - 50 * s))], fill=(200, 200, 210), width=P(6 * s))
def b_breakfast(im, t, u):  # you and your brother at the breakfast table; he's stuck on his maths
    im.paste(kitchen()); x, y, r = seat(im, 320, 1500, 1.7, t, "calm", (1, 0.6)); eat_arm(im, 320, 1500, 1.7, t)
    seat(im, 770, 1500, 1.35, t, "worried", (-0.6, 0.6), arms="write"); iq_tag(im, x, y - r - 90, 1000, 60)
    S2.breakfast_table_front(im, 1500, bowls=((290, 0),)); d = D(im); d.rectangle([P(650), P(1440), P(900), P(1485)], fill=(245, 245, 240)); scribbles(d, 660, 1442, 890, 1480, 1, 3, (60, 60, 70))
def b_solve(im, t, u):  # over-the-shoulder: the worksheet fills itself, cereal beside it, glowing tick
    im.paste(kitchen(16)); d = D(im); d.rectangle([P(0), P(1150), P(W), P(H)], fill=(150, 104, 74))
    d.chord([P(780), P(1180), P(1060), P(1400)], 0, 180, fill=(240, 240, 245)); d.rectangle([P(120), P(700), P(740), P(1500)], fill=(245, 245, 240))
    for k in range(10): d.line([(P(150), P(780 + k * 70)), (P(710), P(780 + k * 70))], fill=(190, 210, 235), width=P(3))
    scribbles(d, 160, 740, 700, 1440, int(min(12, t * 11)), 5, (40, 40, 60))
    if t > 1.0: glow(im, lambda dd: dd.line([(P(300), P(1100)), (P(420), P(1230)), (P(660), P(920))], fill=(90, 220, 120), width=P(30)), 16, 2)
def b_bro(im, t, u):  # brother at the table, jaw drop, spoon falls
    im.paste(kitchen(10)); bigface(im, 540, 1200, 300, "shock", (0, 0), rim=RIM); d = D(im)
    sy = 1500 + 900 * min(1, t / 0.6) ** 2; d.line([(P(820), P(sy)), (P(860), P(sy - 120))], fill=(200, 200, 210), width=P(14)); tagtext(im, 540, 640, "?!", 140, CREAM)
def kids_at_desks(im, t, look=(0, -0.5), mood="calm", frozen=False, skip_front=False):
    for ry, s, xs in DESKS:
        for k, x in enumerate(xs):
            if skip_front and ry == DESKS[-1][0] and k == 1: continue
            seat(im, x, ry, s, t + k, mood, look, frozen=frozen)
        d = D(im)
        for x in xs: S2.desk_front(d, x, ry, s)
DESKS = S2.DESK_ROWS
def b_board(im, t, u):  # teacher writes the hardest problem in the world; class watches
    im.paste(cls()); d = D(im); n = int(min(4, t * 4)); scribbles(d, 500, 260, 1020, 590, n, 9)
    actor(im, 900, 1120, 0.9, t, "calm", (-1, -0.3), rim=RIM, arms="write"); tagtext(im, 760, 700, "HARDEST PROBLEM IN THE WORLD", 34, (200, 60, 50))
    kids_at_desks(im, t, (0.4, -0.8))
def b_joke(im, t, u):  # teacher smirks at the class
    im.paste(bgset("class2b", lambda: L.dof(S2.classroom_day(), 12))); bigface(im, 540, 1220, 300, "calm", (0.5, 0), rim=RIM); d = D(im); d.arc([P(450), P(1300), P(640), P(1400)], 20, 160, fill=WHITE, width=P(10))
def b_walkup(im, t, u):  # you stand up from your desk and walk to the board
    im.paste(cls()); d = D(im); scribbles(d, 500, 260, 1020, 590, 4, 9)
    kids_at_desks(im, t, (1, -0.8), "shock", skip_front=True)
    k = ease(t / 0.9); x, y, r = actor(im, lerp(380, 640, k), lerp(1900, 1140, k), lerp(1.0, 0.9, k), t, "calm", (1, -0.5), walk=1.0, rim=(255, 210, 110)); iq_tag(im, x, y - r - 70, 1000, 46)
def b_finish(im, t, u):  # the whole board floods with working, chalk dust
    im.paste(cls()); d = D(im); scribbles(d, 500, 260, 1020, 590, min(30, int(4 + t * 22)), 9)
    actor(im, 760, 1140, 0.9, t * 3, "calm", (0, -1), arms="write", rim=(255, 210, 110)); rr = random.Random(int(t * 15))
    for k in range(14): x, y = rr.uniform(600, 950), rr.uniform(500, 900); d.ellipse([P(x - 5), P(y - 5), P(x + 5), P(y + 5)], fill=(240, 240, 240, 170))
    kids_at_desks(im, t, (0.8, -1), "shock", skip_front=True)
def b_silent(im, t, u):  # the class, frozen with jaws open
    im.paste(cls()); d = D(im); scribbles(d, 500, 260, 1020, 590, 30, 9); kids_at_desks(im, 1.0, (0, -0.3), "shock", frozen=True)
def b_cure(im, t, u):  # a glowing vial, a DNA helix spinning
    im.paste(card_bg((6, 14, 20))); d = D(im); add_light(im, 540, 900, 500, (90, 220, 255), 0.6)
    for k in range(24):
        yy = 520 + k * 34; a = t * 3 + k * 0.5
        for sg in (-1, 1): d.ellipse([P(540 + sg * math.sin(a) * 160 - 12), P(yy - 12), P(540 + sg * math.sin(a) * 160 + 12), P(yy + 12)], fill=(120, 230, 255) if sg > 0 else (255, 140, 200))
        d.line([(P(540 - math.sin(a) * 160), P(yy)), (P(540 + math.sin(a) * 160), P(yy))], fill=(180, 200, 220, 120), width=P(4))
    tagtext(im, 540, 1480, "CURE: FOUND", 96, (120, 240, 160)) if t > 0.8 else None
def b_night(im, t, u):  # formulas orbit you in the dark
    im.paste(night()); x, y, r = actor(im, 540, 1600, 1.3, t, "calm", (0, -0.6), rim=GOLDN, arms="up"); d = D(im); f = mfont(44)
    for k in range(10):
        a = t * 0.8 + k * 0.63; px, py = 540 + math.cos(a) * 380, 1100 + math.sin(a) * 260
        d.text((P(px), P(py)), ["E=mc²", "∞", "π", "ψ", "Σ", "∫", "√2", "λ", "Ω", "∂"][k], font=f, fill=GOLDN + (220,), anchor="mm")
    iq_tag(im, x, y - r - 80, 1000, 52)
def b_onemore(im, t, u):  # close-up: your eyes go wide
    im.paste(night()); im = im if True else im; bigface(im, 540, 1220, 320, "calm" if t < 0.6 else "shock", (0, -0.2), rim=GOLDN)
def b_date(im, t, u):  # a calendar date, glitching red
    im.paste(card_bg((16, 4, 6))); d = D(im); d.rounded_rectangle([P(260), P(560), P(820), P(1240)], radius=P(40), fill=(240, 240, 245)); d.rounded_rectangle([P(260), P(560), P(820), P(740)], radius=P(40), fill=(220, 50, 50))
    rr = random.Random(int(t * 10)); txt = "??" if t < 0.6 else str(rr.randint(1, 28)); d.text((P(540), P(1000)), txt, font=font(260), fill=HEAD, anchor="mm")
    for dx, c in ((-14, (255, 70, 90)), (14, (80, 200, 255))):
        if int(t * 8) % 3 == 0: d.text((P(540 + dx), P(1000)), txt, font=font(260), fill=c + (150,), anchor="mm")
    tagtext(im, 540, 1420, "THE DAY THE WORLD ENDS", 64, LOW)
def b_sooner(im, t, u):  # earth, a red countdown racing
    im.paste(card_bg((4, 4, 12))); d = D(im); add_light(im, 540, 1200, 500, (60, 110, 220), 0.6); d.ellipse([P(240), P(900), P(840), P(1500)], fill=(40, 90, 180))
    for k in range(5): d.ellipse([P(320 + k * 90), P(1000 + (k % 2) * 160), P(420 + k * 90), P(1100 + (k % 2) * 160)], fill=(60, 150, 90))
    s = max(0, 999 - int(t * 260)); tagtext(im, 540, 640, f"{s} DAYS", 150, LOW)
def b_warn(im, t, u):  # you talk, your speech bubble is pure maths; people stare blankly
    im.paste(street(False)); x, y, r = actor(im, 300, 1650, 1.3, t, "worried", (1, 0), arms="shrug", rim=GOLDN)
    for k in range(2): actor(im, 700 + k * 200, 1640, 1.2, t + k, "calm", (-1, 0), rim=RIM)
    d = D(im); d.rounded_rectangle([P(120), P(780), P(820), P(1080)], radius=P(40), fill=(30, 30, 50, 230)); scribbles(d, 150, 800, 800, 1060, 5, 2, GOLDN)
def b_nobody(im, t, u):
    im.paste(street(False, 10)); x, y, r = actor(im, 540, 1650, 1.5, t, "worried", (0, 0.4), rim=GOLDN)
    for k in range(3): p = (t * 1.2 + k * 0.33) % 1; tagtext(im, 240 + k * 300, 1000 - p * 200, "?", 90, CREAM)
def b_choice(im, t, u):
    im.paste(card_bg()); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=GOLDN, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=ICE, width=P(6))
    tagtext(im, 290, 760, "KEEP", 100, GOLDN); tagtext(im, 290, 880, "IQ 1,000", 70, GOLDN); tagtext(im, 790, 760, "GO BACK", 90, ICE); tagtext(im, 790, 880, "TO NORMAL", 64, ICE)
    actor(im, 290, 1260, 0.8, t, "calm", (0, 0), arms="up", rim=GOLDN); actor(im, 790, 1260, 0.8, t, "calm", (0, 0), arms="shrug")
    tagtext(im, 540, 380, "WOULD YOU KEEP IT?", 72, CREAM); tagtext(im, 540, 1560, "COMMENT BELOW", 64, MINT)
def _old_bro(im, t, u):
    im.paste(room(False, 14)); bigface(im, 540, 1220, 300, "shock", (0, 0), rim=RIM); tagtext(im, 540, 640, "?!", 140, CREAM)
def _old_joke(im, t, u):  # teacher smirks
    im.paste(classroom()); bigface(im, 540, 1220, 300, "calm", (0.5, 0), rim=RIM); d = D(im); d.arc([P(450), P(1300), P(640), P(1400)], 20, 160, fill=WHITE, width=P(10))
def b_ten(im, t, u):
    im.paste(card_bg((14, 10, 4))); sc = 1 + 0.25 * max(0, 1 - t * 4); add_light(im, 540, 900, 600, GOLDN, 0.6); tagtext(im, 540, 880, "10", int(320 * sc), GOLDN); tagtext(im, 540, 1120, "SECONDS", 100, CREAM)
def b_doctors(im, t, u):
    im.paste(card_bg((8, 18, 26))); add_light(im, 540, 800, 500, (90, 220, 255), 0.5)
    for k in range(3): x, y, r = actor(im, 220 + k * 320, 1600, 1.2, t + k, "shock", (0, 0), rim=(120, 220, 255), arms="up" if k == 1 else "shrug")
    tagtext(im, 540, 500, "100 YEARS", 120, (120, 230, 255))
def b_everything(im, t, u):  # flash-cut icons: planet, atom, brain, black hole
    im.paste(card_bg((6, 6, 14))); i = int(t / 0.3) % 4; d = D(im); add_light(im, 540, 960, 500, GOLDN, 0.4)
    if i == 0: d.ellipse([P(340), P(760), P(740), P(1160)], fill=(60, 120, 200)); d.ellipse([P(200), P(930), P(880), P(990)], outline=GOLDN, width=P(10))
    elif i == 1:
        for a in range(3): d.ellipse([P(540 - 300), P(960 - 110), P(540 + 300), P(960 + 110)], outline=(120, 230, 255), width=P(8)) if a == 0 else None
        d.ellipse([P(500), P(920), P(580), P(1000)], fill=GOLDN)
        for a in (60, 120): d.line([(P(540 - 260 * math.cos(math.radians(a))), P(960 - 260 * math.sin(math.radians(a)))), (P(540 + 260 * math.cos(math.radians(a))), P(960 + 260 * math.sin(math.radians(a))))], fill=(120, 230, 255), width=P(8))
    elif i == 2: d.ellipse([P(360), P(780), P(720), P(1140)], fill=(240, 130, 160)); [d.arc([P(380 + k * 40), P(800), P(560 + k * 40), P(1100)], 200, 340, fill=(200, 80, 110), width=P(8)) for k in range(6)]
    else: d.ellipse([P(390), P(810), P(690), P(1110)], fill=(0, 0, 0)); d.ellipse([P(300), P(920), P(780), P(1000)], outline=(255, 150, 60), width=P(16))
S = [
    ("you wake up", b_wake, "push", 0.05, (540, 960), {}),
    ("and your iq", b_card, "crash", 0.1, (540, 900), {"shake": 6}),
    ("at breakfast you", b_breakfast, "pan_r", 0.06, (540, 1300), {}),
    ("and solve it", b_solve, "push", 0.08, (540, 1000), {}),
    ("before he's even", b_bro, "push", 0.1, (540, 1100), {}),
    ("at school your", b_board, "pull", 0.06, (540, 1000), {}),
    ("as a joke", b_joke, "push", 0.08, (540, 1100), {}),
    ("you walk up", b_walkup, "pan_r", 0.06, (540, 1200), {}),
    ("and finish it", b_finish, "push", 0.1, (540, 900), {}),
    ("in ten seconds", b_ten, "crash", 0.1, (540, 900), {"shake": 6}),
    ("the whole class", b_silent, "pull", 0.08, (540, 1400), {}),
    ("by lunch you've", b_cure, "push", 0.08, (540, 1000), {}),
    ("doctors have been", b_doctors, "pull", 0.06, (540, 1200), {}),
    ("by night you", b_night, "pull", 0.08, (540, 1100), {}),
    ("how almost everything", b_everything, "push", 0.08, (540, 960), {}),
    ("then you work", b_onemore, "push", 0.1, (540, 1100), {}),
    ("the exact date", b_date, "crash", 0.1, (540, 950), {"shake": 6}),
    ("and it's a", b_sooner, "push", 0.08, (540, 900), {}),
    ("you try to", b_warn, "pan_r", 0.06, (540, 1200), {}),
    ("but nobody's smart", b_nobody, "push", 0.06, (540, 1300), {}),
    ("so would you", b_choice, "pull", 0.05, (540, 960), {}),
]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
GR = {}
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; dur = max(0.1, nxt - st[0]); u = t / dur; ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    h = ex.get("hit", 0.05); sh = ex.get("shake", 0) * max(0, 1 - (t - h) / 0.5) if ex.get("shake") and t >= h else 0
    o = camera(im, u, st[2], st[3], st[4], sh, T, 0)
    if ex.get("zi") and t < 0.15: o = zoom_through(o, t / 0.15, (540, 960), False)
    o = o.convert("RGB"); k = int(T * 12) % 6
    if k not in GR: GR[k] = Image.effect_noise((W // 2, H // 2), 40).resize((W, H)).convert("RGB")
    return Image.blend(o, GR[k], 0.035)
def cuts(): return [s[0] for s in SHOTS[1:]]
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            T = s[0] + (nxt - s[0]) * 0.6; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl)
            dd.rectangle([0, 0, 110, 22], fill=(0, 0, 0)); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 9; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
