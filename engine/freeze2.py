"""Freeze Time v2: one shot per PHRASE (rule 25), animated characters, every phrase shown literally. Look 2.0. Daniel."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look2 as L
from look2 import tagtext, add_light, grade, vignette, dof, blank, bigface, eyes, HEAD, WHITE, SHIRT, MINT, LOW, RIM
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, font, camera, zoom_through, debris, burst, ring_wave, title
JOB = os.environ.get("SXJOB", "/home/claude/2026-12-06-0345")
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
# ---------------- beats (one per phrase)
def b_snap(im, t, u):   # you snap your fingers; a shockwave freezes the city; hook text
    k = t - 0.45; im.paste(street(k > 0)); rainfx(im, t, 0 if k > 0 else 1800)
    crowd(im, t, frozen=k > 0, rim=ICE if k > 0 else RIM)
    x, y, r = actor(im, 540, 1820, 2.3, t, "determined" if False else ("shock" if k > 0 else "calm"), (0, 0), rim=ICE if k > 0 else RIM, arms="snap")
    if -0.1 < k < 0.15: burst(im, x + 160, y + 120, k + 0.1, 220, (255, 255, 255))
    if k > 0: ring_wave(im, x + 150, y + 120, min(1, k / 0.6), 1100, (220, 240, 255), 14, 1.0, 1.0); flash(im, k / 0.3)
    title(im, [("YOU JUST FROZE", 80, CREAM), ("THE ENTIRE WORLD", 96, ICE)], 1.0, 330)
def b_wave(im, t, u):   # colour drains across the city; walkers stop mid-step
    im.paste(street(True)); r = lerp(0, 1400, eout(t / 0.8)); ring_wave(im, 540, 1300, min(1, t / 0.8), 1400, (220, 240, 255), 12, 1.0, 1.0)
    crowd(im, 1.0, frozen=True)
def b_birds(im, t, u):
    im.paste(street(True)); fr = t > 0.3; birds(im, t, fr, 700, 11, 1.6)
def b_rain(im, t, u):   # rain slows... and stops
    im.paste(street(True)); sp = max(0, 1800 * (1 - t / 0.6)); rainfx(im, t * (1 if sp else 0), sp); actor(im, 540, 1600, 1.4, t, "shock", (0, -1), arms="up", frozen=False)
def b_eye(im, t, u):
    im.paste(street(True, 16)); bigface(im, 300, 1250, 360, "shock", (1, -0.1), rim=ICE)
    y = lerp(700, 1080, eout(min(1, t / 0.4))); glow(im, lambda dd: dd.ellipse([P(770), P(y - 60), P(870), P(y + 70)], fill=(200, 230, 255, 230)), 10, 1)
    d = D(im); d.polygon([(P(820), P(y - 120)), (P(775), P(y - 20)), (P(865), P(y - 20))], fill=(200, 230, 255, 230)); d.ellipse([P(790), P(y - 30), P(825), P(y + 5)], fill=WHITE)
def b_notice(im, t, u):  # eyes drift upward
    im.paste(street(True, 16)); bigface(im, 540, 1300, 300, "calm", (0, lerp(0.3, -1, ease(t / 0.8))), rim=ICE)
def b_glow(im, t, u):   # tilt up: a glowing number blooms above your head
    im.paste(street(True)); x, y, r = actor(im, 540, 1700, 2.0, t, "shock", (0, -1), arms="up")
    a = min(1, t / 0.6); add_light(im, x, y - r - 150, 260 * a + 1, MINT, 0.7 * a); tagtext(im, x, y - r - 150, "?", 120, MINT) if t < 0.9 else numtag(im, x, y - r - 150, 16, 140)
def b_sixteen(im, t, u):
    im.paste(card_bg()); sc = 1 + 0.25 * max(0, 1 - t * 4); add_light(im, 540, 900, 600, MINT, 0.5); tagtext(im, 540, 900, "16", int(320 * sc), MINT)
def b_shrug(im, t, u):
    im.paste(street(True)); x, y, r = actor(im, 540, 1650, 1.7, t, "calm", (0, 0), arms="shrug"); numtag(im, x, y - r - 100, 16)
    for k in range(3):
        p = (t * 1.2 + k * 0.33) % 1; tagtext(im, 380 + k * 160, 1000 - p * 200, "?", 70, CREAM)
def b_ignore(im, t, u):  # flick it away and stroll off
    im.paste(street(True)); x, y, r = actor(im, lerp(540, 860, ease(t / 1.0)), 1650, 1.6, t, "calm", (1, 0), walk=1.0, arms="down"); numtag(im, x, y - r - 100, 16)
def b_fun(im, t, u):   # bouncing between frozen people, nicking a hat
    im.paste(street(True)); crowd(im, 1.0, True); jx = lerp(150, 950, (t / 1.0) % 1); jump = abs(math.sin(t * math.pi * 2)) * 260
    x, y, r = actor(im, jx, 1700, 1.2, t, "calm", (1, -0.3), arms="up", jump=jump); L.add_light(im, x, y, 120, (255, 255, 255), 0.15)
    numtag(im, x, y - r - 80, 16, 56)
def b_later(im, t, u):  # time-lapse: the sun races across the sky
    im.paste(street(False)); sx = lerp(100, 980, t / 1.0); add_light(im, sx, 300 + 200 * math.cos(t * 3), 260, (255, 210, 120), 1.0)
    tagtext(im, 540, 1500, "LATER THAT DAY", 80, CREAM)
def sign(d, x, y, a=0):
    pts = [(-160, -80), (160, -80), (160, 80), (-160, 80)]; ca, sa = math.cos(a), math.sin(a)
    d.polygon([(P(x + px * ca - py * sa), P(y + px * sa + py * ca)) for px, py in pts], fill=(200, 60, 60)); d.text((P(x), P(y)), "SALE", font=font(80), fill=WHITE, anchor="mm")
def b_sign(im, t, u):   # the sign snaps off and falls
    im.paste(street(False)); d = D(im); d.rectangle([P(420), P(560), P(660), P(580)], fill=(40, 40, 50))
    y = 700 + 900 * (t / 1.1) ** 2; sign(D(im), 540, min(y, 1250), 0.2 * t); actor(im, 860, 1560, 0.9, t, "calm", (-1, 0))
    if t < 0.3: debris(im, t, 540, 600, 10, 4, (60, 60, 70), 300, 200, 2400, (8, 18))
def b_kid(im, t, u):    # close: the kid looks up, the sign's shadow grows
    im.paste(street(False, 14)); sc = 0.5 + t * 0.8; D(im).ellipse([P(540 - 400 * sc), P(1650 - 80 * sc), P(540 + 400 * sc), P(1650 + 80 * sc)], fill=(0, 0, 0, 60))
    bigface(im, 540, 1250, 260, "shock", (0, -1), rim=(255, 190, 120))
def b_freeze2(im, t, u):  # snap: the sign stops an inch above him
    im.paste(street(True)); sign(D(im), 540, 1250, 0.25); actor(im, 560, 1560, 0.9, 1.0, "shock", (0, -1), frozen=True); flash(im, t / 0.3)
def b_walk(im, t, u):
    im.paste(street(True)); sign(D(im), 540, 1250, 0.25); actor(im, 560, 1560, 0.9, 1.0, "shock", (0, -1), frozen=True)
    x, y, r = actor(im, lerp(120, 420, t / 0.9), 1640, 1.3, t, "calm", (1, 0), walk=1.0); numtag(im, x, y - r - 80, 17, 56)
def b_move(im, t, u):  # carry him clear
    im.paste(street(True)); sign(D(im), 540, 1250, 0.25); k = ease(t / 1.0); x0 = lerp(420, 860, k)
    x, y, r = actor(im, x0, 1640, 1.3, t, "calm", (1, 0), walk=1.0, arms="carry"); actor(im, x0 + 70, 1460, 0.6, 1.0, "shock", (0, -1), frozen=True); numtag(im, x, y - r - 80, 17, 56)
def b_nobody(im, t, u):  # time restarts: CRASH where he was; you walk off; people baffled
    im.paste(street(False)); rainfx(im, t, 1800); d = D(im); sign(d, 540, min(1480, 1250 + 900 * t * t), 0.25 + t)
    if t > 0.15: debris(im, t - 0.15, 540, 1500, 16, 3, (200, 60, 60), 500, 500, 2400, (10, 24)); burst(im, 540, 1500, t - 0.15, 260)
    actor(im, 860, 1560, 0.9, t, "shock", (-1, -0.3)); actor(im, 960, 1560, 1.2, t, "shock", (-1, 0), rim=RIM)
    x, y, r = actor(im, lerp(300, 60, u), 1660, 1.2, t, "calm", (-1, 0), walk=1.0, flip=-1); numtag(im, x, y - r - 80, 18, 56)
    if t > 0.6: tagtext(im, 910, 1180, "?", 90, CREAM)
def b_night(im, t, u):  # night, desk lamp
    im.paste(night()); d = D(im); d.rectangle([P(140), P(1360), P(560), P(1390)], fill=(60, 44, 40))
    x, y, r = actor(im, 300, 1560, 1.1, t, "calm", (1, 0.6), arms="write", rim=RIM); numtag(im, x, y - r - 80, 19, 56)
def b_homework(im, t, u):  # pages blur into a growing stack
    im.paste(night()); d = D(im); d.rectangle([P(140), P(1360), P(900), P(1390)], fill=(60, 44, 40)); n = int(4 + t * 22)
    for k in range(n): d.rectangle([P(600 - (k % 2) * 6), P(1350 - k * 14), P(860 - (k % 2) * 6), P(1362 - k * 14)], fill=(240, 240, 245), outline=(180, 180, 190))
    rr = random.Random(int(t * 20))
    for k in range(8): px, py = rr.uniform(200, 900), rr.uniform(700, 1300); d.rectangle([P(px - 50), P(py - 30), P(px + 50), P(py + 30)], fill=(240, 240, 245, 180))
    x, y, r = actor(im, 300, 1560, 1.1, t * 3, "calm", (1, 0.6), arms="write", rim=RIM); numtag(im, x, y - r - 80, int(lerp(19, 21, min(1, t / 1.5))), 56)
def b_dinner(im, t, u):  # mom frozen mid-shout in the doorway; you tiptoe past
    im.paste(room(True)); d = D(im); d.rectangle([P(700), P(700), P(980), P(1400)], fill=(255, 220, 160))
    actor(im, 840, 1400, 1.2, 1.0, "shock", (-1, 0), rim=RIM, arms="wave", frozen=True); d = D(im); d.ellipse([P(800), P(1000), P(880), P(1060)], fill=(80, 50, 40))
    L.add_light(im, 840, 1100, 300, (255, 220, 160), 0.4); tagtext(im, 700, 860, "DINNER!", 80, CREAM)
    x, y, r = actor(im, lerp(200, 520, u), 1600, 1.1, t, "calm", (1, 0), walk=0.6); numtag(im, x, y - r - 80, 22, 56)
def b_weekend(im, t, u):  # calendar pages flip MON -> SAT
    im.paste(card_bg((12, 10, 20))); days = ["MON", "TUE", "WED", "THU", "FRI", "SAT"]; i = min(5, int(t / 0.18)); d = D(im)
    d.rounded_rectangle([P(290), P(600), P(790), P(1200)], radius=P(40), fill=(240, 240, 245)); d.rounded_rectangle([P(290), P(600), P(790), P(760)], radius=P(40), fill=(220, 70, 60))
    d.text((P(540), P(990)), days[i], font=font(170), fill=HEAD, anchor="mm")
def b_rooftop(im, t, u):  # sit and freeze a gorgeous sunset
    im.paste(room(False)); x, y, r = actor(im, 420, 1320, 1.0, t, "calm", (1, -0.6), rim=RIM, arms="snap" if t < 0.4 else "down"); numtag(im, x, y - r - 70, 23, 52)
    if 0.35 < t < 0.7: flash(im, (t - 0.35) / 0.35, (255, 230, 200))
def b_hours(im, t, u):   # a clock spins wildly over the sunset; the number climbs
    im.paste(room(False, 10)); d = D(im); cx, cy = 540, 900
    d.ellipse([P(cx - 260), P(cy - 260), P(cx + 260), P(cy + 260)], fill=(240, 240, 245)); a1, a2 = t * 14, t * 1.2
    d.line([(P(cx), P(cy)), (P(cx + math.cos(a1) * 200), P(cy + math.sin(a1) * 200))], fill=HEAD, width=P(10)); d.line([(P(cx), P(cy)), (P(cx + math.cos(a2) * 130), P(cy + math.sin(a2) * 130))], fill=HEAD, width=P(16))
    numtag(im, 540, 1350, int(lerp(23, 34, min(1, t / 1.0))), 120)
def b_climb(im, t, u):
    im.paste(card_bg((16, 10, 8))); n = int(lerp(34, 48, min(1, t / 1.2))); sc = 1 + 0.1 * math.sin(t * 20); add_light(im, 540, 900, 600, GOLD if n < 45 else LOW, 0.6)
    tagtext(im, 540, 900, str(n), int(300 * sc), GOLD if n < 45 else LOW)
def b_dontcare(im, t, u):  # grinning, shrugging, strolling
    im.paste(street(False)); x, y, r = actor(im, lerp(300, 700, u), 1650, 1.6, t, "calm", (1, 0), walk=0.8, arms="shrug", rim=RIM); numtag(im, x, y - r - 100, 49)
def b_morning(im, t, u):
    im.paste(street(False)); add_light(im, 900, 400, 500, (255, 220, 150), 0.6); actor(im, lerp(100, 400, u), 1680, 1.2, t, "calm", (1, 0), walk=1.0, rim=RIM)
def b_window(im, t, u):   # walking past a shop window, your reflection walks with you; you turn
    im.paste(street(False)); d = D(im); d.rectangle([P(140), P(820), P(940), P(1500)], fill=(30, 40, 60)); d.rectangle([P(160), P(840), P(920), P(1480)], fill=(60, 80, 110))
    add_light(im, 540, 1150, 400, (120, 160, 220), 0.4); x = lerp(300, 540, ease(min(1, t / 1.0)))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); actor(lay, x + 20, 1440, 1.1, t, "calm", (-1, 0), walk=1.0 if t < 1 else 0, rim=(200, 200, 200), grey=1.0)
    im.alpha_composite(Image.blend(Image.new("RGBA", im.size, (0, 0, 0, 0)), lay, 0.4)); actor(im, x, 1700, 1.2, t, "calm" if t < 1 else "shock", (1, -0.3) if t < 1 else (0, -0.6), walk=1.0 if t < 1 else 0, rim=RIM)
def old_face(im, x, y, r, grey, wr):
    bigface(im, x, y, r, "shock", (0, 0), rim=LOW); d = D(im); c = tuple(int(lerp(20, 215, grey)) for _ in range(3))
    for sg in (-1, 1): d.chord([P(x + sg * r * 0.55 - r * 0.45), P(y - r * 0.85), P(x + sg * r * 0.55 + r * 0.45), P(y + r * 0.1)], 180 if sg < 0 else 270, 270 if sg < 0 else 360, fill=c)
    for k in range(int(3 * wr)): d.arc([P(x - r * 0.35), P(y - r * 0.75 + k * r * 0.09), P(x + r * 0.35), P(y - r * 0.45 + k * r * 0.09)], 200, 340, fill=(110, 110, 120), width=P(5))
    if wr > 0.6:
        for sg in (-1, 1): d.arc([P(x + sg * r * 0.55 - r * 0.15), P(y - r * 0.05), P(x + sg * r * 0.55 + r * 0.15), P(y + r * 0.2)], 20, 160, fill=(110, 110, 120), width=P(4))
def b_grey(im, t, u):
    im.paste(street(False, 18)); D(im).rectangle([0, 0, P(W), P(H)], fill=(20, 30, 50, 110)); old_face(im, 540, 1220, 320, min(1, t / 0.7), 0)
def b_wrinkles(im, t, u):
    im.paste(street(False, 18)); D(im).rectangle([0, 0, P(W), P(H)], fill=(20, 30, 50, 110)); old_face(im, 540, 1220, 380, 1, min(1, t / 0.6))
def b_fiftytwo(im, t, u):
    im.paste(street(False, 18)); D(im).rectangle([0, 0, P(W), P(H)], fill=(20, 30, 50, 110)); old_face(im, 540, 1350, 300, 1, 1)
    if t > 0.9: add_light(im, 540, 700, 280, LOW, 0.8); tagtext(im, 540, 700, "52", 240, LOW)
    if 0.9 < t < 1.15: [D(im).text((P(540 + dx), P(700)), "52", font=font(240), fill=c + (170,), anchor="mm") for dx, c in ((-16, (255, 70, 90)), (16, (80, 200, 255)))]
def b_never(im, t, u):
    im.paste(card_bg((10, 6, 10))); tagtext(im, 540, 700, "52", 300, LOW); s = "IT WAS NEVER A COUNTDOWN"; n = int(len(s) * min(1, t / 0.8)); tagtext(im, 540, 1000, s[:n], 62, CREAM)
def b_age(im, t, u):
    im.paste(card_bg((10, 6, 10))); tagtext(im, 540, 700, "52", 300, LOW); tagtext(im, 540, 1000, "IT WAS YOUR AGE", 100, LOW)
def b_choice(im, t, u):
    im.paste(card_bg()); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=ICE, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=LOW, width=P(6))
    tagtext(im, 290, 800, "USE IT", 100, ICE); tagtext(im, 790, 760, "NEVER", 100, LOW); tagtext(im, 790, 880, "AGAIN", 100, LOW)
    actor(im, 290, 1260, 0.8, t, "calm", (0, 0), arms="snap"); actor(im, 790, 1260, 0.8, t, "worried", (0, 0), arms="shrug", rim=LOW, grey=1)
    tagtext(im, 540, 380, "WOULD YOU STILL USE IT?", 66, CREAM); tagtext(im, 540, 1560, "COMMENT BELOW", 64, MINT)
S = [
    ("you just froze", b_snap, "push", 0.05, (540, 960), {"shake": 8, "hit": 0.45}),
    ("with one snap", b_wave, "pull", 0.08, (540, 1200), {}),
    ("birds hang in", b_birds, "tilt_up", 0.08, (540, 800), {}),
    ("a raindrop stops", b_rain, "push", 0.08, (540, 1100), {}),
    ("an inch from", b_eye, "push", 0.12, (800, 1000), {}),
    ("then you notice", b_notice, "push", 0.06, (540, 1200), {}),
    ("a glowing number", b_glow, "tilt_up", 0.1, (540, 900), {}),
    ("sixteen", b_sixteen, "crash", 0.1, (540, 900), {"shake": 6}),
    ("you've got no", b_shrug, "pull", 0.06, (540, 1200), {}),
    ("so you ignore", b_ignore, "pan_r", 0.06, (700, 1300), {}),
    ("and start having", b_fun, "pan_r", 0.08, (540, 1300), {}),
    ("later that day", b_later, "pull", 0.06, (540, 900), {}),
    ("a sign comes", b_sign, "tilt_down", 0.06, (540, 1000), {}),
    ("toward a little", b_kid, "push", 0.1, (540, 1200), {}),
    ("you freeze time", b_freeze2, "crash", 0.08, (540, 1300), {"shake": 6}),
    ("walk over", b_walk, "pan_r", 0.06, (400, 1400), {}),
    ("and move him", b_move, "pan_r", 0.06, (600, 1400), {}),
    ("nobody ever knows", b_nobody, "pull", 0.08, (540, 1300), {"shake": 8, "hit": 0.15}),
    ("that night you", b_night, "push", 0.06, (400, 1300), {}),
    ("a whole year", b_homework, "push", 0.08, (540, 1200), {}),
    ("before your mom", b_dinner, "pan_r", 0.06, (540, 1200), {}),
    ("by the weekend", b_weekend, "push", 0.08, (540, 900), {}),
    ("you're freezing time", b_rooftop, "pull", 0.08, (500, 1100), {}),
    ("for hours", b_hours, "push", 0.08, (540, 900), {}),
    ("the number keeps", b_climb, "crash", 0.08, (540, 900), {"shake": 4}),
    ("but you don't", b_dontcare, "pan_r", 0.06, (540, 1300), {}),
    ("then one morning", b_morning, "pan_r", 0.06, (540, 1300), {}),
    ("you catch your", b_window, "push", 0.06, (540, 1200), {}),
    ("grey hair", b_grey, "push", 0.08, (540, 1000), {"zi": True}),
    ("wrinkles", b_wrinkles, "push", 0.1, (540, 1100), {}),
    ("and above your", b_fiftytwo, "tilt_up", 0.1, (540, 900), {"shake": 8, "hit": 0.95}),
    ("it was never", b_never, "pull", 0.05, (540, 900), {}),
    ("it was your", b_age, "push", 0.08, (540, 900), {"shake": 4}),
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
        sh.save(f"{JOB}/review2.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
