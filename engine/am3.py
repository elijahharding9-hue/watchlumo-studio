"""3AM: 'my girlfriend let the dog out'. First-person horror, RULE 43 clean + simple: near-black frames, ONE light source per shot,
1-2 shapes. Frame 1 = the crawl reveal (tease), last shot = same crawl -> loops."""
import math, subprocess, sys, json, random, os
os.environ.setdefault("JDIR", "/home/claude/jul")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from juliane import Pen, rect, bg, label, rgba, glow, flash, head, person, lerp, ease, rot, INK, RED, W, H, FPS, SS, MARK
JOB = os.environ.get("ADIR", "/home/claude/am3")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
END = WORDS[-1][2] + 0.7
NIGHT, BLUE, WARM, CLOCK, PALE = (8, 9, 16), (60, 80, 140), (255, 214, 140), (255, 50, 40), (225, 225, 235)
GIRL = dict(hair="long", hcol=(40, 26, 20), dress=(170, 180, 210)); ME = dict(hair="short", shirt=(70, 90, 140))
def dark(p, col=NIGHT): bg(p, col)
def cone(p, x0, x1, y0, xb0, xb1, col=WARM, a=70):
    rgba(p).polygon([(x0 * SS, y0 * SS), (x1 * SS, y0 * SS), (xb1 * SS, H * SS), (xb0 * SS, H * SS)], fill=col + (a,))
def digits(p, txt, x, y, sz):   # glowing red alarm clock digits
    glow(p, x, y, sz * 1.2, CLOCK, 60); p.text(x, y, txt, sz, CLOCK)
def crawler(p, x, y, s, t, eyes=True):
    """Girlfriend in a backbend crawl, coming TOWARD camera: arms planted wide, elbows jutting up, head hanging upside down, hair on the grass."""
    w = 9 * s ** 0.5; sk = (240, 238, 245); jit = math.sin(t * 9) * 6 * s
    for sg in (-1, 1):   # legs behind (smaller, further away)
        p.line([(x + sg * 60 * s, y - 330 * s), (x + sg * 150 * s, y - 420 * s), (x + sg * 170 * s + jit, y - 250 * s)], w * 0.8, sk)
    p.poly([(x - 90 * s, y - 330 * s), (x + 90 * s, y - 330 * s), (x + 120 * s, y - 150 * s), (x - 120 * s, y - 150 * s)], GIRL["dress"], w * 0.7)   # arched torso
    for sg in (-1, 1):   # spidery arms: shoulder -> elbow up high -> hand planted on the grass
        sh = (x + sg * 110 * s, y - 160 * s); el = (x + sg * 270 * s, y - 330 * s + (jit if sg > 0 else -jit)); hd = (x + sg * 300 * s, y)
        p.line([sh, el, hd], w, sk); p.line([(hd[0] - 30 * s, y), (hd[0] + 30 * s, y)], w * 0.8, sk)
    hx, hy = x, y - 40 * s; r = 95 * s
    for k in range(9):   # hair hangs DOWN from the top of her upside-down head onto the grass
        hx0 = hx + (k - 4) * r * 0.22; p.line([(hx0, hy + r * 0.6), (hx0 + math.sin(t * 3 + k) * 8 * s, hy + r * 2.0)], w * 1.3, GIRL["hcol"])
    p.circle(hx, hy, r, fill=sk, w=w)
    p.poly([(hx - r * 0.95, hy + r * 0.3), (hx + r * 0.95, hy + r * 0.3), (hx + r * 0.7, hy + r * 0.85), (hx - r * 0.7, hy + r * 0.85)], GIRL["hcol"], 0)
    for sg in (-1, 1):   # upside-down face: big staring eyes, brows UNDER them, wide grin ABOVE them
        ex, ey = hx + sg * r * 0.33, hy + r * 0.05; p.circle(ex, ey, r * 0.24, fill=(255, 255, 255), w=w * 0.6)
        p.d.ellipse([(ex - r * 0.04) * SS, (ey - r * 0.04) * SS, (ex + r * 0.04) * SS, (ey + r * 0.04) * SS], fill=INK)
        p.line([(ex - r * 0.2, ey + r * 0.36 + sg * r * 0.05), (ex + r * 0.2, ey + r * 0.36 - sg * r * 0.05)], w * 0.8)
        if eyes: glow(p, ex, ey, r * 0.35, (255, 240, 200), 40)
    p.d.chord([(hx - r * 0.55) * SS, (hy - r * 0.85) * SS, (hx + r * 0.55) * SS, (hy - r * 0.15) * SS], 180, 360, fill=INK)
    for k in range(6): tx = hx - r * 0.42 + k * r * 0.17; p.d.rectangle([tx * SS, (hy - r * 0.5) * SS, (tx + r * 0.12) * SS, (hy - r * 0.36) * SS], fill=(250, 250, 250))
def garden(p, t, light=True, doorx=540):
    dark(p, (6, 10, 10)); p.d.rectangle([0, 1250 * SS, W * SS, H * SS], fill=(12, 22, 14))
    for k in range(10): x = (k * 131) % W; p.line([(x, 1250), (x + 20, 1230)], 3, (20, 34, 22))
    if light: cone(p, doorx - 160, doorx + 160, 1250, doorx - 520, doorx + 520, WARM, 60)
def s_tease(p, t):   # FRAME 1 + LOOP: she crawls into the light toward you
    garden(p, t); s = 1.35; crawler(p, 540, 1520, s, t)
    p.text(540, 260, "3:00 AM", 130, CLOCK, 0)
def bedroom(p, t, she_up=0.0):
    dark(p, (10, 11, 22)); rect(p, 120, 1250, 960, 1420, (24, 26, 44), 6); rect(p, 100, 1100, 160, 1450, (20, 20, 36), 6)
    rect(p, 170, 1150, 450, 1230, (60, 64, 90), 5)
    p.poly([(170, 1250), (960, 1250), (960, 1330), (170, 1330)], (40, 50, 90), 6)   # duvet
    head(p, 330, 1190, 60, "closed", (0, 0), True, "short", INK)   # me, asleep
    if she_up < 1: head(p, 640, 1190 - 260 * she_up, 60, "calm" if she_up > 0.3 else "closed", (0, 0), she_up < 0.3, "long", GIRL["hcol"])
    else:
        p.poly([(600, 1250), (680, 1250), (700, 1060), (580, 1060)], GIRL["dress"], 6); head(p, 640, 950, 62, "calm", (0, 0), False, "long", GIRL["hcol"])
    rect(p, 990, 1180, 1070, 1260, (20, 20, 30), 4); digits(p, "3:00", 860, 1130, 70)
    glow(p, 860, 1130, 300, CLOCK, 25)
def s_bed(p, t):   # she sits bolt upright
    bedroom(p, t, ease(min(1, max(0, (t - (at("sat straight") - SH["bed"])) / 0.25))))
def s_face(p, t):   # close: her blank face, red light on one side
    dark(p, (8, 6, 10)); glow(p, 240, 900, 700, CLOCK, 50)
    head(p, 560, 980, 300, "calm", (0, 0), False, "long", GIRL["hcol"])
    for sg in (-1, 1): ex, ey = 560 + sg * 90 + 36, 995; p.circle(ex, ey, 60, fill=(255, 255, 255), w=6); p.d.ellipse([(ex - 8) * SS, (ey - 8) * SS, (ex + 8) * SS, (ey + 8) * SS], fill=INK)
    p.text(540, 1560, '"I NEED TO LET', 70, PALE); p.text(540, 1650, 'THE DOG OUT."', 70, PALE)
def s_half(p, t):   # POV half asleep: her silhouette walking out the door (left -> right), eyelids closing
    dark(p, (10, 11, 22)); rect(p, 640, 500, 900, 1300, (20, 22, 40), 6)
    x = lerp(380, 800, ease(min(1, t / 2.6))); person(p, x, 1300, 0.95, t, "calm", "walk", look=(1, 0), **GIRL)
    lid = 0.35 + 0.25 * (0.5 + 0.5 * math.sin(t * 2.2)); p.d.rectangle([0, 0, W * SS, H * lid * 0.5 * SS], fill=(0, 0, 0)); p.d.rectangle([0, H * (1 - lid * 0.5) * SS, W * SS, H * SS], fill=(0, 0, 0))
def s_door(p, t):   # I heard the back door open... then nothing: tiny far door, creak, then black
    dark(p, (4, 4, 8)); u = ease(min(1, t / 1.0)); nothing = t + SH["door"] >= at("then nothing")
    if not nothing:
        rect(p, 360, 560, 720, 1300, (40, 60, 110), 7); glow(p, 540, 930, 420, (90, 130, 220), 30)
        p.poly([(360, 560), (360 + 360 * (1 - u * 0.7), 560 + 40 * u), (360 + 360 * (1 - u * 0.7), 1300 - 40 * u), (360, 1300)], (60, 48, 40), 6)
        p.text(540, 300, "*creak*", 90, (150, 160, 190))
    else: p.text(540, 960, "...", 120, (60, 60, 80))
def s_clock(p, t):   # ten minutes, twenty, thirty: clock flips
    dark(p, (6, 4, 6)); n = 3 if t + SH["clock"] >= at("thirty") else (2 if t + SH["clock"] >= at("twenty") else 1)
    digits(p, f"3:{n}0", 540, 960, 260)
def s_cold(p, t):   # her side of the bed was cold: my hand on the empty sheet, blue frost
    dark(p, (8, 12, 24)); p.poly([(80, 1000), (1000, 1000), (1080, 1500), (0, 1500)], (40, 50, 90), 6)
    x = lerp(150, 520, ease(min(1, t / 1.0))); p.line([(0, 1420), (x, 1250)], 70, ME["shirt"]); p.circle(x + 30, 1235, 52, fill=(240, 240, 245), w=7)
    for k in range(4): a = -0.9 + k * 0.35; p.line([(x + 30 + math.cos(a) * 45, 1235 + math.sin(a) * 45), (x + 30 + math.cos(a) * 95, 1235 + math.sin(a) * 85)], 16, (240, 240, 245))
    glow(p, 700, 1200, 260, (120, 170, 255), 40)
    for k in range(6): fx, fy = 600 + (k * 73) % 260, 1100 + (k * 47) % 200; p.line([(fx - 12, fy), (fx + 12, fy)], 3, (180, 210, 255)); p.line([(fx, fy - 12), (fx, fy + 12)], 3, (180, 210, 255))
    p.text(540, 600, "COLD.", 150, (150, 190, 255))
def s_stairs(p, t):   # I went downstairs: steps, my phone torch, walking down left -> right
    dark(p, (6, 6, 12)); u = ease(min(1, t / 1.5))
    for k in range(8): x0 = 100 + k * 110; y0 = 700 + k * 110; p.poly([(x0, y0), (x0 + 110, y0), (x0 + 110, y0 + 110), (x0, y0 + 110)], (22, 22, 34), 4)
    k = 1 + u * 5; px, py = 100 + k * 110 + 40, 700 + k * 110
    cone(p, px + 40, px + 60, py - 470, px + 300, px + 560, (220, 230, 255), 50)
    person(p, px, py, 0.6, t, "shock", "walk", look=(1, 0.5), **ME)
def s_open(p, t):   # the back door was wide open: door frame, black garden outside, door swaying
    dark(p, (14, 12, 18)); rect(p, 300, 500, 780, 1500, (3, 4, 6), 8); sw = 20 * math.sin(t * 1.5)
    p.poly([(780, 500), (980 + sw, 450), (980 + sw, 1550), (780, 1500)], (60, 48, 40), 6); p.circle(940 + sw, 1000, 14, fill=(180, 170, 120), w=3)
    for k in range(20): x, y = 320 + (k * 67) % 440, 520 + (k * 113) % 400; p.d.ellipse([(x - 2) * SS, (y - 2) * SS, (x + 2) * SS, (y + 2) * SS], fill=(180, 180, 200))
    p.text(540, 300, "WIDE OPEN", 110, PALE)
def s_shout(p, t):   # I stood in the doorway and shouted: me from behind, kitchen light spilling out onto the grass
    garden(p, t); rect(p, 380, 820, 700, 1260, (40, 34, 30), 6); p.d.rectangle([390 * SS, 830 * SS, 690 * SS, 1250 * SS], fill=(90, 72, 46))
    person(p, 540, 1250, 0.6, t, "calm", "call", look=(0, -1), **ME)
    word = "BUDDY!?" if t + SH["shout"] < at("then hers") else "SOPHIE!?"; a = 1 + 0.15 * math.sin(t * 8)
    p.text(540, 560, word, 120 * a, PALE)
def s_paws(p, t):   # I heard paws, running towards me: black garden, two glints getting closer
    garden(p, t); s = 0.2 + 0.5 * ease(min(1, t / 3.0)); y = 1300 + 200 * s
    for sg in (-1, 1): ex = 540 + sg * 30 * s; glow(p, ex, y, 30 * s + 6, (255, 240, 200), 80); p.circle(ex, y, 8 * s + 2, fill=(255, 250, 220), w=0)
    for k in range(4): u = (t * 1.6 + k / 4) % 1; p.text(540 + (k - 1.5) * 150 * (1 - u), 1600 - 300 * u, "tap", 40 + 30 * u, (120, 120, 140))
    p.text(540, 300, "FAST.", 120, PALE) if t + SH["paws"] >= at("fast") else None
def s_smile(p, t):   # I smiled: my face, warm doorway light
    dark(p, (14, 10, 8)); glow(p, 540, 1000, 700, WARM, 50); head(p, 540, 1000, 300, "smile", (0, 0.3), False, "short", INK)
def s_light(p, t):   # until it came into the light: shape at the edge of the cone
    garden(p, t); u = ease(min(1, t / 1.6)); y = lerp(1250, 1380, u); s = lerp(0.35, 0.5, u)
    rgba(p).ellipse([(540 - 300 * s) * SS, (y - 120 * s) * SS, (540 + 300 * s) * SS, (y + 20 * s) * SS], fill=(0, 0, 0, 230))
    for sg in (-1, 1): p.circle(540 + sg * 30, y - 30, 7, fill=(255, 250, 220), w=0)
def s_notdog(p, t):   # it wasn't the dog: hard cut to near black, a single word
    dark(p, (2, 2, 4)); p.text(540, 960, "IT WASN'T", 120, PALE); p.text(540, 1110, "THE DOG.", 140, RED)
def s_reveal(p, t):   # it was her. crawling towards me... upside down (BIG HIT)
    garden(p, t); s = lerp(0.8, 1.35, ease(min(1, t / 3.0))); crawler(p, 540, lerp(1420, 1520, ease(min(1, t / 3.0))), s, t)
    if t + SH["reveal"] >= at("upside down"): p.text(540, 300, "UPSIDE DOWN.", 120, RED)
def s_loop(p, t): s_tease(p, t - (END - SH["loop"]))
S = [("it was three", s_tease, 1.0, 1.04), ("when my girlfriend", s_bed, 1.4, 1.5, (640, 1150)), ("need to let", s_face, 1.06, 1.0), ("i was half", s_half, 1.0, 1.04),
     ("i heard the", s_door, 1.0, 1.08), ("ten minutes", s_clock, 1.0, 1.1), ("her side of", s_cold, 1.04, 1.0), ("so i went", s_stairs, 1.0, 1.05),
     ("back door was", s_open, 1.0, 1.06), ("i stood in", s_shout, 1.0, 1.05), ("and i heard", s_paws, 1.0, 1.12), ("i smiled", s_smile, 1.0, 1.05),
     ("until it came", s_light, 1.0, 1.08), ("it wasn't the", s_notdog, 1.0, 1.04), ("it was her", s_reveal, 1.0, 1.1)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
SH = {s[1].__name__[2:]: SHOTS[i][0] for i, s in enumerate(S)}
HITS = [SH["notdog"], at("upside down")]
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 4 or x[0][-1:] in '.,?!":': GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 56)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0].strip('"') for i in g if WORDS[i][1] - 0.08 <= T)
    ImageDraw.Draw(o).text((W / 2, 1330), txt, font=SUBF, fill=(235, 235, 240), anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i)
    st[1](p, t)
    z = lerp(st[2], st[3], ease(u)); shk = sum(16 * math.exp(-(T - h) * 4) for h in HITS if T >= h)
    if shk > 0.5: z = max(z, 1.03)
    fx, fy = st[4] if len(st) > 4 else (540, 960)
    cx, cy = fx * SS + shk * math.sin(T * 63) * SS, fy * SS + shk * math.cos(T * 47) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    o = im.resize((W, H), Image.LANCZOS, box=(cx - hw, cy - hh, cx + hw, cy + hh))
    if st[1] not in (s_tease, s_reveal): subtitle(o, T)
    return o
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
