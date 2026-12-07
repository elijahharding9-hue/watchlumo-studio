"""WatchLumo Short: What If Everyone Vanished Except You? Style B (style_hh illustrated street), vertical 1080x1920.
Shots are drawn on the 16:9 world canvas and a 9:16 window is cropped from it.
python3 vanished.py stills | render A B OUT"""
import math, random, os, sys, json, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep1, ep1_open as O, ep1_day1 as D, style_hh as S
from ep1 import C, P, INK, figure, who, YOU, street_base, pet_store, cage, parrot, rooftop, ins_phone, ins_calls, walkers_right, NOANIM, FONTB, stars
W, H, SS, FPS = 1920, 1080, 2, 30
OW, OH = 1080, 1920
JOB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "jobs", "vanished")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [w[0].lower().strip('.,?!…') for w in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]
    return WORDS[hits[n]][1] - 0.12
END = WORDS[-1][2] + 0.25   # loop: no tail, cut straight back to frame 1
def label(im, txt, t, key=None):
    """kinetic label: navy box, red keyword, pops in"""
    d = ImageDraw.Draw(im, "RGBA"); s = min(1.0, 0.6 + t * 4); f = FONTB(int(86 * s))
    w = d.textlength(txt, font=f); x0, y0 = OW / 2 - w / 2 - 34, 200
    d.rounded_rectangle([x0, y0, x0 + w + 68, y0 + 130 * s], radius=26, fill=(20, 28, 64, 235))
    d.text((OW / 2, y0 + 65 * s), txt, font=f, fill=(255, 70, 60) if key else (255, 255, 255), anchor="mm")
def litter_blow(c, t):
    rr = random.Random(3)
    for k in range(6):
        x = (rr.uniform(-200, 1900) + t * rr.uniform(220, 420)) % 2200 - 150; y = 880 + rr.uniform(-60, 120) + 30 * math.sin(t * 3 + k)
        a = t * 4 + k; c.poly([(x + 40 * math.cos(a), y + 15 * math.sin(a)), (x - 40 * math.cos(a), y - 15 * math.sin(a)), (x - 30 * math.cos(a) + 10, y + 30), (x + 30 * math.cos(a) + 10, y + 30)], (240, 236, 226), 2)
def lamps_off(c, t):
    for Z in range(9, 170, 18):
        for sg in (-1, 1):
            X = sg * 5.6; arm = S.proj(X - math.copysign(1.3, X), 6.2, Z); k = S.ppm(Z); r = max(2.5, k * 0.28)
            if t < 0.3 + (Z - 9) / 160 * 1.0:
                c.ell(arm[0], arm[1] + r * 0.4, r, r * 0.55, (255, 238, 186), 0); c.d.ellipse([P(arm[0] - r * 4, arm[1] - r * 2), P(arm[0] + r * 4, arm[1] + r * 4)], fill=(255, 220, 150, 40))
def bus_exhaust(c, t):
    for j in range(5):
        u = (t * 0.8 + j / 5) % 1; p = S.proj(4.9 + u * 0.9, 0.5 + u * 0.7, 17.0); k = S.ppm(17)
        c.d.ellipse([P(p[0] - (0.15 + 0.4 * u) * k, p[1] - (0.12 + 0.3 * u) * k), P(p[0] + (0.15 + 0.4 * u) * k, p[1] + (0.12 + 0.3 * u) * k)], fill=(230, 230, 236, int(190 * (1 - u))))
def hello_far(c, t):
    p = S.proj(-1.0, 3.0, 70); a = min(1, t * 2.5); s = 1 + 0.08 * math.sin(t * 9)
    d = c.d; f = FONTB(int(70 * s * SS)); w = d.textlength("HELLO?", font=f) / SS
    d.rounded_rectangle([P(p[0] - w / 2 - 26, p[1] - 60), P(p[0] + w / 2 + 26, p[1] + 40)], radius=30 * SS, fill=(255, 255, 255, int(235 * a)), outline=INK, width=5 * SS)
    d.polygon([P(p[0] - 10, p[1] + 38), P(p[0] + 18, p[1] + 38), P(p[0] - 6, p[1] + 80)], fill=(255, 255, 255, int(235 * a)))
    d.text(P(p[0], p[1] - 10), "HELLO?", font=f, fill=(20, 20, 30, int(255 * a)), anchor="mm")
def star_sky(c, t):
    """looking straight up: sky packed with stars, a milky way band, rooftops at the edges"""
    ep1.gradient(c, (6, 8, 26), (20, 24, 60), 0, H); rr = random.Random(8)
    for k in range(900):
        x, y = rr.uniform(0, W), rr.uniform(0, H); r = rr.choice((1, 1, 1, 1.5, 2, 2.5)); tw = 0.6 + 0.4 * math.sin(t * rr.uniform(1, 4) + k)
        c.d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(255, 250, 230, int(255 * tw)))
    for k in range(2200):   # milky way band
        u = rr.random(); x = u * W; y = 820 - u * 640 + rr.gauss(0, 70); r = rr.choice((0.8, 1, 1.2))
        c.d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(220, 210, 255, rr.randint(60, 200)))
    c.d.ellipse([P(-300, 120), P(W + 300, 1000)], fill=(140, 120, 200, 14))
    for sx, sg in ((0, 1), (W, -1)):   # building tops leaning in at the frame edges (we're looking up)
        c.poly([(sx, 0), (sx + sg * 260, 0), (sx + sg * 520, H), (sx, H)], (10, 12, 22), 0)
        c.poly([(sx + sg * 260, 0), (sx + sg * 300, 0), (sx + sg * 560, H), (sx + sg * 520, H)], (24, 26, 44), 0)
    if int(t * 0.7) % 2 == 0 and (t % 1.43) < 0.5:   # a shooting star
        u = (t % 1.43) / 0.5; x0, y0 = 1200 - u * 500, 150 + u * 220; c.line([(x0, y0), (x0 + 140, y0 - 60)], 4, (255, 255, 255))
def shopfront(c, t):
    ep1.gradient(c, (200, 214, 230), (230, 236, 242), 0, 300); c.d.rectangle([P(0, 300), P(W, H)], fill=(200, 110, 80))
    c.d.rectangle([P(560, 190), P(1360, 330)], fill=(40, 120, 90), outline=INK, width=8 * SS)
    c.d.text(P(960, 262), "PET SHOP", font=FONTB(100 * SS), fill=(255, 236, 140), anchor="mm")
    c.d.rectangle([P(600, 380), P(1320, 940)], fill=(140, 196, 220), outline=INK, width=10 * SS)
    for x in (840, 1080): c.line([(x, 380), (x, 940)], 8)
    cage(c, 1.15 * 0 + 0.0, 0.0, 3.0, 1.0) if False else None
    cx, cy = 960, 820   # cage + parrot behind the glass
    for j in range(9): xx = cx - 150 + j * 37; c.line([(xx, cy - 330), (xx, cy)], 5, (190, 170, 110))
    c.d.arc([P(cx - 150, cy - 430), P(cx + 150, cy - 230)], 180, 360, fill=(190, 170, 110), width=8 * SS)
    parrot(c, cx, cy - 200, 34, t, talk=True, d=-1)
    for k in range(3): c.poly([(640 + k * 220, 400), (700 + k * 220, 400), (600 + k * 220, 920), (560 + k * 220, 920)], (255, 255, 255, 0), 0); c.d.polygon([P(640 + k * 240, 390), P(690 + k * 240, 390), P(600 + k * 240, 930), P(570 + k * 240, 930)], fill=(255, 255, 255, 40))
    c.d.rectangle([P(0, 960), P(W, H)], fill=(170, 166, 160))
def big_parrot(c, t):
    ep1.gradient(c, (150, 200, 225), (200, 225, 240), 0, H)
    for j in range(16): xx = 400 + j * 75; c.line([(xx, 0), (xx, H)], 7, (190, 170, 110))
    parrot(c, 1000, 600, 66, t, talk=True, d=-1)
    a = 0.5 + 0.5 * abs(math.sin(t * 5)); d = c.d; f = FONTB(110 * SS)
    d.rounded_rectangle([P(740, 110), P(1180, 290)], radius=40 * SS, fill=(255, 255, 255, int(240 * a)), outline=INK, width=6 * SS)
    d.text(P(960, 200), "HELLO?", font=f, fill=(20, 20, 30, int(255 * a)), anchor="mm")
def SH():
    sh = []
    def add(phrase, base, anim=NOANIM, cam=(1.0, 1.05, 0, 0, 0, 0), n=0, lab=None):
        sh.append(dict(p=phrase, n=n, base=base, anim=anim, cam=cam, lab=lab))
    STD = lambda **k: (lambda: street_base("day", **k))
    FACE = lambda c, t, blink=(0.35, 0.75): O.face_close(c, t, YOU, "worried", blink_at=blink, look=(0, -0.1))
    add("you blink", C, lambda c, t: FACE(c, t), (1.0, 1.06, 0, 0, 0, -30))
    add("and eight billion", STD(bus=False), lambda c, t: litter_blow(c, t), (1.6, 1.0, 120, 80, 40, 0), lab=("8 BILLION GONE", True))
    add("the city doesn't notice", STD(bus=False), lambda c, t: litter_blow(c, t * 0.7), (1.1, 1.2, -300, 300, -120, -120))
    add("traffic lights still", C, lambda c, t: D.traffic_close(c, t), (1.0, 1.08, 330, 350, 0, -20))
    add("a bus sits", STD(), bus_exhaust, (1.25, 1.4, 340, 330, 40, 50))
    add("your phone says", C, lambda c, t: ins_phone(c, t), (1.0, 1.08, 0, 0, 0, 0))
    add("you call forty", C, lambda c, t: ins_calls(c, t), (1.0, 1.06, 0, 0, 0, 0))
    add("on the third night", lambda: street_base("evening", lit=0.55), lambda c, t: D.lamps_on(c, 9), (1.05, 1.15, 60, 60, 0, 0), lab=("DAY 3", False))
    add("the power dies", lambda: street_base("night", lit=0.0, lamps=False, bus=False), lamps_off, (1.0, 1.08, 40, 40, 0, 0))
    add("block by block", lambda: street_base("night", lit=0.0, lamps=False, bus=False), lambda c, t: figure(c, -6.6, 3.6, who(YOU, back=True)), (1.2, 1.3, -280, -280, 0, -60))
    add("and you see more", C, star_sky, (1.0, 1.1, 0, 120, 0, -40))
    add("then on day six", STD(bus=False), lambda c, t: figure(c, -7.0, 3.6, who(YOU, expr="shock" if t > 0.8 else "calm", look=(0.7 * math.sin(t * 2.5), 0))), (1.3, 1.45, -330, -330, 30, 30), lab=("DAY 6", False))
    add("a voice three streets", STD(bus=False), lambda c, t: hello_far(c, t - 2.4), (1.1, 1.35, 60, 60, -20, -20))
    add("you run", STD(camx=0.0, bus=False), walkers_right([(YOU, -2.8, 6.0)], speed=4.0), (1.0, 1.0, -400, 20, 60, 60))
    add("you turn the corner", STD(camx=0.0, bus=False), lambda c, t: None, (1.3, 1.0, -500, 500, 0, 0))
    add("and it's a parrot", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), lambda c, t: parrot(c, *S.proj(1.9, 1.5, 7.8), 0.12 * S.ppm(7.8), t, talk=True, d=-1), (2.0, 2.3, 219, 219, 40, 40))
    add("in a pet shop", C, shopfront, (1.0, 1.08, 0, 0, 0, -20))
    add("shouting hello at", C, big_parrot, (1.0, 1.1, 0, 30, 0, -20))
    add("every morning", lambda: street_base("dawn", lit=0.0, lamps=False, bus=False), lambda c, t: litter_blow(c, t), (1.0, 1.1, 60, 60, 0, 0))
    add("since the second", C, lambda c, t: FACE(c, t, blink=(9, 9)), (1.06, 1.0, 0, 0, -30, 0))   # loops into frame 1
    return sh
SHOTS = []
for s in SH():
    s["t"] = 0.0 if not SHOTS else at(s["p"], s["n"]); SHOTS.append(s)
SHOTS.sort(key=lambda s: s["t"])
_B = {}
def base_for(i):
    if i not in _B:
        if len(_B) > 3: _B.pop(next(iter(_B)))
        c = SHOTS[i]["base"](); _B[i] = (c.im, (S.HY, S.F, S.CAMH, S.CAMX, S.HAZE, S.LITP, S.LAMPON))
    return _B[i]
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s["t"] <= T); s = SHOTS[i]; nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
    t = T - s["t"]; u = min(1, t / max(0.1, nxt - s["t"])); u = u * u * (3 - 2 * u)
    base, st = base_for(i); S.HY, S.F, S.CAMH, S.CAMX, S.HAZE, S.LITP, S.LAMPON = st; S.TT = T
    c = C(); c.im = base.copy(); c.d = ImageDraw.Draw(c.im, "RGBA"); s["anim"](c, t)
    z0, z1, x0, x1, y0, y1 = s["cam"]; z = z0 + (z1 - z0) * u
    hh = H * SS / 2 / z; hw = hh * OW / OH
    cx = (960 + x0 + (x1 - x0) * u) * SS; cy = (540 + y0 + (y1 - y0) * u) * SS
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    im = c.im.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).convert("RGB").resize((OW, OH), Image.BILINEAR)
    if s["lab"]: label(im, s["lab"][0], t, s["lab"][1])
    if t < 0.08 and i > 0: im = Image.blend(Image.new("RGB", (OW, OH)), im, 0.55 + t / 0.08 * 0.45)
    return im
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
            for f in (0.2, 0.85):
                T = s["t"] + (nxt - s["t"]) * f; im = frame(T).resize((216, 384)); ImageDraw.Draw(im).text((4, 4), f"{T:.1f} {s['p'][:14]}", fill=(255, 0, 0)); tiles.append(im)
        cols = 10; rows = (len(tiles) + cols - 1) // cols; out = Image.new("RGB", (216 * cols, 384 * rows))
        for k, tl in enumerate(tiles): out.paste(tl, (216 * (k % cols), 384 * (k // cols)))
        out.save("/home/claude/vanished_sheet.png"); print(len(SHOTS), "shots", round(END, 2))
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", out)
