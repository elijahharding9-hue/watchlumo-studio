"""What if you could see how many times you'll ever see someone again? Battery-video look (LEARNINGS rule 19). Brady J."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import *
JOB = os.environ.get("SXJOB", "/home/claude/seeagain")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.2
MINT, LOW = (120, 235, 190), (255, 95, 90)
BGC = {}
def bg(key, fn):
    if key not in BGC: BGC[key] = fn().filter(ImageFilter.GaussianBlur(P(2.5)))
    return BGC[key].copy()
# ------------------------------------------------------------------ helpers
def gtext(im, x, y, txt, sz, col=MINT, a=1.0, blur=14):
    if a <= 0: return
    f = font(sz); cc = col + (int(255 * min(1, a)),)
    glow(im, lambda dd: dd.text((P(x), P(y)), txt, font=f, fill=cc, anchor="mm"), blur, 1)
    D(im).text((P(x), P(y)), txt, font=f, fill=cc, anchor="mm")
def tag(im, ch, n, s=1.0, col=None, a=1.0):
    hx, hy, hr = ch["head"]; c = col or (MINT if (isinstance(n, str) or n > 9) else LOW)
    soft_light(im, hx, hy - hr - 60 * s, 120 * s, c, int(70 * a)); gtext(im, hx, hy - hr - 60 * s, n if isinstance(n, str) else f"{n:,}", 64 * s, c, a)
def grandad_face(im, hx, hy, hr):
    d = D(im)
    for sg in (-1, 1): d.chord([P(hx + sg * hr * 0.55 - hr * 0.4), P(hy - hr * 0.75), P(hx + sg * hr * 0.55 + hr * 0.4), P(hy - hr * 0.05)], 180 if sg < 0 else 270, 270 if sg < 0 else 360, fill=(230, 230, 235))
    for sg in (-1, 1): d.ellipse([P(hx + sg * hr * 0.16 - hr * 0.2), P(hy + hr * 0.2), P(hx + sg * hr * 0.16 + hr * 0.2), P(hy + hr * 0.36)], fill=(235, 235, 240))
def grandad(im, x, fy, s, t, mood="smile", look=(0, 0), **kw):
    ch = character(im, x, fy, s, t, mood, look, hood=GREYH, **kw); grandad_face(im, *ch["head"]); return ch
def big_grandad(im, x, y, r, t, mood="smile", look=(0, 0)):
    big_head(im, x, y, r, t, mood, look, hood=GREYH); grandad_face(im, x, y, r)
def card(im, txt, t, col=MINT, sub=None, subcol=CREAM, y=900, sz=300):
    gtext(im, 540, y, txt, sz, col, min(1, t * 4 + 0.2), 22)
    if sub: gtext(im, 540, y + sz * 0.75, sub, 70, subcol, min(1, t * 3))
def glitch(im, txt, y, sz):
    for dx, c in ((-16, (255, 70, 90)), (16, (80, 200, 255))): D(im).text((P(540 + dx), P(y)), txt, font=font(sz), fill=c + (170,), anchor="mm")
# ------------------------------------------------------------------ sets
def kitchen():
    def b():
        im = grad((34, 26, 40), (20, 16, 26)); d = D(im)
        rect(d, 560, 300, 1000, 900, (24, 18, 30), 14); im.alpha_composite(grad((255, 170, 110), (120, 70, 120)).crop((0, 0, P(410), P(570))), (P(575), P(315))); d = D(im)
        skyline(d, 880, 41, (40, 28, 50), (255, 200, 130), 80, 260, 0.3, 575, 985)
        line(d, [(790, 315), (790, 885)], (24, 18, 30), 12); line(d, [(575, 600), (985, 600)], (24, 18, 30), 12)
        soft_light(im, 780, 600, 520, (255, 170, 110), 90); d = D(im)
        for k in range(3): rect(d, 60 + k * 160, 330, 200 + k * 160, 560, (46, 36, 56), 8)
        rect(d, 0, 1220, W, 1270, (60, 46, 60)); rect(d, 0, 1270, W, H, (28, 22, 34)); return im
    return bg("k", b)
def stairs():
    def b():
        im = grad((30, 24, 40), (18, 14, 26)); d = D(im)
        for k in range(9): rect(d, -40 + k * 90, 700 + k * 110, W + 40, 720 + k * 110 + 110, (44 + k * 2, 34, 50), 0); rect(d, -40 + k * 90, 700 + k * 110, W, 712 + k * 110, (70, 54, 74))
        soft_light(im, 900, 300, 500, (255, 180, 120), 80); return im
    return bg("st", b)
def street():
    def b():
        im = grad((24, 22, 50), (70, 50, 80), (40, 30, 64)); d = D(im); stars(d, 50, 3, 0, 0.3)
        skyline(d, 1280, 5, (40, 34, 64), (255, 200, 130), 300, 700, 0.3); skyline(d, 1330, 9, (28, 24, 46), (255, 210, 140), 200, 520, 0.35)
        rect(d, 0, 1330, W, H, (30, 26, 40)); rect(d, 0, 1330, W, 1350, (70, 60, 80))
        for x in (180, 900): line(d, [(x, 1330), (x, 880)], (20, 20, 30), 10); soft_light(im, x, 880, 160, (255, 210, 140), 120); d = D(im)
        return im
    return bg("sr", b)
def living():
    def b():
        im = grad((50, 34, 36), (26, 18, 22)); d = D(im)
        rect(d, 80, 330, 400, 640, (40, 28, 30), 10, (120, 90, 70), 6); rect(d, 110, 360, 370, 610, (90, 70, 60), 6)
        for k in range(3): rect(d, 560 + k * 140, 380, 660 + k * 140, 500, (70, 50, 46), 6, (160, 120, 90), 4)
        soft_light(im, 260, 900, 380, (255, 180, 110), 110); d = D(im)
        rect(d, 0, 1450, W, H, (60, 40, 36)); rect(d, 0, 1450, W, 1470, (90, 62, 52)); return im
    return bg("lv", b)
def bedroom():
    def b():
        im = grad((24, 26, 52), (14, 14, 30)); d = D(im)
        rect(d, 560, 300, 980, 860, (18, 18, 36), 16); im.alpha_composite(grad((40, 50, 110), (20, 24, 60)).crop((0, 0, P(390), P(530))), (P(575), P(315))); d = D(im)
        circ(d, 860, 420, 40, (230, 230, 250)); line(d, [(770, 315), (770, 845)], (18, 18, 36), 12); line(d, [(575, 580), (965, 580)], (18, 18, 36), 12)
        rect(d, 0, 1480, W, H, (26, 22, 40)); return im
    return bg("bd", b)
def doorway(day=True):
    def b():
        im = grad((90, 80, 110), (60, 50, 70)) if day else grad((20, 20, 44), (40, 30, 60)); d = D(im)
        rect(d, 0, 0, W, H, (70, 56, 70) if day else (34, 28, 48)); rect(d, 300, 380, 780, 1560, (30, 22, 30), 8)
        rect(d, 0, 1560, W, H, (50, 40, 50)); return im
    return bg(("door", day), b)
# ------------------------------------------------------------------ shots
def s_hook(im, t, u):
    im.paste(kitchen()); character(im, 170, 1760, 0.6, t, "shock" if t > 1.4 else "calm", (1, -0.6), pose="stand")
    ch = character(im, 540, 1640, 0.8, t, "smile", (-0.6, 0.2), hood=PURPH, hair="bun", pose="cup"); tag(im, ch, 4112, 1.4, a=min(1, 0.2 + t / 0.5))
    rect(D(im), 120, 190, 960, 560, (14, 18, 40, 230), 40, MINT, 4)
    title(im, [("HOW MANY TIMES", 66, CREAM), ("WILL YOU SEE THEM", 66, CREAM), ("AGAIN?", 118, MINT)], 1.0, 255)
def s_down(im, t, u):   # you come downstairs, rubbing your eyes
    im.paste(stairs()); x = lerp(760, 440, ease(u)); y = lerp(1250, 1700, ease(u))
    character(im, x, y, 0.75, t, "calm", (-1, 0.3), pose="walk", legs="walk")
def s_momtag(im, t, u):
    im.paste(kitchen()); ch = character(im, 600, 1640, 0.95, t, "smile", (-0.5, 0.2), hood=PURPH, hair="bun", pose="cup")
    tag(im, ch, 4112, 1.6, a=min(1, t / 0.4)); character(im, 150, 1800, 0.5, t, "shock", (1, -0.8), pose="palms")
def s_morning(im, t, u):
    im.paste(kitchen()); shade(im, (10, 8, 20), 50); big_head(im, 540, 1250, 290, t, "smile", (0.3, 0.1), hood=PURPH); circ(D(im), 540, 940, 100, HEAD)
    gtext(im, 540, 560, "4,112", 150, MINT); bubble(im, 300, 1650, "Morning!", 64, min(1, t / 0.2), (420, 1560), speech=True)
def s_tick(im, t, u):
    im.paste(grad((10, 14, 24), (4, 6, 12))); soft_light(im, 540, 900, 600, MINT, 70)
    k = t - (wt("eleven") - at("it ticks down")); n = "4,112" if k < 0 else "4,111"
    if 0 < k < 0.22: glitch(im, n, 900, 230)
    card(im, n, 1.0, MINT, None, y=900, sz=230)
    if k > 0: gtext(im, 760, 1080, "-1", 90, LOW, min(1, k * 3))
def s_outside(im, t, u):
    im.paste(street()); rr = [(150, 0.5, BLUEH, 2000), (420, 0.46, GREYH, 640), (700, 0.52, PURPH, 3100), (930, 0.44, (60, 130, 110), 15)]
    for k, (x, s, c, n) in enumerate(rr):
        ch = character(im, x, 1620 + (k % 2) * 40, s, t, "calm", (0, 0), hood=c, pose="walk", legs="walk", ph=k, hair="pigtails" if k == 2 else None); tag(im, ch, n, 0.8)
    character(im, lerp(460, 560, u), 1850, 0.62, t, "shock", (0.5, -0.8), pose="stand")
def s_friend(im, t, u):
    im.paste(street()); ch = character(im, 600, 1760, 1.0, t, "smile", (-0.4, 0), hood=BLUEH, pose="wave"); tag(im, ch, 2000, 1.5)
    pill(im, 540, 380, "BEST FRIEND", 56, t - 0.1)
def s_teacher(im, t, u):
    im.paste(street()); ch = character(im, 480, 1760, 1.0, t, "calm", (0.4, 0), hood=(110, 70, 90), hair="bun", pose="hold"); tag(im, ch, 90, 1.5)
    pill(im, 540, 380, "TEACHER", 56, t - 0.1)
def s_driver(im, t, u):
    im.paste(street()); d = D(im); rect(d, 120, 760, 1100, 1560, (230, 180, 50), 50); rect(d, 160, 820, 640, 1180, (150, 200, 230), 20); rect(d, 700, 820, 1060, 1180, (150, 200, 230), 20)
    for x in (300, 900): circ(d, x, 1560, 90, (30, 30, 36)); circ(d, x, 1560, 36, (140, 140, 150))
    ch = character(im, 400, 1330, 0.55, t, "smile", (0.5, 0), hood=(60, 90, 80), pose="hold", bob=False)
    rect(D(im), 160, 1120, 640, 1180, (150, 200, 230), 0); tag(im, ch, 1, 2.4)
    pill(im, 540, 380, "BUS DRIVER", 56, t - 0.1, (90, 16, 20), WHITE, LOW)
def s_visit(im, t, u):
    im.paste(living()); d = D(im); rect(d, 640, 1150, 1000, 1460, (110, 60, 60), 40); rect(d, 600, 1080, 680, 1460, (120, 66, 66), 30)
    soft_light(im, 260, 950, 260, (120, 180, 255), 60 + int(30 * math.sin(t * 9)))
    grandad(im, 820, 1460, 0.7, t, "smile", (-1, 0), pose="sit", legs="sit"); character(im, lerp(80, 300, ease(u)), 1700, 0.6, t, "smile", (1, 0), pose="walk", legs="walk")
def s_three(im, t, u):
    im.paste(living()); shade(im, (10, 6, 8), 60); big_grandad(im, 540, 1240, 300, t, "smile", (0.4, 0.1))
    gtext(im, 540, 620, "3", 260, LOW, min(1, t / 0.5)); soft_light(im, 540, 620, 240, LOW, int(60 * min(1, t / 0.5)))
def s_testing(im, t, u, n=0):
    im.paste(grad((10, 14, 24), (4, 6, 12))); d = D(im); gtext(im, 540, 360, "TESTING IT", 80, CREAM)
    gtext(im, 540, 500, "3", 120, LOW)
    items = ["FACETIME HIM", "OLD PHOTOS", "STAY AWAY"]
    for k, it in enumerate(items[: n + 1]):
        y = 760 + k * 150; rect(d, 200, y - 40, 280, y + 40, None, 10, CREAM, 5); d.text((P(320), P(y)), it, font=font(58), fill=CREAM, anchor="lm")
        if k < n or (k == n and t > 0.7 and n < 2): line(d, [(210, y - 30), (270, y + 30)], LOW, 10); line(d, [(270, y - 30), (210, y + 30)], LOW, 10)
def s_facetime(im, t, u):   # POV: holding the phone, grandad on the screen
    im.paste(bedroom()); d = D(im); rect(d, 300, 520, 780, 1460, (20, 20, 26), 60); rect(d, 330, 580, 750, 1400, (60, 44, 44), 30)
    big_grandad(im, 540, 1000, 150, t, "smile", (0, 0)); d = D(im)
    for sg in (-1, 1): rect(d, 540 + sg * 290 - 70, 1250, 540 + sg * 290 + 70, 1600, HEAD, 50)
    rect(d, 150, 1550, 930, H + 20, HOOD, 60)
    gtext(im, 540, 380, "STILL 3", 110, LOW, min(1, (t - 0.6) * 3))
def s_photos(im, t, u):
    im.paste(bedroom()); d = D(im)
    for k, (x, y, a) in enumerate(((350, 900, -8), (700, 980, 6), (520, 1250, -3))):
        rect(d, x - 190, y - 150, x + 190, y + 150, (240, 236, 225), 6); rect(d, x - 165, y - 125, x + 165, y + 95, (150, 120, 100), 4)
        grandad(im, x, y + 95, 0.28, 0.5, "smile", (0, 0), pose="wave", bob=False)
    gtext(im, 540, 380, "STILL 3", 110, LOW, min(1, (t - 0.5) * 3))
def s_away(im, t, u):
    im.paste(bedroom()); d = D(im); rect(d, 120, 1300, 860, 1480, (60, 70, 130), 30); rect(d, 120, 1240, 300, 1330, (220, 220, 235), 30)
    character(im, 480, 1480, 0.7, t, "sad", (1, -0.3), pose="sit", legs="sit"); rect(D(im), 120, 1360, 860, 1480, (50, 60, 120), 30)
    n = min(7, 1 + int(t * 3.5)); gtext(im, 540, 400, f"DAY {n}", 100, CREAM)
def s_knock(im, t, u):
    im.paste(doorway(True)); d = D(im); rect(d, 320, 400, 760, 1560, (120, 80, 60), 8); circ(d, 700, 1000, 18, (230, 200, 120))
    for k in range(3):
        kk = (t * 2.2 - k * 0.35) % 1.0
        if kk < 0.4: ring_wave(im, 540, 900, kk, 300, (255, 230, 180), 8, 0.4, 1.0)
    gtext(im, 540, 300, "KNOCK KNOCK", 90, CREAM, min(1, t * 3))
def s_grandoor(im, t, u):
    im.paste(doorway(True)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1000, 500, (255, 220, 160), 120)
    ch = grandad(im, 540, 1560, 0.9, t, "smile", (0, 0.2), pose="wave"); tag(im, ch, 3, 2.4, LOW)
def s_two(im, t, u):
    im.paste(grad((20, 8, 12), (6, 4, 8))); soft_light(im, 540, 900, 600, LOW, 70)
    k = t - 0.45; n = "3" if k < 0 else "2"
    if 0 < k < 0.25: glitch(im, n, 900, 420)
    card(im, n, 1.0, LOW, None, y=900, sz=420)
    if k > 0: gtext(im, 760, 1200, "-1", 90, LOW, min(1, k * 3))
def s_either(im, t, u):
    s_testing(im, t, u, 2); d = D(im)
    for k in range(3): y = 760 + k * 150; line(d, [(210, y - 30), (270, y + 30)], LOW, 10); line(d, [(270, y - 30), (210, y + 30)], LOW, 10)
    gtext(im, 540, 500, "2", 120, LOW); gtext(im, 540, 1160, "IT GOES DOWN", 80, LOW, min(1, t * 2)); gtext(im, 540, 1260, "EITHER WAY", 80, LOW, min(1, t * 2 - 0.3))
def s_run(im, t, u):
    im.paste(street()); shade(im, (10, 10, 30), 60); hlines(im, t, 18, (255, 220, 200), 3, -1, 150, 900, 1700)
    character(im, 540 + 30 * math.sin(t * 2), 1700, 0.95, t, "determined", (1, 0), pose="run", legs="run", lean=55)
    dust(im, t % 0.5, 420, 1700, 6, 9, (180, 160, 190), 50, 260); speedlines(im, t, 16, (255, 220, 180), 7, 540, 1200, 80, 420)
def s_opens(im, t, u):
    im.paste(doorway(False)); d = D(im); op = ease(t / 0.8); rect(d, 320, 400, 320 + 440 * (1 - op), 1560, (120, 80, 60), 8)
    rect(d, 320 + 440 * (1 - op), 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1000, 500 * op, (255, 220, 160), 120)
    if op > 0.5: ch = grandad(im, 600, 1560, 0.9, t, "shock", (-0.3, 0.2), pose="stand"); tag(im, ch, 2, 2.4, LOW)
    character(im, 200, 1800, 0.75, t, "sad", (1, -0.4), pose="stand")
def s_hug(im, t, u):
    im.paste(doorway(False)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1100, 650, (255, 200, 140), 160)
    grandad(im, 610, 1620, 0.95, t, "smile", (-1, 0.3), pose="hug"); character(im, 440, 1680, 0.8, t, "sad", (1, -0.3), pose="hug")
    sparkles(im, t, 540, 1150, 10, 380, (255, 210, 180))
def s_one(im, t, u):
    im.paste(grad((20, 8, 12), (6, 4, 8))); soft_light(im, 540, 900, 600, LOW, 70)
    k = t - (wt("one", -1) - at("above his head the")) - 0.1; n = "2" if k < 0 else "1"
    if 0 < k < 0.25: glitch(im, n, 900, 420)
    card(im, n, 1.0, LOW, None, y=900, sz=420)
def s_whisper(im, t, u):   # close-up: grandad whispers, warm doorway light
    im.paste(doorway(False)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1000, 650, (255, 200, 140), 150); shade(im, (20, 10, 10), 40)
    big_grandad(im, 540, 1250, 310, t, "calm", (0, 0.2))
    bubble(im, 540, 560, "I know. I can see them too.", 54, min(1, t / 0.3), (540, 900), speech=True)
def s_notlooking(im, t, u):  # his eyes drift up... above YOUR head
    im.paste(doorway(False)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1000, 650, (255, 200, 140), 130); shade(im, (20, 10, 10), 70)
    big_grandad(im, 540, 1250, 310, t, "worried", (0.0, -1.0) if t > 0.5 else (0, 0.3))
def s_yours(im, t, u):  # grandad's view: you, with a red 1 above your head
    im.paste(street()); shade(im, (10, 4, 8), 120)
    big_head(im, 540, 1300, 300, t, "shock", (0, 0))
    a = min(1, t / 0.6); soft_light(im, 540, 700, 320, LOW, int(110 * a)); gtext(im, 540, 700, "1", 300, LOW, a, 26)
    if t > 1.0 and int(t * 6) % 7 == 0: glitch(im, "1", 700, 300)
    if t > 2.2: shade(im, (0, 0, 0), int(min(235, (t - 2.2) * 160)))
S = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.2
MINT, LOW = (120, 235, 190), (255, 95, 90)
BGC = {}
def bg(key, fn):
    if key not in BGC: BGC[key] = fn().filter(ImageFilter.GaussianBlur(P(2.5)))
    return BGC[key].copy()
# ------------------------------------------------------------------ helpers
def gtext(im, x, y, txt, sz, col=MINT, a=1.0, blur=14):
    if a <= 0: return
    f = font(sz); cc = col + (int(255 * min(1, a)),)
    glow(im, lambda dd: dd.text((P(x), P(y)), txt, font=f, fill=cc, anchor="mm"), blur, 1)
    D(im).text((P(x), P(y)), txt, font=f, fill=cc, anchor="mm")
def tag(im, ch, n, s=1.0, col=None, a=1.0):
    hx, hy, hr = ch["head"]; c = col or (MINT if (isinstance(n, str) or n > 9) else LOW)
    soft_light(im, hx, hy - hr - 60 * s, 120 * s, c, int(70 * a)); gtext(im, hx, hy - hr - 60 * s, n if isinstance(n, str) else f"{n:,}", 64 * s, c, a)
def grandad_face(im, hx, hy, hr):
    d = D(im)
    for sg in (-1, 1): d.chord([P(hx + sg * hr * 0.55 - hr * 0.4), P(hy - hr * 0.75), P(hx + sg * hr * 0.55 + hr * 0.4), P(hy - hr * 0.05)], 180 if sg < 0 else 270, 270 if sg < 0 else 360, fill=(230, 230, 235))
    for sg in (-1, 1): d.ellipse([P(hx + sg * hr * 0.16 - hr * 0.2), P(hy + hr * 0.2), P(hx + sg * hr * 0.16 + hr * 0.2), P(hy + hr * 0.36)], fill=(235, 235, 240))
def grandad(im, x, fy, s, t, mood="smile", look=(0, 0), **kw):
    ch = character(im, x, fy, s, t, mood, look, hood=GREYH, **kw); grandad_face(im, *ch["head"]); return ch
def big_grandad(im, x, y, r, t, mood="smile", look=(0, 0)):
    big_head(im, x, y, r, t, mood, look, hood=GREYH); grandad_face(im, x, y, r)
def card(im, txt, t, col=MINT, sub=None, subcol=CREAM, y=900, sz=300):
    gtext(im, 540, y, txt, sz, col, min(1, t * 4 + 0.2), 22)
    if sub: gtext(im, 540, y + sz * 0.75, sub, 70, subcol, min(1, t * 3))
def glitch(im, txt, y, sz):
    for dx, c in ((-16, (255, 70, 90)), (16, (80, 200, 255))): D(im).text((P(540 + dx), P(y)), txt, font=font(sz), fill=c + (170,), anchor="mm")
# ------------------------------------------------------------------ sets
def kitchen():
    def b():
        im = grad((34, 26, 40), (20, 16, 26)); d = D(im)
        rect(d, 560, 300, 1000, 900, (24, 18, 30), 14); im.alpha_composite(grad((255, 170, 110), (120, 70, 120)).crop((0, 0, P(410), P(570))), (P(575), P(315))); d = D(im)
        skyline(d, 880, 41, (40, 28, 50), (255, 200, 130), 80, 260, 0.3, 575, 985)
        line(d, [(790, 315), (790, 885)], (24, 18, 30), 12); line(d, [(575, 600), (985, 600)], (24, 18, 30), 12)
        soft_light(im, 780, 600, 520, (255, 170, 110), 90); d = D(im)
        for k in range(3): rect(d, 60 + k * 160, 330, 200 + k * 160, 560, (46, 36, 56), 8)
        rect(d, 0, 1220, W, 1270, (60, 46, 60)); rect(d, 0, 1270, W, H, (28, 22, 34)); return im
    return bg("k", b)
def stairs():
    def b():
        im = grad((30, 24, 40), (18, 14, 26)); d = D(im)
        for k in range(9): rect(d, -40 + k * 90, 700 + k * 110, W + 40, 720 + k * 110 + 110, (44 + k * 2, 34, 50), 0); rect(d, -40 + k * 90, 700 + k * 110, W, 712 + k * 110, (70, 54, 74))
        soft_light(im, 900, 300, 500, (255, 180, 120), 80); return im
    return bg("st", b)
def street():
    def b():
        im = grad((24, 22, 50), (70, 50, 80), (40, 30, 64)); d = D(im); stars(d, 50, 3, 0, 0.3)
        skyline(d, 1280, 5, (40, 34, 64), (255, 200, 130), 300, 700, 0.3); skyline(d, 1330, 9, (28, 24, 46), (255, 210, 140), 200, 520, 0.35)
        rect(d, 0, 1330, W, H, (30, 26, 40)); rect(d, 0, 1330, W, 1350, (70, 60, 80))
        for x in (180, 900): line(d, [(x, 1330), (x, 880)], (20, 20, 30), 10); soft_light(im, x, 880, 160, (255, 210, 140), 120); d = D(im)
        return im
    return bg("sr", b)
def living():
    def b():
        im = grad((50, 34, 36), (26, 18, 22)); d = D(im)
        rect(d, 80, 330, 400, 640, (40, 28, 30), 10, (120, 90, 70), 6); rect(d, 110, 360, 370, 610, (90, 70, 60), 6)
        for k in range(3): rect(d, 560 + k * 140, 380, 660 + k * 140, 500, (70, 50, 46), 6, (160, 120, 90), 4)
        soft_light(im, 260, 900, 380, (255, 180, 110), 110); d = D(im)
        rect(d, 0, 1450, W, H, (60, 40, 36)); rect(d, 0, 1450, W, 1470, (90, 62, 52)); return im
    return bg("lv", b)
def bedroom():
    def b():
        im = grad((24, 26, 52), (14, 14, 30)); d = D(im)
        rect(d, 560, 300, 980, 860, (18, 18, 36), 16); im.alpha_composite(grad((40, 50, 110), (20, 24, 60)).crop((0, 0, P(390), P(530))), (P(575), P(315))); d = D(im)
        circ(d, 860, 420, 40, (230, 230, 250)); line(d, [(770, 315), (770, 845)], (18, 18, 36), 12); line(d, [(575, 580), (965, 580)], (18, 18, 36), 12)
        rect(d, 0, 1480, W, H, (26, 22, 40)); return im
    return bg("bd", b)
def doorway(day=True):
    def b():
        im = grad((90, 80, 110), (60, 50, 70)) if day else grad((20, 20, 44), (40, 30, 60)); d = D(im)
        rect(d, 0, 0, W, H, (70, 56, 70) if day else (34, 28, 48)); rect(d, 300, 380, 780, 1560, (30, 22, 30), 8)
        rect(d, 0, 1560, W, H, (50, 40, 50)); return im
    return bg(("door", day), b)
# ------------------------------------------------------------------ shots
def s_hook(im, t, u):
    im.paste(kitchen()); character(im, 170, 1760, 0.6, t, "shock" if t > 1.4 else "calm", (1, -0.6), pose="stand")
    ch = character(im, 540, 1640, 0.8, t, "smile", (-0.6, 0.2), hood=PURPH, hair="bun", pose="cup"); tag(im, ch, 4112, 1.4, a=min(1, 0.2 + t / 0.5))
    rect(D(im), 120, 190, 960, 560, (14, 18, 40, 230), 40, MINT, 4)
    title(im, [("HOW MANY TIMES", 66, CREAM), ("WILL YOU SEE THEM", 66, CREAM), ("AGAIN?", 118, MINT)], 1.0, 255)
def s_down(im, t, u):   # you come downstairs, rubbing your eyes
    im.paste(stairs()); x = lerp(760, 440, ease(u)); y = lerp(1250, 1700, ease(u))
    character(im, x, y, 0.75, t, "calm", (-1, 0.3), pose="walk", legs="walk")
def s_momtag(im, t, u):
    im.paste(kitchen()); ch = character(im, 600, 1640, 0.95, t, "smile", (-0.5, 0.2), hood=PURPH, hair="bun", pose="cup")
    tag(im, ch, 4112, 1.6, a=min(1, t / 0.4)); character(im, 150, 1800, 0.5, t, "shock", (1, -0.8), pose="palms")
def s_morning(im, t, u):
    im.paste(kitchen()); shade(im, (10, 8, 20), 50); big_head(im, 540, 1250, 290, t, "smile", (0.3, 0.1), hood=PURPH); circ(D(im), 540, 940, 100, HEAD)
    gtext(im, 540, 560, "4,112", 150, MINT); bubble(im, 300, 1650, "Morning!", 64, min(1, t / 0.2), (420, 1560), speech=True)
def s_tick(im, t, u):
    im.paste(grad((10, 14, 24), (4, 6, 12))); soft_light(im, 540, 900, 600, MINT, 70)
    k = t - (wt("eleven") - at("it ticks down")); n = "4,112" if k < 0 else "4,111"
    if 0 < k < 0.22: glitch(im, n, 900, 230)
    card(im, n, 1.0, MINT, None, y=900, sz=230)
    if k > 0: gtext(im, 760, 1080, "-1", 90, LOW, min(1, k * 3))
def s_outside(im, t, u):
    im.paste(street()); rr = [(150, 0.5, BLUEH, 2000), (420, 0.46, GREYH, 640), (700, 0.52, PURPH, 3100), (930, 0.44, (60, 130, 110), 15)]
    for k, (x, s, c, n) in enumerate(rr):
        ch = character(im, x, 1620 + (k % 2) * 40, s, t, "calm", (0, 0), hood=c, pose="walk", legs="walk", ph=k, hair="pigtails" if k == 2 else None); tag(im, ch, n, 0.8)
    character(im, lerp(460, 560, u), 1850, 0.62, t, "shock", (0.5, -0.8), pose="stand")
def s_friend(im, t, u):
    im.paste(street()); ch = character(im, 600, 1760, 1.0, t, "smile", (-0.4, 0), hood=BLUEH, pose="wave"); tag(im, ch, 2000, 1.5)
    pill(im, 540, 380, "BEST FRIEND", 56, t - 0.1)
def s_teacher(im, t, u):
    im.paste(street()); ch = character(im, 480, 1760, 1.0, t, "calm", (0.4, 0), hood=(110, 70, 90), hair="bun", pose="hold"); tag(im, ch, 90, 1.5)
    pill(im, 540, 380, "TEACHER", 56, t - 0.1)
def s_driver(im, t, u):
    im.paste(street()); d = D(im); rect(d, 120, 760, 1100, 1560, (230, 180, 50), 50); rect(d, 160, 820, 640, 1180, (150, 200, 230), 20); rect(d, 700, 820, 1060, 1180, (150, 200, 230), 20)
    for x in (300, 900): circ(d, x, 1560, 90, (30, 30, 36)); circ(d, x, 1560, 36, (140, 140, 150))
    ch = character(im, 400, 1330, 0.55, t, "smile", (0.5, 0), hood=(60, 90, 80), pose="hold", bob=False)
    rect(D(im), 160, 1120, 640, 1180, (150, 200, 230), 0); tag(im, ch, 1, 2.4)
    pill(im, 540, 380, "BUS DRIVER", 56, t - 0.1, (90, 16, 20), WHITE, LOW)
def s_visit(im, t, u):
    im.paste(living()); d = D(im); rect(d, 640, 1150, 1000, 1460, (110, 60, 60), 40); rect(d, 600, 1080, 680, 1460, (120, 66, 66), 30)
    soft_light(im, 260, 950, 260, (120, 180, 255), 60 + int(30 * math.sin(t * 9)))
    grandad(im, 820, 1460, 0.7, t, "smile", (-1, 0), pose="sit", legs="sit"); character(im, lerp(80, 300, ease(u)), 1700, 0.6, t, "smile", (1, 0), pose="walk", legs="walk")
def s_three(im, t, u):
    im.paste(living()); shade(im, (10, 6, 8), 60); big_grandad(im, 540, 1240, 300, t, "smile", (0.4, 0.1))
    gtext(im, 540, 620, "3", 260, LOW, min(1, t / 0.5)); soft_light(im, 540, 620, 240, LOW, int(60 * min(1, t / 0.5)))
def s_testing(im, t, u, n=0):
    im.paste(grad((10, 14, 24), (4, 6, 12))); d = D(im); gtext(im, 540, 360, "TESTING IT", 80, CREAM)
    gtext(im, 540, 500, "3", 120, LOW)
    items = ["FACETIME HIM", "OLD PHOTOS", "STAY AWAY"]
    for k, it in enumerate(items[: n + 1]):
        y = 760 + k * 150; rect(d, 200, y - 40, 280, y + 40, None, 10, CREAM, 5); d.text((P(320), P(y)), it, font=font(58), fill=CREAM, anchor="lm")
        if k < n or (k == n and t > 0.7 and n < 2): line(d, [(210, y - 30), (270, y + 30)], LOW, 10); line(d, [(270, y - 30), (210, y + 30)], LOW, 10)
def s_facetime(im, t, u):   # POV: holding the phone, grandad on the screen
    im.paste(bedroom()); d = D(im); rect(d, 300, 520, 780, 1460, (20, 20, 26), 60); rect(d, 330, 580, 750, 1400, (60, 44, 44), 30)
    big_grandad(im, 540, 1000, 150, t, "smile", (0, 0)); d = D(im)
    for sg in (-1, 1): rect(d, 540 + sg * 290 - 70, 1250, 540 + sg * 290 + 70, 1600, HEAD, 50)
    rect(d, 150, 1550, 930, H + 20, HOOD, 60)
    gtext(im, 540, 380, "STILL 3", 110, LOW, min(1, (t - 0.6) * 3))
def s_photos(im, t, u):
    im.paste(bedroom()); d = D(im)
    for k, (x, y, a) in enumerate(((350, 900, -8), (700, 980, 6), (520, 1250, -3))):
        rect(d, x - 190, y - 150, x + 190, y + 150, (240, 236, 225), 6); rect(d, x - 165, y - 125, x + 165, y + 95, (150, 120, 100), 4)
        grandad(im, x, y + 95, 0.28, 0.5, "smile", (0, 0), pose="wave", bob=False)
    gtext(im, 540, 380, "STILL 3", 110, LOW, min(1, (t - 0.5) * 3))
def s_away(im, t, u):
    im.paste(bedroom()); d = D(im); rect(d, 120, 1300, 860, 1480, (60, 70, 130), 30); rect(d, 120, 1240, 300, 1330, (220, 220, 235), 30)
    character(im, 480, 1480, 0.7, t, "sad", (1, -0.3), pose="sit", legs="sit"); rect(D(im), 120, 1360, 860, 1480, (50, 60, 120), 30)
    n = min(7, 1 + int(t * 3.5)); gtext(im, 540, 400, f"DAY {n}", 100, CREAM)
def s_knock(im, t, u):
    im.paste(doorway(True)); d = D(im); rect(d, 320, 400, 760, 1560, (120, 80, 60), 8); circ(d, 700, 1000, 18, (230, 200, 120))
    for k in range(3):
        kk = (t * 2.2 - k * 0.35) % 1.0
        if kk < 0.4: ring_wave(im, 540, 900, kk, 300, (255, 230, 180), 8, 0.4, 1.0)
    gtext(im, 540, 300, "KNOCK KNOCK", 90, CREAM, min(1, t * 3))
def s_grandoor(im, t, u):
    im.paste(doorway(True)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1000, 500, (255, 220, 160), 120)
    ch = grandad(im, 540, 1560, 0.9, t, "smile", (0, 0.2), pose="wave"); tag(im, ch, 3, 2.4, LOW)
def s_two(im, t, u):
    im.paste(grad((20, 8, 12), (6, 4, 8))); soft_light(im, 540, 900, 600, LOW, 70)
    k = t - 0.45; n = "3" if k < 0 else "2"
    if 0 < k < 0.25: glitch(im, n, 900, 420)
    card(im, n, 1.0, LOW, None, y=900, sz=420)
    if k > 0: gtext(im, 760, 1200, "-1", 90, LOW, min(1, k * 3))
def s_either(im, t, u):
    s_testing(im, t, u, 2); d = D(im)
    for k in range(3): y = 760 + k * 150; line(d, [(210, y - 30), (270, y + 30)], LOW, 10); line(d, [(270, y - 30), (210, y + 30)], LOW, 10)
    gtext(im, 540, 500, "2", 120, LOW); gtext(im, 540, 1160, "IT GOES DOWN", 80, LOW, min(1, t * 2)); gtext(im, 540, 1260, "EITHER WAY", 80, LOW, min(1, t * 2 - 0.3))
def s_run(im, t, u):
    im.paste(street()); shade(im, (10, 10, 30), 60); hlines(im, t, 18, (255, 220, 200), 3, -1, 150, 900, 1700)
    character(im, 540 + 30 * math.sin(t * 2), 1700, 0.95, t, "determined", (1, 0), pose="run", legs="run", lean=55)
    dust(im, t % 0.5, 420, 1700, 6, 9, (180, 160, 190), 50, 260); speedlines(im, t, 16, (255, 220, 180), 7, 540, 1200, 80, 420)
def s_opens(im, t, u):
    im.paste(doorway(False)); d = D(im); op = ease(t / 0.8); rect(d, 320, 400, 320 + 440 * (1 - op), 1560, (120, 80, 60), 8)
    rect(d, 320 + 440 * (1 - op), 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1000, 500 * op, (255, 220, 160), 120)
    if op > 0.5: ch = grandad(im, 600, 1560, 0.9, t, "shock", (-0.3, 0.2), pose="stand"); tag(im, ch, 2, 2.4, LOW)
    character(im, 200, 1800, 0.75, t, "sad", (1, -0.4), pose="stand")
def s_hug(im, t, u):
    im.paste(doorway(False)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1100, 650, (255, 200, 140), 160)
    grandad(im, 610, 1620, 0.95, t, "smile", (-1, 0.3), pose="hug"); character(im, 440, 1680, 0.8, t, "sad", (1, -0.3), pose="hug")
    sparkles(im, t, 540, 1150, 10, 380, (255, 210, 180))
def s_one(im, t, u):
    im.paste(grad((20, 8, 12), (6, 4, 8))); soft_light(im, 540, 900, 600, LOW, 70)
    k = t - (wt("one", -1) - at("above his head the")) - 0.1; n = "2" if k < 0 else "1"
    if 0 < k < 0.25: glitch(im, n, 900, 420)
    card(im, n, 1.0, LOW, None, y=900, sz=420)
def s_dontlet(im, t, u):
    im.paste(doorway(False)); d = D(im); rect(d, 320, 400, 760, 1560, (255, 220, 160), 8); soft_light(im, 540, 1100, 650, (255, 200, 140), 160)
    ch = grandad(im, 610, 1620, 0.95, t, "smile", (-1, 0.3), pose="hug"); character(im, 440, 1680, 0.8, t, "sad", (1, -0.3), pose="hug")
    tag(im, ch, 1, 2.6, LOW, a=0.6 + 0.4 * abs(math.sin(t * 2)))
    if t > 1.2: shade(im, (0, 0, 0), int(min(220, (t - 1.2) * 140)))
S = [
    ("what if you", s_hook, "pull", 0.08, (540, 1000), {}),
    ("you come downstairs", s_down, "pan_l", 0.06, (540, 1300), {}),
    ("above your mom's", s_momtag, "push", 0.1, (600, 1100), {}),
    ("she says morning", s_morning, "pull", 0.06, (540, 1000), {"zi": True}),
    ("it ticks down", s_tick, "push", 0.12, (540, 900), {"hit": "ticks down", "shake": 6}),
    ("you walk outside", s_outside, "pan_r", 0.06, (540, 1400), {}),
    ("your best friend", s_friend, "push", 0.08, (600, 1200), {}),
    ("your teacher", s_teacher, "pan_l", 0.06, (480, 1200), {}),
    ("the bus driver", s_driver, "crash", 0.1, (400, 1100), {"shake": 4}),
    ("then you visit", s_visit, "pan_r", 0.06, (540, 1200), {"zo": (820, 1200)}),
    ("above his head#0", s_three, "push", 0.08, (540, 900), {"zi": True}),
    ("so you start", s_testing, "pull", 0.06, (540, 800), {}),
    ("you facetime him", s_facetime, "push", 0.08, (540, 1000), {}),
    ("you look at", s_photos, "pan_l", 0.06, (540, 1000), {}),
    ("you stay away", s_away, "pull", 0.08, (540, 1200), {}),
    ("then on sunday", s_knock, "push", 0.08, (540, 1000), {"shake": 5}),
    ("it's grandad", s_grandoor, "tilt_up", 0.06, (540, 1100), {}),
    ("and above his", s_two, "crash", 0.12, (540, 900), {"shake": 8}),
    ("you can't save", s_either, "pull", 0.06, (540, 1000), {}),
    ("so that night", s_run, "pan_r", 0.08, (540, 1300), {}),
    ("he opens the", s_opens, "push", 0.08, (540, 1100), {}),
    ("and you hug", s_hug, "pull", 0.06, (540, 1200), {}),
    ("above his head the", s_one, "push", 0.12, (540, 900), {"shake": 6}),
    ("then grandad whispers", s_whisper, "push", 0.06, (540, 1100), {"zi": True}),
    ("and he's not", s_notlooking, "push", 0.1, (540, 1000), {}),
    ("he's looking at", s_yours, "pull", 0.08, (540, 900), {"shake": 5}),
]
def ph(p):
    if "#" in p: a, n = p.split("#"); return at(a, int(n))
    return at(p)
SHOTS = [(0.0 if i == 0 else ph(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
GROUPS = make_groups(WORDS)
def frame(T, subs=True):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; dur = max(0.1, nxt - st[0]); u = t / dur; ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    shake = ex.get("shake", 0)
    if "hit" in ex:
        h = wt(ex["hit"]) - st[0]; shake = ex.get("shake", 6) * max(0, 1 - (t - h) / 0.5) if t >= h else 0
    elif shake: shake = shake * max(0.25, 1 - t / 0.6)
    vignette(im, 150)
    o = camera(im, u, st[2], st[3], st[4], shake, T, ex.get("dutch", 0))
    if "zo" in ex and dur - t < 0.22: o = zoom_through(o, 1 - (dur - t) / 0.22, ex["zo"], True)
    if ex.get("zi") and t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    if subs: subtitle(o, T, WORDS, GROUPS, cut=st[0])
    return o.convert("RGB")
def cuts(): return [s[0] for s in SHOTS[1:]], []
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.8):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl)
                dd.rectangle([0, 0, 110, 22], fill=(0, 0, 0)); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 10; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
