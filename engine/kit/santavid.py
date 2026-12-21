"""You Just Caught Santa: NEW STYLE, one continuous shot.
Stairwell at 3am -> creep down -> living room (tree, fire) -> Santa mid-cookie -> push INTO his old 1955 newspaper
(comic strip: the ad, the wrong number, the secret red phone, the colonel, the radar) -> back out -> shh, cookie, deal."""
import sys, math, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B
from polish import grade, bloom
from fx import outline_text, react, sparkles, hearts_float, burst
from dogvid import bubble, label
TEMPO = 1.06
J = '/home/claude/watchlumo-studio/jobs/2026-12-24-santa-caught/'
WORDS = [(w, a / TEMPO, b / TEMPO) for w, a, b in json.load(open(J + 'words_raw.json')) if not w.startswith('[')]
def T(x): return x / TEMPO
END = 38.2
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def win(t, a, b): return a <= t < b
SANTA = dict(B.JAKE, top='#D62F2F', top_d='#A82222', belt='#1B1416', trim=True, hat=True, beard=True, cheeks=True, hair='#F4F4F4', bw=1.35)
COLONEL = dict(B.JAKE, top='#4E6B3C', top_d='#3B5230', belt='#3A2A1E', cap=True)

# ---------------- sets: living room (x -2.4..2.4) + stairwell (x 2.45..4.8, two floors)
SX0, SX1 = 2.45, 4.8
def stair_y(x):                         # floor height along the stairs (landing at the top-left, bottom at the right)
    if x < 3.0: return 2.9
    if x > 4.5: return 0.0
    return 2.9 * (1 - (x - 3.0) / 1.5)

def stairwell(c, cam, t):
    poly(c, cam, [(SX0, 0, 5), (SX1, 0, 5), (SX1, 5.6, 5), (SX0, 5.6, 5)], hx("#3B4C7E"))
    poly(c, cam, [(SX1, 0, -3), (SX1, 0, 5), (SX1, 5.6, 5), (SX1, 5.6, -3)], hx("#334370"))
    poly(c, cam, [(SX0, 0, -3), (SX1, 0, -3), (SX1, 0, 5), (SX0, 0, 5)], hx("#6B4A33"))
    # wallpaper diamonds + family photos on the stair wall
    for i, (px, py, col) in enumerate(((3.3, 3.9, "#F2C94C"), (3.9, 3.3, "#5FA8D3"), (4.3, 2.4, "#E57562"))):
        poly(c, cam, [(px - 0.25, py - 0.3, 4.99), (px + 0.25, py - 0.3, 4.99), (px + 0.25, py + 0.3, 4.99), (px - 0.25, py + 0.3, 4.99)], hx("#F4F1EA"), lw=4)
        poly(c, cam, [(px - 0.19, py - 0.24, 4.985), (px + 0.19, py - 0.24, 4.985), (px + 0.19, py + 0.24, 4.985), (px - 0.19, py + 0.24, 4.985)], hx(col), lw=3)
    # upper landing + steps
    box(c, cam, SX0, 2.7, 2.5, 3.0, 2.9, 3.6, "#8A5E3C", 4)
    n = 11
    for k in range(n):
        x0 = 3.0 + k * 1.5 / n; y1 = 2.9 * (1 - (k + 1) / n) + 0.02
        box(c, cam, x0, 0, 2.5, x0 + 1.5 / n + 0.01, y1 + 0.24, 3.6, "#9C6B3E", 3)
    # banister on the near side
    for k in range(0, n + 1, 2):
        x = 3.0 + k * 1.5 / n; y = 2.9 * (1 - k / n)
        a = cam.P((x, y, 2.5)); b = cam.P((x, y + 0.9, 2.5)); c.move_to(*a); c.line_to(*b)
    a = cam.P((2.5, 3.8, 2.5)); b = cam.P((3.0, 3.8, 2.5)); e = cam.P((4.5, 0.9, 2.5)); c.move_to(*a); c.line_to(*b); c.line_to(*e)
    c.set_source_rgb(*INK); c.set_line_width(cam.f * 0.03 / max(0.3, 2.5 - cam.z)); c.set_line_cap(1); c.stroke()
    # night light on the landing
    p = cam.P((2.7, 3.3, 4.95)); glow(c, p[0], p[1], cam.f * 0.9 / max(0.3, 4.9 - cam.z), hx("#FFC870"), 0.25)

def tree(c, cam, t, x, z):
    base = 0.25
    for k, (y0, w) in enumerate(((0.25, 0.75), (0.75, 0.6), (1.2, 0.45), (1.6, 0.3))):
        pts = [(x - w, y0, z), (x + w, y0, z), (x, y0 + 0.75, z)]
        poly(c, cam, pts, hx("#2E8B57" if k % 2 == 0 else "#3AA066"), lw=5)
    box(c, cam, x - 0.08, 0, z - 0.08, x + 0.08, 0.25, z + 0.08, "#7A5236", 3)
    cols = [hx("#FFD36B"), hx("#FF6B6B"), hx("#7AD7FF"), hx("#B8FF8A")]
    for i in range(22):
        u = (i * 0.37) % 1; lvl = (i * 0.61) % 1
        yy = 0.35 + lvl * 1.75; half = 0.75 * (1 - lvl * 0.85)
        p = cam.P((x + (u * 2 - 1) * half * 0.8, yy, z - 0.02)); tw = 0.5 + 0.5 * math.sin(t * 3 + i * 1.7)
        glow(c, p[0], p[1], 28, cols[i % 4], 0.5 * tw); c.arc(p[0], p[1], 7, 0, 6.3); c.set_source_rgb(*cols[i % 4]); c.fill()
    s = cam.P((x, 2.4, z - 0.02)); r = cam.f * 0.12 / max(0.3, z - cam.z)
    glow(c, s[0], s[1], r * 3, hx("#FFE27A"), 0.6)
    c.move_to(s[0], s[1] - r)
    for i in range(1, 10):
        a = i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45; c.line_to(s[0] + rr * math.sin(a), s[1] - rr * math.cos(a))
    c.close_path(); c.set_source_rgb(*hx("#FFD23F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for i, (dx, col, w, h) in enumerate(((-0.55, "#E24A3B", 0.35, 0.3), (-0.1, "#5FA8D3", 0.3, 0.22), (0.35, "#F2C94C", 0.38, 0.28), (0.1, "#8E6CC8", 0.25, 0.4))):
        box(c, cam, x + dx, 0, z - 0.55 - i * 0.05, x + dx + w, h, z - 0.25 - i * 0.05, col, 4)
        box(c, cam, x + dx + w / 2 - 0.03, 0, z - 0.56 - i * 0.05, x + dx + w / 2 + 0.03, h + 0.005, z - 0.24 - i * 0.05, "#F4F1EA", 2)

def living(c, cam, t, tbl=True):
    RX, RZ, RH = 2.4, 5.0, 2.7
    poly(c, cam, [(-RX, 0, RZ), (RX, 0, RZ), (RX, RH, RZ), (-RX, RH, RZ)], hx("#33467A"))
    poly(c, cam, [(-RX, RH, -3), (RX, RH, -3), (RX, RH, RZ), (-RX, RH, RZ)], hx("#2A3A66"))
    poly(c, cam, [(-RX, 0, -3), (-RX, 0, RZ), (-RX, RH, RZ), (-RX, RH, -3)], hx("#2C3D6C"))
    poly(c, cam, [(-RX, 0, -3), (RX, 0, -3), (RX, 0, RZ), (-RX, 0, RZ)], hx("#8A5A3C"))
    c.set_line_width(2.5); c.set_source_rgba(*hx("#5E3B26"), 0.7)
    for i in range(-12, 13):
        a = cam.P((i * 0.2, 0, -3)); b = cam.P((i * 0.2, 0, RZ)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    box(c, cam, -RX, 0, RZ - 0.04, RX, 0.12, RZ, "#E9E4D8", 3)
    # window with falling snow
    wx0, wx1 = -2.0, -0.9
    q = [cam.P((wx0, 1.1, RZ)), cam.P((wx1, 1.1, RZ)), cam.P((wx1, 2.2, RZ)), cam.P((wx0, 2.2, RZ))]
    g = cairo.LinearGradient(0, q[2][1], 0, q[0][1]); g.add_color_stop_rgb(0, *hx("#0E1640")); g.add_color_stop_rgb(1, *hx("#2B4FA0"))
    c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.set_source(g); c.fill()
    c.save(); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.clip()
    m = cam.P((-1.2, 2.0, RZ + 4)); c.arc(*m, 14, 0, 6.3); c.set_source_rgb(*hx("#F4F1DE")); c.fill()
    for i in range(40):
        sx = wx0 + ((i * 0.137) % 1) * (wx1 - wx0); sy = 2.2 - ((t * 0.25 + i * 0.077) % 1) * 1.1
        p = cam.P((sx + 0.03 * math.sin(t + i), sy, RZ + 0.5)); c.arc(*p, 3.5, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    c.restore()
    for a0, a1, b0, b1 in ((wx0 - 0.06, wx1 + 0.06, 2.2, 2.26), (wx0 - 0.06, wx1 + 0.06, 1.04, 1.1), (wx0 - 0.06, wx0, 1.1, 2.2), (wx1, wx1 + 0.06, 1.1, 2.2), (-1.47, -1.43, 1.1, 2.2)):
        box(c, cam, a0, b0, RZ - 0.06, a1, b1, RZ, "#ECE6D6", 3)
    # fireplace + fire + stockings
    box(c, cam, -0.55, 0, 4.6, 0.75, 1.15, 5.0, "#B5462F")
    box(c, cam, -0.7, 1.15, 4.5, 0.9, 1.25, 5.0, "#ECE6D6", 3)
    poly(c, cam, [(-0.25, 0.08, 4.59), (0.45, 0.08, 4.59), (0.45, 0.75, 4.59), (-0.25, 0.75, 4.59)], hx("#1B1416"), lw=4)
    fp = cam.P((0.1, 0.3, 4.58)); k = cam.f / max(0.3, 4.58 - cam.z)
    glow(c, fp[0], fp[1], k * 1.6, hx("#FF9A3C"), 0.35 + 0.05 * math.sin(t * 9))
    for i in range(5):
        fl = 0.18 + 0.06 * math.sin(t * 11 + i * 2)
        bx = cam.P((-0.12 + i * 0.11, 0.1, 4.58)); tp = cam.P((-0.12 + i * 0.11 + 0.02 * math.sin(t * 7 + i), 0.1 + fl + 0.1 * (i % 2), 4.58))
        c.move_to(bx[0] - k * 0.05, bx[1]); c.curve_to(bx[0] - k * 0.06, bx[1] - k * 0.1, tp[0], tp[1] + k * 0.05, tp[0], tp[1])
        c.curve_to(tp[0], tp[1] + k * 0.05, bx[0] + k * 0.06, bx[1] - k * 0.1, bx[0] + k * 0.05, bx[1]); c.close_path()
        c.set_source_rgb(*hx("#FFB23C" if i % 2 else "#FF6B2C")); c.fill()
    for i, col in enumerate(("#D62F2F", "#2E8B57", "#D62F2F")):
        x = -0.45 + i * 0.5
        poly(c, cam, [(x, 0.85, 4.49), (x + 0.16, 0.85, 4.49), (x + 0.16, 1.15, 4.49), (x, 1.15, 4.49)], hx(col), lw=3)
        poly(c, cam, [(x - 0.06, 0.78, 4.49), (x + 0.12, 0.78, 4.49), (x + 0.12, 0.88, 4.49), (x - 0.06, 0.88, 4.49)], hx(col), lw=3)
        poly(c, cam, [(x, 1.1, 4.485), (x + 0.16, 1.1, 4.485), (x + 0.16, 1.15, 4.485), (x, 1.15, 4.485)], hx("#FFFFFF"), ol=False)
    tree(c, cam, t, 1.55, 4.2)
    # sofa (left), rug, coffee table with cookies + milk
    box(c, cam, -2.35, 0, 2.6, -1.85, 0.42, 4.0, "#7A4E8E"); box(c, cam, -2.35, 0.42, 2.6, -2.05, 0.95, 4.0, "#6A4180")
    poly(c, cam, [(-1.2, 0.006, 1.8), (1.2, 0.006, 1.8), (1.2, 0.006, 3.6), (-1.2, 0.006, 3.6)], hx("#C0392B"), lw=4)
    poly(c, cam, [(-1.0, 0.008, 2.0), (1.0, 0.008, 2.0), (1.0, 0.008, 3.4), (-1.0, 0.008, 3.4)], hx("#2E8B57"), ol=False, a=0.6)
    if tbl:
        box(c, cam, -0.55, 0, 2.55, 0.55, 0.38, 3.15, "#9C6B3E")
        box(c, cam, -0.25, 0.38, 2.75, 0.15, 0.4, 3.0, "#F4F1EA", 3)                          # plate
        box(c, cam, 0.28, 0.38, 2.8, 0.4, 0.6, 2.92, "#F4F1EA", 3)                            # milk

def cookie(c, x, y, r, bite=0.0):
    c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*hx("#D9A35E")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for px, py in ((-0.35, -0.3), (0.3, -0.1), (-0.1, 0.35), (0.35, 0.35)):
        c.arc(x + px * r, y + py * r, r * 0.13, 0, 6.3); c.set_source_rgb(*hx("#4A2B18")); c.fill()
    if bite > 0:
        c.arc(x + r * 0.8, y - r * 0.5, r * 0.45 * bite, 0, 6.3); c.set_source_rgb(0, 0, 0); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER)

# ---------------- comic strip (the 1955 story), drawn into a 4-panel wide surface
SEPIA = hx("#F2E4C4")
def strip(t):
    SW = W * 4; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, H); c = cairo.Context(s)
    c.set_source_rgb(*SEPIA); c.paint()
    for i in range(400):                                   # paper grain
        c.arc((i * 7919) % SW, (i * 104729) % H, 2, 0, 6.3); c.set_source_rgba(0.5, 0.35, 0.2, 0.08); c.fill()
    for p in range(4):
        c.rectangle(p * W + 40, 260, W - 80, H - 520); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    # panel 1: the newspaper ad
    x0 = 0
    c.select_font_face("Georgia", 0, 1); c.set_font_size(70); c.move_to(x0 + 90, 360); c.set_source_rgb(*INK); c.show_text("THE DAILY GAZETTE")
    c.set_font_size(40); c.move_to(x0 + 90, 420); c.show_text("DECEMBER 1955  -  COLORADO SPRINGS")
    c.rectangle(x0 + 80, 450, W - 160, 8); c.fill()
    c.rectangle(x0 + 110, 520, W - 220, 1000); c.set_line_width(8); c.stroke()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(78)
    for k, l in enumerate(("HEY KIDS!", "CALL SANTA", "ON HIS PRIVATE", "PHONE!")):
        e = c.text_extents(l); c.move_to(x0 + W / 2 - e[4] / 2, 640 + k * 92); c.show_text(l)
    B.draw(c, x0 + W / 2, 1420, 0.95, st=SANTA, exp='happy', arms=((14, 20), (150, 40)))
    c.set_font_size(66); num = "ME 2-6681"; e = c.text_extents(num)
    c.rectangle(x0 + W / 2 - e[4] / 2 - 30, 1440, e[4] + 60, 90); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(x0 + W / 2 - e[4] / 2, 1508); c.show_text(num)
    # panel 2: the number was wrong -> a red phone on a military desk
    x0 = W
    c.rectangle(x0 + 40, 260, W - 80, H - 520); c.set_source_rgb(*hx("#5C6B4E")); c.fill()
    c.rectangle(x0 + 40, 1150, W - 80, 510); c.set_source_rgb(*hx("#7A5A3A")); c.fill()
    c.rectangle(x0 + 260, 360, 560, 120); c.set_source_rgb(*hx("#E9E4D8")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_font_size(64); e = c.text_extents("TOP SECRET"); c.move_to(x0 + W / 2 - e[4] / 2, 445); c.set_source_rgb(*hx("#C0392B")); c.show_text("TOP SECRET")
    ring = math.sin(t * 50) * 10 if win(t, T(21.0), T(23.7)) else 0
    c.save(); c.translate(x0 + W / 2 + ring, 1080)
    c.rectangle(-170, -40, 340, 150); c.set_source_rgb(*hx("#D62F2F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if not win(t, T(23.7), 99):
        c.rectangle(-210, -110, 420, 70); c.set_source_rgb(*hx("#B82424")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.arc(0, 40, 50, 0, 6.3); c.set_source_rgb(*hx("#F4F1EA")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.restore()
    if win(t, T(21.0), T(23.7)):
        for s_ in (-1, 1):
            for k in range(3):
                c.arc(x0 + W / 2 + s_ * (260 + k * 40), 1000, 30 + k * 30, -0.6 + (0 if s_ > 0 else math.pi), 0.6 + (0 if s_ > 0 else math.pi))
                c.set_source_rgba(*INK, 0.8); c.set_line_width(8); c.stroke()
        outline_text(c, "RING! RING!", x0 + W / 2, 820, 96, "#ffd23f", 10)
    # panel 3: the colonel picks up
    x0 = W * 2
    c.rectangle(x0 + 40, 260, W - 80, H - 520); c.set_source_rgb(*hx("#5C6B4E")); c.fill()
    c.rectangle(x0 + 40, 1350, W - 80, 310); c.set_source_rgb(*hx("#7A5A3A")); c.fill()
    pick = ease((t - T(23.7)) / 0.4)
    B.draw(c, x0 + W / 2, 1560, 1.8, st=COLONEL, exp='shock' if t < T(24.7) else 'happy', look=(0, 0), arms=((14, 20), (lerp(20, 150, pick), lerp(20, 150, pick))))
    c.save(); hand = B.HANDS[-1] if B.HANDS else (x0 + W / 2 + 150, 900)
    c.translate(hand[0] - 20, hand[1] - 30); c.rotate(-0.5)
    c.rectangle(-30, -110, 60, 220); c.set_source_rgb(*hx("#D62F2F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
    # panel 4: the radar
    x0 = W * 3
    c.rectangle(x0 + 40, 260, W - 80, H - 520); c.set_source_rgb(*hx("#1E2A22")); c.fill()
    cx, cy, rr = x0 + W / 2, 900, 380
    c.arc(cx, cy, rr, 0, 6.3); c.set_source_rgb(*hx("#0E3B1E")); c.fill_preserve(); c.set_source_rgb(*hx("#6BFF8A")); c.set_line_width(8); c.stroke()
    for k in (0.33, 0.66):
        c.arc(cx, cy, rr * k, 0, 6.3); c.set_source_rgba(0.42, 1, 0.54, 0.5); c.set_line_width(3); c.stroke()
    c.move_to(cx - rr, cy); c.line_to(cx + rr, cy); c.move_to(cx, cy - rr); c.line_to(cx, cy + rr); c.stroke()
    a = t * 2.5
    for k in range(18):
        aa = a - k * 0.04; c.move_to(cx, cy); c.line_to(cx + rr * math.cos(aa), cy + rr * math.sin(aa)); c.set_source_rgba(0.42, 1, 0.54, 0.5 * (1 - k / 18)); c.set_line_width(6); c.stroke()
    u = ((t - T(25.84)) * 0.12) % 1
    bx, by = cx - rr * 0.6 + rr * 1.1 * u, cy + rr * 0.3 - rr * 0.5 * u
    glow(c, bx, by, 60, (0.42, 1, 0.54), 0.6); c.arc(bx, by, 14, 0, 6.3); c.set_source_rgb(*hx("#D9FFE0")); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(46); c.move_to(bx + 26, by - 18); c.set_source_rgb(*hx("#D9FFE0")); c.show_text("SLEIGH")
    B.draw(c, x0 + 230, 1640, 1.0, st=COLONEL, facing=1, exp='happy', arms=((14, 20), (150, 150)))
    return s

# ---------------- camera
KEYS = [(0.0, 3.1, 3.6, 0.9, 1100), (T(4.4), 3.3, 3.5, 0.8, 1100), (T(5.9), 3.6, 2.0, 0.4, 1080), (T(7.2), 0.45, 1.15, 0.3, 1080),
        (T(9.4), 0.5, 1.1, 0.8, 1120), (T(11.2), 0.5, 1.05, 1.0, 1150), (T(13.9), 0.45, 1.05, 0.95, 1150), (T(31.4), 0.45, 1.05, 0.95, 1150),
        (T(33.4), 0.45, 1.05, 1.25, 1200), (T(36.6), 0.55, 1.0, 0.9, 1120), (END, 0.6, 1.1, 0.4, 1080)]
def camera(t):
    for (t0, *a), (t1, *b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return Cam(*[x + (y - x) * u for x, y in zip(a, b)])
    return Cam(*KEYS[-1][1:])

def cast(t):
    # Santa at the coffee table
    sx, sz = 0.0, 3.45
    if t < T(8.2): sp = dict(facing=-1, exp='happy', arms=((14, 20), (160, 163)), st=SANTA, tilt=4 * math.sin(t * 8))
    elif t < T(12.1): sp = dict(facing=0, exp='shock', arms=((14, 20), (160, 163)), st=SANTA)
    elif t < T(14.3): sp = dict(facing=0, exp='smug', arms=((120, 40), (120, 40)), st=SANTA, tilt=6)
    elif t < T(31.6): sp = dict(facing=0, exp='smug', arms=((120, 40), (120, 40)), st=SANTA)
    elif t < T(33.4): sp = dict(facing=0, exp='idle', look=(1, 0.2), arms=((14, 20), (14, 20)), st=SANTA)
    elif t < T(35.0): sp = dict(facing=0, exp='smug', look=(1, 0.2), arms=((14, 20), (160, 163)), st=SANTA, tilt=-5)
    elif t < T(37.2): sp = dict(facing=0, exp='happy', look=(1, 0.2), arms=((14, 20), (40, 20)), st=SANTA)
    else:
        u = ease((t - T(37.2)) / 0.3); sp = dict(facing=0, exp='happy', look=(1, 0), arms=((14, 20), (lerp(40, 75, u), 15)), st=SANTA)
    # Jake: top landing -> creep down the stairs -> peeks in the doorway
    if t < T(4.4):
        jx, jy, jz = 2.75, 2.9, 3.05
        jp = dict(facing=0, exp='shock' if t > T(2.9) else 'idle', look=(1, 0.8) if t > T(2.9) else (0, 0), blink=(0.6 < t < 0.75), arms=((14, 20), (14, 20)))
    elif t < T(7.6):
        u = (t - T(4.4)) / (T(7.6) - T(4.4)); ph = 2 * math.pi * (t - T(4.4)) / 1.2
        if u < 0.7:
            x = lerp(2.9, 4.5, u / 0.7); jx, jy, jz = x, stair_y(x), 3.05
        else:
            jx, jy, jz = lerp(4.5, 2.75, (u - 0.7) / 0.3), 0, 3.05
        jp = dict(facing=1 if u < 0.7 else -1, walk=ph, arms=((50, 70), (50, 70)), lean=9 * (1 if u < 0.7 else -1), bob=-4 * abs(math.cos(ph)), exp='worried', look=(1 if u < 0.7 else -1, 0.3))
    else:
        jx, jy, jz = 1.05, 0, 2.45
        if t < T(9.4):
            u = ease((t - T(7.6)) / 0.6); jx = lerp(2.75, 1.05, u); jz = lerp(3.05, 2.45, u)
            jp = dict(facing=-1, exp='worried', look=(-1, 0), arms=((50, 70), (50, 70)), lean=-6)
        elif t < T(31.6): jp = dict(facing=0, exp='shock' if t < T(14.3) else 'worried', look=(-1, 0), arms=((130, 30), (130, 30)) if t < T(12.1) else ((14, 20), (14, 20)))
        elif t < T(35.0): jp = dict(facing=0, exp='shock', look=(-1, 0), arms=((14, 20), (14, 20)))
        elif t < T(37.2): jp = dict(facing=0, exp='happy', look=(-1, 0.3), arms=((14, 20), (14, 20)), tilt=-5)
        else:
            u = ease((t - T(37.2)) / 0.3); jp = dict(facing=0, exp='happy', look=(-1, 0), arms=((lerp(14, 75, u), 15), (14, 20)))
    return (sx, 0, sz, sp), (jx, jy, jz, jp)

def draw_char(c, cam, x, y, z, p):
    if z - cam.z < 0.35: return None
    feet = cam.P((x, y, z)); sc = cam.f / max(0.3, z - cam.z) * 1.25 / B.HEIGHT
    c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
    B.draw(c, feet[0], feet[1], sc, **p)
    return B.head_point(feet[0], feet[1], sc), sc, list(B.HANDS)

def frame(t, strip_cache={}):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    cam = camera(t)
    (sx, sy, sz, sp), (jx, jy, jz, jp) = cast(t)
    if cam.x < 2.4:
        stairwell(c, cam, t); living(c, cam, t)
    else:
        living(c, cam, t); stairwell(c, cam, t)
    jake_in_stair = jx > 2.4
    if jake_in_stair and cam.x < 2.4: J = draw_char(c, cam, jx, jy, jz, jp)
    # shared wall (both floors) with the ground doorway; upper floor slab
    col = "#33467A" if cam.x < 2.4 else "#3B4C7E"
    box(c, cam, 2.35, 0, 1.0, 2.45, 2.7, 2.6, col, 5); box(c, cam, 2.35, 0, 3.5, 2.45, 2.7, 5.0, col, 5); box(c, cam, 2.35, 2.05, 2.6, 2.45, 2.7, 3.5, col, 5)
    box(c, cam, 2.35, 2.7, 1.0, 2.45, 5.6, 5.0, "#3B4C7E", 5)
    box(c, cam, -2.4, 2.7, 1.0, 2.45, 2.9, 5.0, "#1B1F2E", 4)
    S = draw_char(c, cam, sx, sy, sz, sp)
    if not (jake_in_stair and cam.x < 2.4): J = draw_char(c, cam, jx, jy, jz, jp)
    (sh, ssc, shands) = S if S else ((0, 0), 1, [])
    (jh, jsc, jhands) = J if J else ((0, 0), 1, [])
    # Santa's cookie (in hand while eating / sliding across at the end)
    if t < T(12.1) and shands:
        hx_, hy_ = shands[-1]; cookie(c, hx_, hy_ - 10 * ssc, 46 * ssc * 1.6, bite=min(1, t / 2) if t > T(6.0) else 0)
        if t < T(8.2) and int(t * 6) % 2: outline_text(c, "CRUNCH", hx_ + 120 * ssc, hy_ - 140 * ssc, 64, "#ffd23f", 8)
    if win(t, T(10.5), T(12.5)):
        for i in range(16):
            u = ((t - T(10.5)) * 1.2 + i * 0.13) % 1
            px = sh[0] + (i - 8) * 14 * ssc * 3; py = sh[1] + 80 * ssc + u * 500 * ssc
            c.arc(px, py, 7 * ssc * 3, 0, 6.3); c.set_source_rgb(*hx("#C9853F")); c.fill()
    if win(t, T(35.0), END):
        u = ease((t - T(35.2)) / 1.0); p0 = cam.P((-0.05, 0.42, 2.85)); p1 = cam.P((1.2, 0.42, 2.85)) if not jhands else jhands[0]
        if t > T(37.2) and jhands: p1 = jhands[0]
        cookie(c, lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), 46 * jsc * 1.6)
    # newspaper prop + push INTO the comic strip and back out
    z_in = ease((t - T(14.0)) / 0.55) * (1 - ease((t - T(31.0)) / 0.55))
    if win(t, T(12.6), T(31.9)) and shands and len(shands) >= 2:
        (ax, ay), (bx, by) = shands[0], shands[-1]
        nw = abs(bx - ax) + 160 * ssc; nh = nw * H / W; ncx, ncy = (ax + bx) / 2, min(ay, by) - nh * 0.45
        raise_k = ease((t - T(12.6)) / 0.4)
        ncy = lerp(ncy + nh * 0.6, ncy, raise_k)
        pan = 0.0
        for (t0, p_) in ((T(14.36), 0), (T(19.6), 1), (T(23.6), 2), (T(25.8), 3)):
            if t >= t0: pan = p_ - (1 - ease((t - t0) / 0.6)) if p_ > 0 else 0
        st_ = strip(t)
        sc_ = lerp(nw / W, 1.0, z_in)
        cx_ = lerp(ncx, W / 2, z_in); cy_ = lerp(ncy, H / 2, z_in)
        c.save(); c.translate(cx_, cy_); c.scale(sc_, sc_)
        c.rectangle(-W / 2, -H / 2, W, H); c.clip()
        c.set_source_surface(st_, -W / 2 - pan * W, -H / 2); c.paint()
        c.restore()
        c.save(); c.translate(cx_, cy_); c.scale(sc_, sc_); c.rectangle(-W / 2, -H / 2, W, H); c.restore()
        c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        if z_in > 0.9:
            if win(t, T(19.6), T(21.0)):
                k = min(1, (t - T(19.6)) / 0.2); c.save(); c.translate(W / 2 + 40, 1300); c.rotate(-0.18); c.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
                outline_text(c, "WRONG NUMBER!", 0, 0, 100, "#E23B3B", 12); c.restore()
            if win(t, T(24.6), T(25.8)): bubble(c, W / 2 + 60, 560, "...Santa? Uh... HO HO HO!", t - T(24.6), tail=(-80, 200), w=760, size=62)
            if win(t, T(26.0), T(28.0)): bubble(c, W / 2 + 120, 560, "He's flying over Canada right now!", t - T(26.0), tail=(-260, 420), w=760, size=58)
    # bubbles + reactions in the room
    if z_in < 0.5:
        if win(t, 0.3, T(2.4)): bubble(c, jh[0] + 160, jh[1] - 280, "zzz... huh?", t - 0.3, tail=(-80, 200), w=400, size=52, think=True)
        if win(t, T(2.9), T(4.3)): react(c, jh[0] + 110 * jsc, jh[1] - 150 * jsc, '!', (t - T(2.9)) / 1.3, 1.1)
        if win(t, T(8.2), T(9.4)): react(c, sh[0] + 140 * ssc, sh[1] - 170 * ssc, '!', (t - T(8.2)) / 1.2, 1.1)
        if win(t, T(9.8), T(11.2)): react(c, jh[0] + 110 * jsc, jh[1] - 160 * jsc, '!', (t - T(9.8)) / 1.4, 1.1)
        if win(t, T(9.8), T(11.0)):
            k = min(1, (t - T(9.8)) / 0.15); outline_text(c, "FREEZE!", W / 2, 560, 120 * (0.7 + 0.3 * k), "#7FD3FF", 12)
        if win(t, T(32.6), T(35.0)): bubble(c, sh[0] - 120, sh[1] - 330, "Shhh...", t - T(32.6), tail=(80, 200), w=360, size=64)
        if win(t, T(37.2), T(38.0)):
            mid = ((sh[0] + jh[0]) / 2, (sh[1] + jh[1]) / 2 + 180 * jsc); burst(c, mid[0], mid[1], (t - T(37.2)) / 0.8, r=220)
        if t > T(36.0): sparkles(c, jh[0], jh[1], t, n=5, spread=260)
    # tint + vignette
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.4)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for a, b, txt, colr in ((0.05, T(2.4), "3:00 AM", "#ffd23f"), (T(2.4), T(4.4), "CHRISTMAS EVE", "#ffffff"), (T(12.1), T(14.3), "NOT THE FIRST KID", "#ffd23f"),
                            (T(14.36), T(19.5), "1955", "#ffd23f"), (T(21.2), T(23.6), "SECRET MILITARY HOTLINE", "#ff6b5b"),
                            (T(28.2), T(31.5), "TRACKING SANTA EVER SINCE", "#ffd23f"), (T(37.25), T(38.05), "DEAL.", "#ffd23f"),
                            (T(38.05), END, "WHAT ARE YOU ASKING FOR?", "#ffd23f")):
        if a <= t < b: label(c, txt, t, a, colr, size=62 if len(txt) > 16 else 74 if len(txt) > 12 else 84)
    KEY = {'christmas', 'eve', 'crunch', 'santa', 'cookies', 'freezes', 'freeze', 'crumbs', 'first', 'nineteen', 'fifty-five', 'wrong', 'secret', 'military', 'radar', 'tracked', 'lips', 'cookie', 'deal'}
    for i, (w, a, b) in enumerate(WORDS):
        nxt = WORDS[i + 1][1] if i + 1 < len(WORDS) else END
        if a <= t < min(nxt, b + 0.5):
            k = min(1, (t - a) / 0.08); clean = w.strip('".,?!')
            outline_text(c, clean, W / 2, 1600 - 10 * (1 - k), 80, '#ffd23f' if clean.lower() in KEY else '#ffffff', 10); break
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 232, 0.18)

# ---------------- action sounds
SR = 48000; rng = np.random.default_rng(9)
def env(n, a=0.004, d=0.08):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)
def lp(x, k):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y
def crunch():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    x = rng.standard_normal(n) * (rng.random(n) < 0.08) * 3 + lp(rng.standard_normal(n), 0.4) * 0.4
    return x * np.exp(-tt / 0.12)
def tiptoe():
    n = int(0.07 * SR); return lp(rng.standard_normal(n), 0.25) * env(n, 0.001, 0.012) * 1.2
def stair_creak():
    n = int(0.35 * SR); tt = np.arange(n) / SR; f = 210 + 50 * np.sin(2 * np.pi * 3 * tt)
    saw = ((np.cumsum(f) / SR) % 1) * 2 - 1
    return lp(saw, 0.1) * np.minimum(1, tt / 0.02) * np.minimum(1, (0.35 - tt) / 0.1) * 0.35
def fire(d):
    n = int(d * SR); x = lp(rng.standard_normal(n), 0.05) * 0.3 + rng.standard_normal(n) * (rng.random(n) < 0.002) * 1.5
    return x
def ring(d=0.9):
    n = int(d * SR); tt = np.arange(n) / SR
    bell = (np.sin(2 * np.pi * 1180 * tt) + 0.6 * np.sin(2 * np.pi * 1420 * tt)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * tt)))
    return bell * np.minimum(1, (d - tt) / 0.05) * 0.25
def ping():
    n = int(0.6 * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * 1320 * tt) * np.exp(-tt / 0.15) * 0.3
def rustle(d=0.6):
    n = int(d * SR); tt = np.arange(n) / SR
    return (lp(rng.standard_normal(n), 0.5) - lp(rng.standard_normal(n), 0.1)) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tt)) ** 2 * np.minimum(1, (d - tt) / 0.2) * 0.5
def slide(d=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; return lp(rng.standard_normal(n), 0.15) * np.minimum(1, tt / 0.1) * np.minimum(1, (d - tt) / 0.2) * 0.3
def bump():
    n = int(0.12 * SR); return lp(rng.standard_normal(n), 0.1) * env(n, 0.002, 0.03) * 2.5
def put(buf, at, s, g):
    i = int(at * SR); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g
def sounds():
    buf = np.zeros(int((END + 1) * SR))
    put(buf, T(2.85), crunch(), 0.35)
    for k in range(12):
        tt = T(4.45) + k * 0.26
        if tt < T(7.6): put(buf, tt, tiptoe(), 0.22)
        if k % 3 == 0 and tt < T(6.7): put(buf, tt, stair_creak(), 0.25)
    put(buf, T(6.0), fire(12.0), 0.08); put(buf, T(31.5), fire(6.0), 0.08)
    for tt in (T(6.4), T(7.0)): put(buf, tt, crunch(), 0.3)
    put(buf, T(12.7), rustle(0.7), 0.3)
    for tt in (T(21.1), T(22.2)): put(buf, tt, ring(0.8), 1.0)
    for k in range(4): put(buf, T(26.0) + k * 1.2, ping(), 0.6)
    put(buf, T(31.1), rustle(0.6), 0.3)
    put(buf, T(35.2), slide(1.1), 0.5)
    put(buf, T(37.25), bump(), 0.4)
    return buf[:int(END * SR)].astype(np.float32)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/You Just Caught Santa.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    from scipy.io import wavfile
    wavfile.write('/tmp/santa_fx.wav', SR, sounds())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/home/claude/santa/vo.wav', '-i', '/tmp/santa_fx.wav', '-filter_complex',
                    '[0]loudnorm=I=-15:TP=-1.5,apad,atrim=0:%s[v];[1]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89' % END, '-ar', '48000', '/tmp/santa_mix.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/santa_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', str(END), out], stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
