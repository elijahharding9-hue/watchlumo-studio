"""Motion Detected - Part 3 (FINAL). Current engine: low-poly 3D night sets + 2D round-head cast (helpers from fg/full.py)."""
import json, math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
sys.path.insert(0, "/home/claude/v3d"); sys.path.insert(0, "/home/claude/fg")
import shcomp as S
import full as Fu
from shcomp import fig, crop, ease, lerp, F, YELLOW, OW, OH, INK, DOWN
W = json.load(open("/home/claude/p3/words.json")); FPS = 30; END = W[-1][2] + 1.4
WS = [w[0].lower().strip('.,?!"') for w in W]
def at(ph, n=0):
    p = ph.split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return W[hits[n]][1] - 0.06
S.SPECS["you"] = S.base_spec(h=1.5, head=(150, 150), body=(230, 300), leg=250, coat=(38, 42, 58), sleeve=(38, 42, 58), shirt=(38, 42, 58), hoodie=True, hair="short", hairc=(60, 40, 28), skin=(214, 160, 112), brows=(40, 28, 20))
S.SPECS["cop"] = S.base_spec(h=1.85, head=(150, 150), body=(310, 400), leg=380, coat=(30, 40, 70), sleeve=(30, 40, 70), shirt=(200, 210, 230), hair="short", hairc=(40, 30, 25), hat="cap", hatc=(25, 30, 55), skin=(236, 188, 150))
UNDER = Image.open("/home/claude/p3/under.png").convert("RGBA"); ROOM = Image.open("/home/claude/p3/room.png").convert("RGBA")
NM = "/home/claude/v3d/nm"
def night(o, k=1.0):
    o = o.convert("RGB"); g = o.convert("L").convert("RGB"); o = Image.blend(o, g, 0.2 * k)
    return ImageChops.multiply(o, Image.new("RGB", o.size, (int(lerp(255, 200, k)), int(lerp(255, 215, k)), 255)))
def underlit(im, strength=1.0):
    """Light a figure from below with a cold phone glow."""
    g = Image.linear_gradient("L").resize(im.size); dark = Image.new("RGB", im.size, (25, 30, 60)); lit = Image.new("RGB", im.size, (245, 250, 255))
    tint = Image.composite(lit, dark, g); a = im.getchannel("A"); out = ImageChops.multiply(im.convert("RGB"), tint).convert("RGBA"); out.putalpha(a); return out
def scar(d, cx, cy, s):
    d.line([(cx - 14 * s, cy - 6 * s), (cx + 12 * s, cy + 8 * s)], fill=(150, 80, 70), width=max(3, int(5 * s)))
def copy_face(t, smile=True, blink=False, whisper=False, z=1.0, grin=0.0, look=0.0, flick=1.0):
    """The copy of you under the bed, chin on the floor, lit by its phone."""
    b = UNDER.copy(); pose = dict(L=DOWN, R=DOWN, mood=("o" if (whisper and int(t * 8) % 2) else "smile") if smile else "flat", eyes="blink" if blink else "wide", brow=-1, look=look)
    im, ax, ay = fig("you", pose, 1100); sp = S.SPECS["you"]; k = 1100 * sp["h"] / 1.8 / 1000
    neck = ay - int((sp["leg"] + sp["body"][1]) * k); head = im.crop((0, 0, im.size[0], neck + 10)); head = underlit(head)
    hx, hy = 540, 1060; b.alpha_composite(head, (int(hx - ax), int(hy - neck - 10)))
    d = ImageDraw.Draw(b); scar(d, hx + 30, hy - 18, 1.1)
    if grin > 0:   # the smile stretches too wide (stays inside the face)
        w = 50 + 40 * grin; top = hy - 92; bot = hy - 58 + 26 * grin
        d.chord([hx - w, top - 30, hx + w, bot], 0, 180, fill=(30, 10, 14), outline=INK, width=6)
        n = 6 + int(4 * grin)
        mid = (top - 30 + bot) / 2
        for k in range(n): x = hx - w * 0.8 + k * (1.6 * w / n); d.rectangle([x, mid + 3, x + 1.6 * w / n - 5, mid + 20], fill=(235, 235, 225))
    o = crop(night(b, 0.6), 540, 930, 1 / (z * 1.25), t); o = ImageEnhance.Brightness(o).enhance(flick)
    v = Image.new("L", o.size, 0); ImageDraw.Draw(v).ellipse([-150, 150, OW + 150, OH - 250], fill=255); v = v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(o, Image.new("RGB", o.size, (0, 0, 0)), v)
# ------------------------------------------------------------------ hook (0 -> 'so you hold')
def hook(t, dur):
    zz = lerp(2.0, 2.35, ease(t / dur)); fl = 0.35 if t < 0.07 or 0.2 < t < 0.26 else 1.0; lk = 0.6 if t < 0.15 else 0.0
    o = copy_face(t, smile=True, z=zz, grin=ease(min(1, (t - 0.1) / 0.4)) if t > 0.1 else 0.0, look=lk, flick=fl)
    o = o.transform(o.size, Image.AFFINE, (1, 0, 3 * math.sin(t * 40), 0, 1, 2 * math.cos(t * 33)), Image.BICUBIC)
    d = ImageDraw.Draw(o); d.rounded_rectangle([90, 130, 990, 330], radius=24, fill=(0, 0, 0))
    d.text((540, 190), "THE THING UNDER YOUR BED", font=F(48), fill=(255, 255, 255), anchor="mm"); d.text((540, 270), "IS YOU.", font=F(84), fill=(255, 70, 60), anchor="mm")
    d.rounded_rectangle([40, 1760, 420, 1840], radius=16, fill=YELLOW); d.text((230, 1800), "FINAL PART", font=F(46), fill=(0, 0, 0), anchor="mm")
    return o

import nmcomp as N
NMP = {k: Image.open(f"{NM}/{k}.png").convert("RGBA") for k in ("cam_stairs", "bedroom_door", "house_wide", "cam_sofa", "cam_front_on", "cam_back", "bedroom")}
def blurp(img, cx=540, cy=960, s=1.0, r=14): return crop(img.convert("RGB"), cx, cy, s).filter(ImageFilter.GaussianBlur(r))
def you_close(t, z0, z1, dur, mood="o", eyes="wide", brow=1, look=0.0, bg=None, light=(200, 210, 255)):
    o = Fu.close(bg or UNDER, "you", dict(L=("ik", (-40.0, 150.0), None), R=("ik", (40.0, 150.0), None), mood=mood, eyes=eyes, brow=brow, look=look), t, z0, z1, dur, face_y=760, light=light)
    return night(o, 0.7)
def label(o, top, big=None, col=(255, 255, 255)):
    d = ImageDraw.Draw(o); d.rounded_rectangle([90, 130, 990, 330 if big else 250], radius=24, fill=(0, 0, 0)); d.text((540, 190), top, font=F(54), fill=col, anchor="mm")
    if big: d.text((540, 270), big, font=F(84), fill=(255, 70, 60), anchor="mm")
def glitch(o, amt):
    r, g, b_ = o.split(); dx = int(30 * amt); o = Image.merge("RGB", (ImageChops.offset(r, dx, 0), g, ImageChops.offset(b_, -dx, 0)))
    d = ImageDraw.Draw(o)
    for k in range(int(12 * amt)): y = random.randint(0, OH); d.rectangle([0, y, OW, y + random.randint(4, 30)], fill=(random.randint(150, 255),) * 3)
    return Image.blend(o, Image.effect_noise(o.size, 90).convert("RGB"), 0.4 * amt)
def hub(o, cx, cy, s, t, cables=False, plugged=True, spark=0.0):
    d = ImageDraw.Draw(o)
    if cables:
        for k, (ex, ey) in enumerate(((-420, -700), (-200, -900), (150, -950), (420, -720), (520, -300))):
            pts = [(cx + ex * u * s + 40 * math.sin(u * 5 + k), cy - 60 * s + ey * u * s) for u in [i / 20 for i in range(21)]]
            d.line(pts, fill=(25, 25, 30), width=int(14 * s)); ph = (t * 1.2 + k * 0.2) % 1; px, py = pts[int(ph * 20)]
            d.ellipse([px - 12 * s, py - 12 * s, px + 12 * s, py + 12 * s], fill=(120, 200, 255))
    d.rounded_rectangle([cx - 230 * s, cy - 110 * s, cx + 230 * s, cy + 110 * s], radius=int(30 * s), fill=(235, 235, 240), outline=INK, width=int(8 * s))
    for k in range(6):
        on = (int(t * 4 + k) % 3 != 0) and plugged; x = cx - 170 * s + k * 68 * s
        d.ellipse([x - 14 * s, cy - 40 * s, x + 14 * s, cy - 12 * s], fill=(60, 230, 120) if on else (60, 70, 60))
    d.text((cx, cy + 45 * s), "HOME CAMERAS", font=F(int(40 * s)), fill=(60, 60, 70), anchor="mm")
    if plugged: d.line([(cx, cy + 110 * s), (cx, cy + 420 * s)], fill=(25, 25, 30), width=int(18 * s))
    else:
        d.line([(cx, cy + 110 * s), (cx + 160 * s, cy + 300 * s)], fill=(25, 25, 30), width=int(18 * s)); d.rectangle([cx + 140 * s, cy + 290 * s, cx + 200 * s, cy + 350 * s], fill=(70, 70, 80), outline=INK, width=4)
    if spark > 0:
        for k in range(14):
            a = k / 14 * 2 * math.pi; r1, r2 = 40 * s * spark, 160 * s * spark; d.line([(cx + r1 * math.cos(a), cy + 420 * s + r1 * math.sin(a)), (cx + r2 * math.cos(a), cy + 420 * s + r2 * math.sin(a))], fill=(255, 230, 120), width=int(6 * s))
HALL = blurp(NMP["bedroom_door"], 540, 1100, 0.6, 10)
_st = NMP["cam_stairs"].resize((3413, 1920)); STAIRS = _st.crop((1167, 0, 2247, 1920))
def wall_hub(t, s0, s1, dur, **kw):
    o = ImageEnhance.Brightness(HALL).enhance(0.8).copy(); hub(o, 540, 860, 1.7, t, **kw); return night(crop(o, 540, 900, 1 / lerp(s0, s1, ease(t / dur)), t), 0.5)
def hand_grab(o, t, pull=0.0):
    d = ImageDraw.Draw(o); x, y = 560 + 160 * pull, 1430 + 80 * pull
    d.rounded_rectangle([x - 150, y - 40, x + 140, y + 160], radius=70, fill=(214, 160, 112), outline=INK, width=8)
    for k in range(4): d.rounded_rectangle([x - 140 + k * 70, y - 90, x - 85 + k * 70, y + 20], radius=26, fill=(214, 160, 112), outline=INK, width=7)
    d.rounded_rectangle([x - 200, y + 140, x + 180, y + 420], radius=40, fill=(38, 42, 58), outline=INK, width=8)
def two_of_you(t, dur):
    b = ROOM.copy(); Fu.place(b, "you", dict(L=DOWN, R=DOWN, mood="o", eyes="wide", brow=1, look=0.4), 430, 1700, 700, light=(170, 185, 255))
    Fu.place(b, "you", dict(L=DOWN, R=DOWN, mood="smile", eyes="wide", brow=-1, look=-0.4), 700, 1700, 700, light=(170, 185, 255))
    o = night(crop(b.convert("RGB"), 560, 1300, lerp(0.75, 0.62, ease(t / dur)), t), 0.6)
    k = 0.5 + 0.5 * math.sin(t * 9); tint = Image.new("RGB", o.size, (int(60 + 120 * k), 30, int(200 - 120 * k))); o = ImageChops.screen(o, ImageEnhance.Brightness(tint).enhance(0.35))
    return o
def cctv_grid(t, dur):
    feeds = [("cam_front_on", "FRONT DOOR"), ("cam_back", "BACK GATE"), ("cam_sofa", "LIVING ROOM"), ("cam_stairs", "STAIRS")]; o = Image.new("RGB", (OW, OH), (0, 0, 0))
    for i, (k, lab) in enumerate(feeds):
        f = N.cctv(NMP[k].convert("RGB").resize((1280, 720)), t + i, lab, f"0{2 + i}:1{i}:0{i}").resize((540, 304)); o.paste(f, ((i % 2) * 540, 500 + (i // 2) * 310))
    z = lerp(1.0, 1.25, ease(t / dur)); return crop(o, 540, 810, 1 / z, t)
def phone_log(t, dur):
    sc_ = Image.new("RGB", (900, 1950), (14, 14, 18)); d = ImageDraw.Draw(sc_); d.text((60, 200), "Recents", font=F(84), fill="white", anchor="lm")
    rows = [("911", "outgoing call", "3:04", False), ("911", "outgoing call", "3:02", True)]
    for i, (n, sub, when, hot) in enumerate(rows):
        y = 380 + i * 200
        if hot: d.rounded_rectangle([30, y - 80, 870, y + 80], radius=30, fill=(120, 20, 20))
        d.text((70, y - 25), n, font=F(64), fill=(255, 90, 80) if hot else "white", anchor="lm"); d.text((70, y + 40), sub, font=F(36, "Medium"), fill=(180, 180, 190), anchor="lm"); d.text((840, y), when, font=F(44, "Medium"), fill=(255, 200, 200) if hot else (170, 170, 180), anchor="rm")
    o = N.hand_phone(ImageEnhance.Brightness(blurp(UNDER, 540, 960, 0.6, 18)).enhance(0.5), sc_, t, tilt=-2); return crop(o, 540, 820, lerp(0.9, 0.7, ease(t / dur)), t)
def flash_whisper(t, dur):
    o = copy_face(t, smile=False, whisper=True, z=lerp(1.6, 1.9, ease(t / dur))); g = o.convert("L").convert("RGB"); o = Image.blend(o, g, 0.85)
    o = Image.blend(o, Image.effect_noise(o.size, 80).convert("RGB"), 0.08); d = ImageDraw.Draw(o)
    d.rounded_rectangle([250, 190, 830, 280], radius=16, fill=(170, 20, 20)); d.text((540, 235), "2 MINUTES BEFORE YOU", font=F(46), fill="white", anchor="mm"); return o
def voice_waves(t, dur):
    o = copy_face(t, smile=False, whisper=True, z=lerp(2.2, 2.5, ease(t / dur))); d = ImageDraw.Draw(o)
    for k in range(4): r = 120 + ((t * 300 + k * 90) % 360); d.arc([540 - r, 1150 - r * 0.6, 540 + r, 1150 + r * 0.6], 20, 160, fill=(150, 200, 255), width=8)
    return o
def mirror(t, dur):
    o = ImageEnhance.Brightness(blurp(ROOM, 600, 900, 0.6, 12)).enhance(0.7).convert("RGBA"); d = ImageDraw.Draw(o)
    d.rounded_rectangle([230, 360, 850, 1300], radius=40, fill=(150, 170, 200), outline=(120, 90, 60), width=26)
    im, ax, ay = fig("you", dict(L=DOWN, R=DOWN, mood="flat", look=0.0), 1500); sp = S.SPECS["you"]
    m = Image.new("L", o.size, 0); ImageDraw.Draw(m).rounded_rectangle([256, 386, 824, 1274], radius=26, fill=255)
    lay = Image.new("RGBA", o.size); lay.alpha_composite(underlit(im, 0.5), (int(540 - ax), int(1900 - ay))); o.paste(lay, (0, 0), ImageChops.multiply(lay.getchannel("A"), m))
    for k in range(3): d.line([(300 + k * 60, 420), (380 + k * 60, 520)], fill=(235, 240, 255), width=8)
    return night(crop(o.convert("RGB"), 540, 840, 1 / lerp(1.0, 1.15, ease(t / dur)), t), 0.5)
def same(t, dur):
    o = Image.new("RGB", (OW, OH), (10, 12, 24)); a = you_close(t, 1.2, 1.2, 1, mood="o").resize((540, 960)); b2 = copy_face(t, z=2.0).resize((540, 960))
    o.paste(a.crop((0, 0, 540, 960)), (0, 480)); o.paste(b2.crop((0, 0, 540, 960)), (540, 480)); d = ImageDraw.Draw(o); d.line([(540, 480), (540, 1440)], fill="white", width=6)
    d.text((270, 430), "YOU", font=F(64), fill="white", anchor="mm"); d.text((810, 430), "IT", font=F(64), fill=(255, 70, 60), anchor="mm")
    for k, (w_, y) in enumerate((("HOODIE", 1520), ("HAIR", 1620), ("SCAR", 1720))):
        if T_ABS[0] >= at(["same hoodie", "same messy", "same little"][k]): d.text((540, y), f"SAME {w_}", font=F(60), fill=YELLOW, anchor="mm")
    return o
T_ABS = [0.0]
def run_room(t, dur):
    b = ROOM.copy(); u = ease(t / dur); sw = math.sin(t * 16)
    Fu.place(b, "you", dict(step=sw * 1.5, bob=abs(sw) * -20, L=(15 + 10 * sw, -10, None), R=(15 - 10 * sw, -10, None), mood="o", eyes="wide", brow=1, look=0.0), lerp(500, 600, u), lerp(1500, 1950, u), lerp(800, 1300, u), light=(170, 185, 255))
    o = night(crop(b.convert("RGB"), 560, lerp(1150, 1300, u), 0.8, t, 6), 0.6); return o
def stairs(t, dur):
    b = STAIRS.copy(); u = ease(t / dur); sw = math.sin(t * 16)
    b = ImageEnhance.Brightness(b.convert("RGB")).enhance(1.5).convert("RGBA")
    Fu.place(b, "you", dict(step=sw * 1.5, bob=abs(sw) * -20, L=(15 + 10 * sw, -10, None), R=(15 - 10 * sw, -10, None), mood="o", eyes="wide", brow=1), lerp(430, 540, u), lerp(1350, 1900, u), lerp(600, 1100, u), light=(160, 170, 230))
    return night(crop(b.convert("RGB"), 540, 1250, 0.95, t, 8), 0.6)
def heart(t, dur):
    o = you_close(t, 1.0, 1.15, dur, mood="o", look=0.3); N2 = o.copy(); S.heart_pulse(o, t); return o
def lights_out(t, dur):
    b = NMP["house_wide"].convert("RGB"); o = crop(b, 540, 1000, lerp(0.9, 0.8, ease(t / dur)), t); o = ImageEnhance.Brightness(o).enhance(1.4)
    if t > 0.35: o = ImageEnhance.Brightness(o).enhance(0.18)
    return night(o, 0.7)
def scream(t, dur):
    b = NMP["bedroom_door"].convert("RGB"); o = ImageEnhance.Brightness(crop(b, 540, 1000, 0.75, t, 6 if t < 2 else 1)).enhance(0.9 if t < 3.4 else 0.3)
    if 1.5 < t < 4.6:
        k = min(1, (t - 1.5) / 1.5); face = copy_face(t, smile=False, whisper=True, z=2.2).resize((540, 960)); f2 = Image.new("RGB", o.size); f2.paste(face, (270, 420))
        o = Image.blend(o, f2, 0.55 * (1 - max(0, (t - 3.6) / 1.0))); o = glitch(o, k * (1 - max(0, (t - 4.0) / 0.6)))
    if t > 4.6: o = Image.new("RGB", o.size, (0, 0, 0))
    return night(o, 0.7)
def police(t, dur):
    b = ImageEnhance.Brightness(NMP["bedroom_door"].copy()).enhance(1.3).convert("RGBA")
    Fu.place(b, "cop", dict(L=DOWN, R=("ik", (90.0, 120.0), None), mood="flat", look=-0.4), 760, 1760, 900, light=(170, 185, 255))
    Fu.place(b, "you", dict(L=DOWN, R=DOWN, mood="flat", eyes="wide", look=0.5), 380, 1820, 760, light=(170, 185, 255))
    o = night(crop(b.convert("RGB"), 560, 1300, lerp(0.85, 0.75, ease(t / dur)), t), 0.6)
    k = 0.5 + 0.5 * math.sin(t * 8); tint = Image.new("RGB", o.size, (int(60 + 140 * k), 20, int(220 - 140 * k))); o = ImageChops.screen(o, ImageEnhance.Brightness(tint).enhance(0.3))
    d = ImageDraw.Draw(o); d.polygon([(700, 900), (0, 1600), (300, 1920)], fill=None)
    return o
def morning(t, dur):
    b = S.P["kitchen"].convert("RGBA").copy(); Fu.place(b, "mom", dict(L=DOWN, R=("ik", (60.0, 160.0), "mug"), mood="smile", look=0.5), 760, 1340, 640)
    Fu.place(b, "you", dict(L=DOWN, R=DOWN, mood="flat", brow=1, look=0.6), 420, 1380, 520); hub(b, 560, 1450, 0.35, t, plugged=False)
    return Fu.grade(crop(b.convert("RGB"), 600, 1050, lerp(0.7, 0.62, ease(t / dur)), t), 1.0)
def mom_stare(t, dur):
    o = Fu.close(S.P["kitchen"], "mom", dict(L=("ik", (-35.0, 210.0), None), R=("ik", (35.0, 210.0), None), mood="flat", brow=1, look=0.0, nod=25), t, 0.95, 1.1, dur, face_y=780, light=(255, 240, 220))
    return Fu.grade(o, 1.0)
def mom_line(t, dur):
    o = Fu.close(S.P["kitchen"], "mom", dict(L=("ik", (-35.0, 210.0), None), R=("ik", (35.0, 210.0), None), mood="o", eyes="wide", brow=1, look=0.0), t, 1.05, 1.3, dur, face_y=780, light=(255, 240, 220))
    o = Fu.grade(o, 1.0)
    if t > dur - 0.05 + 0.0: pass
    return o
def the_end(t, dur):
    o = Image.new("RGB", (OW, OH), (0, 0, 0)); d = ImageDraw.Draw(o); a = min(1, t / 0.4)
    d.text((540, 860), "THE END", font=F(130), fill=(int(255 * a),) * 3, anchor="mm"); d.text((540, 1000), "MOTION DETECTED  ·  PART 3 OF 3", font=F(42, "Medium"), fill=(int(200 * a), int(60 * a), int(60 * a)), anchor="mm")
    if int(t * 2.5) % 2 == 0: d.ellipse([500, 1080, 530, 1110], fill=(int(230 * a), 40, 40))
    return o
def sh(fn):  # wrap: compute grade-free
    return fn
SHOTS = [
 ("", hook), ("so you hold", lambda t, d: you_close(t, 1.0, 1.15, d, mood="o", look=lerp(0, -0.8, ease((t - 1.6) / 1.5)))),
 ("the second phone", lambda t, d: copy_face(t, smile=False, z=lerp(1.0, 1.4, ease(t / d)))), ("a face you've", mirror), ("it's you", lambda t, d: copy_face(t, smile=False, z=lerp(1.9, 2.2, ease(t / d)))),
 ("same hoodie", same), ("except it isn't", lambda t, d: copy_face(t, smile=False, z=lerp(2.6, 3.0, ease(t / d)))), ("it smiles", lambda t, d: copy_face(t, z=lerp(2.1, 2.3, ease(t / d)), grin=ease(t / 1.2))),
 ("i've been watching", cctv_grid), ("remember the call", phone_log), ("the kid whispering", flash_whisper), ("that wasn't you", voice_waves), ("it wanted the", two_of_you),
 ("you roll out", run_room), ("down the dark", stairs), ("your heart is", heart), ("at the bottom", lambda t, d: wall_hub(t, 1.0, 1.25, d)), ("every camera in the house plugs", lambda t, d: wall_hub(t, 0.75, 0.85, d, cables=True)),
 ("and you remember", lambda t, d: Image.blend(copy_face(t, z=2.3, grin=1.0), Image.new("RGB", (OW, OH), (0, 0, 0)), 0.35).convert("L").convert("RGB")),
 ("so you grab", lambda t, d: (lambda o: (hand_grab(o, t), o)[1])(wall_hub(t, 1.6, 1.7, d))), ("and rip it", lambda t, d: (lambda o: (hand_grab(o, t, min(1, t / 0.25)), o)[1])(wall_hub(t, 1.7, 1.6, d, plugged=t < 0.2, spark=max(0, 1 - abs(t - 0.3) / 0.3)))),
 ("every light in", lights_out), ("upstairs something screams", scream), ("when the police", police), ("your mom gets", morning), ("she just stares", mom_stare), ("sweetheart we never", mom_line),
]
STARTS = [0.0] + [at(p) for p, _ in SHOTS[1:]]
for i in range(1, len(STARTS)): assert STARTS[i] > STARTS[i - 1], SHOTS[i][0]
T_END = W[-1][2] + 0.25
GROUPS = []; _g = []
for _k, _w in enumerate(W):
    _g.append(_k)
    if len(_g) == 3 or _w[0][-1] in ".,?!\"" or _w[0].endswith("..."): GROUPS.append(_g); _g = []
if _g: GROUPS.append(_g)
GOF = {k: g for g in GROUPS for k in g}
KEY = {"look", "run", "breath", "turn", "phone", "face", "mirror", "you", "hoodie", "hair", "scar", "blinking", "smiles", "whispers", "weeks", "camera", "call", "voice", "police", "two", "roll", "hallway",
       "stairs", "heart", "hub", "lights", "cable", "rip", "wall", "out", "screams", "silent", "one", "mom", "morning", "everything", "cameras", "sweetheart"}
NO_CAP = {"hook", "same"}
def caption(o, T, fn):
    if T > W[-1][2] + 0.3 or getattr(fn, "__name__", "") in NO_CAP: return
    i = max([k for k, w in enumerate(W) if w[1] <= T + 0.02] or [0]); g = GOF[i]
    if T > W[g[-1]][2] + 0.1 and (i + 1 >= len(W) or T < W[i + 1][1]): return
    d = ImageDraw.Draw(o); f = F(88); txt = [W[k][0].upper().strip('".,?!').replace("...", "") for k in g]
    while sum(d.textlength(x + " ", font=f) for x in txt) > 960 and f.size > 50: f = F(f.size - 4)
    ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w_, wd in zip(txt, ws): d.text((x, 1560), w_, font=f, fill=YELLOW if w_.lower().strip("'") in KEY else (255, 255, 255), anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def frame(T):
    T_ABS[0] = T
    if T >= T_END: return the_end(T - T_END, END - T_END)
    i = max(k for k, s0 in enumerate(STARTS) if s0 <= T); s0 = STARTS[i]; s1 = STARTS[i + 1] if i + 1 < len(STARTS) else T_END; fn = SHOTS[i][1]
    o = fn(T - s0, s1 - s0).convert("RGB")
    if T - s0 < 0.07 and i > 0: o = Image.blend(o, Image.new("RGB", o.size, (255, 255, 255)), 0.25)
    caption(o, T, fn); return o
if __name__ == "__main__":
    if sys.argv[1] == "board":
        tiles = []
        for i, s0 in enumerate(STARTS + [T_END]):
            s1 = (STARTS + [T_END, END])[i + 1]; T = s0 + (s1 - s0) * 0.6; tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((4, 300), f"{T:.1f}", fill=(255, 255, 0)); tiles.append(tl)
        cols = 14; rows = (len(tiles) + cols - 1) // cols; sh_ = Image.new("RGB", (180 * cols, 322 * rows), (20, 20, 20))
        for k, tl in enumerate(tiles): sh_.paste(tl, (180 * (k % cols), 322 * (k // cols)))
        sh_.save(sys.argv[2]); print("ok", END, len(STARTS))
    elif sys.argv[1] == "render":
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for k in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok", out)
