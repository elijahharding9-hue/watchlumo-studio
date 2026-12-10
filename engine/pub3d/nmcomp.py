"""Nightmare POV Part 1 - 'Motion Detected'. Style copied from @nightmarelevels: you-POV horror, phone POV with real UI, low-poly night sets,
2D cartoon 'you' (beanie + hoodie), PART 1 badge + ticking counter, 2-3 word captions with yellow keyword, A/B choice ending."""
import json, math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
sys.path.insert(0, "/home/claude/v3d")
from cast import draw, ease, lerp
OW, OH, FPS = 1080, 1920, 30; PL = "/home/claude/v3d/nm"; G = "/usr/share/fonts/truetype/google-fonts/"
def F(sz, w="ExtraBold"): return ImageFont.truetype(f"{G}Poppins-{w}.ttf", sz)
WORDS = json.load(open("/home/claude/nm/words.json")); WS = [w[0].lower().strip('.,?!"…:') for w in WORDS]
def at(ph, n=0):
    p = ph.split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 2.6
def load(n): return Image.open(f"{PL}/{n}.png").convert("RGB")
from PIL import ImageEnhance
P = {n: load(n) for n in ("street", "bedroom", "cam_front_on", "cam_front_off", "cam_back", "cam_stairs", "house_wide", "gate_close", "cam_sofa", "shelf_cam", "bedroom_door")}
YOU = dict(h=1.75, head=(150, 150), body=(250, 360), leg=340, coat=(38, 42, 58), sleeve=(38, 42, 58), shirt=(38, 42, 58), tie=None, scarf=None, vest=None,
           hat="beanie", hatc=(30, 30, 38), hoodie=True, tache=None, tachec=None, hair=None, skin=(214, 160, 112), brows=(40, 28, 20), apron=False)
YELLOW = (255, 214, 0)
# ---------------------------------------------------------------- helpers
def crop(img, cx, cy, s, t=0.0, shake=0.0):   # s = fraction of image width shown
    W, H = img.size; w = W * s; h = w * OH / OW
    if h > H: h = H; w = h * OW / OH
    cx += shake * math.sin(t * 31); cy += shake * math.cos(t * 23)
    cx = min(max(cx, w / 2), W - w / 2); cy = min(max(cy, h / 2), H - h / 2)
    return img.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((OW, OH), Image.LANCZOS)
def mv(u, a, b): e = ease(u); return tuple(lerp(x, y, e) for x, y in zip(a, b))
def grade(o, k=0.0):   # cold night grade + slight vignette
    o = ImageChops.multiply(o, Image.new("RGB", o.size, (210, 220, 255)))
    return o
def cctv(img, t, label, stamp, dark=0.0):
    """Security-camera look: desaturated, noisy, REC + timestamp."""
    from PIL import ImageEnhance
    img = ImageEnhance.Brightness(img).enhance(1.7); g = img.convert("L").convert("RGB"); g = Image.blend(img, g, 0.55)
    if dark: g = Image.blend(g, Image.new("RGB", g.size, (0, 0, 0)), dark)
    n = Image.effect_noise(g.size, 60).convert("RGB"); g = Image.blend(g, n, 0.08)
    d = ImageDraw.Draw(g); W, H = g.size; f = F(int(H * 0.05), "Bold")
    if int(t * 2) % 2 == 0: d.ellipse([W * 0.03, H * 0.05, W * 0.03 + H * 0.04, H * 0.09], fill=(230, 40, 40))
    d.text((W * 0.03 + H * 0.06, H * 0.07), "LIVE  " + label, font=f, fill=(255, 255, 255), anchor="lm")
    d.text((W * 0.97, H * 0.93), stamp, font=f, fill=(255, 255, 255), anchor="rm")
    for y in range(0, H, 6): d.line([0, y, W, y], fill=(0, 0, 0), width=1)
    return g
# ---------------------------------------------------------------- phone POV
def hand_phone(bg, screen, t, tilt=0.0, zoom=1.0):
    """A hand holding a phone up to camera (reference look). screen = RGB image of the phone screen (900x1950 logical)."""
    o = bg.copy().convert("RGBA"); d = ImageDraw.Draw(o)
    pw, ph = int(700 * zoom), int(1500 * zoom); cx = OW / 2 + 10 * math.sin(t * 1.3); cy = OH * 0.47 + 8 * math.sin(t * 1.7)
    x0, y0 = cx - pw / 2, cy - ph / 2
    ph_img = Image.new("RGBA", (pw + 40, ph + 40)); pd = ImageDraw.Draw(ph_img)
    pd.rounded_rectangle([0, 0, pw + 40, ph + 40], radius=int(110 * zoom), fill=(20, 20, 24), outline=(70, 70, 78), width=6)
    sc = screen.resize((pw, ph), Image.LANCZOS); m = Image.new("L", (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw, ph], radius=int(90 * zoom), fill=255)
    ph_img.paste(sc, (20, 20), m); pd.rounded_rectangle([pw / 2 - 90 * zoom + 20, 36, pw / 2 + 90 * zoom + 20, 36 + 46 * zoom], radius=int(23 * zoom), fill=(0, 0, 0))
    ph_img = ph_img.rotate(tilt, resample=Image.BICUBIC, expand=True)
    glow = Image.new("RGBA", o.size); ImageDraw.Draw(glow).ellipse([cx - pw, cy - ph * 0.7, cx + pw, cy + ph * 0.7], fill=(120, 150, 255, 70)); o.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    o.alpha_composite(ph_img, (int(cx - ph_img.width / 2), int(cy - ph_img.height / 2)))
    skin, ink = (196, 140, 96), (24, 16, 12); d = ImageDraw.Draw(o); by = cy + ph / 2
    d.ellipse([cx - pw * 0.55, by - 160, cx + pw * 0.55, by + 520], fill=skin, outline=ink, width=8)                     # palm
    d.rounded_rectangle([x0 - 70, cy + ph * 0.05, x0 + 40, cy + ph * 0.42], radius=50, fill=skin, outline=ink, width=8)   # thumb
    for k in range(3): d.rounded_rectangle([x0 + pw + 10, cy + ph * (0.12 + k * 0.1), x0 + pw + 110, cy + ph * (0.2 + k * 0.1)], radius=40, fill=skin, outline=ink, width=8)
    return o.convert("RGB")
def screen_lock(time_s, notif=None, nt=1.0, wall=(14, 18, 34), app="HOME CAMERAS", sub="Someone may be there."):
    s = Image.new("RGB", (900, 1950), wall); d = ImageDraw.Draw(s)
    g = Image.new("RGB", s.size); ImageDraw.Draw(g).ellipse([-300, 900, 1200, 2400], fill=(50, 40, 110)); s = Image.blend(s, g.filter(ImageFilter.GaussianBlur(160)), 0.6); d = ImageDraw.Draw(s)
    d.text((450, 260), "Saturday, December 12", font=F(44, "Medium"), fill=(220, 225, 240), anchor="mm"); d.text((450, 430), time_s, font=F(250, "Medium"), fill=(240, 242, 250), anchor="mm")
    if notif and nt > 0:
        y = 760 - 60 * (1 - ease(min(1, nt / 0.3))); a = int(255 * ease(min(1, nt / 0.3)))
        card = Image.new("RGBA", (820, 230)); cd = ImageDraw.Draw(card); cd.rounded_rectangle([0, 0, 820, 230], radius=50, fill=(235, 236, 242, a))
        cd.rounded_rectangle([34, 40, 124, 130], radius=24, fill=(30, 30, 36, a)); cd.ellipse([58, 64, 100, 106], outline=(255, 255, 255, a), width=8)
        cd.text((150, 70), app, font=F(34, "Bold"), fill=(60, 60, 70, a), anchor="lm"); cd.text((786, 70), "now", font=F(32, "Regular"), fill=(110, 110, 120, a), anchor="rm")
        cd.text((150, 130), notif, font=F(44, "Bold"), fill=(15, 15, 20, a), anchor="lm"); cd.text((150, 184), sub, font=F(36, "Regular"), fill=(60, 60, 70, a), anchor="lm")
        s.paste(card, (40, int(y)), card)
    return s
def screen_cam(feed, t, label, stamp, dark=0.0, zoom=1.0):
    s = Image.new("RGB", (900, 1950), (8, 8, 10)); d = ImageDraw.Draw(s)
    d.text((450, 150), label.title(), font=F(54, "Bold"), fill=(255, 255, 255), anchor="mm"); d.text((450, 215), "Live", font=F(38, "Medium"), fill=(230, 60, 60), anchor="mm")
    fw = int(1280 / zoom); fh = int(720 / zoom); fc = feed.crop(((1280 - fw) // 2, (720 - fh) // 2, (1280 + fw) // 2, (720 + fh) // 2)).resize((1280, 720))
    v = cctv(fc, t, label, stamp, dark).resize((860, 484)); s.paste(v, (20, 560))
    for k, lab in enumerate(("Speak", "Siren", "Lights")): d.ellipse([150 + k * 230 - 70, 1300, 150 + k * 230 + 70, 1440], fill=(40, 40, 46)); d.text((150 + k * 230, 1490), lab, font=F(34, "Medium"), fill=(200, 200, 210), anchor="mm")
    return s
def screen_msgs(t, sent, delivered=False, reply=None, rt=0.0, typing=False):
    s = Image.new("RGB", (900, 1950), (0, 0, 0)); d = ImageDraw.Draw(s)
    d.ellipse([400, 130, 500, 230], fill=(120, 120, 130)); d.text((450, 180), "M", font=F(52, "Bold"), fill=(255, 255, 255), anchor="mm"); d.text((450, 270), "Mom", font=F(40, "Medium"), fill=(230, 230, 235), anchor="mm")
    y = 520
    if sent:
        f = F(44, "Medium"); lines = ["did you turn the porch", "light off from your", "phone?"]; bh = 60 * len(lines) + 50
        d.rounded_rectangle([250, y, 860, y + bh], radius=44, fill=(10, 132, 255)); [d.text((285, y + 52 + i * 60), l, font=f, fill=(255, 255, 255), anchor="lm") for i, l in enumerate(lines)]
        y += bh + 20
        if delivered: d.text((860, y + 10), "Delivered", font=F(34, "Medium"), fill=(150, 150, 160), anchor="rm"); y += 70
    if typing:
        d.rounded_rectangle([40, y + 20, 220, y + 110], radius=44, fill=(38, 38, 42))
        for k in range(3): c = 150 + int(80 * (0.5 + 0.5 * math.sin(t * 8 - k))); d.ellipse([80 + k * 45 - 12, y + 53, 80 + k * 45 + 12, y + 77], fill=(c, c, c))
    if reply and rt > 0:
        a = ease(min(1, rt / 0.25)); lines = ["We don't have a camera", "in the living room."]; bh = 60 * len(lines) + 50; yy = y + 20 + 30 * (1 - a)
        d.rounded_rectangle([40, yy, 700, yy + bh], radius=44, fill=(38, 38, 42)); [d.text((75, yy + 52 + i * 60), l, font=F(44, "Medium"), fill=(255, 255, 255), anchor="lm") for i, l in enumerate(lines)]
    d.rounded_rectangle([40, 1800, 860, 1880], radius=40, outline=(80, 80, 90), width=3); d.text((80, 1840), "iMessage", font=F(36, "Regular"), fill=(110, 110, 120), anchor="lm")
    return s
def room_bg(t, blur=18):   # dark bedroom behind the phone
    b = crop(P["bedroom"], 540, 1000, 0.95).filter(ImageFilter.GaussianBlur(blur)); return Image.blend(b, Image.new("RGB", b.size, (0, 0, 0)), 0.45)
# ---------------------------------------------------------------- character shots
def you_in_room(t, pose, cx=540, cy=900, s=0.7, scale=1.0, footy=1880, x=540, phone_glow=True):
    base = P["bedroom"].copy().convert("RGBA"); im, ax, ay = draw(YOU, pose, 1250 * scale)
    if phone_glow:
        gl = Image.new("RGBA", base.size); ImageDraw.Draw(gl).ellipse([x - 300, footy - 1250 * scale * 0.95, x + 300, footy - 1250 * scale * 0.45], fill=(110, 150, 255, 90)); base.alpha_composite(gl.filter(ImageFilter.GaussianBlur(80)))
    base.alpha_composite(im, (int(x - ax), int(footy - ay)))
    return crop(base.convert("RGB"), cx, cy, s, t)
def closeup(t, mood="worried", eyes="dot", look=0.0, brow=1, tilt_cam=0.0, zoom=0.42):
    base = room_bg(t, 6).convert("RGBA"); im, ax, ay = draw(YOU, dict(look=look, mood=mood, eyes=eyes, brow=brow, L=(10, -14, None), R=("ik", (40.0, 60.0), None)), 2700)
    gl = Image.new("RGBA", base.size); ImageDraw.Draw(gl).ellipse([200, 900, 900, 1700], fill=(110, 150, 255, 110)); base.alpha_composite(gl.filter(ImageFilter.GaussianBlur(90)))
    base.alpha_composite(im, (int(540 - ax), int(3050 - ay)))
    o = base.convert("RGB")
    if tilt_cam: o = o.rotate(tilt_cam, resample=Image.BICUBIC)
    return o
def stairs_feed(t):
    f = P["cam_stairs"].copy(); d = ImageDraw.Draw(f); k = 0.5 + 0.5 * math.sin(t * 6)
    d.rounded_rectangle([600, 40, 940, 110], radius=14, fill=(230, 40, 40)); d.text((770, 75), "YOUR ROOM", font=F(40), fill=(255, 255, 255), anchor="mm")
    d.polygon([(750, 112), (790, 112), (770, 150 + 10 * k)], fill=(230, 40, 40)); return f
def door_plate(t, feet=False):   # your bedroom door with hall light under it (+ shadows of two feet)
    o = P["bedroom_door"].convert("RGBA"); gl = Image.new("RGBA", o.size); g = ImageDraw.Draw(gl); y = 1306
    g.polygon([(512, y), (806, y - 6), (806, y + 6), (512, y + 12)], fill=(255, 220, 160, 255)); o.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10))); o.alpha_composite(gl)
    if feet:
        d = ImageDraw.Draw(o); sh = 25 * math.sin(t * 0.8)
        for x in (600 + sh, 720 + sh): d.polygon([(x - 34, y - 2), (x + 34, y - 4), (x + 34, y + 9), (x - 34, y + 11)], fill=(8, 6, 6))
    return o.convert("RGB")
def eyes_dark(t):
    o = Image.new("RGB", (OW, OH), (6, 4, 4)); d = ImageDraw.Draw(o)
    d.polygon([(120, 760), (960, 760), (1040, 820), (40, 820)], fill=(18, 14, 14)); d.rectangle([300, 560, 780, 770], fill=(14, 10, 10))   # hat brim + crown
    blink = 0.15 if int(t * 10) % 37 == 0 else 1.0
    for ex in (420, 660):
        gl = Image.new("RGB", o.size); ImageDraw.Draw(gl).ellipse([ex - 90, 900 - 60, ex + 90, 900 + 60], fill=(200, 120, 30)); o = ImageChops.screen(o, gl.filter(ImageFilter.GaussianBlur(40)))
        d = ImageDraw.Draw(o); d.ellipse([ex - 48, 900 - 30 * blink, ex + 48, 900 + 30 * blink], fill=(250, 190, 80)); d.ellipse([ex - 14, 900 - 26 * blink, ex + 14, 900 + 26 * blink], fill=(20, 10, 5))
    d.chord([360, 980, 720, 1130], 0, 180, fill=(20, 14, 12)); [d.rectangle([380 + k * 38, 1050, 404 + k * 38, 1090], fill=(225, 215, 190)) for k in range(9)]   # grin
    return o
# ---------------------------------------------------------------- overlays
GROUPS = []; _g = []
for _k, _w in enumerate(WORDS):
    _g.append(_k)
    if len(_g) == 3 or _w[0][-1] in ".,?!" or _w[0].endswith("..."): GROUPS.append(_g); _g = []
if _g: GROUPS.append(_g)
GOF = {k: g for g in GROUPS for k in g}
def caption(o, T):
    i = max([k for k, w in enumerate(WORDS) if w[1] <= T + 0.02] or [0])
    if T > WORDS[-1][2] + 0.4 or T < WORDS[0][1]: return
    grp = [WORDS[k] for k in GOF[i]]; d = ImageDraw.Draw(o); f = F(84)
    KEY = {"phone", "motion", "front", "back", "door", "alone", "camera", "nothing", "light", "street", "cat", "gate", "locked", "yourself", "off", "mom", "delivered", "reply", "living", "room", "wrong", "turned", "stairs", "bedroom", "sunday", "nothing", "a", "b", "911", "one", "votes"}
    txt = [w[0].upper().strip('".?,') for w in grp]; ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w, wd in zip(txt, ws):
        c = YELLOW if w.lower().strip("'s") in KEY else (255, 255, 255)
        d.text((x, 1230), w, font=f, fill=c, anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def overlays(o, T):
    d = ImageDraw.Draw(o)
    d.rounded_rectangle([40, 70, 210, 130], radius=14, fill=YELLOW, outline=(0, 0, 0), width=4); d.text((125, 100), "PART 1", font=F(36), fill=(0, 0, 0), anchor="mm")
    n = 1 + (T >= at("two fifty one")) + (T >= at("two fifty eight")); flash = T - [0, at("two fifty one"), at("two fifty eight")][n - 1] < 0.6 and int(T * 8) % 2 == 0
    d.rounded_rectangle([700, 60, 1040, 150], radius=12, fill=(10, 6, 6), outline=(230, 50, 50) if not flash else YELLOW, width=5)
    d.ellipse([722, 82, 740, 100], fill=(230, 50, 50)); d.text((750, 91), "MOTION ALERTS", font=F(24, "Bold"), fill=(230, 80, 80), anchor="lm"); d.text((870, 126), f"{n} / 3", font=F(40), fill=(255, 255, 255), anchor="mm")
def ending(T, t0):
    t = T - t0; o = crop(door_plate(t, True), 650, 1280, 0.85); o = Image.blend(o, Image.new("RGB", o.size, (0, 0, 0)), 0.35); d = ImageDraw.Draw(o)
    d.text((540, 300), "WHAT DO YOU DO?", font=F(92), fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    d.text((540, 380), "MOST VOTED CHOICE HAPPENS IN PART 2", font=F(34, "Bold"), fill=(230, 230, 230), anchor="mm")
    d.rounded_rectangle([330, 1290, 750, 1360], radius=35, fill=YELLOW); d.text((540, 1325), "COMMENT A OR B", font=F(40), fill=(0, 0, 0), anchor="mm")
    hi = 0 if T < at("b open") else 1
    for k, (lab, l1, l2) in enumerate((("A", "HIDE UNDER THE BED + CALL 911", "the camera can see your door, but not under the bed"), ("B", "OPEN THE DOOR", "whatever is out there already knows you're awake"))):
        y = 1400 + k * 200; on = k == hi
        d.rounded_rectangle([90, y, 990, y + 170], radius=26, fill=(14, 12, 12), outline=YELLOW if on else (90, 90, 90), width=6 if on else 3)
        d.ellipse([120, y + 45, 200, y + 125], fill=YELLOW); d.text((160, y + 85), lab, font=F(48), fill=(0, 0, 0), anchor="mm")
        d.text((230, y + 62), l1, font=F(42 if len(l1) < 22 else 34), fill=(255, 255, 255), anchor="lm"); d.text((230, y + 120), l2, font=F(26, "Medium"), fill=(170, 170, 170), anchor="lm")
    return o
def outro(T, t0):
    o = Image.blend(crop(door_plate(T, True), 650, 1280, 0.85), Image.new("RGB", (OW, OH), (0, 0, 0)), 0.6); d = ImageDraw.Draw(o)
    d.text((540, 860), "FOLLOW", font=F(120), fill=(255, 255, 255), anchor="mm"); d.text((540, 990), "FOR MORE", font=F(110), fill=YELLOW, anchor="mm")
    d.rounded_rectangle([330, 1120, 750, 1190], radius=35, fill=YELLOW); d.text((540, 1155), "PART 2 COMING", font=F(40), fill=(0, 0, 0), anchor="mm"); d.text((540, 1250), "@watchlumo", font=F(40, "Bold"), fill=(255, 255, 255), anchor="mm")
    return o
# ---------------------------------------------------------------- shot list: (start phrase, renderer(T, t, u))
def ph(sf): return lambda T, t, u: hand_phone(room_bg(t), sf(T, t), t, tilt=-2 + 2 * math.sin(t))
SH = [
 ("it's two forty", ph(lambda T, t: screen_lock("2:47", "Motion detected: Front Door", 1.0))),
 ("motion detected front", lambda T, t, u: crop(hand_phone(room_bg(t), screen_lock("2:47", "Motion detected: Front Door"), t), 540, 820, lerp(0.75, 0.6, ease(u)), t)),
 ("you're home alone", lambda T, t, u: crop(P["house_wide"], *mv(u, (540, 1000, 1.0), (560, 900, 0.75)), t)),
 ("your parents won't", ph(lambda T, t: screen_lock("2:47", "Back Sunday! Lock up x", 1.0, app="MOM", sub="Sent 6:12 PM"))),
 ("you open the", ph(lambda T, t: screen_cam(P["cam_front_on"], t, "FRONT DOOR", "02:47:31"))),
 ("just the porch", lambda T, t, u: crop(cctv(P["cam_front_on"], t, "FRONT DOOR", "02:47:40"), *mv(u, (500, 360, 0.56), (420, 300, 0.36)))),
 ("probably a cat", lambda T, t, u: closeup(t, "flat", look=0.6, brow=0)),
 ("you put your", lambda T, t, u: you_in_room(t, dict(look=-0.3, mood="flat", eyes="blink" if t > 1.0 else "dot"), *mv(u, (560, 1000, 0.75), (560, 1000, 0.6)), phone_glow=False)),
 ("two fifty one", ph(lambda T, t: screen_lock("2:51", "Motion detected: Back Door", t))),
 ("your back door", lambda T, t, u: crop(cctv(P["cam_back"], t, "BACK GATE", "02:51:08"), *mv(u, (560, 360, 0.56), (560, 380, 0.48)))),
 ("and that gate", lambda T, t, u: crop(P["gate_close"], *mv(u, (540, 1000, 0.9), (420, 1020, 0.6)), t)),
 ("you locked it", lambda T, t, u: crop(P["gate_close"], *mv(u, (400, 1000, 0.5), (380, 1000, 0.36)), t, 3)),
 ("you check the", ph(lambda T, t: screen_cam(P["cam_back"], t, "BACK GATE", "02:51:30"))),
 ("but the porch", lambda T, t, u: crop(cctv(P["cam_front_on" if t < 0.7 else "cam_front_off"], t, "FRONT DOOR", "02:52:02"), 500, 340, 0.45)),
 ("you didn't turn", lambda T, t, u: closeup(t, "o", eyes="wide", look=0.3, brow=-1)),
 ("you text your", ph(lambda T, t: screen_msgs(t, sent=t > 0.8))),
 ("delivered no reply", lambda T, t, u: crop(hand_phone(room_bg(t), screen_msgs(t, True, True), t), 540, 900, lerp(0.8, 0.62, ease(u)), t)),
 ("two fifty eight", ph(lambda T, t: screen_lock("2:58", "Motion detected: Living Room", t))),
 ("you open it", ph(lambda T, t: screen_cam(stairs_feed(t), t, "LIVING ROOM", "02:58:12"))),
 ("the camera's been", lambda T, t, u: crop(P["shelf_cam"].rotate(-6 * ease(u), resample=Image.BICUBIC, center=(560, 900)), *mv(u, (560, 900, 0.8), (560, 920, 0.55)), t)),
 ("it's not pointing", lambda T, t, u: crop(cctv(P["cam_sofa"], t, "LIVING ROOM", "EARLIER"), *mv(u, (360, 420, 0.56), (330, 440, 0.5)))),
 ("it's pointing up", lambda T, t, u: crop(cctv(stairs_feed(t), t, "LIVING ROOM", "02:58:20"), *mv(u, (760, 360, 0.9), (770, 200, 0.5)))),
 ("at your bedroom", lambda T, t, u: crop(door_plate(t), *mv(u, (600, 1000, 1.0), (650, 1050, 0.7)), t)),
 ("then your mom", ph(lambda T, t: screen_msgs(t, True, True, reply=t > 1.3, rt=t - 1.3, typing=t < 1.3))),
 ("we don't have", lambda T, t, u: crop(P["shelf_cam"], *mv(u, (560, 950, 0.5), (580, 960, 0.32)), t, 2)),
 ("what do you", "END"),
]
STARTS = [(0.0 if i == 0 else at(p), f) for i, (p, f) in enumerate(SH)]
for i in range(1, len(STARTS)): assert STARTS[i][0] > STARTS[i - 1][0], SH[i][0]
OUTRO = END - 2.4
def frame(T):
    if T >= OUTRO: return outro(T, OUTRO)
    i = max(k for k, (s0, _) in enumerate(STARTS) if s0 <= T); s0, f = STARTS[i]
    if f == "END": o = ending(T, s0); overlays(o, T); return o
    s1 = STARTS[i + 1][0]; t = T - s0
    o = f(T, t, t / max(0.1, s1 - s0))
    if t < 0.12 and i > 0: o = Image.blend(o, Image.new("RGB", o.size, (0, 0, 0)), 1 - t / 0.12)   # quick dip between shots
    o = grade(o); caption(o, T); overlays(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "board":
        tiles = []
        for i, (s0, f) in enumerate(STARTS):
            s1 = STARTS[i + 1][0] if i + 1 < len(STARTS) else OUTRO; T = s0 + (s1 - s0) * 0.6
            tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((4, 4), f"{i} {T:.1f}", fill=(255, 255, 0)); tiles.append(tl)
        tiles.append(frame(END - 1).resize((180, 320)))
        cols = 8; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (180 * cols, 320 * rows))
        for k, tl in enumerate(tiles): sh.paste(tl, (180 * (k % cols), 320 * (k // cols)))
        sh.save(sys.argv[2]); print("ok", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for k in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)

P["gate_close"] = ImageEnhance.Brightness(P["gate_close"]).enhance(2.6)
