"""Your Dog Can Talk For One Day, NEW STYLE: one continuous shot through the house as the day goes by.
Bean Jake + bean dog, speech/thought bubbles, time labels, effects, action sounds, captions."""
import sys, math, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
import room25 as R
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B, dog_bean as D
from polish import grade, bloom
from fx import outline_text, react, hearts_float, sparkles
J = '/home/claude/watchlumo-studio/jobs/2026-12-24-dog/'
WORDS = json.load(open(J + 'words.json')); END = 34.6
VO = '/home/claude/dogb/vo.wav'
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def win(t, a, b): return a <= t < b
BOFF = 7.45                     # bedroom (room25) shifted right by this much
HX0, HX1 = 2.45, 5.0            # hallway

class Shift:                    # a camera that sees a room as if it were moved right by dx
    def __init__(s, cam, dx): s.x, s.y, s.z, s.f, s.cam, s.dx = cam.x - dx, cam.y, cam.z, cam.f, cam, dx
    def P(s, p): return s.cam.P((p[0] + s.dx, p[1], p[2]))

# ---------------- sets
def sky_cols(t):
    if t < 16: return "#8EC9F2", "#D6EEFB"
    return "#F2A25C", "#FBD9A0"

def living(c, cam, t):
    RX, RZ, RH = 2.4, 5.0, 2.7
    poly(c, cam, [(-RX, 0, RZ), (RX, 0, RZ), (RX, RH, RZ), (-RX, RH, RZ)], hx("#8DB596"))
    poly(c, cam, [(-RX, RH, -3), (RX, RH, -3), (RX, RH, RZ), (-RX, RH, RZ)], hx("#F3EEE2"))
    poly(c, cam, [(-RX, 0, -3), (-RX, 0, RZ), (-RX, RH, RZ), (-RX, RH, -3)], hx("#7AA384"))
    poly(c, cam, [(-RX, 0, -3), (RX, 0, -3), (RX, 0, RZ), (-RX, 0, RZ)], hx("#C99A6B"))
    c.set_line_width(2.5); c.set_source_rgba(*hx("#9C7148"), 0.6)
    for i in range(-12, 13):
        a = cam.P((i * 0.2, 0, -3)); b = cam.P((i * 0.2, 0, RZ)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    # wallpaper stripes
    for i in range(-11, 12):
        x = i * 0.22; poly(c, cam, [(x, 0.12, RZ - 0.002), (x + 0.07, 0.12, RZ - 0.002), (x + 0.07, RH, RZ - 0.002), (x, RH, RZ - 0.002)], hx("#7FAA89"), ol=False)
    box(c, cam, -RX, 0, RZ - 0.04, RX, 0.12, RZ, "#F4F1EA", 3)
    # big window (sky by time of day) + sun beam
    top, bot = sky_cols(t); wx0, wx1, wy0, wy1 = -0.95, 0.95, 0.95, 2.2
    q = [cam.P((wx0, wy0, RZ)), cam.P((wx1, wy0, RZ)), cam.P((wx1, wy1, RZ)), cam.P((wx0, wy1, RZ))]
    g = cairo.LinearGradient(0, q[2][1], 0, q[0][1]); g.add_color_stop_rgb(0, *hx(top)); g.add_color_stop_rgb(1, *hx(bot))
    c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.set_source(g); c.fill()
    c.save(); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.clip()
    for i in range(6):
        x = -1.6 + i * 0.6; h = 1.3 + 0.3 * ((i * 53) % 4) / 4
        poly(c, cam, [(x, 0.6, RZ + 3), (x + 0.5, 0.6, RZ + 3), (x + 0.5, h, RZ + 3), (x, h, RZ + 3)], hx("#E9B78F" if i % 2 else "#D99B7A"), lw=3)
        poly(c, cam, [(x - 0.03, h, RZ + 3), (x + 0.53, h, RZ + 3), (x + 0.25, h + 0.25, RZ + 3)], hx("#B85C4A"), lw=3)
    for i in range(4):
        p = cam.P((-1.3 + i * 0.9, 0.95, RZ + 1.5)); r = cam.f * 0.28 / max(0.3, RZ + 1.5 - cam.z)
        c.arc(p[0], p[1], r, 0, 6.3); c.set_source_rgb(*hx("#5FA857")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.restore()
    for a0, a1, b0, b1 in ((wx0 - 0.06, wx1 + 0.06, wy1, wy1 + 0.06), (wx0 - 0.06, wx1 + 0.06, wy0 - 0.06, wy0), (wx0 - 0.06, wx0, wy0, wy1), (wx1, wx1 + 0.06, wy0, wy1), (-0.02, 0.02, wy0, wy1)):
        box(c, cam, a0, b0, RZ - 0.06, a1, b1, RZ, "#F4F1EA", 3)
    box(c, cam, wx0 - 0.15, wy0 - 0.1, RZ - 0.22, wx1 + 0.15, wy0 - 0.04, RZ, "#F4F1EA", 3)
    beam = [(wx0, 0.004, RZ - 0.25), (wx1, 0.004, RZ - 0.25), (wx1 - 0.5, 0.004, RZ - 2.8), (wx0 - 0.7, 0.004, RZ - 2.8)]
    poly(c, cam, beam, (1, 0.95, 0.75) if t < 16 else (1, 0.75, 0.45), ol=False, a=0.22)
    # sofa (left), coffee table, TV (right), lamp, plant in the corner, frames, clock
    box(c, cam, -2.35, 0, 3.4, -1.1, 0.42, 4.95, "#D9604A")
    box(c, cam, -2.35, 0.42, 4.6, -1.1, 0.95, 4.95, "#C24E3B")
    box(c, cam, -2.35, 0.42, 3.4, -2.05, 0.7, 4.95, "#C24E3B"); box(c, cam, -1.4, 0.42, 3.4, -1.1, 0.7, 4.95, "#C24E3B")
    box(c, cam, -2.0, 0.42, 3.6, -1.45, 0.52, 4.55, "#E57562", 3)
    box(c, cam, -1.95, 0.52, 4.35, -1.55, 0.78, 4.6, "#F2C94C", 3)                         # cushion
    box(c, cam, 1.2, 0, 4.4, 2.3, 0.5, 4.95, "#7A5236")                                       # tv unit
    box(c, cam, 1.3, 0.5, 4.75, 2.2, 1.12, 4.82, "#22252E")
    box(c, cam, 1.35, 0.55, 4.74, 2.15, 1.07, 4.75, "#3D5A80", 2)
    box(c, cam, -0.6, 0, 2.6, 0.6, 0.32, 3.4, "#9C6B3E")                                      # coffee table
    box(c, cam, -0.3, 0.32, 2.85, 0.0, 0.42, 3.1, "#F4F1EA", 3)                               # mug
    # dog bed
    poly(c, cam, [(-1.0, 0.005, 3.7), (-0.2, 0.005, 3.7), (-0.2, 0.005, 4.4), (-1.0, 0.005, 4.4)], hx("#5B7DB1"), lw=4)
    box(c, cam, -1.0, 0, 3.7, -0.2, 0.14, 3.78, "#4A6A9C", 3)
    # plant in the far-left corner
    box(c, cam, -2.2, 0, 1.85, -1.7, 0.45, 2.35, "#C0663A", 5)
    for i in range(7):
        a = -0.9 + i * 0.3; base = cam.P((-1.95, 0.45, 2.1)); tip = cam.P((-1.95 + 0.45 * math.sin(a), 0.45 + 0.8 * math.cos(a * 0.7), 2.1))
        c.move_to(*base); c.curve_to(base[0], base[1] - 50, tip[0], tip[1] + 30, *tip)
        c.set_source_rgb(*hx("#3E9B5A")); c.set_line_width(cam.f * 0.08 / max(0.3, 2.1 - cam.z)); c.set_line_cap(1); c.stroke()
    for z0, z1, y0, y1, col in ((1.8, 2.6, 1.3, 1.9, "#F2C94C"), (3.0, 3.6, 1.4, 2.0, "#5FA8D3")):
        poly(c, cam, [(-RX + 0.01, y0, z0), (-RX + 0.01, y0, z1), (-RX + 0.01, y1, z1), (-RX + 0.01, y1, z0)], hx("#F4F1EA"), lw=4)
        poly(c, cam, [(-RX + 0.012, y0 + 0.06, z0 + 0.06), (-RX + 0.012, y0 + 0.06, z1 - 0.06), (-RX + 0.012, y1 - 0.06, z1 - 0.06), (-RX + 0.012, y1 - 0.06, z0 + 0.06)], hx(col), lw=3)
    # wall clock: the hands run with the story (8am .. 3pm)
    hrs = 8 if t < 9.6 else 10 if t < 12.8 else 12 if t < 16.3 else 15
    p = cam.P((1.75, 2.15, 4.99)); r = cam.f * 0.2 / max(0.3, 4.99 - cam.z)
    c.arc(*p, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for a, L in ((hrs / 12 * 2 * math.pi, 0.5), (0.0, 0.75)):
        c.move_to(*p); c.line_to(p[0] + r * L * math.sin(a), p[1] - r * L * math.cos(a)); c.set_line_width(6); c.set_line_cap(1); c.stroke()

def hall(c, cam, t, door):
    Y = "#E8D3A8"
    poly(c, cam, [(HX0, 0, 5), (HX1, 0, 5), (HX1, 2.7, 5), (HX0, 2.7, 5)], hx(Y))
    poly(c, cam, [(HX0, 2.7, -3), (HX1, 2.7, -3), (HX1, 2.7, 5), (HX0, 2.7, 5)], hx("#F3EEE2"))
    for i in range(int((HX1 - HX0) / 0.25) + 1):
        for j in range(32):
            x0 = HX0 + i * 0.25; z0 = -3 + j * 0.25
            poly(c, cam, [(x0, 0, z0), (min(HX1, x0 + 0.25), 0, z0), (min(HX1, x0 + 0.25), 0, z0 + 0.25), (x0, 0, z0 + 0.25)], hx("#B5462F") if (i + j) % 2 else hx("#E9DCC6"), ol=False)
    box(c, cam, HX0, 0, 4.96, HX1, 0.12, 5.0, "#F4F1EA", 3)
    # outside through the front door
    dx0, dx1 = 3.3, 4.2
    if door > 0:
        top, bot = sky_cols(t)
        q = [cam.P((dx0, 0, 5)), cam.P((dx1, 0, 5)), cam.P((dx1, 2.05, 5)), cam.P((dx0, 2.05, 5))]
        c.save(); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.clip()
        g = cairo.LinearGradient(0, q[2][1], 0, q[0][1]); g.add_color_stop_rgb(0, *hx(top)); g.add_color_stop_rgb(1, *hx(bot)); c.set_source(g); c.paint()
        poly(c, cam, [(2.0, 0, 6), (5.5, 0, 6), (5.5, 0, 14), (2.0, 0, 14)], hx("#BDB7AA"), ol=False)
        poly(c, cam, [(2.0, 0.01, 6), (5.5, 0.01, 6), (5.5, 0.01, 7.2), (2.0, 0.01, 7.2)], hx("#6EAE5C"), ol=False)
        for i in range(4):
            x = 1.8 + i * 1.3
            poly(c, cam, [(x, 0, 12), (x + 1.1, 0, 12), (x + 1.1, 1.8, 12), (x, 1.8, 12)], hx(["#E9B78F", "#9CC4E4", "#F2D16B", "#D99B7A"][i]), lw=3)
            poly(c, cam, [(x - 0.05, 1.8, 12), (x + 1.15, 1.8, 12), (x + 0.55, 2.4, 12)], hx("#8C4B3C"), lw=3)
        if win(t, 9.9, 12.9):        # neighbours laughing at what he tells them
            for k, (nx, col) in enumerate(((3.45, "#5FA8D3"), (4.05, "#8E6CC8"))):
                np_ = cam.P((nx, 0, 8.0)); sc = cam.f / max(0.3, 8.0 - cam.z) * 1.2 / B.HEIGHT
                st = dict(B.JAKE, top=col, top_d=col, hair="#2E2A26" if k else "#C9A24A")
                B.draw(c, np_[0], np_[1], sc, facing=0, exp='happy', arms=((20 + 10 * math.sin(t * 18 + k), 30), (20, 40)), tilt=8 * math.sin(t * 9 + k), st=st)
        c.restore()
    # door frame + door (opens inward to the right)
    for a0, a1, b0, b1 in ((dx0 - 0.07, dx1 + 0.07, 2.05, 2.12), (dx0 - 0.07, dx0, 0, 2.05), (dx1, dx1 + 0.07, 0, 2.05)):
        box(c, cam, a0, b0, 4.93, a1, b1, 5.0, "#F4F1EA", 3)
    a = math.radians(80 * door); ex, ez = dx1 - 0.9 * math.cos(a), 5.0 - 0.9 * math.sin(a)
    poly(c, cam, [(dx1, 0.01, 5.0), (ex, 0.01, ez), (ex, 2.04, ez), (dx1, 2.04, 5.0)], hx("#2E6E8E"), lw=5)
    kn = cam.P((dx1 + (ex - dx1) * 0.88, 1.0, 5.0 + (ez - 5.0) * 0.88)); c.arc(*kn, 8, 0, 6.3); c.set_source_rgb(*hx("#F2C14E")); c.fill()
    poly(c, cam, [(dx0 - 0.1, 0.004, 4.2), (dx1 + 0.1, 0.004, 4.2), (dx1 + 0.1, 0.004, 4.85), (dx0 - 0.1, 0.004, 4.85)], hx("#7A5A3A"), lw=3)
    # coat hooks + shoes + side table
    for i, col in enumerate(("#D9604A", "#5FA8D3")):
        box(c, cam, 2.7 + i * 0.25, 1.1, 4.82, 2.9 + i * 0.25, 1.75, 4.95, col, 3)
    box(c, cam, 2.6, 1.78, 4.9, 3.15, 1.82, 5.0, "#7A5236", 2)
    box(c, cam, 4.45, 0, 4.4, 4.95, 0.75, 4.95, "#9C6B3E")
    box(c, cam, 4.55, 0.75, 4.55, 4.8, 0.95, 4.8, "#5FA857", 3)

def shared_wall(c, cam, x, col_l, col_r, dz0=2.6, dz1=3.5):
    col = col_l if cam.x < x else col_r
    box(c, cam, x - 0.05, 0, 1.0, x + 0.05, 2.7, dz0, col, 5)
    box(c, cam, x - 0.05, 0, dz1, x + 0.05, 2.7, 5.0, col, 5)
    box(c, cam, x - 0.05, 2.05, dz0, x + 0.05, 2.7, dz1, col, 5)
    box(c, cam, x - 0.05, 2.05, dz0 - 0.04, x + 0.06, 2.12, dz1 + 0.04, "#F4F1EA", 3)

# ---------------- characters / props
def bubble(c, x, y, text, k, tail=(0, 0), w=640, size=58, col=(1, 1, 1), think=False):
    if k <= 0: return
    s = 0.55 + 0.45 * min(1, k * 4) + 0.06 * math.sin(min(1, k * 4) * math.pi)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size)
    words = text.split(); lines = []; cur = ""
    for wd in words:
        tryl = (cur + " " + wd).strip()
        if c.text_extents(tryl)[4] > w - 60 and cur: lines.append(cur); cur = wd
        else: cur = tryl
    lines.append(cur)
    bw = max(c.text_extents(l)[4] for l in lines) + 70; bh = len(lines) * size * 1.18 + 44
    tx, ty = tail
    if think:
        for i, r in enumerate((10, 16)):
            c.arc(tx * (0.45 + 0.25 * i), ty * (0.45 + 0.25 * i) + bh * 0.1, r, 0, 6.3); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    else:
        c.move_to(-26, bh / 2 - 8); c.line_to(tx, ty); c.line_to(26, bh / 2 - 8); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    R.rrect = None
    r_ = 36; x0, y0, x1, y1 = -bw / 2, -bh / 2, bw / 2, bh / 2
    c.new_sub_path(); c.arc(x1 - r_, y0 + r_, r_, -math.pi / 2, 0); c.arc(x1 - r_, y1 - r_, r_, 0, math.pi / 2); c.arc(x0 + r_, y1 - r_, r_, math.pi / 2, math.pi); c.arc(x0 + r_, y0 + r_, r_, math.pi, 1.5 * math.pi); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(-24, bh / 2 - 9); c.line_to(24, bh / 2 - 9); c.set_source_rgb(*col); c.set_line_width(10); c.stroke() if not think else None
    for i, l in enumerate(lines):
        e = c.text_extents(l); c.move_to(-e[4] / 2, -bh / 2 + 22 + size * 0.92 + i * size * 1.18); c.set_source_rgb(*INK); c.show_text(l)
    c.restore()

def notes(c, x, y, t, n=4):
    for i in range(n):
        ph = (t * 0.9 + i / n) % 1
        px = x + 160 * ph + 40 * math.sin(ph * 6 + i); py = y - 220 * ph
        a = math.sin(ph * math.pi)
        c.save(); c.translate(px, py); c.rotate(0.3 * math.sin(i))
        c.arc(0, 0, 16, 0, 6.3); c.set_source_rgba(*INK, a); c.fill()
        c.move_to(14, 0); c.line_to(14, -55); c.line_to(36, -45); c.set_line_width(7); c.stroke(); c.restore()

def squirrel(c, x, y, sc, k, t):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.move_to(30, 10); c.curve_to(110, -20, 90, -140, 40, -120); c.curve_to(70, -90, 60, -30, 20, -20)
    from bean import stroke_fill
    stroke_fill(c, hx("#A8653A"), 6)
    c.save(); c.scale(1, 1.2); c.arc(0, -20, 36, 0, 6.3); c.restore(); stroke_fill(c, hx("#C27A46"), 6)
    c.arc(0, -78, 30, 0, 6.3); stroke_fill(c, hx("#C27A46"), 6)
    for s in (-1, 1):
        c.arc(s * 20, -104, 9, 0, 6.3); stroke_fill(c, hx("#C27A46"), 4)
        c.arc(s * 11, -82, 6, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    c.arc(0, -70, 5, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    wv = math.sin(t * 12) * 0.5
    c.move_to(-24, -40); c.line_to(-46, -70 + 10 * wv); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    c.restore()

def ball(c, x, y, r):
    c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*hx("#E24A3B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(x - r * 0.3, y - r * 0.3, r * 0.25, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6); c.fill()

def label(c, txt, t, a, col="#ffd23f", y=250, size=84):
    k = min(1, (t - a) / 0.14); s = 0.75 + 0.25 * k + 0.08 * math.sin(k * math.pi)
    c.save(); c.translate(W / 2, y); c.scale(s, s)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt); w = e[4] + 80
    c.rectangle(-w / 2, -size * 0.95, w, size * 1.4); c.set_source_rgba(0.08, 0.1, 0.25, 0.92); c.fill(); c.restore()
    outline_text(c, txt, W / 2, y, size * s, col, 9)

# ---------------- camera path (one shot)
KEYS = [(0.0, -0.15, 0.75, 1.45, 1150), (2.4, 0.0, 1.05, 0.6, 1100), (4.7, 0.1, 1.05, 0.4, 1100), (9.4, 0.25, 1.0, 0.9, 1120),
        (10.3, 3.35, 1.15, 1.8, 1100), (12.8, 3.6, 1.15, 2.0, 1100), (15.9, 3.7, 1.1, 1.7, 1080), (16.8, -0.9, 1.0, -0.5, 1100),
        (20.3, -1.1, 0.95, -0.2, 1120), (21.8, -0.95, 0.85, 0.2, 1150), (25.6, -0.95, 0.8, 0.5, 1150), (27.2, 5.6, 1.05, 0.0, 1100), (28.4, 5.75, 1.0, 0.4, 1120),
        (31.8, 5.8, 0.95, 0.95, 1180), (END, 5.75, 1.05, 0.1, 1050)]
def camera(t):
    for (t0, *a), (t1, *b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return Cam(*[x + (y - x) * u for x, y in zip(a, b)])
    return Cam(*KEYS[-1][1:])

def talk(t, spans):
    for a, b in spans:
        if a <= t < b: return 0.5 + 0.5 * math.sin(t * 26)
    return 0.0

def cast(t):
    """returns list of (x, z, drawfn) for this frame."""
    out = []
    # ---- the dog
    dspans = [(5.7, 9.3), (13.4, 14.7), (15.2, 16.1), (16.4, 18.2), (19.4, 20.4), (29.5, 31.9)]
    if t < 9.7:
        dx, dz = -0.15, 2.25
        exp = 'shock' if t < 1.2 else 'smug' if win(t, 2.6, 4.8) or win(t, 7.8, 9.6) else 'idle'
        d = dict(pose='sit', exp=exp, talk=talk(t, dspans + [(0.4, 1.2)]), wag=t, look=(1, 0) if t > 4.8 else (0, 0), tilt=-6 if exp == 'smug' else 0)
    elif t < 16.3:
        dx, dz = 3.75, 4.0
        if t < 10.3:
            u = ease((t - 9.7) / 0.6); dx, dz = lerp(-0.15, 3.75, u), lerp(2.25, 4.0, u)
            d = dict(pose='stand', facing=1, wag=t, hop=12 * abs(math.sin(t * 12)))
        elif t < 12.8:
            d = dict(pose='sit', exp='happy' if (t * 3) % 1 < 0.5 else 'idle', talk=0.5 + 0.5 * math.sin(t * 30), wag=t, tilt=10 * math.sin(t * 6))
        elif t < 14.8:
            d = dict(pose='sit', exp='happy', talk=talk(t, dspans), wag=t * 1.6, tilt=-8)
        else:
            d = dict(pose='stand', facing=1, exp='angry', talk=1.0 if (t * 6) % 1 < 0.5 else 0.2, wag=t, hop=18 * abs(math.sin(t * 10)))
    elif t < 25.9:
        if t < 16.9:
            u = ease((t - 16.3) / 0.6); dx, dz = lerp(3.75, -1.45, u), lerp(4.0, 1.9, u)
            d = dict(pose='stand', facing=-1, wag=t, hop=10 * abs(math.sin(t * 12)))
        elif t < 20.5:
            dx, dz = -1.45, 1.9
            d = dict(pose='stand', facing=-1, exp='angry' if t < 18.7 else 'smug', talk=1.0 if (t < 18.4 and (t * 5) % 1 < 0.5) else talk(t, dspans) * 0.6, wag=t, hop=10 * abs(math.sin(t * 9)) if t < 18.4 else 0)
        else:
            dx, dz = -1.15, 2.0
            d = dict(pose='sit', exp='shock' if win(t, 24.3, 25.4) else 'happy', wag=t, tilt=8 * math.sin(t * 2), look=(0, -1))
    else:
        dx, dz = 6.05, 2.35
        if t < 27.0:
            d = dict(pose='stand', facing=1, wag=t, hop=12 * abs(math.sin(t * 12)))
            u = ease((t - 25.9) / 1.1); dx, dz = lerp(-1.15, 6.05, u), lerp(2.0, 2.35, u)
        else:
            d = dict(pose='sit', exp='idle' if t < 29.4 else 'happy', look=(1, -0.2), talk=talk(t, dspans), wag=t * (2 if t > 31.9 else 0.6), tilt=-8 if t > 29.4 else 0)
    out.append((dx, dz, ('dog', d)))
    # ---- Jake
    if t < 9.7:
        jx, jz = 0.75, 2.55
        if t < 1.2: p = dict(facing=0, exp='shock', arms=((130, 30), (130, 30)))
        elif t < 4.8: p = dict(facing=0, exp='worried', look=(-1, 0.3), arms=((14, 20), (14, 20)), tilt=5)
        elif t < 6.6: p = dict(facing=0, exp='happy', look=(-1, 0), arms=((14, 20), (25 + 120 * ease((t - 5.6) / 0.5) * (1 - ease((t - 6.2) / 0.3)), 20)), tilt=4)
        else: p = dict(facing=0, exp='worried', look=(-1, 0.3), arms=((14, 20), (40, 70)), tilt=-6, blush=True)
    elif t < 16.3:
        jx, jz = 2.9, 3.4
        if t < 10.4:
            u = ease((t - 9.7) / 0.7); jx, jz = lerp(0.75, 2.9, u), lerp(2.55, 3.4, u)
            ph = 2 * math.pi * t; p = dict(facing=1, walk=ph, arms=((6 + 9 * math.sin(ph), 22), (6 - 9 * math.sin(ph), 22)), exp='worried', look=(1, 0))
        elif t < 12.8: p = dict(facing=0, exp='worried', look=(1, 0), arms=((60, 90), (60, 90)), tilt=-8, blush=True)
        else: p = dict(facing=0, exp='shock' if t > 14.8 else 'idle', look=(1, 0), arms=((14, 20), (14, 20)) if t < 14.8 else ((110, 30), (110, 30)))
    elif t < 25.9:
        jx, jz = -0.25, 2.3
        if t < 17.0:
            u = ease((t - 16.3) / 0.7); jx, jz = lerp(2.9, -0.25, u), lerp(3.4, 2.3, u)
            ph = 2 * math.pi * t; p = dict(facing=-1, walk=ph, arms=((6 + 9 * math.sin(ph), 22), (6 - 9 * math.sin(ph), 22)), exp='idle', look=(-1, 0))
        elif t < 18.7: p = dict(facing=0, exp='worried', look=(-1, 0), arms=((14, 20), (60, 100)), tilt=6)
        elif t < 20.5: p = dict(facing=0, exp='shock', look=(-1, 0.2), arms=((14, 20), (14, 20)))
        else: p = dict(facing=0, exp='happy', look=(-1, 0), arms=((14, 20), (14, 20)), tilt=4)
    else:
        jx, jz = 5.55, 2.45
        if t < 27.2:
            u = ease((t - 25.9) / 1.3); jx, jz = lerp(-0.25, 5.55, u), lerp(2.4, 2.45, u)
            ph = 2 * math.pi * t; p = dict(facing=1, walk=ph, arms=((6 + 9 * math.sin(ph), 22), (6 - 9 * math.sin(ph), 22)), exp='idle', look=(1, 0))
        elif t < 29.4: p = dict(facing=0, exp='idle', look=(1, 0.2), arms=((14, 20), (14, 20)))
        elif t < 31.9: p = dict(facing=0, exp='happy', look=(1, 0), arms=((14, 20), (14, 20)), tilt=5, tear=True)
        else: p = dict(facing=0, exp='happy', look=(0, 0), arms=((14, 20), (140, 30)), tilt=5)
    out.append((jx, jz, ('jake', p)))
    # ---- mailman (noon)
    if win(t, 12.8, 16.0):
        if t < 15.0: mx, mz = 3.75, 5.6
        else: u = ease((t - 15.0) / 0.8); mx, mz = 3.75 + 2.2 * u, 5.6 + 1.2 * u
        out.append((mx, mz, ('mail', dict(facing=0 if t < 15.0 else 1, exp='happy' if t < 14.8 else 'shock', walk=(2 * math.pi * t * 1.6) if t > 15.0 else None,
                                         arms=((14, 20), (60, 70)) if t < 14.8 else ((140, 20), (140, 20)),
                                         st=dict(B.JAKE, top='#2E5C9A', top_d='#244A7E', hair='#3A2A22')))))
    return out

JHANDS = []
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    cam = camera(t)
    door = ease((t - 9.9) / 0.4) * (1 - ease((t - 16.2) / 0.4))
    bcam = Shift(cam, BOFF)
    rooms = [(0.0, lambda: living(c, cam, t)), ((HX0 + HX1) / 2, lambda: hall(c, cam, t, door)),
             (BOFF, lambda: R.room(c, bcam, t, right=True, left=False))]
    for _, f_ in sorted(rooms, key=lambda r: -abs(r[0] - cam.x)): f_()
    walls = [(2.4, "#8DB596", "#E8D3A8"), (5.0, "#E8D3A8", "#3E5C9A")]
    people = cast(t)
    def room_of(x): return 0 if x < 2.4 else 1 if x < 5.0 else 2
    camroom = room_of(cam.x)
    def draw_person(x, z, kind, p):
        if z - cam.z < 0.35: return
        feet = cam.P((x, 0, z)); k = cam.f / max(0.3, z - cam.z)
        if kind == 'dog':
            sc = k * 0.62 / D.HEIGHT_SIT
            c.save(); c.translate(feet[0], feet[1] + 3); c.scale(sc * 110, sc * 18); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.25); c.fill()
            D.draw(c, feet[0], feet[1], sc, **p)
        else:
            sc = k * 1.25 / B.HEIGHT
            c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
            q = dict(p); blush = q.pop('blush', False); tear = q.pop('tear', False)
            B.draw(c, feet[0], feet[1], sc, **q)
            if kind == 'jake': JHANDS[:] = list(B.HANDS)
            hp = B.head_point(feet[0], feet[1], sc)
            if blush:
                for s_ in (-1, 1): c.save(); c.translate(hp[0] + s_ * 55 * sc, hp[1] + 40 * sc); c.scale(1, 0.55); c.arc(0, 0, 26 * sc, 0, 6.3); c.restore(); c.set_source_rgba(1, 0.4, 0.45, 0.55); c.fill()
            if tear:
                c.save(); c.translate(hp[0] + 40 * sc, hp[1] + 30 * sc + 30 * sc * ((t * 0.8) % 1)); c.scale(sc, sc)
                c.move_to(0, -18); c.curve_to(12, 0, 12, 12, 0, 14); c.curve_to(-12, 12, -12, 0, 0, -18); c.set_source_rgb(*hx("#7FD3FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    behind, front = [], []
    for x, z, (kind, p) in people:
        (front if room_of(x) == camroom or kind == 'mail' else behind).append((z, x, kind, p))
    for z, x, kind, p in sorted(behind, key=lambda a: -a[0]): draw_person(x, z, kind, p)
    for wx, cl, cr in sorted(walls, key=lambda w_: -abs(w_[0] - cam.x)): shared_wall(c, cam, wx, cl, cr)
    if camroom == 2 or cam.x > 4: R.lights(c, bcam, t)
    for z, x, kind, p in sorted(front, key=lambda a: -a[0]):
        if kind == 'mail': continue
        draw_person(x, z, kind, p)
    # mailman is outside the door: only visible through it (drawn into the doorway region)
    for x, z, (kind, p) in people:
        if kind == 'mail':
            dq = [cam.P((3.3, 0, 5)), cam.P((4.2, 0, 5)), cam.P((4.2, 2.05, 5)), cam.P((3.3, 2.05, 5))]
            c.save(); c.move_to(*dq[0]); [c.line_to(*v) for v in dq[1:]]; c.close_path(); c.clip(); draw_person(x, z, 'jake', p); c.restore()
            if t < 15.0: pass
            else:
                for i in range(5):           # dropped letters fluttering
                    ph = (t - 15.0) * 1.4 + i * 0.2; lp = cam.P((3.6 + 0.15 * i, max(0.02, 1.2 - ph * 0.9), 4.8 - 0.1 * i))
                    c.save(); c.translate(*lp); c.rotate(ph * 3 + i); c.rectangle(-22, -14, 44, 28); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    # bubbles, props, effects in screen space
    def hp_of(kind):
        for x, z, (k2, p) in people:
            if k2 == kind:
                feet = cam.P((x, 0, z)); k = cam.f / max(0.3, z - cam.z)
                if kind == 'dog': return D.head_point(feet[0], feet[1], k * 0.62 / D.HEIGHT_SIT, p.get('pose', 'sit'), p.get('facing', 0)), k * 0.62 / D.HEIGHT_SIT
                return B.head_point(feet[0], feet[1], k * 1.25 / B.HEIGHT), k * 1.25 / B.HEIGHT
    (dh, dsc), (jh, jsc) = hp_of('dog'), hp_of('jake')
    def dsay(txt, a, b, dx=0, dy=-330, w=680, **kw):
        if a <= t < b: bubble(c, min(W - 300, max(300, dh[0] + dx)), dh[1] + dy, txt, (t - a), tail=(-dx * 0.6, -dy - 140), w=w, **kw)
    dsay("HELLO.", 0.35, 2.4)
    dsay("FINALLY.", 2.9, 4.6)
    dsay("We need to talk about the fake ball throw.", 5.7, 7.85, dx=60)
    dsay("I know. I've ALWAYS known.", 7.85, 9.5, dx=60)
    dsay("EVERYONE! HE SINGS IN THE SHOWER!", 10.4, 12.8, dx=-40, dy=-360)
    dsay("Sorry, mailman.", 13.4, 14.8, dx=60)
    dsay("...JK. WOOF WOOF!", 14.8, 16.2, dx=80)
    dsay("WOOF! WOOF!", 16.9, 18.6, dx=120, dy=-300)
    dsay("It isn't nothing.", 19.3, 20.5, dx=330, dy=-260)
    dsay("You always come back. That's my favorite part.", 29.5, 32.2, dx=-60, dy=-380)
    if win(t, 17.2, 18.7): bubble(c, min(W - 280, jh[0] + 60), jh[1] - 320, "Why do you bark at nothing?", t - 17.2, tail=(-60, 220), w=540, size=50, think=True)
    if win(t, 10.4, 12.8): notes(c, dh[0] + 60, dh[1] - 120, t)
    if win(t, 10.6, 12.8): react(c, jh[0] - 110 * jsc, jh[1] - 60 * jsc, 'sweat', (t - 10.6) % 1.0)
    if win(t, 6.7, 9.5): react(c, jh[0] - 110 * jsc, jh[1] - 40 * jsc, 'sweat', (t - 6.7) / 2.8)
    if win(t, 0.1, 1.2): react(c, jh[0] + 120 * jsc, jh[1] - 150 * jsc, '!', (t - 0.1) / 1.1, 1.2)
    if win(t, 13.4, 14.8): hearts_float(c, dh[0], dh[1] - 60, t - 13.4, n=4)
    if win(t, 29.6, 33.5): hearts_float(c, (dh[0] + jh[0]) / 2, dh[1] - 40, t - 29.6, n=6)
    if win(t, 14.85, 15.3): react(c, dh[0] + 100, dh[1] - 160, 'anger', (t - 14.85) / 0.45)
    if win(t, 4.8, 9.7) and JHANDS:
        hxp, hyp = JHANDS[-1]; ball(c, hxp, hyp - 14 * jsc, 30 * jsc * 1.3)
        if win(t, 5.7, 6.4): react(c, dh[0] + 140 * dsc, dh[1] - 120 * dsc, '?', (t - 5.7) / 0.7)
    # squirrel behind the plant (3pm reveal)
    if win(t, 19.4, 26.0):
        pp = cam.P((-1.9, 0.45, 2.2)); k = cam.f / max(0.3, 2.2 - cam.z)
        squirrel(c, pp[0] + 30 * ease((t - 19.4) / 0.3), pp[1] - 0.25 * k * ease((t - 19.4) / 0.3), k * 0.0016, 1, t)
    # 89 words floating round the dog
    if win(t, 21.9, 25.8):
        wl = ["WALK", "TREAT", "SIT", "BALL", "PARK", "DINNER", "GOOD BOY", "BATH"]
        for i, wd in enumerate(wl):
            a0 = 22.1 + i * 0.27
            if t < a0: continue
            ang = i / len(wl) * 2 * math.pi + t * 0.4; r = 300 + 20 * math.sin(t * 2 + i)
            k = min(1, (t - a0) / 0.15)
            outline_text(c, wd, dh[0] + r * math.cos(ang), dh[1] + 60 + 0.75 * r * math.sin(ang), 52 * (0.6 + 0.4 * k), "#E24A3B" if wd == "BATH" else "#ffffff", 8)
    # time-of-day grade
    tint = None
    if 16.3 <= t < 26.2: tint = (1.0, 0.62, 0.3, 0.12 * ease((t - 16.3) / 1.0))
    if tint:
        c.rectangle(0, 0, W, H); c.set_source_rgba(*tint); c.fill()
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.35)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # labels (top)
    for a, b, txt, col in ((0.05, 2.6, "YOUR DOG CAN TALK", "#ffd23f"), (2.6, 4.7, "FOR ONE DAY", "#ffffff"), (4.8, 9.6, "8:00 AM", "#ffd23f"),
                           (9.6, 12.8, "10:00 AM", "#ffd23f"), (12.8, 16.2, "12:00 PM", "#ffd23f"), (16.3, 20.4, "3:00 PM", "#ffd23f"),
                           (22.1, 25.8, "89 WORDS", "#ffd23f"), (25.9, 27.3, "11:59 PM", "#ffd23f"), (27.3, 29.4, "1 MINUTE LEFT", "#ff6b5b"),
                           (31.9, END, "WHAT WOULD YOUR PET SAY?", "#ffd23f")):
        if a <= t < b: label(c, txt, t, a, col, size=62 if len(txt) > 16 else 74 if len(txt) > 12 else 84)
    # captions (one word, key words yellow)
    KEY = {'dog', 'talk', 'day', 'years', 'fake', 'ball', 'street', 'shower', 'sorry', 'mailman', 'back', 'nothing', 'eighty', 'nine', 'words', 'minute', 'favorite', 'pet'}
    for i, (w, a, b) in enumerate(WORDS):
        nxt = WORDS[i + 1][1] if i + 1 < len(WORDS) else END
        if a <= t < min(nxt, b + 0.5):
            k = min(1, (t - a) / 0.08); clean = w.strip('".,?!')
            outline_text(c, clean, W / 2, 1560 - 10 * (1 - k), 80, '#ffd23f' if clean.lower() in KEY else '#ffffff', 10); break
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 232, 0.16)

# ---------------- action sounds
SR = 48000; rng = np.random.default_rng(5)
def env(n, a=0.004, d=0.08):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)
def lp(x, k):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y
def bark():
    n = int(0.22 * SR); tt = np.arange(n) / SR; f = 520 - 900 * tt
    tone = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * 0.3
    return lp(tone + 0.4 * rng.standard_normal(n), 0.25) * env(n, 0.005, 0.07)
def step():
    n = int(0.1 * SR); return lp(rng.standard_normal(n), 0.08) * env(n, 0.003, 0.025) * 3
def paws():
    n = int(0.06 * SR); return lp(rng.standard_normal(n), 0.3) * env(n, 0.001, 0.01)
def door_open():
    n = int(0.6 * SR); tt = np.arange(n) / SR; f = 180 + 60 * np.sin(2 * np.pi * 1.6 * tt)
    saw = ((np.cumsum(f) / SR) % 1) * 2 - 1
    return lp(saw, 0.12) * np.minimum(1, tt / 0.05) * np.minimum(1, (0.6 - tt) / 0.2) * 0.5
def rustle(d=0.8):
    n = int(d * SR); tt = np.arange(n) / SR
    return (lp(rng.standard_normal(n), 0.5) - lp(rng.standard_normal(n), 0.1)) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tt)) ** 2 * np.minimum(1, (d - tt) / 0.2) * 0.5
def squeak():
    n = int(0.18 * SR); tt = np.arange(n) / SR; f = 2200 + 1500 * np.sin(2 * np.pi * 4 * tt)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.06) * 0.4
def ballsq():
    n = int(0.15 * SR); tt = np.arange(n) / SR; f = 900 + 600 * tt / 0.15
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.06) * 0.4
def laugh(d=1.6):
    n = int(d * SR); tt = np.arange(n) / SR
    v = lp(rng.standard_normal(n), 0.2) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 6 * tt))) * np.minimum(1, (d - tt) / 0.3)
    return v * 0.25
def put(buf, at, s, g):
    i = int(at * SR); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g
def sounds():
    buf = np.zeros(int((END + 1) * SR))
    put(buf, 6.0, ballsq(), 0.2)
    for k in range(10): put(buf, 9.7 + k * 0.12, paws(), 0.25)
    for k in range(4): put(buf, 9.75 + k * 0.35, step(), 0.12)
    put(buf, 9.95, door_open(), 0.22)
    put(buf, 10.6, laugh(2.0), 0.18)
    for tb in (14.9, 15.3, 15.6, 16.9, 17.3, 17.7, 18.1): put(buf, tb, bark(), 0.3)
    put(buf, 15.05, rustle(0.9), 0.25)
    for k in range(4): put(buf, 15.0 + k * 0.25, step(), 0.12)
    for k in range(10): put(buf, 16.3 + k * 0.1, paws(), 0.25)
    put(buf, 19.45, squeak(), 0.25)
    for k in range(18): put(buf, 25.9 + k * 0.08, paws(), 0.2)
    for k in range(5): put(buf, 25.9 + k * 0.3, step(), 0.12)
    put(buf, 16.15, door_open(), 0.18)
    return buf[:int(END * SR)].astype(np.float32)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Your Dog Can Talk - New Style.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    from scipy.io import wavfile
    wavfile.write('/tmp/dog_fx.wav', SR, sounds())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VO, '-i', '/tmp/dog_fx.wav', '-filter_complex',
                    '[0]loudnorm=I=-15:TP=-1.5,apad,atrim=0:%s[v];[1]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89' % END, '-ar', '48000', '/tmp/dog_mix.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/dog_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', str(END), out], stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
