"""He ate an entire airplane (Michel Lotito, Cessna 150, 1978-80). RULE 43: clean + simple. Plain backgrounds, 2-3 things on screen,
calm holds, one big hit per beat. Stickman marker style (juliane.py helpers). Loop ending: last shot = hook."""
import math, subprocess, sys, json, random, os
os.environ.setdefault("JDIR", "/home/claude/jul")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from juliane import Pen, rect, bg, label, flash, head, person, cloud, lerp, ease, rot, INK, RED, W, H, FPS, SS, BROWN, MARK
JOB = os.environ.get("PDIR", "/home/claude/plane")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
END = WORDS[-1][2] + 0.45
SKY, CREAM, MINTBG, YEL, GOLD = (150, 210, 240), (244, 232, 205), (200, 232, 215), (255, 226, 70), (236, 186, 60)
PLANE, PSTRIPE, SHIRT = (245, 245, 248), (60, 110, 200), (210, 70, 60)
def ground(p, y=1500, col=(120, 175, 95)): p.d.rectangle([0, y * SS, W * SS, H * SS], fill=col); p.line([(0, y), (W, y)], 6)
def plane(p, x, y, s, t, parts=("body", "wing", "tail", "prop", "wheels"), bites=0):
    """Cessna-style high-wing plane, nose pointing RIGHT. (x, y) = centre of the fuselage."""
    if "wheels" in parts:
        for wx in (-60, 150): p.line([(x + wx * s, y + 40 * s), (x + wx * s, y + 120 * s)], 6); p.circle(x + wx * s, y + 130 * s, 26 * s, fill=(50, 50, 55), w=5)
    if "tail" in parts:
        p.poly([(x - 300 * s, y - 10 * s), (x - 380 * s, y - 150 * s), (x - 330 * s, y - 150 * s), (x - 240 * s, y - 20 * s)], PLANE, 6); p.line([(x - 360 * s, y - 120 * s), (x - 300 * s, y - 40 * s)], 8 * s ** 0.5, PSTRIPE)
    if "body" in parts:
        p.poly([(x - 330 * s, y - 20 * s), (x + 140 * s, y - 60 * s), (x + 230 * s, y - 40 * s), (x + 260 * s, y), (x + 230 * s, y + 40 * s), (x - 330 * s, y + 10 * s)], PLANE, 7)
        p.line([(x - 320 * s, y), (x + 250 * s, y + 5 * s)], 8 * s ** 0.5, PSTRIPE)
        p.poly([(x + 60 * s, y - 55 * s), (x + 150 * s, y - 58 * s), (x + 200 * s, y - 25 * s), (x + 60 * s, y - 25 * s)], (150, 205, 240), 5)
    if "wing" in parts:
        wx0, wx1 = x - 90 * s, x + 140 * s; p.poly([(wx0, y - 70 * s), (wx1, y - 75 * s), (wx1 + 10 * s, y - 95 * s), (wx0 - 10 * s, y - 92 * s)], PLANE, 6)
        p.line([(x - 40 * s, y - 72 * s), (x - 10 * s, y - 20 * s)], 5); p.line([(x + 100 * s, y - 72 * s), (x + 70 * s, y - 20 * s)], 5)
        for k in range(bites): bx = wx1 - k * 45 * s; p.d.ellipse([(bx - 28 * s) * SS, (y - 112 * s) * SS, (bx + 28 * s) * SS, (y - 60 * s) * SS], fill=p.bgc)
    if "prop" in parts:
        a = t * 30; c = (x + 268 * s, y); p.circle(c[0], c[1], 14 * s, fill=(90, 90, 95), w=4)
        p.line([(c[0] + math.sin(a) * 6 * s, c[1] - 90 * s * abs(math.cos(a)) - 6), (c[0] - math.sin(a) * 6 * s, c[1] + 90 * s * abs(math.cos(a)) + 6)], 9 * s ** 0.5, (90, 90, 95))
def mike(p, x, fy, s, t, face="calm", pose="stand", look=(1, 0), chew=False, **k):
    if chew: face = "shock" if int(t * 8) % 2 == 0 else "smile"
    person(p, x, fy, s, t, face, pose, look=look, hair="curly", shirt=SHIRT, **k)
def crumbs(p, x, y, t, n=7, col=(200, 200, 210)):   # bits flying off to the RIGHT
    rr = random.Random(int(t * 10))
    for k in range(n):
        u = (t * 1.5 + k / n) % 1; cx = x + u * 220 + rr.uniform(-10, 10); cy = y - 120 * u + 260 * u * u
        p.poly([(cx, cy), (cx + 16, cy + 4), (cx + 6, cy + 16)], col, 3)
def chomp(p, x, y, t, word="CHOMP!"):
    g = 1 + 0.2 * math.sin(t * 20); r1, r2 = 140 * g, 70 * g
    p.poly([(x + math.cos(k * math.pi / 7) * (r1 if k % 2 == 0 else r2), y + math.sin(k * math.pi / 7) * (r1 if k % 2 == 0 else r2)) for k in range(14)], YEL, 6)
    p.text(x, y, word, 52, RED)
def table(p, y=1350): rect(p, 80, y, 1000, y + 50, (170, 120, 80), 7); p.line([(180, y + 50), (180, y + 420)], 14, BROWN); p.line([(900, y + 50), (900, y + 420)], 14, BROWN)
def plate(p, x, y, r=230): p.d.ellipse([(x - r) * SS, (y - r * 0.3) * SS, (x + r) * SS, (y + r * 0.3) * SS], fill=(255, 255, 255), outline=INK, width=8 * SS); p.d.ellipse([(x - r * 0.7) * SS, (y - r * 0.2) * SS, (x + r * 0.7) * SS, (y + r * 0.2) * SS], outline=(200, 200, 205), width=4 * SS)
# ---------------------------------------------------------------- shots
def hook_scene(p, t):   # frame 1: Michel biting a real plane's wing, chomp, bits flying
    p.bgc = SKY; bg(p, SKY); cloud(p, (220 + t * 30) % 1300 - 100, 330, 0.8); ground(p, 1520)
    bites = 1 + int((t % 2.4) / 0.6)
    plane(p, 470, 1260, 1.25, t, bites=bites)
    mike(p, 830, 1620, 0.95, t, chew=True, look=(-1, 0), pose="hold", flip=-1)
    crumbs(p, 640, 1120, t)
    label(p, "HE ATE A WHOLE", 220, (255, 255, 255), 96, 8); label(p, "AIRPLANE", 350, YEL, 150, 9)
def s_hook(p, t): hook_scene(p, t)
def s_toy(p, t):   # not a toy: a toy plane in his hand, crossed out
    p.bgc = CREAM; bg(p, CREAM); mike(p, 540, 1750, 1.05, t, "smile", "hold")
    plane(p, 700, 1300, 0.32, t);
    if t > 0.35: p.line([(380, 950), (860, 1400)], 26, RED); p.line([(860, 950), (380, 1400)], 26, RED)
    label(p, "NOT A TOY...", 300, INK, 120)
def s_real(p, t):   # a real plane: tiny Michel next to a full-size plane
    p.bgc = SKY; bg(p, SKY); ground(p, 1480); plane(p, 470, 1240, 1.45, t)
    mike(p, 900, 1640, 0.45, t, "smile", "wave", look=(-1, 0))
    label(p, "A REAL PLANE", 300, (255, 255, 255), 120, 8)
def s_name(p, t):
    p.bgc = CREAM; bg(p, CREAM); mike(p, 540, 1780, 1.1, t, "smile", "wave")
    for k, c in enumerate(((40, 70, 160), (255, 255, 255), (220, 50, 50))): rect(p, 380 + k * 107, 560, 487 + k * 107, 700, c, 6)
    rect(p, 90, 250, 990, 500, (255, 255, 255), 9); g = ease(t / 0.4)
    p.text(540, 330, "MICHEL", 110 * (0.8 + 0.2 * g), RED); p.text(540, 435, "LOTITO", 110 * (0.8 + 0.2 * g), INK)
def s_apart(p, t):   # 1978: he takes the plane apart (parts slide apart, wrench in hand)
    p.bgc = MINTBG; bg(p, MINTBG); ground(p, 1480, (150, 150, 155)); u = ease(min(1, t / 1.6))
    plane(p, 400 - 60 * u, 1200, 0.95, t, parts=("body", "wheels")); plane(p, 400 + 80 * u, 1200 - 200 * u, 0.95, t, parts=("wing",))
    plane(p, 400 - 160 * u, 1200 + 40 * u, 0.95, t, parts=("tail",)); plane(p, 400 + 200 * u, 1200, 0.95, t, parts=("prop",))
    mike(p, 870, 1700, 0.75, t, "calm", "hold", look=(-1, 0), flip=-1)
    p.line([(760, 1240), (690, 1200)], 14, (150, 150, 160))
    label(p, "1978", 280, INK, 170)
def s_eat(p, t):   # ...and started eating it: close, bite
    p.bgc = CREAM; bg(p, CREAM); head(p, 540, 1050, 300, "shock" if int(t * 8) % 2 == 0 else "smile", (0, 0.3), False, "curly", t=t)
    sx = 540 + 0; p.poly([(sx - 80, 1240), (sx + 110, 1225), (sx + 120, 1290), (sx - 70, 1300)], (200, 205, 215), 6)
    if t > 0.25: chomp(p, 760, 720, t)
    crumbs(p, 640, 1260, t)
label_  = None
def s_day(p, t):   # every day, a little bit more: plate + day counter
    p.bgc = CREAM; bg(p, CREAM); table(p); plate(p, 540, 1330)
    n = 1 + int(t * 6); p.text(540, 600, f"DAY {n}", 150, INK)
    piece = n % 3; pts = [(470, 1310), (600, 1300), (610, 1330), (480, 1340)]
    p.poly(pts, [(200, 205, 215), (60, 110, 200), (90, 90, 95)][piece], 5)
    label(p, "EVERY DAY...", 300, RED, 110)
def part_card(kind, lab):
    def f(p, t):
        p.bgc = CREAM; bg(p, CREAM); table(p); plate(p, 540, 1300, 300); g = ease(t / 0.3)
        if kind == "wing": p.poly([(330, 1270), (750, 1250), (760, 1295), (340, 1310)], PLANE, 7)
        if kind == "seat": rect(p, 470, 1050, 610, 1250, (140, 60, 50), 7); rect(p, 440, 1230, 640, 1300, (160, 70, 60), 7)
        if kind == "prop": c = (540, 1270); p.line([(c[0] - 220, c[1] + 20), (c[0] + 220, c[1] - 20)], 26, (90, 90, 95)); p.circle(c[0], c[1], 30, fill=(90, 90, 95), w=5)
        p.line([(820, 1000), (820, 1290)], 10, (170, 170, 180)); p.line([(260, 1000), (260, 1290)], 10, (170, 170, 180))
        for k in range(3): p.line([(250 + k * 10, 960), (250 + k * 10, 1010)], 5, (170, 170, 180))
        p.text(540, 640, lab, min(150, 1500 / len(lab)) * (0.8 + 0.2 * g), RED, 0)
    f.__name__ = "part_" + kind; return f
def s_cut(p, t):   # he cut the metal into tiny pieces: saw + cubes piling up, sparks to the right
    p.bgc = MINTBG; bg(p, MINTBG); rect(p, 120, 1250, 960, 1300, (170, 120, 80), 7)
    sw = math.sin(t * 14) * 40; rect(p, 300, 1150, 700, 1250, (200, 205, 215), 6)
    p.poly([(560 + sw, 900), (620 + sw, 900), (600 + sw, 1180), (580 + sw, 1180)], (150, 150, 160), 5); rect(p, 520 + sw, 840, 660 + sw, 910, (60, 60, 70), 5)
    n = min(12, int(t * 8))
    for k in range(n): x, y = 760 + (k % 4) * 45, 1225 - (k // 4) * 45; rect(p, x, y, x + 38, y + 38, (200, 205, 215), 4)
    for k in range(5): u = (t * 2 + k / 5) % 1; p.line([(590 + sw + u * 200, 1150 - u * 120), (610 + sw + u * 220, 1150 - u * 130)], 5, (255, 190, 60))
    label(p, "TINY PIECES", 300, INK, 130)
def s_pills(p, t):   # swallowed with oil and water, like pills
    p.bgc = CREAM; bg(p, CREAM); mike(p, 420, 1780, 1.05, t, "closed" if int(t * 2) % 2 else "calm", "hold", look=(1, -0.5))
    rect(p, 640, 1180, 760, 1420, (180, 220, 245), 6); p.d.rectangle([645 * SS, 1260 * SS, 755 * SS, 1415 * SS], fill=(120, 190, 240))
    p.poly([(800, 1260), (880, 1260), (880, 1420), (800, 1420)], (230, 200, 90), 6); rect(p, 822, 1200, 858, 1260, (120, 90, 40), 5); p.text(840, 1340, "OIL", 36, INK)
    for k in range(3): u = (t * 1.2 + k / 3) % 1; x = lerp(640, 470, u); y = lerp(1150, 880, u) - 60 * math.sin(u * math.pi); rect(p, x, y, x + 30, y + 30, (200, 205, 215), 4)
    label(p, "LIKE PILLS", 300, INK, 130)
def s_doctor(p, t):   # doctors: x-ray board with a thick stomach lining
    p.bgc = (220, 235, 245); bg(p, (220, 235, 245)); rect(p, 240, 520, 840, 1200, (20, 30, 50), 9)
    g = 1 + 0.1 * math.sin(t * 4); p.d.ellipse([(400) * SS, (700) * SS, (680) * SS, (1000) * SS], outline=(120, 220, 255), width=int(34 * g * SS)); p.d.ellipse([(450) * SS, (750) * SS, (630) * SS, (950) * SS], outline=(120, 220, 255), width=4 * SS)
    for k in range(3): x, y = 500 + k * 40, 820 + (k % 2) * 50; rect(p, x, y, x + 26, y + 26, (230, 230, 240), 3)
    person(p, 900, 1780, 0.8, t, "shock", "point", look=(-1, -0.6), flip=-1, hair="short", shirt=(255, 255, 255))
    label(p, "THICK STOMACH", 270, INK, 100); label(p, "LINING", 390, RED, 110)
def s_years(p, t):   # two years later: plane fades away part by part, years flip
    p.bgc = SKY; bg(p, SKY); ground(p, 1480); seq = ("prop", "tail", "wing", "wheels", "body"); n = min(5, int(t / 0.33))
    plane(p, 540, 1220, 1.3, t, parts=seq[n:]); yr = "1978" if t < 0.6 else ("1979" if t < 1.2 else "1980")
    p.text(540, 360, yr, 190, INK)
def s_gone(p, t):   # the whole plane was gone: empty field, Michel patting his belly
    p.bgc = SKY; bg(p, SKY); ground(p, 1480); p.line([(250, 1520), (830, 1520)], 4, (90, 140, 70))
    mike(p, 540, 1760, 1.0, t, "smile", "hold"); g = ease(t / 0.4)
    label(p, "GONE.", 380, RED, 200 * (0.8 + 0.2 * g))
def plaque(p, x, y, s, bites=0, bg_=CREAM):
    rect(p, x - 220 * s, y - 150 * s, x + 220 * s, y + 150 * s, GOLD, 8); rect(p, x - 190 * s, y - 120 * s, x + 190 * s, y + 120 * s, (250, 215, 110), 4)
    p.text(x, y - 40 * s, "WORLD", 70 * s, (120, 80, 20)); p.text(x, y + 50 * s, "RECORD", 70 * s, (120, 80, 20))
    for k in range(bites): bx = x + 220 * s - k * 60 * s; p.d.ellipse([(bx - 45 * s) * SS, (y - 170 * s) * SS, (bx + 45 * s) * SS, (y - 90 * s) * SS], fill=bg_)
def s_plaque(p, t):   # they gave him a brass plaque: presented, shining
    p.bgc = CREAM; bg(p, CREAM); u = ease(min(1, t / 0.5)); plaque(p, 540, lerp(1300, 900, u), 1.2)
    for k in range(8): a = k * math.pi / 4 + t; p.line([(540 + math.cos(a) * 320, 900 + math.sin(a) * 260), (540 + math.cos(a) * 380, 900 + math.sin(a) * 310)], 7, YEL)
    mike(p, 540, 1830, 0.6, t, "smile", "jump")
    label(p, "A BRASS PLAQUE", 300, INK, 110)
def s_atetoo(p, t):   # BIG HIT: he ate that too
    p.bgc = CREAM; bg(p, CREAM); b = min(3, int(t / 0.35) + 1); plaque(p, 380, 1050, 1.0, b)
    head(p, 800, 1000, 220, "shock" if int(t * 8) % 2 == 0 else "smile", (-1, 0), False, "curly", t=t)
    chomp(p, 560, 700, t); crumbs(p, 560, 960, t, 6, GOLD)
    label(p, "HE ATE THAT TOO", 1500, RED, 100)
def s_weird(p, t):   # what's the weirdest thing you've ever eaten? comment
    p.bgc = CREAM; bg(p, CREAM); mike(p, 540, 1760, 1.05, t, "smile", "point", look=(0, 0))
    label(p, "WEIRDEST THING", 300, INK, 110); label(p, "YOU'VE EVER EATEN?", 430, RED, 96)
    b = 600 + 25 * math.sin(t * 6); p.poly([(500, b), (580, b), (580, b + 60), (620, b + 60), (540, b + 130), (460, b + 60), (500, b + 60)], YEL, 6)
def s_loop(p, t): hook_scene(p, t - (END - SH["loop"]))
S = [("a man ate", s_hook, 1.0, 1.05), ("not a toy", s_toy, 1.05, 1.0), ("a real plane", s_real, 1.0, 1.06), ("his name was", s_name, 1.0, 1.05),
     ("in nineteen seventy-eight", s_apart, 1.05, 1.0), ("and started eating", s_eat, 1.0, 1.08), ("every day", s_day, 1.0, 1.04),
     ("the wings", part_card("wing", "THE WINGS"), 1.0, 1.04), ("the seats", part_card("seat", "THE SEATS"), 1.04, 1.0), ("even the propeller", part_card("prop", "THE PROPELLER"), 1.0, 1.05),
     ("he cut the", s_cut, 1.0, 1.05), ("and swallowed them", s_pills, 1.05, 1.0), ("doctors checked him", s_doctor, 1.0, 1.06),
     ("two years later", s_years, 1.0, 1.04), ("the whole plane", s_gone, 1.06, 1.0), ("then guinness", s_plaque, 1.0, 1.06),
     ("so he ate", s_atetoo, 1.0, 1.1), ("what's the weirdest", s_weird, 1.05, 1.0), ("because this man", s_loop, 1.05, 1.0)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
SH = {s[1].__name__[2:]: SHOTS[i][0] for i, s in enumerate(S)}
HITS = [SH["eat"] + 0.25, SH["atetoo"] + 0.05]
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 4 or x[0][-1:] in '.,?!":': GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 58)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T)
    ImageDraw.Draw(o).text((W / 2, 1840), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i); p.bgc = CREAM
    st[1](p, t)
    z = lerp(st[2], st[3], ease(u)) if i < len(SHOTS) - 1 else 1.0
    if i == len(SHOTS) - 1: z = lerp(1.05, 1.0, ease(u))
    shk = sum(20 * math.exp(-(T - h) * 5) for h in HITS if T >= h)
    if shk > 0.5: z = max(z, 1.03)
    cx, cy = W * SS / 2 + shk * math.sin(T * 63) * SS, H * SS / 2 + shk * math.cos(T * 47) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    o = im.resize((W, H), Image.LANCZOS, box=(cx - hw, cy - hh, cx + hw, cy + hh))
    if t < 0.1 and 0 < i < len(SHOTS) - 1: o = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), o, 0.6 + t / 0.1 * 0.4)
    subtitle(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.85):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]; sh.save(f"{JOB}/review.png"); print(len(SHOTS), END)
    elif sys.argv[1] == "one": frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
