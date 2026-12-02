"""What if the sun never set? Full video in the calm documentary style (warm, clean, detailed)."""
import numpy as np, math, subprocess, sys, json, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import sun_demo as sd
from sun_demo import W, H, FPS, grad, noise, img, glow, BOLD, SEMI
K = 2
WORDS = json.load(open("/home/claude/sun/words.json"))
def P(x): return int(x * K)
# ---------------------------------------------------------------- characters (front view, proper bodies, simple faces)
SKIN = [(120, 80, 60), (230, 185, 150), (190, 140, 100), (90, 60, 45)]
TX = [0, 0, K]
def person(d, cx, fy, s, top=(30, 110, 120), leg=(38, 48, 78), skin=SKIN[0], hair=(34, 24, 22), pose="stand", face="calm", old=False, kid=False, back=False, phase=0):
    """cx, fy in design units (feet), s = scale (1 = 470px tall adult)."""
    S = TX[2] * s; X = lambda v: (cx - TX[0]) * TX[2] + v * S; Y = lambda v: (fy - TX[1]) * TX[2] + v * S
    hh = 0.8 if kid else 1.0
    legL = 230 * (0.75 if kid else 1)
    # legs
    sw = 0 if pose != "walk" else 22 * math.sin(phase)
    for sg in (-1, 1):
        fx = 22 * sg + (sw * sg)
        d.line([(X(18 * sg), Y(-legL - 10)), (X(fx), Y(-20))], fill=leg, width=int(36 * S), joint="curve")
        d.rounded_rectangle([X(fx - 26), Y(-30), X(fx + 26), Y(4)], radius=12 * S, fill=(235, 232, 225))
    # torso
    tt = -legL - 230 * hh
    d.rounded_rectangle([X(-82 * hh), Y(tt), X(82 * hh), Y(-legL + 20)], radius=48 * S, fill=top)
    dark = tuple(max(0, c - 22) for c in top)
    d.rounded_rectangle([X(-84 * hh), Y(-legL - 20), X(84 * hh), Y(-legL + 22)], radius=16 * S, fill=dark)
    if not back: d.rounded_rectangle([X(-46), Y(tt + 120 * hh), X(46), Y(tt + 175 * hh)], radius=12 * S, fill=dark)   # pocket
    # arms: shoulder -> elbow (always below the shoulder) -> hand
    shy = tt + 40 * hh
    for sg in (-1, 1):
        sx = 78 * hh * sg
        if pose == "wave" and sg == 1: el, ha = (sx + 60, shy + 70), (sx + 70 + 35 * math.sin(phase * 5), shy - 90)
        elif pose == "hold" : el, ha = (sx + 14 * sg, shy + 130), (24 * sg, shy + 110)
        elif pose == "head" : el, ha = (sx + 70 * sg, shy + 40), (52 * sg, tt - 120 * hh)
        elif pose == "walk": a = 0.35 * math.sin(phase + (0 if sg > 0 else math.pi)); el, ha = (sx + 14 * sg + 30 * a, shy + 120), (sx + 18 * sg + 70 * a, shy + 230 * hh)
        else: el, ha = (sx + 16 * sg, shy + 120 * hh), (sx + 22 * sg, shy + 230 * hh)
        d.line([(X(sx), Y(shy)), (X(el[0]), Y(el[1])), (X(ha[0]), Y(ha[1]))], fill=top, width=int(40 * S * hh), joint="curve")
        d.ellipse([X(ha[0] - 20), Y(ha[1] - 21), X(ha[0] + 20), Y(ha[1] + 21)], fill=skin)
    # neck + head
    hy = tt - 95 * hh; hr = 72 * hh
    d.rectangle([X(-20), Y(tt - 40), X(20), Y(tt + 8)], fill=tuple(max(0, c - 15) for c in skin))
    for sg in (-1, 1): d.ellipse([X(sg * hr - 14), Y(hy - 12), X(sg * hr + 14), Y(hy + 20)], fill=skin)
    d.ellipse([X(-hr), Y(hy - hr * 1.08), X(hr), Y(hy + hr * 1.02)], fill=skin)
    if back:
        d.ellipse([X(-hr - 6), Y(hy - hr * 1.2), X(hr + 6), Y(hy + hr * 0.8)], fill=hair)
    else:
        if old: hair = (215, 215, 210)
        d.chord([X(-hr - 6), Y(hy - hr * 1.22), X(hr + 6), Y(hy + hr * 0.5)], 180, 360, fill=hair)
        if kid: # pigtail buns for the granddaughter
            for sg in (-1, 1): d.ellipse([X(sg * (hr + 6) - 26), Y(hy - 70), X(sg * (hr + 6) + 26), Y(hy - 18)], fill=hair)
        ey = hy + 6; ink = (30, 24, 24)
        for sg in (-1, 1):
            ex = 28 * sg
            if face == "blink":
                d.line([(X(ex - 12), Y(ey + 2)), (X(ex + 12), Y(ey + 2))], fill=ink, width=int(5 * S))
            elif face == "tired":
                d.ellipse([X(ex - 13), Y(ey - 11), X(ex + 13), Y(ey + 13)], fill=(250, 248, 242)); d.ellipse([X(ex - 7), Y(ey - 2), X(ex + 7), Y(ey + 12)], fill=ink)
                d.arc([X(ex - 16), Y(ey + 8), X(ex + 16), Y(ey + 26)], 20, 160, fill=tuple(max(0, c - 45) for c in skin), width=int(4 * S))
                d.line([(X(ex - 16), Y(ey - 18)), (X(ex + 16), Y(ey - 22 + 6 * sg))], fill=ink, width=int(5 * S))
            elif face == "smile" or face == "happy":
                d.arc([X(ex - 13), Y(ey - 8), X(ex + 13), Y(ey + 14)], 200, 340, fill=ink, width=int(6 * S))
            else:
                d.ellipse([X(ex - 8), Y(ey - 10), X(ex + 8), Y(ey + 10)], fill=ink); d.ellipse([X(ex - 2), Y(ey - 6), X(ex + 3), Y(ey - 1)], fill=(255, 255, 255))
            if face not in ("tired",): d.line([(X(ex - 14), Y(ey - 24)), (X(ex + 14), Y(ey - 26))], fill=tuple(max(0, c - 10) for c in hair) if not old else (180, 180, 175), width=int(5 * S))
        my = hy + 42
        if face in ("smile", "happy"): d.chord([X(-24), Y(my - 18), X(24), Y(my + 16)], 0, 180, fill=(120, 40, 40)) if face == "happy" else d.arc([X(-22), Y(my - 16), X(22), Y(my + 10)], 20, 160, fill=ink, width=int(5 * S))
        elif face == "tired": d.line([(X(-14), Y(my)), (X(14), Y(my + 2))], fill=ink, width=int(5 * S))
        else: d.arc([X(-14), Y(my - 8), X(14), Y(my + 6)], 30, 150, fill=ink, width=int(5 * S))
        if old:   # glasses + wrinkles
            for sg in (-1, 1): d.ellipse([X(28 * sg - 20), Y(ey - 18), X(28 * sg + 20), Y(ey + 20)], outline=(60, 50, 40), width=int(4 * S))
            d.line([(X(-8), Y(ey)), (X(8), Y(ey))], fill=(60, 50, 40), width=int(4 * S))
def shadow_at(im, cx, fy, s, a=110):
    Q = lambda x, y: ((x - TX[0]) * TX[2], (y - TX[1]) * TX[2])
    d = ImageDraw.Draw(im, "RGBA"); x0, y0 = Q(cx - 110 * s, fy - 18 * s); x1, y1 = Q(cx + 110 * s, fy + 18 * s); d.ellipse([x0, y0, x1, y1], fill=(30, 15, 20, a))
def F(sz, b=True): return ImageFont.truetype(BOLD if b else SEMI, int(sz * K))
# ---------------------------------------------------------------- sets (each built once at 2x)
def street(with_sam=True):
    im = sd.build_street(); sd.glow(im, sd.SUNX * K, sd.SUNY * K, 200 * K, (255, 240, 200), 75)
    if with_sam: sd.sam(im, 0.0)
    return im
def bedroom(clock="3:00", face="calm", sitting=True):
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (238, 214, 190)), (1, (214, 182, 160))]) + noise(w, h, 4, 3)); d = ImageDraw.Draw(im)
    fy = 1500; d.rectangle([0, P(fy), w, h], fill=(150, 110, 85))
    for i in range(0, W, 140): d.line([(P(i), P(fy)), (P(i - 200), h)], fill=(130, 94, 72), width=P(3))
    # big window with blazing daylight
    wx0, wy0, wx1, wy1 = 560, 300, 1000, 980
    sky = img(grad(P(wx1 - wx0), P(wy1 - wy0), [(0, (120, 170, 230)), (1, (255, 225, 170))])); im.paste(sky, (P(wx0), P(wy0)))
    d = ImageDraw.Draw(im); d.ellipse([P(830), P(420), P(930), P(520)], fill=(255, 250, 225)); glow(im, P(880), P(470), P(200), (255, 240, 190), 200)
    d = ImageDraw.Draw(im)
    for x0, y0, x1, y1 in ((wx0 - 22, wy0 - 22, wx1 + 22, wy0), (wx0 - 22, wy1, wx1 + 22, wy1 + 30), (wx0 - 22, wy0, wx0, wy1), (wx1, wy0, wx1 + 22, wy1), ((wx0 + wx1) // 2 - 7, wy0, (wx0 + wx1) // 2 + 7, wy1)):
        d.rectangle([P(x0), P(y0), P(x1), P(y1)], fill=(245, 240, 232))
    for cx0, cx1 in ((wx0 - 90, wx0 + 20), (wx1 - 20, wx1 + 80)):   # curtains pulled open
        d.rounded_rectangle([P(cx0), P(wy0 - 40), P(cx1), P(wy1 + 120)], radius=P(20), fill=(70, 100, 140))
    # sunbeam across the room
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(P(wx0), P(wy0)), (P(wx1), P(wy0)), (P(700), P(1900)), (P(-200), P(1700))], fill=(255, 240, 200, 70)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(P(30))))
    d = ImageDraw.Draw(im)
    # bed with Sam sitting up
    d.rounded_rectangle([P(30), P(1180), P(130), P(1560)], radius=P(14), fill=(110, 75, 55))   # headboard
    d.rounded_rectangle([P(150), P(1000), P(330), P(1110)], radius=P(30), fill=(255, 252, 245))   # pillow behind him
    if sitting: person(d, 380, 1400, 0.95, top=(30, 110, 120), face=face)
    d.rounded_rectangle([P(60), P(1150), P(760), P(1560)], radius=P(30), fill=(250, 246, 238))   # duvet pulled up over his legs
    d.rounded_rectangle([P(60), P(1230), P(760), P(1600)], radius=P(30), fill=(90, 130, 170))
    # bedside table + clock
    d.rectangle([P(800), P(1280), P(1040), P(1600)], fill=(130, 92, 66)); d.rectangle([P(810), P(1300), P(1030), P(1310)], fill=(110, 76, 54))
    d.rounded_rectangle([P(830), P(1170), P(1010), P(1280)], radius=P(16), fill=(40, 40, 46))
    d.text((P(920), P(1226)), clock, font=ImageFont.truetype(BOLD, P(58)), fill=(255, 90, 70), anchor="mm"); d.text((P(992), P(1258)), "AM", font=F(18), fill=(255, 90, 70), anchor="mm")
    return im
def phone_pov():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (240, 214, 186)), (1, (200, 160, 130))]) + noise(w, h, 4, 3)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([P(80), P(1300), P(1000), P(1920)], radius=P(60), fill=(250, 246, 238))   # duvet in front
    # hands holding the phone
    px0, py0, px1, py1 = 300, 520, 780, 1480
    for sg, hx in ((-1, px0), (1, px1)):
        d.rounded_rectangle([P(hx - 70), P(1100), P(hx + 70), P(1700)], radius=P(60), fill=(30, 110, 120))   # sleeves
        d.ellipse([P(hx - 80), P(1020), P(hx + 80), P(1240)], fill=SKIN[0])
    d.rounded_rectangle([P(px0), P(py0), P(px1), P(py1)], radius=P(50), fill=(25, 25, 30)); d.rounded_rectangle([P(px0 + 16), P(py0 + 16), P(px1 - 16), P(py1 - 16)], radius=P(38), fill=(245, 244, 240))
    d.rectangle([P(px0 + 16), P(py0 + 80), P(px1 - 16), P(py0 + 150)], fill=(200, 40, 40)); d.text((P(540), P(py0 + 115)), "BREAKING NEWS", font=F(34), fill=(255, 255, 255), anchor="mm")
    d.text((P(540), P(py0 + 230)), "THE SUN", font=F(56), fill=(30, 30, 40), anchor="mm"); d.text((P(540), P(py0 + 300)), "HASN'T SET", font=F(56), fill=(200, 40, 40), anchor="mm")
    # tiny world map with sun icons everywhere
    my = py0 + 420; d.rounded_rectangle([P(px0 + 50), P(my), P(px1 - 50), P(my + 360)], radius=P(20), fill=(150, 200, 235))
    for bx, by, bw, bh in ((390, 560 + 0, 120, 90), (430, 680, 70, 110), (560, 540, 110, 80), (590, 640, 80, 120), (690, 590, 90, 70), (720, 760, 60, 40)):
        d.ellipse([P(bx), P(by + my - 520), P(bx + bw), P(by + bh + my - 520)], fill=(120, 175, 110))
    for i, (sx, sy) in enumerate(((420, my + 70), (560, my + 60), (700, my + 90), (470, my + 220), (630, my + 200), (730, my + 280))):
        d.ellipse([P(sx - 16), P(sy - 16), P(sx + 16), P(sy + 16)], fill=(255, 200, 60))
    for j in range(3): d.rounded_rectangle([P(px0 + 50), P(my + 400 + j * 50), P(px1 - 50 - j * 80), P(my + 425 + j * 50)], radius=P(10), fill=(215, 215, 220))
    glow(im, P(540), P(1000), P(500), (255, 255, 255), 25)
    return im
def party():
    im = street(False); d = ImageDraw.Draw(im)
    # big clock sign on a building showing midnight
    d.rounded_rectangle([P(70), P(560), P(260), P(660)], radius=P(14), fill=(40, 36, 44)); d.text((P(165), P(610)), "12:04", font=F(52), fill=(255, 210, 120), anchor="mm")
    # barbecue + table
    d.rectangle([P(700), P(1330), P(900), P(1360)], fill=(50, 50, 55)); d.rectangle([P(715), P(1360), P(730), P(1500)], fill=(50, 50, 55)); d.rectangle([P(870), P(1360), P(885), P(1500)], fill=(50, 50, 55))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i in range(5): dl.ellipse([P(730 + i * 30), P(1180 - i * 30), P(800 + i * 30), P(1250 - i * 30)], fill=(230, 225, 220, 70))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(P(12)))); d = ImageDraw.Draw(im)
    for i in range(4): d.rounded_rectangle([P(720 + i * 42), P(1318), P(752 + i * 42), P(1334)], radius=P(6), fill=(150, 70, 50))
    # string lights
    for i in range(14):
        x = 60 + i * 72; y = 900 + 50 * math.sin(i / 13 * math.pi); glow(im, P(x), P(y), P(18), (255, 220, 140), 160); ImageDraw.Draw(im).ellipse([P(x - 7), P(y - 7), P(x + 7), P(y + 7)], fill=(255, 240, 190))
    d = ImageDraw.Draw(im)
    for (cx, fy, s, top, skin, pose, kid) in ((250, 1600, 0.9, (200, 70, 70), SKIN[1], "wave", False), (480, 1580, 0.62, (240, 190, 60), SKIN[2], "walk", True),
                                              (640, 1560, 0.6, (90, 160, 90), SKIN[3], "wave", True), (800, 1640, 0.95, (30, 110, 120), SKIN[0], "stand", False), (980, 1620, 0.9, (120, 90, 170), SKIN[1], "hold", False)):
        shadow_at(im, cx, fy, s); d = ImageDraw.Draw(im); person(d, cx, fy, s, top=top, skin=skin, pose=pose, face="happy", kid=kid, phase=1.0)
    return im
def awake(clock="4:12"):
    im = bedroom(clock, face="tired")
    return im
def melatonin():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (60, 50, 80)), (1, (30, 26, 44))]) + noise(w, h, 4, 3)); d = ImageDraw.Draw(im)
    # big tired close-up of Sam
    person(d, 540, 2700, 3.2, face="tired")
    # bright window light hitting his face
    glow(im, P(980), P(500), P(420), (255, 230, 170), 120)
    return im
def shop():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (250, 215, 170)), (1, (230, 180, 140))]) + noise(w, h, 4, 3)); d = ImageDraw.Draw(im)
    d.rectangle([P(60), P(360), P(1020), P(1500)], fill=(70, 60, 70)); d.rectangle([P(60), P(360), P(1020), P(500)], fill=(170, 60, 55))
    d.text((P(540), P(430)), "HOME STORE", font=F(66), fill=(255, 245, 230), anchor="mm")
    d.rectangle([P(110), P(560), P(970), P(1440)], fill=(230, 235, 240)); d = ImageDraw.Draw(im)
    for i in range(4):   # empty shelves
        y = 760 + i * 190; d.rectangle([P(140), P(y), P(940), P(y + 18)], fill=(160, 150, 140))
        if i == 3:
            d.rounded_rectangle([P(170), P(y - 120), P(260), P(y)], radius=P(8), fill=(40, 50, 80))
    d.rounded_rectangle([P(240), P(880), P(840), P(1120)], radius=P(20), fill=(255, 255, 255)); d.rounded_rectangle([P(250), P(890), P(830), P(1110)], radius=P(16), outline=(200, 40, 40), width=P(10))
    d.text((P(540), P(960)), "BLACKOUT CURTAINS", font=F(40), fill=(40, 40, 50), anchor="mm"); d.text((P(540), P(1045)), "SOLD OUT", font=F(84), fill=(200, 40, 40), anchor="mm")
    d.rectangle([P(0), P(1500), w, h], fill=(170, 150, 140))
    for (cx, s, top, sk) in ((180, 1.0, (120, 90, 170), SKIN[1]), (900, 1.0, (30, 110, 120), SKIN[0])):
        shadow_at(im, cx, 1820, s); person(ImageDraw.Draw(im), cx, 1820, s, top=top, skin=sk, pose="head", face="tired", back=False)
    return im
def heat():
    im = sd.build_street(); d = ImageDraw.Draw(im)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([0, 0, im.size[0], im.size[1]], fill=(255, 120, 40, 50)); im.alpha_composite(lay)
    # giant thermometer on the right building
    d = ImageDraw.Draw(im); tx = 880
    d.rounded_rectangle([P(tx - 50), P(380), P(tx + 50), P(1120)], radius=P(50), fill=(250, 250, 250)); d.ellipse([P(tx - 85), P(1060), P(tx + 85), P(1230)], fill=(220, 50, 40))
    d.rounded_rectangle([P(tx - 22), P(520), P(tx + 22), P(1100)], radius=P(22), fill=(220, 50, 40))
    for i in range(7): d.line([(P(tx + 30), P(420 + i * 100)), (P(tx + 50), P(420 + i * 100))], fill=(120, 120, 120), width=P(4))
    # a sweaty Sam shielding his eyes
    shadow_at(im, 400, 1640, 1.1); person(ImageDraw.Draw(im), 400, 1640, 1.1, pose="head", face="tired")
    return im
def riverbed():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (250, 200, 140)), (0.4, (255, 225, 170)), (0.42, (200, 150, 100)), (1, (170, 120, 80))]) + noise(w, h, 6, 2)); d = ImageDraw.Draw(im)
    d.ellipse([P(440), P(300), P(640), P(500)], fill=(255, 250, 225)); glow(im, P(540), P(400), P(300), (255, 230, 170), 150); d = ImageDraw.Draw(im)
    # cracked mud
    rr = np.random.default_rng(4)
    for i in range(140):
        x = rr.uniform(0, W); y = rr.uniform(830, 1920); L = rr.uniform(40, 140); a = rr.uniform(0, math.pi)
        d.line([(P(x), P(y)), (P(x + math.cos(a) * L), P(y + math.sin(a) * L * 0.5))], fill=(120, 80, 50), width=P(3))
    # thin shrinking stream down the middle
    d.polygon([(P(520), P(830)), (P(560), P(830)), (P(700), P(1920)), (P(380), P(1920))], fill=(90, 140, 170)); d.polygon([(P(530), P(830)), (P(550), P(830)), (P(600), P(1920)), (P(480), P(1920))], fill=(130, 180, 210))
    # old water line on the banks + a stranded boat
    d.line([(0, P(1000)), (w, P(980))], fill=(150, 110, 80), width=P(6))
    d.polygon([(P(130), P(1300)), (P(380), P(1300)), (P(340), P(1370)), (P(170), P(1370))], fill=(160, 70, 50)); d.rectangle([P(250), P(1150), P(258), P(1300)], fill=(90, 60, 40))
    return im
def crops():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (250, 190, 120)), (0.4, (255, 225, 170)), (0.43, (120, 140, 70)), (1, (70, 95, 45))]) + noise(w, h, 5, 2)); d = ImageDraw.Draw(im)
    d.ellipse([P(700), P(250), P(860), P(410)], fill=(255, 250, 225)); glow(im, P(780), P(330), P(280), (255, 230, 170), 150); d = ImageDraw.Draw(im)
    for r in range(9):   # rows of leafy plants with no fruit, in perspective
        y = 860 + (r / 8) ** 1.6 * 1000; sc = 0.3 + 1.3 * (r / 8) ** 1.6
        for c in range(-4, 16):
            x = c * 90 * sc + (540 - 540 * sc) + (r % 2) * 40 * sc
            d.line([(P(x), P(y)), (P(x), P(y - 120 * sc))], fill=(60, 90, 40), width=max(1, P(5 * sc)))
            for k2 in range(4):
                ly = y - 30 * sc - k2 * 26 * sc; sg = 1 if k2 % 2 else -1
                d.ellipse([P(x + (0 if sg > 0 else -46) * sc), P(ly - 13 * sc), P(x + (46 if sg > 0 else 0) * sc), P(ly + 13 * sc)], fill=(90 + 10 * k2, 150, 60))
    # farmer looking at an empty plant
    shadow_at(im, 300, 1800, 1.15); person(ImageDraw.Draw(im), 300, 1800, 1.15, top=(160, 110, 70), skin=SKIN[2], pose="hold", face="calm")
    return im
def lab():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (210, 220, 230)), (1, (170, 180, 195))]) + noise(w, h, 3, 3)); d = ImageDraw.Draw(im)
    d.rectangle([0, P(1450), w, h], fill=(120, 130, 145))
    d.rounded_rectangle([P(140), P(380), P(940), P(980)], radius=P(20), fill=(25, 30, 45)); d.rounded_rectangle([P(160), P(400), P(920), P(960)], radius=P(12), fill=(15, 20, 40))
    # earth on screen with day/night line
    ex, ey, er = 540, 680, 220
    d.ellipse([P(ex - er), P(ey - er), P(ex + er), P(ey + er)], fill=(60, 110, 180)); d.pieslice([P(ex - er), P(ey - er), P(ex + er), P(ey + er)], 90, 270, fill=(20, 30, 70))
    for bx, by in ((-80, -60), (40, 20), (-20, 100), (90, -110)): d.ellipse([P(ex + bx - 40), P(ey + by - 30), P(ex + bx + 40), P(ey + by + 30)], fill=(110, 160, 100) if bx > 0 else (60, 80, 110))
    d.text((P(540), P(440)), "EARTH ROTATION: 0", font=F(34), fill=(255, 90, 80), anchor="mm")
    d.rectangle([P(100), P(1250), P(980), P(1290)], fill=(230, 232, 236)); d.rectangle([P(140), P(1290), P(170), P(1450)], fill=(200, 200, 205)); d.rectangle([P(910), P(1290), P(940), P(1450)], fill=(200, 200, 205))
    for cx, sk, pose in ((270, SKIN[1], "head"), (810, SKIN[3], "hold")):
        person(ImageDraw.Draw(im), cx, 1560, 1.0, top=(245, 245, 245), leg=(60, 60, 70), skin=sk, pose=pose, face="calm")
    return im
def globe():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (8, 10, 25)), (1, (15, 18, 40))])); d = ImageDraw.Draw(im)
    rr = np.random.default_rng(2)
    for i in range(250): x, y = rr.uniform(0, w), rr.uniform(0, h); r = rr.uniform(1, 3) * K; d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 230, 255))
    ex, ey, er = 540, 980, 400
    glow(im, P(1300), P(980), P(500), (255, 220, 150), 200); d = ImageDraw.Draw(im)
    d.ellipse([P(ex - er), P(ey - er), P(ex + er), P(ey + er)], fill=(225, 235, 245))   # frozen night side
    for bx, by, bw, bh in ((-260, -120, 120, 90), (-190, 80, 90, 120), (-300, 200, 60, 50)): d.ellipse([P(ex + bx), P(ey + by), P(ex + bx + bw), P(ey + by + bh)], fill=(190, 205, 225))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.pieslice([P(ex - er), P(ey - er), P(ex + er), P(ey + er)], -90, 90, fill=(190, 130, 70, 255))   # scorched day side
    for bx, by, bw, bh in ((80, -200, 160, 110), (140, 20, 120, 160), (60, 220, 100, 70)): dl.ellipse([P(ex + bx), P(ey + by), P(ex + bx + bw), P(ey + by + bh)], fill=(160, 90, 50, 255))
    im.alpha_composite(lay); d = ImageDraw.Draw(im)
    shade = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(shade).pieslice([P(ex - er), P(ey - er), P(ex + er), P(ey + er)], 90, 270, fill=(10, 20, 60, 120)); im.alpha_composite(shade)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).rectangle([P(ex - 18), P(ey - er), P(ex + 18), P(ey + er)], fill=(255, 210, 140, 180))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([P(ex - er), P(ey - er), P(ex + er), P(ey + er)], fill=255)
    gl.putalpha(Image.fromarray(np.minimum(np.array(gl)[..., 3], np.array(m)))); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(P(10))))
    d = ImageDraw.Draw(im)
    d.text((P(300), P(500)), "FROZEN", font=F(56), fill=(200, 225, 255), anchor="mm"); d.text((P(790), P(500)), "BURNING", font=F(56), fill=(255, 170, 90), anchor="mm")
    return im
def migration():
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (40, 50, 100)), (0.35, (200, 110, 90)), (0.52, (255, 190, 120)), (0.53, (130, 90, 80)), (1, (60, 45, 50))]) + noise(w, h, 4, 2))
    d = ImageDraw.Draw(im); d.chord([P(400), P(900), P(680), P(1180)], 180, 360, fill=(255, 235, 190)); glow(im, P(540), P(1015), P(340), (255, 200, 130), 180)
    d = ImageDraw.Draw(im)
    rr = np.random.default_rng(9)
    for i in reversed(range(34)):   # long line of walkers shrinking toward the horizon (far ones drawn first)
        t = i / 33; y = 1880 - t ** 0.6 * 820; s = 0.75 * (1 - t) ** 1.5 + 0.05; x = 540 + ((-1) ** i * (140 + rr.uniform(0, 260))) * (1 - t) ** 1.3
        person(d, x, y, s, top=tuple(int(v) for v in rr.choice([(30, 110, 120), (200, 70, 70), (240, 190, 60), (120, 90, 170), (160, 110, 70)])), skin=SKIN[i % 4], pose="walk", back=True, phase=i)
    return im
def porch(close=False):
    w, h = W * K, H * K
    im = img(grad(w, h, [(0, (80, 70, 120)), (0.45, (230, 140, 100)), (0.6, (255, 200, 140)), (0.61, (120, 90, 80)), (1, (80, 60, 55))]) + noise(w, h, 4, 2)); d = ImageDraw.Draw(im)
    d.chord([P(620), P(1060), P(860), P(1300)], 180, 360, fill=(255, 235, 190)); glow(im, P(740), P(1170), P(300), (255, 200, 130), 160); d = ImageDraw.Draw(im)
    if close:
        person(d, 540, 3150, 3.0, top=(30, 110, 120), face="smile", old=True); return im
    d.rectangle([0, P(1500), w, h], fill=(110, 80, 60))
    for i in range(0, W, 60): d.line([(P(i), P(1500)), (P(i), h)], fill=(95, 68, 50), width=P(3))
    # rocking chair + old Sam
    d.rounded_rectangle([P(180), P(1020), P(460), P(1500)], radius=P(40), fill=(110, 76, 50))   # armchair back behind him
    person(d, 320, 1640, 1.0, top=(30, 110, 120), face="smile", old=True)
    # granddaughter looking up at him
    person(d, 720, 1700, 0.68, top=(240, 190, 60), skin=SKIN[0], face="calm", kid=True, pose="stand")
    return im
def ending():
    im = sd.build_street(); return im
# ---------------------------------------------------------------- shot list keyed to words
def at(phrase, n=0):
    ws = [x[0].lower().strip(".,?!") for x in WORDS]; p = phrase.lower().split(); hits = [i for i in range(len(ws)) if ws[i:i + len(p)] == p]
    return WORDS[hits[n]][1] - 0.12
SHOTS = [  # (start, builder, camera move, centre x, centre y, zoom from, zoom to, label)
    (0.0, lambda: street(True), "push", 540, 1050, 1.0, 1.07, "title"),
    (at("forever"), lambda: street(False), "sun", 540, 650, 1.6, 1.72, "FOREVER"),
    (at("imagine"), lambda: bedroom("3:00"), "push", 600, 1150, 1.0, 1.1, None),
    (at("you check"), phone_pov, "pull", 540, 1000, 1.12, 1.0, None),
    (at("at first"), party, "pan_r", 480, 1180, 1.12, 1.12, None),
    (at("but by"), lambda: awake("4:12"), "push", 520, 1250, 1.05, 1.2, None),
    (at("your body"), melatonin, "push", 540, 900, 1.0, 1.06, "NO DARK = NO MELATONIN"),
    (at("blackout"), shop, "pull", 540, 1050, 1.12, 1.0, None),
    (at("then the heat"), heat, "push", 600, 1100, 1.0, 1.1, None),
    (at("roads go"), riverbed, "tilt_down", 540, 900, 1.15, 1.15, None),
    (at("the crops"), crops, "pan_l", 600, 1250, 1.12, 1.12, None),
    (at("then scientists"), lab, "push", 540, 900, 1.0, 1.12, None),
    (at("for the sun"), globe, "push", 540, 980, 1.0, 1.15, None),
    (at("so people"), migration, "push", 540, 1200, 1.0, 1.1, "THE TWILIGHT STRIP"),
    (at("sam grows"), lambda: porch(False), "push", 480, 1250, 1.05, 1.15, None),
    (at("sam just"), lambda: porch(True), "push", 540, 1000, 1.0, 1.06, None),
    (at("would you"), ending, "sun", 540, 650, 1.5, 1.65, "ONE MORE NIGHT?"),
]
END = WORDS[-1][2] + 1.2
CACHE = {}
def base(i):
    if i not in CACHE:
        CACHE.clear(); CACHE[i] = SHOTS[i][1]()
    return CACHE[i]
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    u = min(1, (T - st[0]) / max(0.1, nxt - st[0])); e = u * u * (3 - 2 * u) * 0.6 + u * 0.4
    im = base(i); z = st[5] + (st[6] - st[5]) * e; cx, cy = st[3], st[4]
    if st[2] == "pan_r": cx += -60 + 120 * e
    if st[2] == "pan_l": cx += 60 - 120 * e
    if st[2] == "tilt_down": cy += -80 + 160 * e
    if st[2] == "sun": cy = sd.SUNY - 150 / z
    cw, ch = W / z, H / z; cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
    o = im.resize((W, H), Image.BILINEAR, box=(P(cx - cw / 2), P(cy - ch / 2), P(cx + cw / 2), P(cy + ch / 2)))
    t = T - st[0]
    if st[2] == "sun":   # rotating rays
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rx, ry = 540, int((sd.SUNY - cy) * z + 960)
        for k in range(16):
            a = k / 16 * 2 * math.pi + t * 0.12; d.polygon([(rx, ry), (rx + math.cos(a - 0.05) * 1500, ry + math.sin(a - 0.05) * 1500), (rx + math.cos(a + 0.05) * 1500, ry + math.sin(a + 0.05) * 1500)], fill=(255, 240, 200, 38))
        o.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    if st[7] == "title": sd.title(o, T, SHOTS[1][0])
    elif st[7]:
        a = max(0, min(1, (t - 0.15) / 0.4)); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        big = st[7] in ("FOREVER", "ONE MORE NIGHT?"); f = ImageFont.truetype(BOLD, 150 if st[7] == "FOREVER" else (100 if big else 58)); y = 560 if big else 300
        if not big:
            tw = d.textlength(st[7], font=f); d.rounded_rectangle([540 - tw / 2 - 36, y - 56, 540 + tw / 2 + 36, y + 56], radius=28, fill=(20, 22, 40, int(200 * a)))
        d.text((544, y + 6), st[7], font=f, fill=(90, 40, 20, int(130 * a)), anchor="mm"); d.text((540, y), st[7], font=f, fill=(255, 248, 232, int(255 * a)), anchor="mm")
        o.alpha_composite(lay)
    subtitle(o, T)
    if t < 0.2 and i > 0: o = Image.blend(Image.new("RGBA", (W, H), (255, 250, 235, 255)) if st[7] in ("FOREVER",) else frame_prev(T), o, t / 0.2) if st[7] == "FOREVER" else o
    return o
def frame_prev(T): return Image.new("RGBA", (W, H), (0, 0, 0, 255))
# documentary subtitles: phrase groups of up to 5 words, broken at punctuation
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 5 or x[0][-1:] in ".,?!" or x[0].endswith("..."): GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(SEMI, 52)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T).replace("...", "…")
    d = ImageDraw.Draw(o)
    d.text((W / 2, 1662), txt, font=SUBF, fill=(0, 0, 0), anchor="mm", stroke_width=6, stroke_fill=(20, 15, 20))
    d.text((W / 2, 1660), txt, font=SUBF, fill=(255, 255, 255), anchor="mm")
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END; T = (s[0] + nxt) / 2
            t = frame(T).convert("RGB").resize((270, 480)); ImageDraw.Draw(t).text((8, 8), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(t)
        sheet = Image.new("RGB", (270 * 6, 480 * 3)); [sheet.paste(t, (270 * (k % 6), 480 * (k // 6))) for k, t in enumerate(tiles)]; sheet.save("/home/claude/sun/review.png"); print("END", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            T = fr / FPS; o = frame(T)
            if T < 0.4: o = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), o, T / 0.4)
            if T > END - 0.5: o = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), o, max(0, (END - T) / 0.5))
            p.stdin.write(o.convert("RGB").tobytes())
        p.stdin.close(); p.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
