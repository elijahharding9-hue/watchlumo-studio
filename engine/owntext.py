"""What if you got a text from your own number? First full Look 2.0 video (LEARNINGS rule 22). Brady J. No subtitles."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look2 as L
from look2 import stick, bigface, tagtext, add_light, shaft, grade, vignette, dof, blank, HEAD, WHITE, SHIRT, MINT, LOW, RIM
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, font, camera, zoom_through, debris, burst, ring_wave
JOB = os.environ.get("SXJOB", "/home/claude/owntext")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.0
CYAN = (110, 190, 255); CREAM = (240, 225, 200)
SETS = {}
def cached(key, fn):
    if key not in SETS:
        im = fn(); grade(im); vignette(im); SETS[key] = im
    return SETS[key].copy()
def cached_dof(key, fn, r=14):
    k2 = ("dof", key)
    if k2 not in SETS: SETS[k2] = dof(cached(key, fn), r)
    return SETS[k2].copy()
# ---------------- sets
def bedroom_night():
    im = blank((16, 18, 34)); d = D(im)
    for x in range(0, W, 140): d.rectangle([P(x), 0, P(x + 70), P(1400)], fill=(18, 20, 38))
    wx0, wy0, wx1, wy1 = 330, 300, 900, 980
    im.alpha_composite(grad((10, 14, 40), (40, 50, 100)).crop((P(wx0), P(wy0), P(wx1), P(wy1))), (P(wx0), P(wy0))); d = D(im)
    d.ellipse([P(720), P(380), P(800), P(460)], fill=(230, 235, 255)); rr = random.Random(2); x = wx0
    while x < wx1:
        w = rr.uniform(40, 90); h = rr.uniform(80, 260); d.rectangle([P(x), P(wy1 - h), P(x + w), P(wy1)], fill=(14, 16, 34))
        for k in range(int(h / 40)):
            if rr.random() < 0.35: d.rectangle([P(x + 10), P(wy1 - h + 15 + k * 40), P(x + 20), P(wy1 - h + 27 + k * 40)], fill=(255, 210, 140))
        x += w + 4
    for xx in (wx0, 615, wx1): d.rectangle([P(xx - 10), P(wy0), P(xx + 10), P(wy1)], fill=(10, 10, 20))
    for yy in (wy0, 640, wy1): d.rectangle([P(wx0), P(yy - 10), P(wx1), P(yy + 10)], fill=(10, 10, 20))
    d.rectangle([0, P(1400), P(W), P(H)], fill=(14, 14, 26)); shaft(im, [(wx0, wy1), (wx1, wy1), (1080, 1900), (60, 1900)], (120, 150, 255), 40, 30)
    d = D(im); d.rectangle([P(140), P(1260), P(560), P(1400)], fill=(10, 10, 18)); d.rectangle([P(140), P(1150), P(170), P(1400)], fill=(10, 10, 18))
    d.rounded_rectangle([P(180), P(1220), P(300), P(1270)], radius=P(20), fill=(120, 130, 160)); d.rounded_rectangle([P(250), P(1235), P(560), P(1290)], radius=P(14), fill=(40, 52, 96))
    return im
def kitchen_lamp():
    im = blank((40, 28, 26)); d = D(im)
    for x in range(0, W, 120): d.rectangle([P(x), 0, P(x + 60), P(1350)], fill=(44, 31, 28))
    d.rectangle([P(80), P(820), P(1000), P(1350)], fill=(30, 22, 22)); d.rectangle([P(60), P(790), P(1020), P(830)], fill=(90, 70, 60))
    for k in range(4): d.rectangle([P(100 + k * 230), P(330), P(300 + k * 230), P(620)], fill=(34, 25, 24))
    d.line([(P(540), 0), (P(540), P(300))], fill=(10, 8, 8), width=P(6)); d.polygon([(P(460), P(360)), (P(620), P(360)), (P(580), P(290)), (P(500), P(290))], fill=(20, 16, 14))
    shaft(im, [(470, 360), (610, 360), (900, 1400), (180, 1400)], (255, 190, 120), 80, 25); add_light(im, 540, 380, 420, (255, 170, 90), 0.9)
    d = D(im); d.rectangle([0, P(1350), P(W), P(H)], fill=(28, 20, 20)); return im
def living_tv():
    im = blank((12, 14, 26)); d = D(im)
    d.rectangle([P(180), P(500), P(900), P(950)], fill=(6, 6, 10)); d.rectangle([P(200), P(520), P(880), P(930)], fill=(30, 60, 140))
    d.rectangle([P(200), P(820), P(880), P(930)], fill=(200, 30, 40)); d.text((P(540), P(875)), "BREAKING: CRASH ON BRIDGE", font=font(40), fill=WHITE, anchor="mm")
    d.rectangle([P(250), P(560), P(600), P(790)], fill=(60, 70, 110)); d.polygon([(P(280), P(760)), (P(560), P(760)), (P(520), P(660)), (P(330), P(700))], fill=(20, 20, 30))
    d.text((P(740), P(620)), "LIVE", font=font(50), fill=(255, 80, 80), anchor="mm")
    add_light(im, 540, 720, 700, (90, 140, 255), 0.8); d = D(im); d.rectangle([0, P(1400), P(W), P(H)], fill=(10, 10, 18))
    d.rounded_rectangle([P(120), P(1340), P(960), P(1500)], radius=P(40), fill=(20, 20, 36)); return im
def bridge_night():
    im = Image.new("RGBA", (W * K, H * K)); im.paste(grad((8, 10, 26), (30, 30, 60))); d = D(im); L.stars if False else None
    rr = random.Random(7)
    for k in range(80): x, y = rr.uniform(0, W), rr.uniform(0, 900); d.ellipse([P(x - 2), P(y - 2), P(x + 2), P(y + 2)], fill=(200, 210, 255))
    d.rectangle([0, P(1180), P(W), P(1260)], fill=(40, 40, 56)); d.rectangle([0, P(1260), P(W), P(1300)], fill=(26, 26, 40))
    for x in range(0, W + 1, 120): d.rectangle([P(x), P(1100), P(x + 8), P(1180)], fill=(60, 60, 80))
    d.rectangle([0, P(1100), P(W), P(1110)], fill=(60, 60, 80)); d.rectangle([0, P(1300), P(W), P(H)], fill=(10, 14, 30))
    d.polygon([(P(560), P(1180)), (P(840), P(1150)), (P(860), P(1090)), (P(760), P(1040)), (P(610), P(1090))], fill=(20, 20, 26))
    return im
def hospital():
    im = blank((200, 214, 226)); d = D(im)
    d.rectangle([0, 0, P(W), P(1380)], fill=(176, 194, 210)); d.rectangle([P(560), P(300), P(960), P(880)], fill=(120, 150, 190)); d.rectangle([P(580), P(320), P(940), P(860)], fill=(60, 80, 130))
    d.rectangle([P(120), P(500), P(340), P(720)], fill=(30, 40, 50)); d.line([(P(140), P(640)), (P(190), P(640)), (P(210), P(560)), (P(235), P(700)), (P(255), P(640)), (P(320), P(640))], fill=(100, 255, 160), width=P(5))
    d.rectangle([0, P(1380), P(W), P(H)], fill=(150, 160, 176)); d.rectangle([P(160), P(1250), P(920), P(1420)], fill=(230, 236, 244)); d.rectangle([P(140), P(1100), P(180), P(1420)], fill=(140, 150, 170))
    shaft(im, [(580, 860), (940, 860), (1080, 1900), (300, 1900)], (180, 210, 255), 50, 30); return im
def street_dusk(): return L.street_dusk()
# ---------------- phone close-up (POV, blurred room behind)
def phone_ui(im, msgs, typing=None, buzz=0.0, room=("bed", bedroom_night)):
    im.paste(cached_dof(*room)); add_light(im, 540, 980, 520, (90, 150, 255), 0.7)
    jx = buzz * 10 * math.sin(buzz * 90) if buzz > 0 else 0; x0, y0, x1, y1 = 250 + jx, 360, 830 + jx, 1640
    d = D(im); d.rounded_rectangle([P(x0 - 20), P(y0 - 20), P(x1 + 20), P(y1 + 20)], radius=P(70), fill=(8, 8, 12))
    d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(52), fill=(12, 16, 30))
    d.rectangle([P(x0), P(y0 + 40), P(x1), P(y0 + 190)], fill=(22, 26, 44)); d.ellipse([P(x0 + 40), P(y0 + 70), P(x0 + 130), P(y0 + 160)], fill=(70, 110, 190))
    d.text((P(x0 + 85), P(y0 + 115)), "ME", font=font(32), fill=WHITE, anchor="mm"); d.text((P(x0 + 160), P(y0 + 100)), "Me", font=font(46), fill=WHITE, anchor="lm")
    d.text((P(x0 + 160), P(y0 + 145)), "+44 7••• your number", font=font(26), fill=(160, 170, 200), anchor="lm")
    y = y0 + 240
    for side, txt, a in msgs:
        f = font(50); lines = wrap(txt, 15); hh = 70 + 62 * len(lines)
        if side == "in": bx0, bx1, col = x0 + 26, x0 + 500, (58, 62, 78)
        else: bx0, bx1, col = x1 - 500, x1 - 26, (40, 120, 255)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = D(lay); dd.rounded_rectangle([P(bx0), P(y), P(bx1), P(y + hh - 16)], radius=P(34), fill=col + (int(255 * a),))
        for k, ln in enumerate(lines): dd.text((P(bx0 + 32), P(y + 42 + k * 62)), ln, font=f, fill=(255, 255, 255, int(255 * a)), anchor="lm")
        im.alpha_composite(lay); y += hh + 10
    if typing is not None:
        d = D(im); d.rounded_rectangle([P(x0 + 30), P(y), P(x0 + 190), P(y + 70)], radius=P(30), fill=(52, 56, 70))
        for k in range(3): r = 9 + 4 * max(0, math.sin(typing * 6 - k)); d.ellipse([P(x0 + 70 + k * 40 - r), P(y + 35 - r), P(x0 + 70 + k * 40 + r), P(y + 35 + r)], fill=(200, 200, 210))
    d = D(im)
    for sg in (-1, 1): d.rounded_rectangle([P(540 + sg * 300 - 70), P(1500), P(540 + sg * 300 + 70), P(1950)], radius=P(60), fill=HEAD)
def wrap(t, n):
    out, cur = [], ""
    for w in t.split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]
def fade(t, s=0.25): return max(0.0, min(1.0, t / s))
# ---------------- shots
def s_hook(im, t, u):
    im.paste(cached("bed", bedroom_night)); add_light(im, 360, 1180, 260, (90, 160, 255), 0.9 + 0.1 * math.sin(t * 20))
    x, y, r = stick(im, 330, 1300, 1.0, "shock", (0.6, 0.3), rim=(110, 180, 255), sit=True)
    d = D(im); d.rounded_rectangle([P(352), P(1150), P(392), P(1210)], radius=P(6), fill=(140, 200, 255))
    tagtext(im, 560, y - r - 140, "NEW MESSAGE", 46, CREAM); tagtext(im, 560, y - r - 80, "FROM: ME", 64, LOW)
def s_msg1(im, t, u): phone_ui(im, [("in", "Don't get on the bus tomorrow.", fade(t))])
def s_laugh(im, t, u):
    im.paste(cached_dof("bed", bedroom_night)); add_light(im, 540, 1500, 500, (90, 150, 255), 0.6); bigface(im, 540, 1150, 300, "calm", (0.3, 0.4), rim=(110, 180, 255))
def s_msg2(im, t, u):
    b = t - (wt("buzzes") - at("then it buzzes")); phone_ui(im, [("in", "Don't get on the bus tomorrow.", 1)] + ([("in", "Mom's about to drop a plate.", fade(b))] if b > 0 else []), buzz=b if 0 < b < 0.5 else 0)
def s_crash(im, t, u):
    im.paste(cached("kit", kitchen_lamp)); k = t - 0.15; x, y, r = stick(im, 540, 1460, 1.2, "shock" if k > 0 else "calm", (0, 0), rim=(255, 190, 120))
    if k < 0: D(im).ellipse([P(600), P(1240), P(690), P(1270)], fill=(240, 240, 245))
    else:
        debris(im, k, 640, 1440, 18, 4, (240, 240, 245), 500, 500, 2600, (8, 20)); burst(im, 640, 1440, k, 200, (255, 230, 200))
    stick(im, 160, 1560, 0.8, "shock", (1, -0.3), rim=(255, 190, 120))
def s_typed(im, t, u): phone_ui(im, [("in", "Mom's about to drop a plate.", 1), ("out", "Who is this?", fade(t))])
def s_reply(im, t, u): phone_ui(im, [("out", "Who is this?", 1), ("in", "You. 3 years from now.", fade(t - 0.2))], typing=t if t < 0.2 else None)
def s_test(im, t, u):
    im.paste(cached("bed", bedroom_night)); add_light(im, 360, 1180, 220, (90, 160, 255), 0.9)
    x, y, r = stick(im, 330, 1300, 1.0, "worried", (0.6, 0.4), rim=(110, 180, 255), sit=True); tagtext(im, x, y - r - 60, "?", 70, CYAN)
def s_lotto(im, t, u):
    b = t - (wt("no") - at("you ask for")); phone_ui(im, [("out", "Lottery numbers?", 1)] + ([("in", "No.", fade(b))] if b > 0 else []))
def s_rich(im, t, u):
    b = t - (wt("no", 1) - at("you ask if you get")); phone_ui(im, [("out", "Lottery numbers?", 1), ("in", "No.", 1), ("out", "Do I get rich?", 1)] + ([("in", "No.", fade(b))] if b > 0 else []))
def s_happy(im, t, u):
    phone_ui(im, [("in", "No.", 1), ("out", "Am I happy?", 1)], typing=t if t < 1.2 else None)
def s_change(im, t, u):
    ts = [wt("call grandma") - at("then the texts"), wt("be nice") - at("then the texts"), wt("don't let sam") - at("then the texts")]
    m = [("in", "Call grandma tonight.", fade(t - ts[0]))]
    if t > ts[1]: m.append(("in", "Be nice to Dad.", fade(t - ts[1])))
    if t > ts[2]: m.append(("in", "Don't let Sam drive on Saturday.", fade(t - ts[2])))
    phone_ui(im, m, buzz=(t - ts[2]) if 0 < t - ts[2] < 0.5 else 0)
def s_keys(im, t, u):
    im.paste(cached("st", street_dusk)); k = ease(t / 0.8)
    stick(im, lerp(520, 420, k), 1520, 1.3, "calm", (1, 0), rim=(255, 190, 120)); x, y, r = stick(im, 720, 1520, 1.3, "worried" if t > 0.6 else "calm", (-1, 0), rim=(255, 190, 120))
    kx = lerp(660, 470, k); d = D(im); d.ellipse([P(kx - 16), P(1340), P(kx + 16), P(1372)], outline=(255, 220, 120), width=P(5)); d.rectangle([P(kx + 10), P(1352), P(kx + 50), P(1360)], fill=(255, 220, 120))
    add_light(im, kx, 1356, 60, (255, 220, 120), 0.8)
def s_furious(im, t, u):
    im.paste(cached_dof("st", street_dusk)); bigface(im, 540, 1150, 300, "worried", (-0.4, 0), rim=LOW)
    d = D(im)
    for sg in (-1, 1): d.line([(P(540 + sg * 160), P(960)), (P(540 + sg * 50), P(1010))], fill=WHITE, width=P(14))
def s_news(im, t, u):
    im.paste(cached("tv", living_tv)); flick = 0.1 * math.sin(t * 13); add_light(im, 540, 720, 400, (90, 140, 255), 0.3 + flick)
    stick(im, 440, 1450, 0.9, "shock", (0.2, -0.6), rim=(110, 160, 255), sit=True)
def s_bridge(im, t, u):
    im.paste(cached("br", bridge_night)); on = int(t * 4) % 2; d = D(im)
    for x in (150, 450, 750, 1050): d.rectangle([P(x), P(820), P(x + 8), P(1180)], fill=(50, 50, 66)); add_light(im, x + 4, 820, 200, (255, 200, 120), 0.7); d = D(im)
    d.polygon([(P(560), P(1180)), (P(840), P(1150)), (P(860), P(1090)), (P(760), P(1040)), (P(610), P(1090))], fill=(70, 70, 84))
    d.rounded_rectangle([P(140), P(1110), P(420), P(1185)], radius=P(20), fill=(230, 232, 240)); d.rectangle([P(240), P(1090), P(320), P(1112)], fill=(40, 40, 60))
    add_light(im, 470, 1120, 320, (255, 60, 60) if on else (60, 100, 255), 1.0); add_light(im, 940, 1130, 280, (60, 100, 255) if on else (255, 60, 60), 0.9)
    rr = random.Random(5)
    for k in range(7):
        p = (t * 0.5 + k / 7) % 1.0; sx = 730 + rr.uniform(-40, 40) + p * 60; sy = 1060 - p * 500; r = 40 + p * 120
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); D(lay).ellipse([P(sx - r), P(sy - r), P(sx + r), P(sy + r)], fill=(120, 120, 140, int(90 * (1 - p)))); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(P(18))))
    stick(im, 980, 1250, 0.8, "worried", (-1, 0), rim=(255, 120, 120))
def s_thanks(im, t, u): phone_ui(im, [("in", "Don't let Sam drive on Saturday.", 1), ("in", "Thank you.", fade(t - 0.3))])
def s_nothing(im, t, u):
    im.paste(cached("bed", bedroom_night)); x, y, r = stick(im, 330, 1300, 1.0, "worried", (0.6, 0.4), rim=(110, 180, 255), sit=True)
    d = D(im); d.rounded_rectangle([P(352), P(1150), P(392), P(1210)], radius=P(6), fill=(20, 20, 30))
def s_hospital(im, t, u):
    im.paste(cached("hos", hospital)); d = D(im); d.rounded_rectangle([P(200), P(1180), P(330), P(1260)], radius=P(30), fill=(240, 244, 250))
    stick(im, 300, 1300, 1.0, "worried", (0.3, -0.3), rim=(180, 210, 255), sit=True)
    tagtext(im, 540, 360, "3 YEARS LATER", 70, CREAM)
def s_find(im, t, u):
    phone_ui(im, [("in", "Thank you.", 1)], room=("hos", hospital))
def s_typing(im, t, u):
    full = "Don't get on the bus tomorrow."; n = int(len(full) * min(1, t / 2.2))
    phone_ui(im, [("in", "Thank you.", 1), ("out", full[:n] if n < len(full) else full, 1)], room=("hos", hospital))
    if t > 3.0:
        k = t - 3.0
        if k < 0.25: im.paste(blank((0, 0, 0)))
        else: s_hook(im, k, 0); shade_all(im, max(0, 180 - k * 400))
def shade_all(im, a):
    if a > 0: im.alpha_composite(Image.new("RGBA", im.size, (0, 0, 0, int(a))))
S = [
    ("you just got", s_hook, "push", 0.08, (380, 1150), {}),
    ("don't get on", s_msg1, "push", 0.06, (540, 1100), {"zi": True}),
    ("you laugh it", s_laugh, "pull", 0.06, (540, 1100), {}),
    ("then it buzzes", s_msg2, "push", 0.08, (540, 1200), {}),
    ("crash from the", s_crash, "crash", 0.1, (560, 1300), {"shake": 12}),
    ("you text back", s_typed, "push", 0.06, (540, 1200), {}),
    ("you three years", s_reply, "push", 0.1, (540, 1300), {}),
    ("so you test", s_test, "pull", 0.08, (380, 1150), {}),
    ("you ask for", s_lotto, "push", 0.05, (540, 1300), {"zi": True}),
    ("you ask if you get", s_rich, "push", 0.05, (540, 1300), {}),
    ("you ask if you're", s_happy, "push", 0.1, (540, 1300), {}),
    ("then the texts", s_change, "pull", 0.06, (540, 1100), {}),
    ("on saturday you", s_keys, "pan_r", 0.06, (560, 1350), {}),
    ("he's furious", s_furious, "push", 0.08, (540, 1100), {"shake": 6}),
    ("that night the", s_news, "push", 0.08, (540, 900), {}),
    ("right where he", s_bridge, "pull", 0.08, (700, 1150), {}),
    ("one last text", s_thanks, "push", 0.08, (540, 1300), {"zi": True}),
    ("then nothing ever", s_nothing, "pull", 0.1, (380, 1150), {}),
    ("three years later", s_hospital, "push", 0.06, (400, 1200), {}),
    ("you pick up", s_find, "push", 0.06, (540, 1200), {"zi": True}),
    ("and start typing", s_typing, "push", 0.08, (540, 1300), {}),
]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
GR = {}
def grain_out(o, T):
    k = int(T * 12) % 6
    if k not in GR: GR[k] = Image.effect_noise((W // 2, H // 2), 40).resize((W, H)).convert("RGB")
    return Image.blend(o, GR[k], 0.035)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; dur = max(0.1, nxt - st[0]); u = t / dur; ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    sh = ex.get("shake", 0) * max(0, 1 - t / 0.5) if ex.get("shake") and t > 0.1 else 0
    o = camera(im, u, st[2], st[3], st[4], sh, T, 0)
    if "zo" in ex and dur - t < 0.22: o = zoom_through(o, 1 - (dur - t) / 0.22, ex["zo"], True)
    if ex.get("zi") and t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    return grain_out(o.convert("RGB"), T)
def cuts(): return [s[0] for s in SHOTS[1:]]
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.35, 0.85):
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
