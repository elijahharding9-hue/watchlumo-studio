"""What if every time you slept, you woke up one day earlier? Dark battery-video look (rules 19-21). Brady J."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import *
JOB = os.environ.get("SXJOB", "/home/claude/backwards")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.4
MINT, LOW, BLUE = (120, 235, 190), (255, 95, 90), (130, 180, 255)
BGC = {}
def bg(key, fn):
    if key not in BGC: BGC[key] = fn().filter(ImageFilter.GaussianBlur(P(2.5)))
    return BGC[key].copy()
def gtext(im, x, y, txt, sz, col=MINT, a=1.0, blur=14):
    if a <= 0: return
    f = font(sz); cc = col + (int(255 * min(1, a)),)
    glow(im, lambda dd: dd.text((P(x), P(y)), txt, font=f, fill=cc, anchor="mm"), blur, 1); D(im).text((P(x), P(y)), txt, font=f, fill=cc, anchor="mm")
def glitch(im, txt, x, y, sz):
    for dx, c in ((-16, (255, 70, 90)), (16, (80, 200, 255))): D(im).text((P(x + dx), P(y)), txt, font=font(sz), fill=c + (170,), anchor="mm")
def phone(im, x, y, s, day, t, sub=None, col=BLUE):
    d = D(im); rect(d, x - 170 * s, y - 330 * s, x + 170 * s, y + 330 * s, (16, 16, 22), 40 * s); rect(d, x - 150 * s, y - 300 * s, x + 150 * s, y + 300 * s, (20, 30, 60), 24 * s)
    soft_light(im, x, y, 200 * s, col, 70); gtext(im, x, y - 120 * s, "9:41", 70 * s, CREAM); gtext(im, x, y + 10 * s, day, 62 * s, col);
    if sub: gtext(im, x, y + 90 * s, sub, 34 * s, CREAM)
def counter(im, n, t, y=880, label="DAYS LEFT", col=MINT):
    gtext(im, 540, y - 170, label, 70, CREAM); gtext(im, 540, y, f"{n:,}", 230, col, 1, 22)
# ------------------------------------------------------------------ sets
def bedroom(night=False):
    def b():
        im = grad((24, 26, 52), (14, 14, 30)) if night else grad((60, 54, 90), (34, 30, 56)); d = D(im)
        rect(d, 560, 300, 980, 860, (18, 18, 36), 16)
        win = grad((40, 50, 110), (20, 24, 60)) if night else grad((150, 160, 190), (90, 100, 140))
        im.alpha_composite(win.crop((0, 0, P(390), P(530))), (P(575), P(315))); d = D(im)
        rr = random.Random(4)
        for k in range(30): x, y = rr.uniform(585, 960), rr.uniform(325, 835); line(d, [(x, y), (x - 3, y + 18)], (200, 215, 255, 160), 3)
        line(d, [(770, 315), (770, 845)], (18, 18, 36), 12); line(d, [(575, 580), (965, 580)], (18, 18, 36), 12)
        rect(d, 0, 1480, W, H, (26, 22, 40)); return im
    return bg(("bed", night), b)
def bed(d): rect(d, 80, 1300, 820, 1490, (60, 70, 130), 30); rect(d, 80, 1240, 260, 1330, (220, 220, 235), 30)
def kitchen():
    def b():
        im = grad((40, 36, 56), (22, 20, 32)); d = D(im)
        rect(d, 560, 300, 1000, 900, (24, 18, 30), 14); im.alpha_composite(grad((140, 150, 180), (80, 90, 130)).crop((0, 0, P(410), P(570))), (P(575), P(315))); d = D(im)
        rr = random.Random(6)
        for k in range(30): x, y = rr.uniform(590, 980), rr.uniform(330, 880); line(d, [(x, y), (x - 3, y + 18)], (210, 220, 255, 160), 3)
        line(d, [(790, 315), (790, 885)], (24, 18, 30), 12); line(d, [(575, 600), (985, 600)], (24, 18, 30), 12)
        for k in range(3): rect(d, 60 + k * 160, 330, 200 + k * 160, 560, (52, 44, 66), 8)
        rect(d, 0, 1220, W, 1270, (66, 56, 72)); rect(d, 0, 1270, W, H, (30, 26, 38)); return im
    return bg("k", b)
def table(d, y=1380, x0=150, x1=930): rect(d, x0, y, x1, y + 40, (130, 90, 70), 10); rect(d, x0 + 40, y + 40, x0 + 70, y + 330, (100, 66, 50)); rect(d, x1 - 70, y + 40, x1 - 40, y + 330, (100, 66, 50))
def street():
    def b():
        im = grad((40, 44, 70), (90, 80, 110)); d = D(im); skyline(d, 1280, 5, (50, 50, 80), (255, 210, 140), 300, 700, 0.25); skyline(d, 1330, 9, (34, 34, 56), (255, 215, 150), 200, 520, 0.3)
        rect(d, 0, 1330, W, H, (36, 34, 46)); rect(d, 0, 1330, W, 1350, (80, 76, 90)); return im
    return bg("st", b)
def nursery():
    def b():
        im = grad((30, 22, 40), (14, 10, 20)); d = D(im); rect(d, 600, 320, 960, 760, (18, 14, 26), 14)
        im.alpha_composite(grad((30, 40, 90), (14, 18, 50)).crop((0, 0, P(330), P(410))), (P(615), P(335))); d = D(im); stars(d, 20, 5, 0, 0.35); circ(d, 860, 430, 34, (240, 240, 250))
        soft_light(im, 300, 900, 420, (255, 200, 140), 120); d = D(im); rect(d, 0, 1460, W, H, (34, 26, 40)); return im
    return bg("nur", b)
def black(): return Image.new("RGBA", (W * K, H * K), (6, 6, 10, 255))
def baby(d, x, y, s=1.0):
    d.ellipse([P(x - 110 * s), P(y - 70 * s), P(x + 110 * s), P(y + 90 * s)], fill=(235, 230, 240)); circ(d, x - 40 * s, y - 20 * s, 55 * s, HEAD)
    for sg in (-1, 1): circ(d, x - 40 * s + sg * 18 * s, y - 24 * s, 11 * s, WHITE)
# ------------------------------------------------------------------ shots
def s_hook(im, t, u):   # frame 1: you bolt up in bed, phone glitches FRIDAY -> THURSDAY
    im.paste(bedroom()); d = D(im); bed(d)
    character(im, 330, 1480, 0.75, t, "shock", (1, -0.4), (90, 220, 255), pose="palms", legs="sit"); rect(D(im), 80, 1360, 820, 1490, (50, 60, 120), 30)
    k = t - (wt("thursday") - 0.0); day = "FRIDAY" if k < 0 else "THURSDAY"
    phone(im, 790, 1080, 0.95, day, t, "SLEPT: FRIDAY" if k >= 0 else None, BLUE if k < 0 else LOW)
    if -0.25 < k < 0.2 or (k < 0 and int(t * 5) % 4 == 0): glitch(im, day, 790, 1090, 60)
    rect(D(im), 110, 170, 970, 520, (14, 18, 40, 235), 40, LOW, 5)
    title(im, [("YOU SLEPT ON FRIDAY", 66, CREAM), ("WOKE UP ON", 66, CREAM), ("THURSDAY", 120, LOW)], 1.0, 230)
def s_breakfast(im, t, u):
    im.paste(kitchen()); d = D(im); table(d, 1420, 80, 1000)
    character(im, 760, 1640, 0.8, t, "smile", (-0.6, 0.2), hood=PURPH, hair="bun", pose="cup"); character(im, 330, 1700, 0.75, t, "worried", (0.7, -0.2), pose="hold", legs="sit")
    rain(im, t, 40, 7, (210, 220, 255), 90, 0.1, 500); pill(im, 540, 380, "SAME BREAKFAST", 56, t - 0.1)
def s_samewords(im, t, u):
    im.paste(kitchen()); shade(im, (10, 8, 20), 50); big_head(im, 540, 1260, 290, t, "smile", (0.3, 0.1), hood=PURPH); circ(D(im), 540, 950, 100, HEAD)
    bubble(im, 540, 560, "Morning! Don't forget your coat.", 52, min(1, t / 0.2), (540, 880), speech=True)
    title(im, [("AGAIN.", 120, LOW)], t - 0.9, 300)
def s_test(im, t, u):
    im.paste(grad((10, 14, 24), (4, 6, 12))); d = D(im); gtext(im, 540, 360, "TESTING IT", 84, CREAM)
    for k, it in enumerate(["STAY AWAKE", "WRITE ON HAND", "TELL SOMEONE"]):
        y = 700 + k * 160; rect(d, 200, y - 42, 284, y + 42, None, 10, CREAM, 5); d.text((P(330), P(y)), it, font=font(60), fill=CREAM, anchor="lm")
def s_awake(im, t, u):
    im.paste(bedroom(True)); d = D(im); bed(d)
    character(im, 330, 1480, 0.75, t, "determined", (1, -0.5), pose="hold", legs="sit"); rect(D(im), 80, 1360, 820, 1490, (40, 46, 100), 30)
    hh = 1 + int(u * 4.9); gtext(im, 780, 1060, f"{hh}:00 AM", 90, CREAM); pill(im, 540, 380, "STAY AWAKE", 56, t - 0.1)
def s_blink(im, t, u):
    k = t - 0.25
    if k < 0.18: im.paste(black()); return
    im.paste(bedroom()); shade(im, (0, 0, 0), int(max(0, 200 - k * 600)))
    phone(im, 540, 1000, 1.3, "WEDNESDAY", t, None, LOW)
    if k < 0.4: glitch(im, "WEDNESDAY", 540, 1015, 80)
def s_help(im, t, u):   # POV: HELP written on your palm
    im.paste(bedroom(True)); shade(im, (0, 0, 10), 60); d = D(im)
    rect(d, 380, 1300, 700, H + 40, HOOD, 60); d.ellipse([P(300), P(760), P(780), P(1380)], fill=HEAD)
    for k in range(4): rect(d, 320 + k * 115, 430 + abs(k - 1.5) * 50, 420 + k * 115, 900, HEAD, 50)
    line(d, [(760, 1200), (930, 990)], HEAD, 100)
    gtext(im, 540, 1090, "HELP", 110, (240, 240, 255), min(1, t / 0.3), 6)
def s_gone(im, t, u):
    im.paste(bedroom()); d = D(im)
    rect(d, 380, 1300, 700, H + 40, HOOD, 60); d.ellipse([P(300), P(760), P(780), P(1380)], fill=HEAD)
    for k in range(4): rect(d, 320 + k * 115, 430 + abs(k - 1.5) * 50, 420 + k * 115, 900, HEAD, 50)
    line(d, [(760, 1200), (930, 990)], HEAD, 100)
    if t < 0.5: gtext(im, 540, 1090, "HELP", 110, (240, 240, 255), 1 - t * 2, 6)
    title(im, [("GONE.", 130, LOW)], t - 0.4, 360)
def s_tell(im, t, u):
    im.paste(street()); ch = character(im, 330, 1700, 0.85, t, "worried", (1, 0), pose="palms")
    character(im, 760, 1700, 0.85, t, "shock", (-1, 0), hood=BLUEH, pose="stand")
    bubble(im, 330, 760, "It's going backwards!", 50, min(1, t / 0.2), (330, 980), speech=True)
def s_neverheard(im, t, u):
    im.paste(street()); shade(im, (10, 10, 20), 40); big_head(im, 540, 1240, 300, t, "calm", (0, 0), hood=BLUEH)
    bubble(im, 540, 560, "What are you on about?", 54, min(1, t / 0.2), (540, 880), speech=True)
def s_maths(im, t, u):
    im.paste(grad((10, 14, 24), (4, 6, 12))); soft_light(im, 540, 900, 600, MINT, 60)
    gtext(im, 540, 640, "16 YEARS", 130, CREAM, min(1, t * 3)); gtext(im, 540, 820, "=", 110, LOW, min(1, t * 3 - 0.6))
    gtext(im, 540, 1020, "5,840 DAYS", 140, MINT, min(1, t * 3 - 1.2), 20)
def s_count(im, t, u):
    im.paste(grad((10, 14, 24), (4, 6, 12))); soft_light(im, 540, 900, 600, MINT, 60)
    k = t - (wt("one less") - at("and every night")); n = 5840 if k < 0 else 5839
    if 0 < k < 0.25: glitch(im, f"{n:,}", 540, 880, 230)
    counter(im, n, t);
    if k > 0: gtext(im, 790, 1060, "-1", 90, LOW, min(1, k * 3))
def s_weeks(im, t, u):   # calendar pages flying backwards, counter racing down
    im.paste(grad((14, 16, 30), (6, 6, 14))); d = D(im); rr = random.Random(2)
    for k in range(10):
        p = (t * 1.6 + k * 0.13) % 1.0; x = 540 + rr.uniform(-380, 380) * p; y = 1000 - 700 * p; a = int(255 * (1 - p))
        rect(d, x - 90, y - 110, x + 90, y + 110, (240, 240, 245, a), 12); rect(d, x - 90, y - 110, x + 90, y - 60, (220, 70, 60, a), 12)
    counter(im, int(lerp(5839, 5000, ease(u))), t, 1320); speedlines(im, t, 22, (200, 220, 255), 3, 540, 1000, 70, 380)
def s_voice(im, t, u):
    im.paste(bedroom()); s = lerp(0.82, 0.66, ease(u)); character(im, 540, 1700, s, t, "shock", (0, -0.4), pose="palms")
    pill(im, 540, 380, "YOUR VOICE: HIGHER", 54, t - 0.1); counter_small(im, int(lerp(4900, 4500, u)))
def counter_small(im, n): gtext(im, 540, 560, f"{n:,} DAYS LEFT", 64, MINT)
def s_oldphone(im, t, u):
    im.paste(bedroom()); d = D(im); rect(d, 380, 640, 700, 1280, (60, 60, 70), 40); rect(d, 410, 690, 670, 960, (120, 160, 120), 10)
    for r in range(4):
        for c in range(3): rect(d, 430 + c * 80, 1000 + r * 65, 490 + c * 80, 1045 + r * 65, (100, 100, 110), 10)
    gtext(im, 540, 820, "2019", 80, (30, 60, 30)); pill(im, 540, 380, "YOUR OLD PHONE", 56, t - 0.1); counter_small(im, int(lerp(3800, 3500, u)))
def s_grandma(im, t, u):   # she's alive again, making breakfast; you run to her
    im.paste(kitchen()); soft_light(im, 600, 1100, 600, (255, 200, 140), 140)
    ch = character(im, 700, 1640, 0.82, t, "smile", (-0.6, 0.2), hood=(130, 110, 140), hair="bun", pose="wave")
    d = D(im); hx, hy, hr = ch["head"]; circ(d, hx, hy - hr * 1.0, hr * 0.38, (220, 220, 228))
    character(im, lerp(150, 380, ease(u)), 1720, 0.6, t, "shock", (1, -0.3), pose="hug", legs="run" if u < 0.6 else "stand", lean=30 if u < 0.6 else 0)
    title(im, [("GRANDMA", 110, CREAM)], t - 0.3, 380)
def s_years(im, t, u):   # years rewind; you shrink
    im.paste(street()); shade(im, (10, 10, 30), 50); yr = int(lerp(14, 3, ease(u)))
    character(im, 540, 1720, lerp(0.55, 0.32, ease(u)), t, "smile", (0, -0.4), pose="walk", legs="walk")
    hlines(im, t, 16, (220, 230, 255), 5, 1, 120, 300, 1600)
    gtext(im, 540, 600, f"AGE {yr}", 150, CREAM, 1, 18); counter_small(im, int(lerp(3000, 800, ease(u))))
def s_youngmom(im, t, u):
    im.paste(kitchen()); soft_light(im, 540, 1100, 600, (255, 200, 140), 150); big_head(im, 540, 1250, 300, t, "smile", (0, 0), hood=PURPH)
    d = D(im); circ(d, 540, 940, 100, HEAD); sparkles(im, t, 540, 1100, 8, 360, (255, 220, 180))
    title(im, [("NO GREY HAIR", 96, CREAM)], t - 0.6, 380)
def s_lastnight(im, t, u):
    im.paste(nursery()); d = D(im)
    ch = character(im, 600, 1640, 0.85, t, "smile", (-0.6, 0.4), hood=PURPH, hair="bun", pose="hug")
    hx = (ch["hands"][0][0] + ch["hands"][1][0]) / 2; hy = ch["hands"][0][1]; baby(D(im), hx, hy - 20, 0.9)
    gtext(im, 540, 470, "DAYS LEFT", 66, CREAM); gtext(im, 540, 620, "1", 200, LOW, 1, 22)
def s_whisper(im, t, u):
    im.paste(nursery()); shade(im, (10, 6, 12), 80); big_head(im, 540, 1250, 310, t, "calm", (0.4, 0.3), hood=PURPH); circ(D(im), 540, 930, 105, HEAD)
    bubble(im, 540, 520, "Don't be scared.", 60, min(1, t / 0.2), (540, 860), speech=True)
def s_lasttime(im, t, u):  # the twist: then hard cut back to frame 1's phone: FRIDAY
    k = t - (WORDS[-1][2] - at("you did this")) - 0.25
    if k < 0:
        im.paste(nursery()); shade(im, (10, 6, 12), 110); big_head(im, 540, 1250, 310, t, "smile", (0.4, 0.3), hood=PURPH); circ(D(im), 540, 930, 105, HEAD)
        bubble(im, 540, 520, "You did this last time too.", 56, 1.0, (540, 860), speech=True)
    elif k < 0.3: im.paste(black())
    else:
        im.paste(bedroom()); phone(im, 540, 1000, 1.3, "FRIDAY", t, None, BLUE); gtext(im, 540, 1520, "AGAIN.", 110, LOW, min(1, (k - 0.6) * 3))
S = [
    ("you went to", s_hook, "push", 0.1, (600, 1000), {"shake": 3}),
    ("same breakfast", s_breakfast, "pan_r", 0.06, (540, 1300), {}),
    ("your mom says", s_samewords, "push", 0.08, (540, 1000), {"zi": True}),
    ("so you test", s_test, "pull", 0.06, (540, 900), {}),
    ("you stay awake", s_awake, "pan_l", 0.06, (540, 1200), {}),
    ("you blink once", s_blink, "push", 0.1, (540, 1000), {"shake": 6}),
    ("you write help", s_help, "pull", 0.06, (540, 1000), {}),
    ("you wake up", s_gone, "push", 0.08, (540, 1000), {"shake": 4}),
    ("you tell your", s_tell, "pan_r", 0.06, (540, 1300), {}),
    ("next morning he's", s_neverheard, "push", 0.08, (540, 1000), {}),
    ("then you do", s_maths, "pull", 0.06, (540, 900), {}),
    ("and every night", s_count, "push", 0.12, (540, 900), {"shake": 6}),
    ("weeks fly backwards", s_weeks, "crash", 0.1, (540, 1000), {"shake": 4}),
    ("your voice gets", s_voice, "pan_l", 0.06, (540, 1300), {}),
    ("your old phone", s_oldphone, "push", 0.08, (540, 1000), {}),
    ("and one morning", s_grandma, "pan_r", 0.06, (540, 1300), {"zi": True}),
    ("years go by", s_years, "pull", 0.08, (540, 1200), {}),
    ("your mom is", s_youngmom, "push", 0.06, (540, 1100), {}),
    ("on the very", s_lastnight, "tilt_down", 0.06, (540, 1200), {"zo": (600, 1300)}),
    ("don't be scared", s_whisper, "push", 0.06, (540, 1000), {"zi": True}),
    ("you did this", s_lasttime, "push", 0.1, (540, 1000), {}),
]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
GROUPS = make_groups(WORDS)
def frame(T, subs=True):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; dur = max(0.1, nxt - st[0]); u = t / dur; ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    shake = ex.get("shake", 0); shake = shake * max(0.25, 1 - t / 0.6) if shake else 0
    vignette(im, 150)
    o = camera(im, u, st[2], st[3], st[4], shake, T, ex.get("dutch", 0))
    if "zo" in ex and dur - t < 0.22: o = zoom_through(o, 1 - (dur - t) / 0.22, ex["zo"], True)
    if ex.get("zi") and t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    if subs: subtitle(o, T, WORDS, GROUPS, cut=st[0])
    return o.convert("RGB")
def cuts(): return [s[0] for s in SHOTS[1:]]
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
