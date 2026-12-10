"""Flat cartoon animals in the cast style (thick ink, 2-tone flat shading): dire wolf / grey wolf (side view, walk + howl), pup, close-up wolf face, mammoth, dodo.
All face RIGHT (things move left -> right). draw_* return (RGBA, anchor_x, anchor_y) with the anchor at the ground under the body."""
import math
from PIL import Image, ImageDraw, ImageChops, ImageFilter
INK = (18, 16, 22)
WHITE_FUR = ((244, 246, 250), (196, 206, 222))
GREY_FUR = ((150, 152, 160), (104, 106, 116))
def _rell(d, R, k, x0, y0, x1, y1, **kw):
    cx, cy = R((x0 + x1) / 2, (y0 + y1) / 2); rx, ry = abs(x1 - x0) / 2 * k, abs(y1 - y0) / 2 * k; d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)
def _canvas(w, h, k): im = Image.new("RGBA", (int(w * k), int(h * k))); return im, ImageDraw.Draw(im)
def _smooth(pts, n=8):
    """Closed Catmull-Rom spline through pts."""
    out = []; L = len(pts)
    for i in range(L):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % L], pts[(i + 2) % L]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3) for c in (0, 1)))
    return out
BODY = [(-600, -700), (-400, -860), (-50, -900), (300, -990), (470, -1080), (560, -1150), (620, -1180), (720, -1190), (820, -1170), (940, -1120), (1030, -1090), (1040, -1030), (930, -1005), (820, -1000), (720, -960),
        (700, -820), (650, -560), (520, -470), (240, -500), (-120, -520), (-420, -500), (-600, -560)]
def wolf(fur=WHITE_FUR, px_h=300, phase=0.0, walk=0.0, howl=0.0, glow=False, young=0.0, ss=2):
    """Side view facing right. px_h = shoulder height in px. phase/walk = walk cycle; howl = head up 0..1; young = pup proportions 0..1."""
    U = 1000; k = px_h * ss / U * 1.1; W, H = 2600, 1900; im, d = _canvas(W, H, k); ox, oy = W * 0.45, H - 60
    def P(x, y): return (ox * k + x * k, oy * k + y * k)
    def lw(v): return max(1, int(v * k))
    base, shade = fur; o = lw(16); lg = 1 - 0.35 * young
    def leg(top, mid, low, ph, far, back):
        sw = math.sin(phase + ph) * walk; lift = max(0, math.cos(phase + ph)) * 80 * walk
        col = shade if far else base; tx, ty = top
        m = (mid[0] + sw * 60, ty + (mid[1] - ty) * lg - lift * 0.4); pw = (low[0] + sw * 150, -lift)
        for w, c in ((200, INK), (166, col)): d.line([P(tx, ty), P(*m), P(pw[0], pw[1] - 40)], fill=c, width=lw(w), joint="curve")
        d.ellipse([P(pw[0] - 70, pw[1] - 80), P(pw[0] + 110, pw[1] + 10)], fill=col, outline=INK, width=o)
    yo = (1 - lg) * 560   # body sits lower for pups
    def Y(pts): return [(x, y + yo) for x, y in pts]
    leg((-480, -560 + yo), (-380, -270), (-460, 0), math.pi, True, True); leg((480, -560 + yo), (520, -280), (540, 0), 0, True, False)
    tw = math.sin(phase * 0.5) * 50 * walk
    tail = _smooth(Y([(-560, -820), (-760, -800 + tw * 0.3), (-940, -620 + tw), (-1000, -420 + tw), (-900, -450 + tw), (-760, -600), (-580, -660)]), 6)
    d.polygon([P(*q) for q in tail], fill=base, outline=INK, width=o)
    a = -math.radians(50) * howl; hx, hy = 600, -1060 + yo
    hs = 1.18 + 0.5 * young
    def RH(x, y):
        x, y = hx + (x - hx) * hs, hy + (y - hy) * hs; c, s_ = math.cos(a), math.sin(a); dx, dy = x - hx, y - hy; return (hx + dx * c - dy * s_, hy + dx * s_ + dy * c)
    def SN(x, y):   # pups: shorter snout
        return (820 + (x - 820) * (1 - 0.45 * young), y) if x > 820 else (x, y)
    body = [RH(*SN(x, y + yo)) if x > 520 and y < -960 else (x, y + yo) for x, y in BODY]
    sm = _smooth(body, 8); d.polygon([P(*q) for q in sm], fill=base)
    belly = _smooth(Y([(-560, -560), (-300, -620), (200, -600), (600, -560), (620, -500), (300, -490), (-200, -510), (-520, -510)]), 6)
    d.polygon([P(*q) for q in belly], fill=shade)
    d.polygon([P(*q) for q in sm], outline=INK, width=o)
    for j in range(4): x0, y0 = 710 - j * 30, -960 + j * 80 + yo; d.polygon([P(x0, y0), P(x0 + 90, y0 + 30), P(x0 - 10, y0 + 70)], fill=base, outline=INK, width=lw(8))   # throat ruff
    for e, col in (((560, -1140, 600, -1390, 700, -1180), shade), ((630, -1160, 700, -1420, 770, -1170), base)):
        d.polygon([P(*RH(e[0], e[1] + yo)), P(*RH(e[2], e[3] + yo)), P(*RH(e[4], e[5] + yo))], fill=col, outline=INK, width=o)
    nx, ny = RH(*SN(1035, -1080 + yo)); r = 34 * k * hs; d.ellipse([P(nx, ny)[0] - r, P(nx, ny)[1] - r, P(nx, ny)[0] + r, P(nx, ny)[1] + r], fill=INK)
    d.line([P(*RH(*SN(880, -1045 + yo))), P(*RH(*SN(1000, -1040 + yo)))], fill=INK, width=lw(8))   # mouth line
    if howl > 0.5: d.polygon([P(*RH(900, -1040 + yo)), P(*RH(1030, -1040 + yo)), P(*RH(960, -970 + yo))], fill=(90, 20, 30), outline=INK, width=lw(8))
    ex, ey = P(*RH(790, -1120 + yo)); r = 30 * k * hs * (1 + 0.5 * young)
    if glow:
        gl = Image.new("RGBA", im.size); ImageDraw.Draw(gl).ellipse([ex - r * 4, ey - r * 4, ex + r * 4, ey + r * 4], fill=(150, 230, 255, 200))
        im = ImageChops.screen(im, gl.filter(ImageFilter.GaussianBlur(r * 2))); d = ImageDraw.Draw(im)
        d.polygon([(ex - r * 1.5, ey + r * 0.2), (ex, ey - r * 0.8), (ex + r * 1.3, ey + r * 0.1), (ex, ey + r * 0.6)], fill=(210, 250, 255), outline=INK)
    else:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=INK); d.ellipse([ex - r * 0.1, ey - r * 0.65, ex + r * 0.4, ey - r * 0.15], fill=(255, 255, 255))
    d.line([P(*RH(740, -1165 + yo)), P(*RH(840, -1145 + yo))], fill=INK, width=lw(12))   # brow
    leg((-500, -560 + yo), (-400, -270), (-480, 0), 0, False, True); leg((470, -560 + yo), (500, -280), (520, 0), math.pi, False, False)
    im = im.resize((im.width // ss, im.height // ss), Image.LANCZOS)
    return im, ox * k / ss, oy * k / ss
def pup(fur=WHITE_FUR, px_h=200, t=0.0, ss=2):
    """Sitting pup facing right, head tilt wobble. px_h = sitting height."""
    U = 1000; k = px_h * ss / U; W, H = 1500, 1200; im, d = _canvas(W, H, k); ox, oy = W * 0.45, H - 40
    def P(x, y): return (ox * k + x * k, oy * k + y * k)
    def lw(v): return max(1, int(v * k))
    base, shade = fur; o = lw(16)
    d.polygon([P(-380, -120), P(-640, -260 + 30 * math.sin(t * 8)), P(-600, -160), P(-380, -60)], fill=base, outline=INK, width=o)   # wagging tail
    d.ellipse([P(-420, -620), P(320, 0)], fill=base, outline=INK, width=o); d.ellipse([P(-380, -300), P(260, -10)], fill=shade)
    for x in (40, 200): d.rounded_rectangle([P(x - 50, -360), P(x + 50, -20)], radius=lw(40), fill=base, outline=INK, width=o); d.ellipse([P(x - 70, -70), P(x + 90, 10)], fill=base, outline=INK, width=o)
    a = math.radians(10 * math.sin(t * 2.2)); cx, cy = 120, -760
    def R(x, y): c, s = math.cos(a), math.sin(a); return P(cx + x * c - y * s, cy + x * s + y * c)
    for ex0 in (-120, 120): d.polygon([R(ex0 - 90, -200), R(ex0, -400), R(ex0 + 90, -200)], fill=base, outline=INK, width=o)
    _rell(d, R, k, -300, -320, 300, 260, fill=base, outline=INK, width=o)
    _rell(d, R, k, -120, 20, 240, 250, fill=shade, outline=INK, width=lw(10))
    _rell(d, R, k, 30, 40, 130, 120, fill=INK)
    for ex0 in (-120, 150):
        ex, ey = R(ex0, -60); r = 48 * k; d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=INK); d.ellipse([ex - r * 0.1, ey - r * 0.6, ex + r * 0.45, ey - r * 0.1], fill=(255, 255, 255))
    im = im.resize((im.width // ss, im.height // ss), Image.LANCZOS)
    return im, ox * k / ss, oy * k / ss
def wolf_face(size=900, t=0.0, snarl=0.0, ss=2):
    """Big front-facing dire wolf face for the hook close-up, glowing ice-blue eyes. size = face width in px."""
    k = size * ss / 1000; W, H = 1400, 1400; im, d = _canvas(W, H, k); ox, oy = W / 2, H * 0.52
    def P(x, y): return (ox * k + x * k, oy * k + y * k)
    def lw(v): return max(1, int(v * k))
    base, shade = WHITE_FUR; o = lw(14)
    for sx in (-1, 1): d.polygon([P(sx * 160, -360), P(sx * 420, -700), P(sx * 480, -260)], fill=base, outline=INK, width=o); d.polygon([P(sx * 240, -360), P(sx * 400, -600), P(sx * 420, -300)], fill=(230, 190, 200))
    pts = [P(-560, -120), P(-460, -380), P(0, -460), P(460, -380), P(560, -120), P(520, 140), P(380, 360), P(0, 480), P(-380, 360), P(-520, 140)]
    d.polygon(pts, fill=base, outline=INK, width=o)
    for sx in (-1, 1):   # fluffy cheek ruff
        for j in range(3): yy = -60 + j * 120; d.polygon([P(sx * 540, yy), P(sx * (660 - j * 20), yy + 70), P(sx * 520, yy + 120)], fill=base, outline=INK, width=o)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); sh_ = Image.new("L", im.size, 0); ImageDraw.Draw(sh_).polygon([P(80, -480), P(700, -480), P(700, 520), P(40, 520), P(180, 0)], fill=255)
    im.paste(Image.new("RGBA", im.size, shade + (255,)), (0, 0), ImageChops.multiply(m, sh_)); d = ImageDraw.Draw(im); d.polygon(pts, outline=INK, width=o)
    d.polygon([P(-90, -430), P(0, -250), P(90, -430)], fill=shade)   # forehead marking
    d.polygon([P(-200, 40), P(200, 40), P(160, 380), P(0, 450), P(-160, 380)], fill=shade)
    d.rounded_rectangle([P(-120, 120), P(120, 260)], radius=lw(60), fill=INK)   # nose
    if snarl > 0:
        d.polygon([P(-220, 330), P(220, 330), P(150, 330 + 120 * snarl), P(-150, 330 + 120 * snarl)], fill=(80, 15, 25), outline=INK, width=lw(10))
        for sx in (-1, 1): d.polygon([P(sx * 120, 330), P(sx * 90, 330 + 90 * snarl), P(sx * 60, 330)], fill=(255, 255, 255))
    for sx in (-1, 1):
        ex, ey = P(sx * 230, -110); r = 70 * k; br = 1 + 0.15 * math.sin(t * 5)
        gl = Image.new("RGBA", im.size); ImageDraw.Draw(gl).ellipse([ex - r * 2.0 * br, ey - r * 1.5 * br, ex + r * 2.0 * br, ey + r * 1.5 * br], fill=(40, 170, 255, 190)); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(r * 0.7)))
        d = ImageDraw.Draw(im)
        d.polygon([(ex - r * 1.4, ey + r * 0.1 * sx * 0), (ex, ey - r * 0.75), (ex + r * 1.4, ey), (ex, ey + r * 0.75)], fill=(200, 245, 255), outline=INK)
        d.ellipse([ex - r * 0.3, ey - r * 0.6, ex + r * 0.3, ey + r * 0.6], fill=INK)
        d.line([P(sx * 110, -150), P(sx * 340, -250)], fill=INK, width=lw(24))   # angry brow (inner end low)
    im = im.resize((im.width // ss, im.height // ss), Image.LANCZOS)
    return im, ox * k / ss, oy * k / ss
def mammoth(px_h=600, phase=0.0, walk=0.0, ss=2):
    """Woolly mammoth side view facing right. px_h = height to top of head."""
    k = px_h * ss / 1000; W, H = 1900, 1250; im, d = _canvas(W, H, k); ox, oy = W * 0.46, H - 40
    def P(x, y): return (ox * k + x * k, oy * k + y * k)
    def lw(v): return max(1, int(v * k))
    base, shade = (120, 78, 48), (92, 58, 36); o = lw(12)
    def leg(x, ph, far):
        sw = math.sin(phase + ph) * walk; col = shade if far else base
        d.rounded_rectangle([P(x - 70 + sw * 40, -420), P(x + 70 + sw * 60, -10)], radius=lw(50), fill=col, outline=INK, width=o)
    for x, ph in ((-380, math.pi), (240, 0)): leg(x, ph, True)
    d.ellipse([P(-620, -900), P(460, -300)], fill=base, outline=INK, width=o)
    for j in range(9): d.polygon([P(-560 + j * 115, -360), P(-510 + j * 115, -250), P(-460 + j * 115, -360)], fill=base, outline=INK, width=lw(7))   # shaggy fringe
    for x, ph in ((-280, 0), (330, math.pi)): leg(x, ph, False)
    d.ellipse([P(220, -1000), P(640, -560)], fill=base, outline=INK, width=o)   # domed head
    def tusk(x0, y0, sc_):   # big curved ivory tusk sweeping forward and up
        pts = [(x0 + sc_ * (230 + 230 * math.cos(a)), y0 + sc_ * (230 * math.sin(a) - 60)) for a in [math.radians(v) for v in range(200, 20, -10)]]
        for w, c in ((70, INK), (54, (245, 238, 215))): d.line([P(*q) for q in pts], fill=c, width=lw(w * sc_), joint="curve")
    tusk(560, -560, 0.85)   # far tusk
    d.polygon([P(600, -760), P(740, -640), P(780, -380), P(760, -140), P(800, -60), P(700, -40), P(670, -160), P(660, -380), P(560, -600)], fill=base, outline=INK, width=o)   # long trunk
    for j in range(5): d.arc([P(650 + j * 6, -560 + j * 90), P(790 - j * 4, -500 + j * 90)], 200, 340, fill=shade, width=lw(10))
    tusk(580, -520, 1.0)   # near tusk
    d.ellipse([P(470, -820), P(510, -780)], fill=INK); d.ellipse([P(300, -860), P(400, -700)], fill=shade, outline=INK, width=lw(8))   # eye, ear
    im = im.resize((im.width // ss, im.height // ss), Image.LANCZOS)
    return im, ox * k / ss, oy * k / ss
def dodo(px_h=200, ss=2):
    k = px_h * ss / 1000; W, H = 1200, 1200; im, d = _canvas(W, H, k); ox, oy = W * 0.45, H - 30
    def P(x, y): return (ox * k + x * k, oy * k + y * k)
    def lw(v): return max(1, int(v * k))
    o = lw(14)
    for x in (-60, 80): d.line([P(x, -260), P(x, -20)], fill=(230, 180, 60), width=lw(34)); d.line([P(x - 50, -20), P(x + 70, -20)], fill=(230, 180, 60), width=lw(30))
    d.ellipse([P(-420, -760), P(320, -200)], fill=(140, 140, 150), outline=INK, width=o); d.polygon([P(-420, -560), P(-560, -660), P(-500, -480)], fill=(240, 240, 240), outline=INK, width=o)
    d.ellipse([P(60, -1000), P(380, -680)], fill=(160, 160, 170), outline=INK, width=o)
    d.polygon([P(320, -900), P(620, -860), P(640, -760), P(560, -700), P(320, -760)], fill=(220, 200, 120), outline=INK, width=o)
    d.ellipse([P(220, -900), P(280, -840)], fill=INK)
    im = im.resize((im.width // ss, im.height // ss), Image.LANCZOS)
    return im, ox * k / ss, oy * k / ss
if __name__ == "__main__":
    c = Image.new("RGBA", (2000, 1400), (60, 80, 120, 255))
    for i, (im, ax, ay) in enumerate((wolf(px_h=300, phase=1.0, walk=1), wolf(GREY_FUR, px_h=260), wolf(px_h=300, howl=1, glow=True))):
        c.alpha_composite(im, (int(250 + 600 * i - ax), int(560 - ay)))
    im, ax, ay = wolf(px_h=200, young=1, phase=2, walk=0.6); c.alpha_composite(im, (int(250 - ax), int(1300 - ay)))
    im, ax, ay = wolf_face(500, 0.2, 0.6); c.alpha_composite(im, (int(700 - ax), int(1000 - ay)))
    im, ax, ay = mammoth(500, 0.5, 1); c.alpha_composite(im, (int(1350 - ax), int(1300 - ay)))
    im, ax, ay = dodo(220); c.alpha_composite(im, (int(1850 - ax), int(1300 - ay)))
    c.convert("RGB").save("/tmp/animals.png")
