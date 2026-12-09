"""Imagine if you could swap lives with anyone for 24 hours. IQ format (dark Look 2.0, no subtitles), one simple scene per option, ending vote 1-5."""
import math, subprocess, sys, json, random, os
os.environ["SXJOB"] = "/home/claude/watchlumo-studio/jobs/2026-12-06-0515"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from iq import actor, room, card_bg
from look2 import tagtext, add_light, bigface, MINT
from sx import W, H, FPS, K, P, lerp, ease, eout, D, glow, font, camera, title
JOB = os.environ.get("FJOB", "/home/claude/swap")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 2.0
GOLD, ICE, CREAM, RED, GREEN, PINK, PURPLE = (255, 205, 90), (150, 210, 255), (240, 225, 200), (255, 80, 80), (90, 220, 120), (255, 120, 190), (170, 120, 255)
def since(word, t, shot): return t - (at(word) - SH[shot])
def pop(t, t0, d=0.25): return eout(max(0, min(1, (t - t0) / d)))
def swap_ring(im, cx, cy, r, t, col=MINT):
    a0 = t * 140
    def f(dd):
        for k in range(2):
            s = a0 + k * 180; dd.arc([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], s, s + 130, fill=col + (255,), width=P(14))
            ang = math.radians(s + 130); hx, hy = cx + r * math.cos(ang), cy + r * math.sin(ang); tx, ty = -math.sin(ang), math.cos(ang)
            dd.polygon([(P(hx + tx * 46), P(hy + ty * 46)), (P(hx - ty * 30), P(hy + tx * 30)), (P(hx + ty * 30), P(hy - tx * 30))], fill=col + (255,))
    glow(im, f, 14, 2)
def clock24(im, x, y, r, t, frac):
    d = D(im); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(20, 24, 44), outline=CREAM, width=P(8))
    d.pieslice([P(x - r + 14), P(y - r + 14), P(x + r - 14), P(y + r - 14)], -90, -90 + 360 * frac, fill=MINT + (200,))
    d.text((P(x), P(y)), "24H", font=font(int(r * 0.5)), fill=(255, 255, 255), anchor="mm")
def s_hook(im, t, u):   # you <-> a mystery person, a spinning swap ring, 24h clock
    im.paste(card_bg((8, 10, 26))); add_light(im, 280, 1250, 380, ICE, 0.4); add_light(im, 800, 1250, 380, GOLD, 0.4)
    swap_ring(im, 540, 1250, 300, t)
    actor(im, 290, 1640, 2.4, t, "shock", (0.6, 0), ICE, arms="up")
    d = D(im); hx, fy = 790, 1640   # mystery silhouette with a ?
    actor(im, hx, fy, 2.4, t, "calm", (-0.6, 0), GOLD, arms="shrug"); tagtext(im, hx, 1130, "?", 160, GOLD)
    clock24(im, 540, 820, 110, t, min(1, t / 3.8))
    title(im, [("SWAP LIVES WITH", 84, CREAM), ("ANYONE", 120, MINT)], 1.0, 300)
def mansion(im, t):
    d = D(im); d.rectangle([P(0), P(1500), P(W), P(H)], fill=(18, 30, 22))
    d.rectangle([P(140), P(900), P(940), P(1500)], fill=(225, 215, 195)); d.polygon([(P(100), P(910)), (P(540), P(620)), (P(980), P(910))], fill=(70, 50, 60))
    for c in range(4):
        x = 230 + c * 200; d.rectangle([P(x - 14), P(930), P(x + 14), P(1500)], fill=(250, 245, 235))
    for r in range(2):
        for c in range(3): x = 330 + c * 210; y = 1000 + r * 230; d.rectangle([P(x - 50), P(y), P(x + 50), P(y + 120)], fill=(255, 210, 110))
    d.rectangle([P(480), P(1320), P(600), P(1500)], fill=(80, 50, 30))
def s_rich(im, t, u):   # richest person alive: mansion, falling money, buy anything -> items pop
    im.paste(card_bg((10, 14, 30))); add_light(im, 540, 1100, 600, GOLD, 0.35); mansion(im, t)
    rr = random.Random(5); d = D(im)
    for k in range(26):
        x = rr.uniform(40, 1040); y = (rr.uniform(0, 1900) + t * rr.uniform(260, 420)) % 2000 - 60; a = math.sin(t * 3 + k) * 0.5
        w, h = 90, 46; cs, sn = math.cos(a), math.sin(a); pts = [(x + dx * cs - dy * sn, y + dx * sn + dy * cs) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
        d.polygon([(P(px), P(py)) for px, py in pts], fill=(110, 200, 110), outline=(40, 110, 50)); d.text((P(x), P(y)), "$", font=font(30), fill=(30, 90, 40), anchor="mm")
    actor(im, 540, 1760, 2.2, t, "smile" if t < since("buy", t, "rich") + t else "smile", (0, 0), GOLD, arms="up")
    b = since("buy", t, "rich")
    if b > 0:
        for k, (lab, x, y) in enumerate((("CARS", 200, 700), ("JETS", 540, 600), ("ISLANDS", 880, 700))):
            s = pop(b, k * 0.3)
            if s > 0: tagtext(im, x, y, lab, int(70 * s), GOLD)
    tagtext(im, 540, 360, "RICHEST PERSON", 100, GOLD); tagtext(im, 540, 470, "ALIVE", 100, CREAM)
def stadium(im, t, roar=0):
    d = D(im); rr = random.Random(9)
    for row in range(9):
        y = 520 + row * 52
        for k in range(30):
            x = (k + (row % 2) * 0.5) * 38; c = rr.choice(((200, 60, 60), (60, 90, 200), (230, 230, 230), (230, 200, 60)))
            j = math.sin(t * 14 + k + row) * 8 * roar; d.ellipse([P(x - 13), P(y - 13 + j), P(x + 13), P(y + 13 + j)], fill=c)
    d.rectangle([P(0), P(1000), P(W), P(H)], fill=(40, 120, 50))
    for k in range(6): d.rectangle([P(0), P(1000 + k * 160), P(W), P(1080 + k * 160)], fill=(46, 135, 58))
def s_foot(im, t, u):   # best footballer: ball flies left->right into the net on "winner", crowd roars
    im.paste(card_bg((8, 12, 26))); stadium(im, t, roar=1 if t > since("winner", 0, "foot") * -1 and since("winner", t, "foot") > 0 else 0.15)
    d = D(im); gx = 860
    d.rectangle([P(gx - 10), P(1060), P(gx + 210), P(1080)], fill=(250, 250, 250)); d.rectangle([P(gx - 10), P(1060), P(gx + 10), P(1420)], fill=(250, 250, 250))
    for k in range(8): d.line([(P(gx + 10 + k * 26), P(1080)), (P(gx + 10 + k * 26), P(1420))], fill=(220, 220, 220), width=P(2))
    for k in range(13): d.line([(P(gx + 10), P(1080 + k * 26)), (P(gx + 200), P(1080 + k * 26))], fill=(220, 220, 220), width=P(2))
    w = since("winner", t, "foot"); k = ease(min(1, max(0, w / 0.45)))
    bx, by = lerp(430, 930, k), lerp(1500, 1200, k) - math.sin(k * math.pi) * 180
    actor(im, 300, 1780, 2.3, t, "shock" if w > 0.5 else "calm", (0.6, 0), ICE, arms="up" if w > 0.5 else "point")
    glow(im, lambda dd: dd.ellipse([P(bx - 38), P(by - 38), P(bx + 38), P(by + 38)], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=P(4)), 8, 1)
    if w > 0.5: tagtext(im, 540, 900, "GOAL!", int(150 * pop(w, 0.5, 0.2)), GOLD)
    if since("sixty", t, "foot") > 0: tagtext(im, 540, 360, "60,000 FANS", int(100 * pop(since("sixty", t, "foot"), 0)), CREAM)
    else: tagtext(im, 540, 360, "BEST IN THE WORLD", 84, CREAM)
def s_singer(im, t, u):   # biggest singer: lit stage, sweeping spotlight cones from above, crowd silhouettes + phone lights in front
    im.paste(card_bg((10, 6, 24))); add_light(im, 540, 1300, 520, PINK, 0.45)
    for k, col in enumerate((PINK, PURPLE, ICE, GOLD)):
        x0 = 100 + k * 290; sw = 260 * math.sin(t * 1.4 + k * 1.7); xb = 540 + sw
        glow(im, lambda dd, x0=x0, xb=xb, col=col: dd.polygon([(P(x0 - 10), P(0)), (P(x0 + 10), P(0)), (P(xb + 150), P(1420)), (P(xb - 150), P(1420))], fill=col + (70,)), 24, 1)
    d = D(im); d.rectangle([P(0), P(1400), P(W), P(1500)], fill=(70, 40, 90)); d.rectangle([P(0), P(1400), P(W), P(1412)], fill=PINK)
    actor(im, 540, 1410, 2.3, t, "smile", (0, 0), PINK, arms="up")
    rr = random.Random(2); d = D(im)
    for k in range(16):
        x = k * 72 + rr.uniform(-10, 10); y = 1720 + rr.uniform(-30, 30) - abs(math.sin(t * 6 + k)) * 30
        d.ellipse([P(x - 58), P(y - 58), P(x + 58), P(y + 58)], fill=(16, 10, 24), outline=(120, 60, 120), width=P(3)); d.rectangle([P(x - 70), P(y + 40), P(x + 70), P(H)], fill=(16, 10, 24))
        if k % 3 == 1:
            d.line([(P(x + 50), P(y + 20)), (P(x + 70), P(y - 150))], fill=(16, 10, 24), width=P(18))
            glow(im, lambda dd, x=x, y=y: dd.rectangle([P(x + 56), P(y - 200), P(x + 86), P(y - 150)], fill=(255, 255, 230, 255)), 10, 1); d = D(im)
    tagtext(im, 540, 360, "BIGGEST SINGER", 100, PINK); tagtext(im, 540, 470, "ON THE PLANET", 80, CREAM)
def flag(im, x, y, t, cols, star=True):
    d = D(im); d.line([(P(x), P(y)), (P(x), P(y + 520))], fill=(200, 180, 120), width=P(10))
    for k, c in enumerate(cols):
        pts = [(P(x + i * 20), P(y + 10 + k * 60 + math.sin(t * 4 + i * 0.6) * 10)) for i in range(13)] + [(P(x + i * 20), P(y + 70 + k * 60 + math.sin(t * 4 + i * 0.6) * 10)) for i in range(12, -1, -1)]
        d.polygon(pts, fill=c)
    if star:
        cx, cy = x + 120, y + 100 + math.sin(t * 4 + 6 * 0.6) * 10; pts = []
        for i in range(10): r = 44 if i % 2 == 0 else 18; a = -math.pi / 2 + i * math.pi / 5; pts.append((P(cx + r * math.cos(a)), P(cy + r * math.sin(a))))
        d.polygon(pts, fill=GOLD)
def s_pres(im, t, u):   # president: big office, flags, desk, phone -> whole world listens
    im.paste(card_bg((14, 16, 32))); add_light(im, 540, 900, 520, (255, 230, 180), 0.3)
    d = D(im); d.rectangle([P(260), P(520), P(820), P(1120)], fill=(40, 60, 110)); d.rectangle([P(300), P(560), P(780), P(1080)], fill=(120, 160, 220))
    flag(im, 110, 720, t, ((40, 60, 150), (230, 190, 80), (40, 60, 150)), False); flag(im, 860, 720, t + 1, ((40, 60, 150), (230, 190, 80), (40, 60, 150)), False)
    actor(im, 540, 1640, 2.2, t, "calm", (0, 0), GOLD, arms="point")
    d = D(im); d.rounded_rectangle([P(120), P(1420), P(960), P(1560)], radius=P(16), fill=(90, 50, 30)); d.rectangle([P(160), P(1560), P(300), P(1900)], fill=(70, 40, 24)); d.rectangle([P(780), P(1560), P(920), P(1900)], fill=(70, 40, 24))
    d.rounded_rectangle([P(700), P(1370), P(840), P(1430)], radius=P(14), fill=(200, 40, 40)); d.ellipse([P(720), P(1340), P(820), P(1390)], fill=(200, 40, 40))
    tagtext(im, 540, 360, "PRESIDENT", 120, GOLD); tagtext(im, 540, 470, "FOR ONE DAY", 84, CREAM)
def s_teacher(im, t, u):   # your teacher: chalkboard TEST, big red X on "cancel", kids cheer
    im.paste(card_bg((14, 12, 20))); d = D(im)
    d.rectangle([P(80), P(560), P(1000), P(1100)], fill=(30, 70, 50), outline=(120, 80, 40), width=P(18))
    d.text((P(540), P(830)), "TEST", font=font(220), fill=(235, 235, 225), anchor="mm")
    c = since("cancel", t, "teacher")
    if c > 0:
        k = min(1, c / 0.3); glow(im, lambda dd: (dd.line([(P(220), P(660)), (P(lerp(220, 860, k)), P(lerp(660, 1000, k)))], fill=RED + (255,), width=P(30)), dd.line([(P(860), P(660)), (P(lerp(860, 220, max(0, k * 2 - 1))), P(lerp(660, 1000, max(0, k * 2 - 1))))], fill=RED + (255,), width=P(30)) if k > 0.5 else None), 10, 1)
    actor(im, 760, 1720, 2.1, t, "smile", (-0.5, 0), MINT, arms="point" if c < 0 else "up")
    for k, x in enumerate((160, 330)):
        actor(im, x, 1780, 1.3, t + k, "shock" if c < 0.3 else "smile", (0.5, 0), ICE, arms="up" if c > 0.3 else "down")
    tagtext(im, 540, 360, "CANCEL", 110, RED); tagtext(im, 540, 470, "EVERY TEST", 90, CREAM)
ICONS = [("RICH", GOLD), ("FOOTBALLER", GREEN), ("SINGER", PINK), ("PRESIDENT", ICE), ("TEACHER", RED)]
def card(im, x, y, w, h, n, lab, col, s=1.0):
    d = D(im); w, h = w * s, h * s
    d.rounded_rectangle([P(x - w / 2), P(y - h / 2), P(x + w / 2), P(y + h / 2)], radius=P(28 * s), fill=(18, 22, 40), outline=col, width=P(6))
    d.text((P(x), P(y - h * 0.16)), str(n), font=font(int(110 * s)), fill=col, anchor="mm"); d.text((P(x), P(y + h * 0.26)), lab, font=font(int(min(44, w * 1.5 / len(lab)))), fill=CREAM, anchor="mm")
def s_one(im, t, u):   # only one pick: 5 cards; tomorrow you're back to normal -> cards vanish, you in your normal room
    back = since("tomorrow", t, "one")
    if back < 0:
        im.paste(card_bg((8, 10, 24)))
        for k, (lab, col) in enumerate(ICONS):
            x = 540 + (k - 2) * 188; s = min(1, pop(t, k * 0.12)); card(im, x, 1050 + (k % 2) * 70, 168, 240, k + 1, lab, col, s)
        tagtext(im, 540, 380, "ONLY ONE PICK", 96, MINT)
    else:
        im.paste(room(False)); actor(im, 540, 1700, 2.3, t, "calm", (0, 0.3), ICE, arms="down"); tagtext(im, 540, 380, "BACK TO NORMAL", 86, CREAM)
def s_choice(im, t, u):   # ending: vote 1-5 in the comments (loops into the opening question)
    im.paste(card_bg((8, 10, 24)))
    for k, (lab, col) in enumerate(ICONS):
        r, c = divmod(k, 3) if k < 3 else (1, k - 3)
        x = (200 + c * 340) if k < 3 else (370 + (k - 3) * 340); y = 900 + r * 420; card(im, x, y, 300, 380, k + 1, lab, col, pop(t, k * 0.08))
    tagtext(im, 540, 380, "WHO WOULD", 110, CREAM); tagtext(im, 540, 500, "YOU PICK?", 120, MINT)
    if t > 0.6: tagtext(im, 540, 1640, "COMMENT 1-5 👇".replace("👇", ""), 80, GOLD)
S = [("imagine if", s_hook, "push", 0.06, (540, 1200), {}),
     ("you could be the richest", s_rich, "pull", 0.06, (540, 1100), {}),
     ("you could be the best", s_foot, "pan_r", 0.05, (540, 1200), {"shake": 6, "hit": "winner"}),
     ("you could be the biggest", s_singer, "push", 0.07, (540, 1300), {}),
     ("you could be the president", s_pres, "pull", 0.06, (540, 1200), {}),
     ("or your teacher", s_teacher, "push", 0.06, (540, 900), {"shake": 5, "hit": "cancel"}),
     ("but you only", s_one, "push", 0.03, (540, 1100), {}),
     ("so who would", s_choice, "push", 0.05, (540, 1100), {})]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
SH = {s[1].__name__[2:]: SHOTS[i][0] for i, s in enumerate(S)}
GR = {}
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0]); ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    h = (at(ex["hit"]) - st[0]) if isinstance(ex.get("hit"), str) else 0.05
    sh = ex.get("shake", 0) * max(0, 1 - (t - h) / 0.5) if ex.get("shake") and t >= h else 0
    o = camera(im, u, st[2], st[3], st[4], sh, T, 0).convert("RGB"); k = int(T * 12) % 6
    if k not in GR: GR[k] = Image.effect_noise((W // 2, H // 2), 40).resize((W, H)).convert("RGB")
    return Image.blend(o, GR[k], 0.035)
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for fr in (0.2, 0.85):
                T = s[0] + (nxt - s[0]) * fr; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 6; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
