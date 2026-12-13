"""'Nobody Remembers You' - full video. Nightmare-style engine (low-poly 3D plates + 2D round-head cast), one literal shot per line.
Cold blue at home -> warm golden at grandma's. 0-4.5s is the approved demo (demo2.py)."""
import json, math, os, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
sys.path.insert(0, "/home/claude/v3d"); sys.path.insert(0, "/home/claude/fg")
import shcomp as S
import demo2 as D
import nmcomp as N
from shcomp import fig, crop, ease, lerp, F, YELLOW, OW, OH, INK, DOWN
W = json.load(open("/home/claude/watchlumo-studio/jobs/next-forgotten/words.json")); FPS = 30; END = W[-1][2] + 1.3
def at(i): return W[i][1] - 0.06
S.SPECS["mom"] = S.base_spec(h=1.65, head=(145, 145), body=(260, 340), leg=300, coat=(70, 120, 170), sleeve=(70, 120, 170), shirt=(240, 236, 230), hair="bun", hairc=(110, 70, 40), skin=(240, 196, 160), brows=(90, 60, 40))
S.SPECS["bro"] = S.base_spec(h=1.15, head=(150, 150), body=(200, 250), leg=200, coat=(60, 150, 90), sleeve=(60, 150, 90), shirt=(60, 150, 90), hoodie=True, hair="short", hairc=(92, 56, 30), skin=(240, 196, 160), brows=(80, 50, 30))
S.SPECS["uncle"] = dict(S.DAD, coat=(90, 90, 140), sleeve=(90, 90, 140), hat=None, hair="short", tache=None)
D.T2 = D.T3 = W[7][1] - 0.12   # drop the neighbour beat: mate holds longer, Earth gets 2s
BED = D.BED; TOWN = D.TOWN; KIT = S.P["kitchen"].convert("RGBA")
DC = Image.open("/home/claude/fg/door_closed.png").convert("RGBA"); DO = Image.open("/home/claude/fg/door_open.png").convert("RGBA")
COLD, WARM = 0.0, 1.0
def grade(o, warm):
    o = o.convert("RGB"); g = o.convert("L").convert("RGB")
    if warm < 0.5: o = Image.blend(o, g, 0.25 * (1 - warm * 2))
    c = (255, int(lerp(222, 238, warm)), int(lerp(255, 200, warm))); o = ImageChops.multiply(o, Image.new("RGB", o.size, c))
    return ImageEnhance.Brightness(o).enhance(lerp(1.12, 1.08, warm))
place = D.place; qmark = D.qmark
def close(bg, who, pose, t, z0, z1, dur, x=540, face_y=640, blur=14, light=(255, 244, 228), px=1900):
    """Big face close-up over a blurred plate (head centred at face_y)."""
    sp = S.SPECS[who]; im, ax, ay = fig(who, pose, px); k = px * sp["h"] / 1.8 / 1000
    a = im.getchannel("A"); im = ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, light)).convert("RGBA"); im.putalpha(a)
    head_c = (sp["leg"] + sp["body"][1] + sp["head"][1]) * k   # head centre above the feet
    b = bg.convert("RGB").filter(ImageFilter.GaussianBlur(blur)).convert("RGBA"); b.alpha_composite(im, (int(x - ax), int(face_y + head_c - ay)))
    z = lerp(z0, z1, ease(t / dur)) * 1.5; return crop(b.convert("RGB"), 540, face_y + 280, 1 / z, t)
def kid_in_bed(b, pose, X=600, HIPY=980, px=620):
    im, ax, ay = fig("kid", pose, px); hip = ay - int(250 * px * 1.5 / 1.8 / 1000)
    a = im.getchannel("A"); im = ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, (255, 238, 215))).convert("RGBA"); im.putalpha(a)
    b.alpha_composite(im.crop((0, 0, im.size[0], hip + 10)), (int(X - ax), int(HIPY - hip))); d = ImageDraw.Draw(b)
    d.polygon([(300, 965), (420, 945), (560, 958), (720, 948), (880, 972), (900, 1060), (280, 1070)], fill=(176, 52, 54)); d.line([(300, 965), (420, 945), (560, 958), (720, 948), (880, 972)], fill=(214, 96, 92), width=9)
def blur_of(img, cx, cy, s, r=16): return crop(img.convert("RGB"), cx, cy, s).filter(ImageFilter.GaussianBlur(r))
# ---------------------------------------------------------------- phone screens (900x1950)
def scr_base():
    s = Image.new("RGB", (900, 1950), (14, 14, 18)); d = ImageDraw.Draw(s); d.text((80, 70), "9:41", font=F(44), fill="white", anchor="lm"); return s, d
CHATS = [("Mason", "bro you coming later?"), ("Mom", "Dinner at 6 x"), ("Squad", "who's bringing the ball"), ("Ellie", "omg did you see that"), ("Grandma", "Love you sweetheart"), ("Josh", "lol")]
def scr_chats(n_left, t):
    s, d = scr_base(); d.text((60, 200), "Chats", font=F(84), fill="white", anchor="lm")
    for i, (nm, msg) in enumerate(CHATS[:n_left]):
        y = 330 + i * 190; d.ellipse([60, y, 190, y + 130], fill=(80 + i * 25, 110, 170)); d.text((125, y + 65), nm[0], font=F(60), fill="white", anchor="mm")
        d.text((230, y + 42), nm, font=F(48), fill="white", anchor="lm"); d.text((230, y + 98), msg, font=F(34, "Medium"), fill=(160, 160, 170), anchor="lm")
    if n_left == 0: d.text((450, 900), "No messages", font=F(64), fill=(200, 200, 210), anchor="mm"); d.text((450, 990), "Start a new chat", font=F(38, "Medium"), fill=(130, 130, 140), anchor="mm")
    return s
def scr_mate(stage, t):
    s, d = scr_base(); d.rectangle([0, 130, 900, 300], fill=(26, 26, 32)); d.ellipse([60, 165, 170, 275], fill=(90, 140, 200)); d.text((115, 220), "M", font=F(56), fill="white", anchor="mm")
    d.text((200, 220), "Mason", font=F(54), fill="white", anchor="lm")
    d.rounded_rectangle([300, 420, 860, 560], radius=60, fill=(40, 120, 240)); d.text((580, 490), "bro it's me, answer!!", font=F(40, "Medium"), fill="white", anchor="mm")
    if stage == 1:
        for k in range(3): r = 16 + 6 * max(0, math.sin(t * 8 - k)); d.ellipse([100 + k * 60 - r, 680 - r, 100 + k * 60 + r, 680 + r], fill=(160, 160, 170))
    if stage == 2:
        d.rounded_rectangle([40, 620, 640, 760], radius=60, fill=(52, 52, 60)); d.text((340, 690), "Sorry... who's this?", font=F(44, "Medium"), fill="white", anchor="mm")
    return s
PHONE_BG = ImageEnhance.Brightness(blur_of(KIT, 560, 1000, 0.6, 20)).enhance(0.55)
# ---------------------------------------------------------------- photo frame
def photo(t, mode, w=760, h=560):
    """mode 'family': mom, brother, dad - and a fading dotted outline of you closing up.  mode 'gran': her two kids with a sticky note."""
    p = Image.new("RGBA", (w, h), (170, 215, 240, 255)); d = ImageDraw.Draw(p); d.rectangle([0, h * 0.62, w, h], fill=(110, 180, 90))
    d.ellipse([w - 170, 40, w - 70, 140], fill=(255, 225, 120))
    if mode in ("family", "erase"):
        gap = 1 - ease((t - 0.6) / 1.1) if (t > 0.6 and mode == "family") else 1.0
        xs = [w * 0.2 + (1 - gap) * w * 0.08, w * 0.5, w * 0.8 - (1 - gap) * w * 0.08]; who = ["mom", "bro", "dad"]
        if mode == "erase":
            gap = 1.0; fade = ease(t / 1.2)
            im, ax, ay = fig("kid", dict(L=DOWN, R=DOWN, mood="o", eyes="wide", brow=1), 300); solid = im.copy(); solid.putalpha(im.getchannel("A").point(lambda v: int(v * (1 - fade))))
            p.alpha_composite(solid, (int(w * 0.36 - ax), int(h * 0.95 - ay)))
        if gap > 0.02:   # dotted outline where you used to stand
            im, ax, ay = fig("kid", dict(L=DOWN, R=DOWN, mood="smile"), 300); sil = im.getchannel("A").filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(5))
            ghost = Image.new("RGBA", im.size, (255, 255, 255, 0)); ghost.putalpha(sil.point(lambda v: int(v * 0.9 * gap)))
            p.alpha_composite(ghost, (int(w * 0.36 - ax), int(h * 0.95 - ay)))
        xs = [w * 0.17 + (1 - gap) * w * 0.12, w * 0.55 - (1 - gap) * w * 0.07, w * 0.82 - (1 - gap) * w * 0.1]
    if mode == "gran":
        xs = [w * 0.33, w * 0.67]; who = ["mom", "uncle"]
    for x, wh in zip(xs, who):
        im, ax, ay = fig(wh, dict(L=DOWN, R=DOWN, mood="smile"), 300 if wh != "bro" else 300); p.alpha_composite(im, (int(x - ax), int(h * 0.95 - ay)))
    fr = Image.new("RGBA", (w + 80, h + 80), (120, 80, 45, 255)); ImageDraw.Draw(fr).rectangle([0, 0, w + 79, h + 79], outline=INK, width=8); fr.alpha_composite(p, (40, 40))
    ImageDraw.Draw(fr).rectangle([40, 40, w + 40, h + 40], outline=INK, width=5)
    return fr
def sticky(d, x, y, text, size=46, rot=0, col=(255, 228, 90)):
    w = max(170, int(d.textlength(text, font=F(size)) + 50)); n = Image.new("RGBA", (w, int(size * 2.4)), col + (255,)); nd = ImageDraw.Draw(n)
    nd.text((w / 2, size * 1.2), text, font=F(size), fill=(40, 30, 20), anchor="mm"); n = n.rotate(rot, expand=True, resample=Image.BICUBIC); return n, (int(x - n.width / 2), int(y - n.height / 2))
def gran_kitchen(t, notes=True):
    b = KIT.copy()
    if notes:
        for (x, y, tx, r) in ((470, 720, "KETTLE", -4), (690, 700, "CUPS", 5), (930, 735, "DOOR", -3), (560, 860, "TABLE", 3), (850, 880, "SPOONS", -6)):
            n, pos = sticky(ImageDraw.Draw(b), x, y, tx, 30, r); b.alpha_composite(n, pos)
    return b
# ---------------------------------------------------------------- shots
def sB(t, dur):   # mom walks into your room
    b = BED.copy(); kid_in_bed(b, dict(L=DOWN, R=DOWN, mood="smile", look=0.5))
    st = ease(min(1, t / 0.9)); place(b, "mom", dict(L=DOWN, R=("ik", (60.0, 160.0), "mug"), mood="smile", look=-0.5, bob=6 * math.sin(t * 8) * (1 - st)), lerp(1100, 800, st), 1560, 700, light=(255, 238, 215))
    return grade(crop(b.convert("RGB"), lerp(680, 660, ease(t / dur)), 1020, lerp(0.82, 0.76, ease(t / dur)), t), 0.15)
def sC(t, dur):   # she screams
    o = close(BED, "mom", dict(L=("ik", (-200.0, -20.0), None), R=("ik", (200.0, -20.0), None), mood="o", eyes="wide", brow=1, look=-0.3), t, 0.82, 0.92, dur, x=540, face_y=760)
    d = ImageDraw.Draw(o)
    for k in range(6): a = k * math.pi / 3 + 0.3; d.line([(540 + 360 * math.cos(a), 560 + 360 * math.sin(a)), (540 + 460 * math.cos(a), 560 + 460 * math.sin(a))], fill=(255, 255, 255), width=12)
    o = o.transform(o.size, Image.AFFINE, (1, 0, 9 * math.sin(t * 60), 0, 1, 7 * math.cos(t * 53)), Image.BICUBIC); return grade(o, 0.1)
def sD(t, dur):   # 'Who are you?' - she points at you
    b = BED.copy(); kid_in_bed(b, dict(L=("ik", (-60.0, 90.0), None), R=("ik", (60.0, 90.0), None), mood="o", eyes="wide", brow=1, look=0.5), X=560)
    place(b, "mom", dict(L=DOWN, R=("ik", (-230.0 + 8 * math.sin(t * 10), 40.0), None), mood="frown", brow=1, look=-0.6), 800, 1560, 700, light=(255, 238, 215))
    return grade(crop(b.convert("RGB"), 660, 1000, lerp(0.74, 0.68, ease(t / dur)), t, 3), 0.1)
def sE(t, dur):   # 'Get out of my house' - you, terrified
    o = close(BED, "kid", dict(L=("ik", (-40.0, 150.0), None), R=("ik", (40.0, 150.0), None), mood="o", eyes="wide", brow=1, look=0.3), t, 0.85, 1.0, dur, x=520, face_y=760)
    d = ImageDraw.Draw(o); ty = 600 + 220 * ease(t / dur); d.ellipse([650, ty, 690, ty + 52], fill=(130, 190, 255), outline=INK, width=3)
    return grade(o, 0.0)
def sF(t, dur):   # little brother looks straight through you
    b = KIT.copy(); w = math.sin(t * 14)
    place(b, "bro", dict(L=DOWN, R=("ik", (70.0, 150.0), "mug"), mood="flat", look=0.8, eyes="dot"), 730, 1400, 640)
    place(b, "kid", dict(L=DOWN, R=("ik", (250.0 + 20 * w, 50.0 + 15 * w), None), mood="o", brow=1, look=0.6), 520, 1440, 640)
    o = crop(b.convert("RGB"), lerp(500, 540, ease(t / dur)), 1080, lerp(0.62, 0.55, ease(t / dur)), t); d = ImageDraw.Draw(o)
    return grade(o, 0.0)
def sG(t, dur): return grade(N.hand_phone(PHONE_BG, scr_chats(6, t), t, tilt=-2), 0.0)
def sH(t, dur):
    n = 6 if t < 0.9 else max(0, 6 - int((t - 0.9) / 0.6 * 6)); o = N.hand_phone(PHONE_BG, scr_chats(n, t), t, tilt=-2)
    return grade(crop(o, 540, 900, lerp(1.0, 0.85, ease(t / dur)), t), 0.0)
def sI(t, dur): o = N.hand_phone(PHONE_BG, scr_mate(1, t), t, tilt=2); return grade(crop(o, 540, 760, lerp(0.8, 0.7, ease(t / dur)), t), 0.0)
def sJ(t, dur):
    o = N.hand_phone(PHONE_BG, scr_mate(2, t), t, tilt=2); return grade(crop(o, 540, lerp(900, 760, ease(t / dur)), lerp(1.0, 0.65, ease(t / dur)), t), 0.0)
WALL = ImageEnhance.Brightness(blur_of(KIT, 600, 700, 0.5, 10)).enhance(0.95)
def wallphoto(t, mode, z0, z1, dur, cx=540, cy=820):
    o = WALL.copy().convert("RGBA"); fr = photo(t, mode); o.alpha_composite(fr, (int(540 - fr.width / 2), int(820 - fr.height / 2)))
    return crop(o.convert("RGB"), cx, cy, 1 / lerp(z0, z1, ease(t / dur)), t)
def hookA(t, dur):   # HOOK: you being erased from your own family photo
    o = wallphoto(t, "erase", lerp(3.0, 2.3, ease(t / 0.35)), 2.3, 1, cx=440, cy=880); d = ImageDraw.Draw(o)
    d.rounded_rectangle([110, 150, 970, 300], radius=26, fill=(0, 0, 0)); d.text((540, 225), "NOBODY REMEMBERS YOU", font=F(64), fill=YELLOW, anchor="mm")
    return grade(o, 0.0)
def hookB(t, dur):   # HOOK alt: mom screaming at you
    o = sC(t + 0.3, 1.28); d = ImageDraw.Draw(o); d.rounded_rectangle([110, 150, 970, 300], radius=26, fill=(0, 0, 0)); d.text((540, 225), "NOBODY REMEMBERS YOU", font=F(64), fill=YELLOW, anchor="mm"); return o
def hookC(t, dur):   # HOOK: mom screaming at you while you glitch out of existence in the foreground
    o = close(BED, "mom", dict(L=DOWN, R=DOWN, mood="o", eyes="wide", brow=1, look=0.3), t, 0.95, 1.05, dur, x=760, face_y=640).convert("RGBA")
    im, ax, ay = fig("kid", dict(L=DOWN, R=DOWN, mood="o", eyes="wide", brow=1, look=-0.3), 2600)
    fade = ease((t - 0.15) / 0.45) if t > 0.15 else 0.0; flick = 0.2 if (t > 0.1 and int(t * 16) % 3 == 0 and fade < 0.95) else 1.0
    a = im.getchannel("A").point(lambda v: int(v * (1 - fade) * flick)); edge = im.getchannel("A").filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(7)).point(lambda v: 255 if v > 60 else 0)
    kid = im.copy(); kid.putalpha(a); ol = Image.new("RGBA", im.size, (255, 255, 255, 0)); ol.putalpha(edge.point(lambda v: int(v * min(1, fade * 1.5))))
    dx = int(12 * math.sin(t * 50)) if int(t * 14) % 3 == 0 else 0
    for layer in (kid, ol): o.alpha_composite(layer, (int(260 - ax) + dx, int(2900 - ay)))
    o = o.convert("RGB"); d = ImageDraw.Draw(o)
    for k in range(8): ang = k * math.pi / 4 + 0.2; d.line([(760 + 380 * math.cos(ang), 520 + 380 * math.sin(ang)), (760 + 470 * math.cos(ang), 520 + 470 * math.sin(ang))], fill=(255, 255, 255), width=14)
    o = o.transform(o.size, Image.AFFINE, (1, 0, 14 * math.sin(t * 61), 0, 1, 10 * math.cos(t * 57)), Image.BICUBIC)
    d = ImageDraw.Draw(o); d.rounded_rectangle([110, 150, 970, 300], radius=26, fill=(0, 0, 0)); d.text((540, 225), "NOBODY REMEMBERS YOU", font=F(64), fill=YELLOW, anchor="mm")
    return grade(o, 0.0)
def sK(t, dur): return grade(wallphoto(0, "family", 1.2, 1.4, dur), 0.05)
def sL(t, dur): return grade(wallphoto(0, "family", 1.45, 1.6, dur), 0.05)
def sM(t, dur): return grade(wallphoto(t, "family", 1.6, 1.75, dur, cx=520, cy=840), 0.05)
def sN(t, dur):   # you walk to the one place you've got left (towards camera, grade warms)
    b = TOWN.copy(); u = ease(t / dur)
    sw = math.sin(t * 9); place(b, "kid", dict(step=sw * 1.2, bob=abs(sw) * -14, L=(12 + 8 * sw, -12, None), R=(12 - 8 * sw, -12, None), look=0.0, mood="frown", brow=1), 540, lerp(1500, 1700, u), lerp(430, 600, u))
    return grade(crop(b.convert("RGB"), 540, lerp(1250, 1350, u), lerp(0.75, 0.6, u), t), lerp(0.2, 0.8, u))
def sO(t, dur): return grade(crop(DC.convert("RGB"), 540, lerp(1100, 1000, ease(t / dur)), lerp(1.0, 0.85, ease(t / dur)), t), 1.0)
def sP(t, dur):   # the grandma who forgets everyone
    b = gran_kitchen(t); place(b, "gran", dict(L=DOWN, R=("ik", (70.0, 160.0), "mug"), mood="flat", look=0.4 * math.sin(t * 1.5), brow=1), 640, 1340, 620)
    o = crop(b.convert("RGB"), lerp(640, 660, ease(t / dur)), lerp(1000, 960, ease(t / dur)), lerp(0.7, 0.6, ease(t / dur)), t); d = ImageDraw.Draw(o)
    if t > 0.5: qmark(d, 830, 470, 70, t - 0.5)
    return grade(o, 1.0)
def sQ(t, dur):   # her own kids - a photo of them with a sticky note
    o = WALL.copy().convert("RGBA"); fr = photo(t, "gran"); o.alpha_composite(fr, (int(540 - fr.width / 2), int(820 - fr.height / 2)))
    n, pos = sticky(ImageDraw.Draw(o), 700, 640, "WHO ARE THEY?", 40, -8); o.alpha_composite(n, pos)
    return grade(crop(o.convert("RGB"), 560, 800, 1 / lerp(1.25, 1.45, ease(t / dur)), t), 1.0)
def sR(t, dur):   # her own name
    o = gran_kitchen(t).convert("RGB").filter(ImageFilter.GaussianBlur(9)).convert("RGBA"); n, pos = sticky(ImageDraw.Draw(o), 540, 900, "YOUR NAME IS ROSE", 54, -3); o.alpha_composite(n, pos)
    return grade(crop(o.convert("RGB"), 540, 900, 1 / lerp(1.15, 1.35, ease(t / dur)), t), 1.0)
def door_scene(t, open_amt, gran_pose=None, kid=False, kid_pose=None):
    b = Image.blend(DC, DO, open_amt) if 0 < open_amt < 1 else (DO.copy() if open_amt >= 1 else DC.copy())
    if gran_pose and open_amt > 0.6: place(b, "gran", gran_pose, 560, 1560, 860, light=(255, 236, 205))
    if kid: place(b, "kid", kid_pose, 180, 1900, 1000, light=(255, 236, 205))
    return b
def sS(t, dur):   # she opens the door
    o = door_scene(t, ease((t - 0.2) / 0.8), dict(L=DOWN, R=DOWN, mood="flat", look=-0.2, brow=1))
    return grade(crop(o.convert("RGB"), 560, lerp(1080, 1040, ease(t / dur)), lerp(0.95, 0.85, ease(t / dur)), t), 1.0)
def sT(t, dur):   # looks at you for a long time
    eyes = "blink" if 1.2 < t < 1.32 else "dot"
    return grade(close(DO, "gran", dict(L=("ik", (-35.0, 210.0), None), R=("ik", (35.0, 210.0), None), mood="flat", brow=1 if t < 1.5 else 0, look=0.0, eyes=eyes), t, 0.85, 1.02, dur, face_y=780, light=(255, 236, 205)), 1.0)
def sT2(t, dur):   # you, nervous, waiting
    return grade(close(DO, "kid", dict(L=DOWN, R=DOWN, mood="flat", brow=1, look=0.2, eyes="dot"), t, 0.9, 1.05, dur, face_y=780, light=(255, 236, 205)), 1.0)
def sV1(t, dur):  # 'I saved you a biscuit' - her hand holding it out to you
    o = close(DO, "gran", dict(L=DOWN, R=DOWN, mood="smile", look=0.0), t, 0.95, 1.0, dur, face_y=700, light=(255, 236, 205)); d = ImageDraw.Draw(o)
    y = lerp(1900, 1380, ease(t / 0.7)); r = 190
    d.ellipse([540 - 230, y + 60, 540 + 230, y + 330], fill=(236, 196, 160), outline=INK, width=8)
    d.ellipse([540 - r, y - r * 0.85, 540 + r, y + r * 0.85], fill=(214, 160, 82), outline=INK, width=9)
    for dx, dy in ((-70, -40), (50, -70), (10, 30), (90, 40), (-40, 70)): d.ellipse([540 + dx - 16, y + dy - 13, 540 + dx + 16, y + dy + 13], fill=(110, 66, 30))
    return grade(o, 1.0)
def sV2(t, dur):  # you: relief, happy tears
    o = close(DO, "kid", dict(L=DOWN, R=DOWN, mood="smile", brow=1, look=0.0, eyes="blink" if t > 0.6 else "dot"), t, 1.0, 1.12, dur, face_y=780, light=(255, 236, 205)); d = ImageDraw.Draw(o)
    for k, x in enumerate((455, 640)): ty = 590 + ((t * 260 + k * 80) % 260); d.ellipse([x - 16, ty, x + 16, ty + 40], fill=(130, 190, 255), outline=INK, width=3)
    return grade(o, 1.0)
def sU(t, dur):   # 'There you are.'
    a = ease(t / 0.5)
    return grade(close(DO, "gran", dict(L=("ik", (-35.0, 210.0), None), R=("ik", (35.0, 210.0), None), mood="smile", look=0.0, nod=6 * math.sin(a * 3)), t, 1.02, 0.92, dur, face_y=780, light=(255, 236, 205)), 1.0)
def sV(t, dur):   # 'I saved you a biscuit.'
    b = DO.copy(); place(b, "gran", dict(R=DOWN, L=("ik", (-lerp(120, 250, ease(t / 0.6)), 210.0), "biscuit"), mood="smile", look=-0.4), 660, 1600, 820, light=(255, 236, 205))
    place(b, "kid", dict(L=DOWN, R=DOWN, mood="smile", look=0.5, brow=1), 300, 1700, 700, light=(255, 236, 205))
    o = crop(b.convert("RGB"), 480, lerp(1180, 1120, ease(t / dur)), lerp(0.78, 0.7, ease(t / dur)), t); d = ImageDraw.Draw(o)
    return grade(o, 1.0)
random.seed(7); QS = [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(40)]
def planet(t, glow, zoom=1.0):
    o = Image.new("RGB", (OW, OH), (10, 14, 34)); d = ImageDraw.Draw(o); random.seed(1)
    for _ in range(140): x, y = random.randint(0, OW), random.randint(0, OH); d.ellipse([x, y, x + 3, y + 3], fill=(200, 210, 255))
    R = int(380 * zoom); cx, cy = 540, 860; d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(40, 110, 200), outline=INK, width=8)
    for (bx, by, br) in ((-0.35, -0.25, 0.32), (0.3, 0.1, 0.28), (-0.1, 0.45, 0.22), (0.45, -0.45, 0.15)):
        d.ellipse([cx + bx * R - br * R, cy + by * R - br * R * 0.8, cx + bx * R + br * R, cy + by * R + br * R * 0.8], fill=(80, 170, 90))
    for qx, qy in QS:
        if qx * qx + qy * qy < 0.8: qmark(d, cx + qx * R * 0.85, cy + qy * R * 0.85, 26 * zoom ** 0.5, 1)
    if glow > 0:
        gx, gy = cx - 0.12 * R, cy + 0.08 * R; gl = Image.new("RGB", o.size); ImageDraw.Draw(gl).ellipse([gx - 120 * glow, gy - 120 * glow, gx + 120 * glow, gy + 120 * glow], fill=(255, 200, 90))
        o = ImageChops.screen(o, gl.filter(ImageFilter.GaussianBlur(40))); ImageDraw.Draw(o).ellipse([gx - 22, gy - 22, gx + 22, gy + 22], fill=(255, 235, 160), outline=INK, width=4)
    return o
def sW(t, dur): return planet(t, ease((t - 0.8) / 0.8), lerp(1.0, 1.15, ease(t / dur)))
def hug(t, s0, s1, dur):
    b = DO.copy()
    place(b, "kid", dict(L=DOWN, R=DOWN, mood="smile", eyes="blink", look=0.4), 450, 1630, 700, light=(255, 236, 205))
    place(b, "gran", dict(L=DOWN, R=DOWN, mood="smile", eyes="blink", look=-0.3), 640, 1600, 820, light=(255, 236, 205))
    o = crop(b.convert("RGB"), 540, 1150, lerp(s0, s1, ease(t / dur)), t); d = ImageDraw.Draw(o); k = min(1, max(0, t / 0.4)); hx, hy, r = 470, 900 - 80 * k, 60 * k   # a little heart between you
    if r > 2: d.ellipse([hx - r, hy - r, hx, hy], fill=(235, 70, 90), outline=INK, width=5); d.ellipse([hx, hy - r, hx + r, hy], fill=(235, 70, 90), outline=INK, width=5); d.polygon([(hx - r + 4, hy - r * 0.35), (hx + r - 4, hy - r * 0.35), (hx, hy + r * 0.9)], fill=(235, 70, 90))
    return o
def sX(t, dur):
    if t < 0.45: k = t / 0.45; o = planet(t, 1.0, lerp(1.15, 6.0, ease(k))); return Image.blend(o, Image.new("RGB", o.size, (255, 230, 170)), max(0, (k - 0.6) / 0.4))
    return grade(hug(t - 0.45, 0.55, 0.68, dur - 0.45), 1.0)
def sY(t, dur):   # the one who forgets everything - tea and biscuits, notes everywhere, one new note
    b = gran_kitchen(t); place(b, "gran", dict(L=DOWN, R=("ik", (90.0, 170.0), "mug"), mood="smile", look=-0.4), 720, 1340, 600)
    place(b, "kid", dict(L=DOWN, R=("ik", (80.0, 150.0), "biscuit"), mood="smile", look=0.5), 420, 1380, 560)
    if t > 0.7: n, pos = sticky(ImageDraw.Draw(b), 640, 640, "MY GRANDCHILD", 34, 4, (255, 170, 190)); b.alpha_composite(n, pos)
    k = ease((t - 0.8) / (dur - 0.8)) if t > 0.8 else 0
    return grade(crop(b.convert("RGB"), lerp(580, 640, k), lerp(1000, 700, k), lerp(0.62, 0.3, k), t), 1.0)
def sZ(t, dur):
    o = ImageEnhance.Brightness(hug(1.0, lerp(0.75, 0.6, ease(t / dur)), lerp(0.75, 0.6, ease(t / dur)), 1).filter(ImageFilter.GaussianBlur(8))).enhance(0.55); o = grade(o, 1.0); d = ImageDraw.Draw(o)
    d.text((540, 640), "WHO WOULD STILL", font=F(90), fill="white", anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0)); d.text((540, 760), "REMEMBER YOU?", font=F(100), fill=YELLOW, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    if T_Z2 <= t + T_Z: k = t + T_Z - T_Z2; bob = 10 * math.sin(k * 5); sc_ = 1 + 0.25 * max(0, 1 - k / 0.2); d.rounded_rectangle([540 - 420 * sc_, 900 + bob, 540 + 420 * sc_, 1060 + bob], radius=80, fill=YELLOW, outline=(0, 0, 0), width=7); d.text((540, 980 + bob), "COMMENT THEIR NAME", font=F(int(64 * sc_)), fill=(0, 0, 0), anchor="mm")
    return o
T_Z, T_Z2 = at(124), at(129)
SHOTS = [(0, None), (11, sB), (17, sC), (19, sD), (22, sE), (27, sF), (34, sH), (40, sI), (44, sJ), (47, sK), (50, sL), (54, sM), (63, sN), (73, sO), (75, sP), (80, sQ),
         (83, sR), (86, sS), (90, sT), (97, sU), (102, sV1), (107, sW), (112, sX), (118, sY), (124, sZ)]
STARTS = [0.0 if i == 0 else at(i) for i, _ in SHOTS]
GROUPS = []; _g = []
for _k, _w in enumerate(W):
    _g.append(_k)
    if len(_g) == 3 or _w[0][-1] in ".,?!\"" or _w[0].endswith("..."): GROUPS.append(_g); _g = []
if _g: GROUPS.append(_g)
GOF = {k: g for g in GROUPS for k in g}
KEY = {"wake", "tomorrow", "nobody", "earth", "exist", "mom", "screams", "who", "out", "house", "brother", "through", "phone", "gone", "mate", "sorry", "photos", "them", "smiling", "never",
       "space", "walk", "left", "grandma's", "forgets", "everyone", "kids", "name", "door", "long", "there", "biscuit", "eight", "billion", "only", "remembers", "everything"}
CAP_TOP = {sB, sD, sF, sN, sX, sV2}
CAP_LOW = {sK, sL, sM, sQ}
def caption(o, T, fn=None):
    if T >= T_Z or T > W[-1][2] + 0.3 or fn is hookC: return
    i = max([k for k, w in enumerate(W) if w[1] <= T + 0.02] or [0]); g = GOF[i]
    if T > W[g[-1]][2] + 0.1 and (i + 1 >= len(W) or T < W[i + 1][1]): return
    d = ImageDraw.Draw(o); f = F(88); txt = [W[k][0].upper().strip('".,?!').replace("...", "") for k in g]
    while sum(d.textlength(x + " ", font=f) for x in txt) > 960 and f.size > 50: f = F(f.size - 4)
    ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w_, wd in zip(txt, ws):
        d.text((x, 400 if fn is hookC else 300 if fn in CAP_TOP else 1640 if fn in CAP_LOW else 1230), w_, font=f, fill=YELLOW if w_.lower() in KEY else (255, 255, 255), anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def frame(T):
    if T < D.T1: o = hookC(T, D.T1).convert("RGB"); return o
    if T < STARTS[1]: return D.frame(T)
    i = max(k for k, s0 in enumerate(STARTS) if s0 <= T); s0 = STARTS[i]; s1 = STARTS[i + 1] if i + 1 < len(STARTS) else END; fn = SHOTS[i][1]
    o = fn(T - s0, s1 - s0).convert("RGB")
    if T - s0 < 0.07: o = Image.blend(o, Image.new("RGB", o.size, (255, 255, 255)), 0.3)
    caption(o, T, fn); return o
if __name__ == "__main__":
    if sys.argv[1] == "board":
        tiles = []
        for i, s0 in enumerate(STARTS):
            s1 = STARTS[i + 1] if i + 1 < len(STARTS) else END
            for fr_ in (0.25, 0.8): T = s0 + (s1 - s0) * fr_; tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((4, 300), f"{T:.1f}", fill=(255, 255, 0)); tiles.append(tl)
        cols = 13; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (180 * cols, 322 * rows), (20, 20, 20))
        for k, tl in enumerate(tiles): sh.paste(tl, (180 * (k % cols), 322 * (k // cols)))
        sh.save(sys.argv[2]); print("ok", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for k in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok", out)
