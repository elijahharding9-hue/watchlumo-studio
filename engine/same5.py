"""Are you even the same person you were at five? Philosophical, IQ format (rule 46): dark Look 2.0, no subtitles, ~33s.
One simple idea per beat: kid-you vs now-you, the body as blocks being swapped, voice wave dropping, memories fading, YES/NO ending. Daniel."""
import math, subprocess, sys, json, random, os
os.environ["SXJOB"] = "/home/claude/watchlumo-studio/jobs/2026-12-06-0515"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from iq import actor, room, card_bg, bgset
from look2 import blank, tagtext, add_light, bigface, HEAD, MINT, RIM, SHIRT
from sx import W, H, FPS, K, P, lerp, ease, eout, D, glow, font, camera, title
JOB = os.environ.get("FJOB", "/home/claude/same5")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 2.0
GOLD, ORANGE, CREAM, ICE, PINK = (255, 205, 90), (255, 150, 70), (240, 225, 200), (150, 210, 255), (255, 140, 190)
def kid(im, x, fy, s, t, mood="smile", look=(0, 0), rim=GOLD, arms="down"): return actor(im, x, fy, s * 0.7, t, mood, look, rim, arms=arms)
def polaroid(im, x, y, w, t, fade=0.0, who="kid"):
    d = D(im); h = w * 1.15; x0, y0, x1, y1 = x - w / 2 + 20, y - h / 2 + 20, x + w / 2 - 20, y + h / 2 - 90
    d.rectangle([P(x - w / 2), P(y - h / 2), P(x + w / 2), P(y + h / 2)], fill=(245, 240, 230))
    d.rectangle([P(x0), P(y0), P(x1), P(y1)], fill=(60, 70, 110))
    if fade < 1:
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ph = y1 - y0
        if who == "kid": kid(lay, x, y1 + ph * 0.62, ph / 160, t, "smile", (0, 0), GOLD, arms="down")
        else: actor(lay, x, y1 + ph * 0.62, ph / 215, t, "calm", (0, 0), ICE)
        m = Image.new("L", im.size, 0); D(m).rectangle([P(x0), P(y0), P(x1), P(y1)], fill=255)
        im.paste(lay, (0, 0), Image.composite(lay.getchannel("A"), m, m))
    if fade > 0: D(im).rectangle([P(x0), P(y0), P(x1), P(y1)], fill=(int(lerp(60, 235, fade)), int(lerp(70, 232, fade)), int(lerp(110, 225, fade))))
def s_hook(im, t, u):   # frame 1: 5-year-old you vs you now, a big ? between
    im.paste(card_bg((10, 12, 26))); add_light(im, 260, 1300, 360, GOLD, 0.35); add_light(im, 800, 1300, 420, ICE, 0.35)
    kid(im, 280, 1640, 2.6, t, "smile", (0.6, 0), GOLD, arms="wave"); actor(im, 790, 1660, 2.5, t, "worried", (-0.6, 0), ICE, arms="shrug")
    tagtext(im, 280, 1740, "AGE 5", 64, GOLD); tagtext(im, 790, 1760, "NOW", 64, ICE)
    s = 1 + 0.1 * math.sin(t * 4); tagtext(im, 540, 1000, "?", int(240 * s), CREAM)
    title(im, [("ARE YOU EVEN", 90, CREAM), ("THE SAME PERSON?", 96, MINT)], 1.0, 320)
def s_photo(im, t, u):   # look at a photo of five-year-old you
    im.paste(card_bg((14, 12, 20))); add_light(im, 540, 960, 500, (255, 230, 180), 0.4); polaroid(im, 540, 960, 560, t)
    tagtext(im, 540, 1420, "YOU. AGE 5.", 70, CREAM)
BX, BY = 540, 1640
def body_blocks(im, t, k):   # your body as glowing blocks; fraction k of them swapped from old (gold) to new (mint)
    d = D(im); rr = random.Random(3); cells = []
    for row in range(16):
        y = 620 + row * 62
        w = 4 if row < 4 else (6 if row < 10 else 4); x0 = BX - w * 31 + (0 if row < 10 else 0)
        for c in range(w):
            if row >= 10: x0 = BX - 130 + (c // 2) * 160 - 31
            cells.append((x0 + c * 62 if row < 10 else x0 + (c % 2) * 62, y))
    order = list(range(len(cells))); rr.shuffle(order); n = int(k * len(cells))
    for idx, (x, y) in enumerate(cells):
        new = order.index(idx) < n; c = MINT if new else GOLD
        d.rounded_rectangle([P(x + 3), P(y + 3), P(x + 59), P(y + 59)], radius=P(10), fill=c + (230,))
    glow(im, lambda dd: [dd.rounded_rectangle([P(x + 3), P(y + 3), P(x + 59), P(y + 59)], radius=P(10), outline=(255, 255, 255, 60), width=P(2)) for x, y in cells], 8, 1)
def s_blocks(im, t, u):   # most of the stuff your body was made of... gone. replaced.
    im.paste(card_bg((6, 10, 20))); g = at("gone") - SH["blocks"]; r = at("replaced") - SH["blocks"]
    k = 0.15 + 0.75 * eout(min(1, t / max(0.1, r + 0.4)))
    body_blocks(im, t, k)
    if t >= g: tagtext(im, 540, 360, "GONE.", 140, ORANGE) if t < r else tagtext(im, 540, 360, "REPLACED.", 130, MINT)
def s_face(im, t, u):   # your face changed: small round kid face grows into today's face
    im.paste(card_bg((10, 12, 26))); k = ease(min(1, t / 0.9))
    bigface(im, 540, 1000, lerp(160, 300, k), "smile" if k < 0.5 else "calm", (0, 0), rim=GOLD if k < 0.5 else ICE)
    tagtext(im, 540, 420, "FACE", 110, CREAM); tagtext(im, 540, 530, "CHANGED", 90, ORANGE)
def s_voice(im, t, u):   # your voice changed: high squiggly wave drops to a low slow one
    im.paste(card_bg((8, 10, 22))); d = D(im); k = ease(min(1, t / 0.9)); f = lerp(9, 2.2, k); a = lerp(120, 220, k)
    pts = [(x, 960 + math.sin(x / 1080 * f * 2 * math.pi + t * 10) * a * (0.6 + 0.4 * math.sin(x / 200))) for x in range(0, W + 1, 12)]
    col = tuple(int(lerp(c0, c1, k)) for c0, c1 in zip(GOLD, ICE))
    glow(im, lambda dd: dd.line([(P(x), P(y)) for x, y in pts], fill=col + (255,), width=P(10), joint="curve"), 14, 2)
    tagtext(im, 540, 420, "VOICE", 110, CREAM); tagtext(im, 540, 530, "CHANGED", 90, ORANGE)
def s_memory(im, t, u):   # you don't even remember: polaroids fading to white
    im.paste(card_bg((14, 12, 20)))
    for k, (x, y, w) in enumerate(((300, 760, 360), (780, 900, 360), (420, 1340, 380))): polaroid(im, x, y, w, t + k, min(1, max(0, (t - k * 0.35) / 1.2)))
    tagtext(im, 540, 360, "FORGOTTEN", 110, CREAM)
def s_food(im, t, u):   # different food... not scared of the same things (monster under the bed fades)
    scared = t >= at("you're not scared") - SH["food"]
    if not scared:
        im.paste(card_bg((12, 10, 18))); tagtext(im, 290, 520, "THEN", 80, GOLD); tagtext(im, 790, 520, "NOW", 80, ICE)
        for px, ok in ((290, False), (790, True)):
            d = D(im); d.ellipse([P(px - 170), P(1380), P(px + 170), P(1470)], fill=(235, 235, 240))
            for k, (bx, by) in enumerate(((-60, 1395), (0, 1380), (60, 1398))): d.ellipse([P(px + bx - 42), P(by - 42), P(px + bx + 42), P(by + 30)], fill=(70, 170, 80)); d.rectangle([P(px + bx - 10), P(by + 10), P(px + bx + 10), P(by + 50)], fill=(120, 190, 110))
            tagtext(im, px, 1560, "LOVE IT" if ok else "GROSS", 70, ICE if ok else (255, 90, 90))
        kid(im, 290, 1330, 1.9, t, "worried", (0, 0.4), GOLD, arms="down"); actor(im, 790, 1330, 1.7, t, "smile", (0, 0.4), ICE, arms="shrug")
    else:
        im.paste(room(False)); d = D(im); d.rectangle([P(140), P(1260), P(900), P(1400)], fill=(26, 18, 20)); d.rounded_rectangle([P(250), P(1235), P(900), P(1290)], radius=P(14), fill=(80, 100, 150))
        a = max(0, min(1, 1 - (t - (at("you're not scared") - SH["food"]) - 0.9) / 0.9))
        if a > 0: d.ellipse([P(420), P(1340), P(700), P(1420)], fill=(120, 60, 160, int(255 * a))); [d.ellipse([P(500 + k * 80 - 14), P(1360), P(500 + k * 80 + 14), P(1388)], fill=(255, 240, 80, int(255 * a))) for k in range(2)]
        actor(im, 560, 1240, 1.2, t, "calm", (0, 0.6), ICE)
        tagtext(im, 540, 420, "NOT SCARED", 100, CREAM); tagtext(im, 540, 530, "ANYMORE", 90, ICE)
def s_left(im, t, u):   # so what's actually left? an empty outline... a name tag
    im.paste(card_bg((6, 8, 18))); d = D(im); hx, hy = 540, 760
    glow(im, lambda dd: (dd.ellipse([P(hx - 110), P(hy - 110), P(hx + 110), P(hy + 110)], outline=(200, 210, 255, 200), width=P(6)), dd.rounded_rectangle([P(hx - 150), P(hy + 130), P(hx + 150), P(hy + 520)], radius=P(60), outline=(200, 210, 255, 200), width=P(6)), dd.line([(P(hx - 70), P(hy + 520)), (P(hx - 70), P(hy + 860))], fill=(200, 210, 255, 200), width=P(6)), dd.line([(P(hx + 70), P(hy + 520)), (P(hx + 70), P(hy + 860))], fill=(200, 210, 255, 200), width=P(6))), 10, 1)
    if t >= at("a name") - SH["left"]:
        d = D(im); d.rounded_rectangle([P(400), P(980), P(680), P(1160)], radius=P(16), fill=(240, 60, 60)); d.rectangle([P(410), P(1040), P(670), P(1150)], fill=(250, 250, 250))
        d.text((P(540), P(1012)), "HELLO MY NAME IS", font=font(26), fill=(255, 255, 255), anchor="mm"); d.text((P(540), P(1095)), "YOU?", font=font(60), fill=(30, 30, 40), anchor="mm")
    tagtext(im, 540, 380, "WHAT'S LEFT?", 110, CREAM)
def s_future(im, t, u):   # in ten years, someone looks back at you right now
    im.paste(card_bg((10, 8, 20))); tagtext(im, 540, 380, "10 YEARS LATER", 100, MINT)
    actor(im, 300, 1720, 2.3, t, "calm", (1, 0.3), MINT, arms="point", grey=0.4); polaroid(im, 760, 1080, 420, t, who="now")
    if t >= at("the exact same") - SH["future"]: tagtext(im, 760, 1420, "\"WHO IS THAT?\"", 64, CREAM)
def s_choice(im, t, u):
    im.paste(card_bg()); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=GOLD, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=ICE, width=P(6))
    tagtext(im, 290, 760, "YES", 120, GOLD); tagtext(im, 290, 880, "STILL ME", 64, GOLD); tagtext(im, 790, 760, "NO", 120, ICE); tagtext(im, 790, 880, "SOMEONE ELSE", 52, ICE)
    kid(im, 290, 1300, 1.7, t, "smile", (0, 0), GOLD, arms="down"); actor(im, 790, 1300, 1.25, t, "calm", (0, 0), ICE, arms="shrug")
    tagtext(im, 540, 380, "IS 5-YEAR-OLD YOU", 66, CREAM); tagtext(im, 540, 460, "STILL YOU?", 80, CREAM); tagtext(im, 540, 1560, "COMMENT BELOW", 64, MINT)
S = [("are you even", s_hook, "push", 0.05, (540, 1100), {}),
     ("look at a", s_photo, "push", 0.1, (540, 960), {}),
     ("most of the", s_blocks, "pull", 0.06, (540, 1100), {"shake": 5, "hit": "gone"}),
     ("your face changed", s_face, "push", 0.06, (540, 1000), {}),
     ("your voice changed", s_voice, "pan_r", 0.05, (540, 960), {}),
     ("you don't even", s_memory, "push", 0.06, (540, 1000), {}),
     ("you don't like", s_food, "pull", 0.05, (540, 1200), {}),
     ("so what's actually", s_left, "push", 0.08, (540, 1100), {}),
     ("here's the weird", s_future, "pan_r", 0.05, (540, 1200), {}),
     ("so is five-year-old", s_choice, "pull", 0.05, (540, 960), {})]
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
            for fr in (0.25, 0.85):
                T = s[0] + (nxt - s[0]) * fr; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 6; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
