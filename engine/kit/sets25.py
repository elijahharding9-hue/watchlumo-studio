"""WatchLumo 2.5D set library (clean flat-shaded boxes, ink outlines, real perspective + parallax).
Each set: draw(c, cam, t, jake_fn) paints back to front and calls jake_fn(c, cam) at the right depth.
Sets: school, market, airport, snow, moon, underwater, kitchen, city.  Demo reel: python3 sets25.py out.mp4"""
import sys, math, subprocess, random
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B
from polish import grade, bloom
from fx import outline_text, react, sparkles, burst, dust
from dogvid import label, ease, lerp, win

def quad(c, cam, x0, y0, x1, y1, z, col, ol=True, lw=4, a=1.0):
    poly(c, cam, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], hx(col) if isinstance(col, str) else col, ol=ol, lw=lw, a=a)

def floor(c, cam, x0, x1, z0, z1, col, y=0.0):
    poly(c, cam, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], hx(col))

def gridlines(c, cam, x0, x1, z0, z1, dx, dz, col, a=0.5, y=0.002):
    c.set_line_width(2.5); c.set_source_rgba(*hx(col), a)
    x = x0
    while x <= x1 + 1e-6:
        p, q = cam.P((x, y, z0)), cam.P((x, y, z1)); c.move_to(*p); c.line_to(*q); x += dx
    z = z0
    while z <= z1 + 1e-6:
        p, q = cam.P((x0, y, z)), cam.P((x1, y, z)); c.move_to(*p); c.line_to(*q); z += dz
    c.stroke()

def wall_text(c, cam, s, x, y, z, size_m, col, ol=6):
    p = cam.P((x, y, z)); outline_text(c, s, p[0], p[1], cam.f * size_m / max(0.3, z - cam.z), col, ol)

def ch(c, cam, x, z, y=0.0, st=None, **pose):
    """character feet at world (x,y,z); returns head point"""
    if z - cam.z < 0.35: return (0, 0), 1
    feet = cam.P((x, y, z)); sc = cam.f / max(0.3, z - cam.z) * 1.25 / B.HEIGHT
    c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
    B.draw(c, feet[0], feet[1], sc, st=st or B.JAKE, **pose)
    return B.head_point(feet[0], feet[1], sc), sc

def rnd(seed): r = random.Random(seed); return r

# ============================================================ 1. SCHOOL (classroom at night)
def school(c, cam, t, jake):
    floor(c, cam, -3, 3, -2, 5.5, "#B9A27E"); gridlines(c, cam, -3, 3, -2, 5.5, 0.5, 0.5, "#9C8562", 0.6)
    quad(c, cam, -3, 0, 3, 3.0, 5.5, "#7FA88E")                                     # back wall (pale green)
    poly(c, cam, [(-3, 0, -2), (-3, 0, 5.5), (-3, 3, 5.5), (-3, 3, -2)], hx("#6E967D"))
    poly(c, cam, [(3, 0, -2), (3, 0, 5.5), (3, 3, 5.5), (3, 3, -2)], hx("#6E967D"))
    poly(c, cam, [(-3, 3, -2), (3, 3, -2), (3, 3, 5.5), (-3, 3, 5.5)], hx("#DCD8CC"))
    for i in range(4):                                                                 # ceiling lights (off)
        box(c, cam, -1.6 + i * 0.0, 2.92, 1.0 + i * 1.2, 1.6, 2.98, 1.3 + i * 1.2, "#F4F2EA", 3)
    quad(c, cam, -1.9, 0.95, 1.9, 2.35, 5.48, "#7A4E30")                              # chalkboard frame
    quad(c, cam, -1.8, 1.05, 1.8, 2.25, 5.47, "#2E5B45")
    wall_text(c, cam, "2 + 2 = ?", -0.6, 1.85, 5.46, 0.32, "#FFFFFF", 3)
    wall_text(c, cam, "NO HOMEWORK", 0.75, 1.35, 5.46, 0.2, "#FFE58A", 3)
    box(c, cam, -1.8, 0.98, 5.3, 1.8, 1.02, 5.47, "#7A4E30", 3)                       # chalk tray
    p = cam.P((2.45, 2.3, 5.48)); r = cam.f * 0.22 / max(0.3, 5.48 - cam.z)              # clock
    c.arc(*p, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for a_, L in ((-math.pi / 2 + 0.0, 0.7), (math.pi / 2 + 0.9, 0.5)):
        c.move_to(*p); c.line_to(p[0] + r * L * math.cos(a_), p[1] + r * L * math.sin(a_)); c.stroke()
    for k in range(3):                                                               # windows on left wall (night)
        z0 = 0.6 + k * 1.6
        poly(c, cam, [(-2.99, 1.0, z0), (-2.99, 1.0, z0 + 1.1), (-2.99, 2.4, z0 + 1.1), (-2.99, 2.4, z0)], hx("#1B2A5E"))
        poly(c, cam, [(-2.98, 1.7, z0), (-2.98, 1.7, z0 + 1.1)], hx("#ECE6D6"), lw=5)
        mp = cam.P((-2.98, 1.0, z0 + 0.55)); qp = cam.P((-2.98, 2.4, z0 + 0.55))
        c.move_to(*mp); c.line_to(*qp); c.set_source_rgb(*hx("#ECE6D6")); c.set_line_width(5); c.stroke()
    for (px, col) in ((-2.4, "#E57562"), (2.2, "#F2C94C")):                           # posters
        quad(c, cam, px - 0.3, 1.2, px + 0.3, 2.0, 5.47, "#F4F1EA"); quad(c, cam, px - 0.24, 1.26, px + 0.24, 1.94, 5.46, col)
    box(c, cam, 1.2, 0, 4.2, 2.6, 0.78, 4.9, "#8A5E3C")                                # teacher desk
    box(c, cam, 1.5, 0.78, 4.4, 1.75, 1.0, 4.6, "#D94F45", 3)                         # apple-ish mug
    rows = []
    for r_ in range(2):
        for k in range(3):
            rows.append((-1.9 + k * 1.5, 3.4 - r_ * 1.25))
    drawn = False
    for (dx, dz) in sorted(rows, key=lambda q: -q[1]):
        if not drawn and dz < 2.0: jake(c, cam); drawn = True
        box(c, cam, dx - 0.22, 0, dz + 0.35, dx + 0.22, 0.45, dz + 0.75, "#3F6FB0", 3)      # chair
        box(c, cam, dx - 0.22, 0.45, dz + 0.7, dx + 0.22, 0.9, dz + 0.75, "#3F6FB0", 3)
        box(c, cam, dx - 0.4, 0, dz - 0.05, dx - 0.35, 0.7, dz + 0.3, "#55595F", 2)
        box(c, cam, dx + 0.35, 0, dz - 0.05, dx + 0.4, 0.7, dz + 0.3, "#55595F", 2)
        box(c, cam, dx - 0.45, 0.7, dz - 0.1, dx + 0.45, 0.76, dz + 0.35, "#D9B98A", 3)     # desk top
    if not drawn: jake(c, cam)
    m = cam.P((-2.9, 1.7, 2.0)); glow(c, m[0], m[1], cam.f * 2.0 / max(0.3, 2.0 - cam.z), (0.6, 0.75, 1.0), 0.2)

# ============================================================ 2. SUPERMARKET (after closing)
PROD = ["#E24A3B", "#F2C94C", "#3E9B5A", "#3F7CC4", "#F07A22", "#8E6CC8", "#FFFFFF", "#E57AA8"]
def shelf_unit(c, cam, x0, x1, z0, z1, seed, face):
    """long shelving along z; face=+1 products face +x side, -1 face -x"""
    box(c, cam, x0, 0, z0, x1, 1.9, z1, "#D8DCE3", 4)
    r = rnd(seed); fx_ = x1 + 0.001 if face > 0 else x0 - 0.001
    for lvl in range(4):
        y = 0.15 + lvl * 0.45
        poly(c, cam, [(fx_, y, z0), (fx_, y, z1), (fx_, y + 0.04, z1), (fx_, y + 0.04, z0)], hx("#9AA3B0"), lw=2)
        z = z0 + 0.05
        while z < z1 - 0.2:
            w = 0.12 + r.random() * 0.12; h = 0.2 + r.random() * 0.15; col = r.choice(PROD)
            poly(c, cam, [(fx_, y + 0.04, z), (fx_, y + 0.04, z + w), (fx_, y + 0.04 + h, z + w), (fx_, y + 0.04 + h, z)], hx(col), lw=2)
            z += w + 0.02

def market(c, cam, t, jake):
    floor(c, cam, -4, 4, -2, 9, "#D9DEE6"); gridlines(c, cam, -4, 4, -2, 9, 0.5, 0.5, "#AEB5C2", 0.9)
    quad(c, cam, -4, 0, 4, 3.4, 9, "#F3EFE6")
    poly(c, cam, [(-4, 3.4, -2), (4, 3.4, -2), (4, 3.4, 9), (-4, 3.4, 9)], hx("#2A2F3D"))
    for k in range(5):                                                                 # freezers along back wall (glowing)
        x0 = -3.8 + k * 1.55
        box(c, cam, x0, 0, 8.4, x0 + 1.45, 2.1, 9, "#E9EEF5", 4)
        quad(c, cam, x0 + 0.08, 0.2, x0 + 1.37, 2.0, 8.39, "#9FD8F2")
        p = cam.P((x0 + 0.72, 1.1, 8.39)); glow(c, p[0], p[1], cam.f * 0.9 / max(0.3, 8.4 - cam.z), (0.7, 0.92, 1.0), 0.45)
        for i in range(3): quad(c, cam, x0 + 0.15 + i * 0.4, 0.3, x0 + 0.45 + i * 0.4, 0.6, 8.38, PROD[(k + i) % 8], lw=2)
    wall_text(c, cam, "FROZEN", 0, 2.65, 8.99, 0.3, "#3F7CC4", 5)
    for (lx, lz) in ((-1.2, 3.0), (1.2, 3.0), (-1.2, 6.0), (1.2, 6.0)):                 # strip lights
        box(c, cam, lx - 0.08, 3.3, lz - 1.0, lx + 0.08, 3.36, lz + 1.0, "#FFFFFF", 2)
    shelf_unit(c, cam, -3.9, -3.3, 0.0, 7.5, 3, +1)
    shelf_unit(c, cam, 3.3, 3.9, 0.0, 7.5, 5, -1)
    shelf_unit(c, cam, -1.9, -1.3, 0.5, 7.0, 7, +1)
    shelf_unit(c, cam, 1.3, 1.9, 0.5, 7.0, 9, -1)
    # hanging aisle sign
    p0, p1 = cam.P((0, 3.4, 4.5)), cam.P((0, 2.85, 4.5)); c.move_to(*p0); c.line_to(*p1); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    box(c, cam, -0.55, 2.55, 4.48, 0.55, 2.85, 4.52, "#E24A3B", 4)
    wall_text(c, cam, "AISLE 7", 0, 2.63, 4.47, 0.17, "#FFFFFF", 4)
    box(c, cam, -0.35, 0, 5.6, 0.35, 0.9, 6.0, "#F2C94C", 4)                          # wet floor sign-ish stack
    wall_text(c, cam, "SALE", 0, 0.38, 5.59, 0.15, "#E24A3B", 4)
    jake(c, cam)

def trolley(c, cam, x, z, k=1.0):
    pts = lambda a: [cam.P(p) for p in a]
    box(c, cam, x, 0.35, z - 0.25, x + 0.75, 0.95, z + 0.25, (0.85, 0.88, 0.92), 3)
    for i in range(1, 5):
        a = cam.P((x + i * 0.15, 0.35, z - 0.25)); b = cam.P((x + i * 0.15, 0.95, z - 0.25))
        c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#6A7280"), 0.9); c.set_line_width(2.5); c.stroke()
    for (wx, wz) in ((x + 0.05, z - 0.2), (x + 0.7, z - 0.2)):
        p = cam.P((wx, 0.07, wz)); r = cam.f * 0.07 / max(0.3, wz - cam.z); c.arc(*p, r, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    for i, col in enumerate(("#E24A3B", "#3E9B5A", "#F2C94C")):
        box(c, cam, x + 0.1 + i * 0.2, 0.95, z - 0.15, x + 0.28 + i * 0.2, 1.15 + 0.06 * i, z + 0.1, col, 3)

# ============================================================ 3. AIRPORT (baggage claim)
def airport(c, cam, t, jake):
    floor(c, cam, -5, 5, -2, 9, "#C9CDD6"); gridlines(c, cam, -5, 5, -2, 9, 1.0, 1.0, "#AEB3BF", 0.9)
    quad(c, cam, -5, 0, 5, 4.2, 9, "#1E2F55")                                          # big window wall
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("#23336E")); g.add_color_stop_rgb(1, *hx("#F08A5D"))
    a, b = cam.P((-4.9, 4.1, 8.99)), cam.P((4.9, 0.5, 8.99)); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.set_source(g); c.fill()
    for i in range(9):                                                                 # window mullions
        x = -4.9 + i * 1.225; p, q = cam.P((x, 0.5, 8.98)), cam.P((x, 4.1, 8.98)); c.move_to(*p); c.line_to(*q)
    c.set_source_rgb(*hx("#11182E")); c.set_line_width(cam.f * 0.06 / max(0.3, 9 - cam.z)); c.stroke()
    # plane outside (flat silhouette, moving slowly)
    px = -2 + (t * 0.25) % 6; s_ = cam.f / max(0.3, 14 - cam.z)
    o = cam.P((px, 1.2, 14)); c.save(); c.translate(*o); c.scale(s_, s_)
    c.move_to(-2.2, 0); c.line_to(2.0, 0); c.curve_to(2.5, 0, 2.5, -0.5, 2.0, -0.5); c.line_to(-2.0, -0.5); c.close_path()
    c.move_to(-0.3, -0.25); c.line_to(0.6, 1.0); c.line_to(1.0, 1.0); c.line_to(0.6, -0.25); c.close_path()
    c.move_to(-2.0, -0.5); c.line_to(-2.4, -1.4); c.line_to(-1.8, -1.4); c.line_to(-1.3, -0.5); c.close_path()
    c.restore(); c.set_source_rgb(*hx("#E9EDF5")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    poly(c, cam, [(-5, 4.2, -2), (5, 4.2, -2), (5, 4.2, 9), (-5, 4.2, 9)], hx("#3A4357"))
    # arrivals board + sign
    box(c, cam, 1.5, 2.6, 7.0, 4.3, 3.9, 7.1, "#1B1F2E", 4)
    for i, (txt, col) in enumerate((("LDN  LANDED", "#9BFF8A"), ("NYC  DELAYED", "#FF6B5B"), ("TKY  BAGGAGE 3", "#FFD23F"), ("SYD  ON TIME", "#9BFF8A"))):
        wall_text(c, cam, txt, 2.9, 3.6 - i * 0.28, 6.99, 0.15, col, 2)
    box(c, cam, -4.0, 2.9, 6.8, -1.2, 3.5, 6.9, "#F2C94C", 4); wall_text(c, cam, "BAGGAGE 3", -2.6, 3.06, 6.79, 0.3, "#1B1F2E", 0)
    # carousel: long belt along x with moving bags
    box(c, cam, -4.2, 0, 4.2, 2.8, 0.45, 5.2, "#7E8798", 4)
    poly(c, cam, [(-4.1, 0.46, 4.3), (2.7, 0.46, 4.3), (2.7, 0.46, 5.1), (-4.1, 0.46, 5.1)], hx("#2C3140"))
    for i in range(18):
        x = -4.1 + ((i * 0.38 + t * 0.7) % 6.8); p, q = cam.P((x, 0.47, 4.3)), cam.P((x, 0.47, 5.1)); c.move_to(*p); c.line_to(*q)
    c.set_source_rgba(*hx("#4A5166"), 1); c.set_line_width(3); c.stroke()
    bags = [("#E24A3B", 0.55, 0.42), ("#3F7CC4", 0.7, 0.5), ("#F2C94C", 0.5, 0.36), ("#3E9B5A", 0.6, 0.45), ("#8E6CC8", 0.65, 0.4)]
    for i, (col, w, h) in enumerate(bags):
        x = -4.0 + ((i * 1.35 + t * 0.7) % 6.6)
        box(c, cam, x, 0.47, 4.45, x + w, 0.47 + h, 4.95, col, 4)
        hp0, hp1 = cam.P((x + w * 0.3, 0.47 + h, 4.7)), cam.P((x + w * 0.7, 0.47 + h, 4.7))
        c.move_to(*hp0); c.curve_to(hp0[0], hp0[1] - 14, hp1[0], hp1[1] - 14, *hp1); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    # chairs row (back)
    for k in range(4):
        box(c, cam, 3.2 + k * 0.0, 0, 2.0 + k * 0.6, 3.7, 0.45, 2.5 + k * 0.6, "#3F7CC4", 3)
    jake(c, cam)
    box(c, cam, -4.6, 0, 0.2, -3.9, 1.1, 0.5, "#C9CDD6", 5)                            # bollard / pillar foreground
    box(c, cam, -4.55, 1.1, 0.25, -3.95, 4.2, 0.45, "#D8DCE3", 5)

# ============================================================ 4. SNOWY STREET
def snow(c, cam, t, jake):
    g = cairo.LinearGradient(0, 0, 0, H * 0.7); g.add_color_stop_rgb(0, *hx("#14204D")); g.add_color_stop_rgb(1, *hx("#5671B5"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    m = cam.P((3.5, 7.5, 30)); glow(c, m[0], m[1], 220, (0.85, 0.9, 1), 0.35); c.arc(*m, 55, 0, 6.3); c.set_source_rgb(*hx("#F4F1DE")); c.fill()
    floor(c, cam, -12, 12, -3, 14, "#EEF3FA")
    poly(c, cam, [(-12, 0.01, 2.5), (12, 0.01, 2.5), (12, 0.01, 4.5), (-12, 0.01, 4.5)], hx("#C9D3E3"))          # road (snowy)
    for i in range(-6, 7):
        a, b = cam.P((i * 1.6, 0.02, 3.45)), cam.P((i * 1.6 + 0.8, 0.02, 3.55)); c.rectangle(a[0], b[1], b[0] - a[0], 4); c.set_source_rgb(*hx("#E8B04A")); c.fill()
    houses = [(-7.2, "#B5523B"), (-4.4, "#3F6FB0"), (-1.6, "#3E8B5A"), (1.2, "#C98B3E"), (4.0, "#8E6CC8"), (6.8, "#B5523B")]
    for (x0, col) in houses:
        w_ = 2.6; z0 = 7.0
        box(c, cam, x0, 0, z0, x0 + w_, 2.6, z0 + 2, col, 5)
        roof = [(x0 - 0.15, 2.6, z0), (x0 + w_ + 0.15, 2.6, z0), (x0 + w_ / 2, 3.7, z0)]
        poly(c, cam, roof, hx("#F7FAFF"), lw=5)
        for wx in (x0 + 0.4, x0 + 1.7):
            quad(c, cam, wx, 1.3, wx + 0.5, 1.9, z0 - 0.01, "#FFD36B", lw=4)
            p = cam.P((wx + 0.25, 1.6, z0)); glow(c, p[0], p[1], cam.f * 0.6 / max(0.3, z0 - cam.z), hx("#FFC870"), 0.35)
        quad(c, cam, x0 + 1.05, 0, x0 + 1.55, 1.0, z0 - 0.01, "#5A3A26", lw=4)
        lp = [cam.P((x0 + 0.1 + i * 0.12, 2.55 - 0.05 * (i % 2), z0 - 0.02)) for i in range(21)]
        for i, p in enumerate(lp): c.arc(*p, 5, 0, 6.3); c.set_source_rgb(*[hx("#FF6B5B"), hx("#9BFF8A"), hx("#FFD23F")][i % 3]); c.fill()
    for lx in (-5.5, 0.0, 5.5):                                                         # street lamps
        box(c, cam, lx - 0.05, 0, 5.0, lx + 0.05, 2.9, 5.1, "#2A2F3D", 3)
        box(c, cam, lx - 0.18, 2.9, 4.95, lx + 0.18, 3.15, 5.15, "#FFE7A0", 3)
        p = cam.P((lx, 3.0, 5.05)); glow(c, p[0], p[1], cam.f * 1.4 / max(0.3, 5.05 - cam.z), hx("#FFD98A"), 0.4)
    # snowman
    for (r_, y_) in ((0.45, 0.42), (0.33, 1.05), (0.24, 1.52)):
        p = cam.P((2.0, y_, 5.0)); rr = cam.f * r_ / max(0.3, 5.0 - cam.z)
        c.arc(*p, rr, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    p = cam.P((2.0, 1.52, 5.0)); rr = cam.f * 0.24 / max(0.3, 5.0 - cam.z)
    for ex in (-0.35, 0.35): c.arc(p[0] + ex * rr, p[1] - 0.15 * rr, rr * 0.1, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    c.move_to(p[0], p[1] + 0.05 * rr); c.line_to(p[0] + rr * 0.8, p[1] + 0.15 * rr); c.line_to(p[0], p[1] + 0.25 * rr); c.close_path(); c.set_source_rgb(*hx("#F07A22")); c.fill()
    jake(c, cam)
    # falling snow (two depths)
    r = rnd(11)
    for i in range(140):
        x = r.uniform(-4, 4); z = r.uniform(0.5, 8); sp = r.uniform(0.3, 0.6)
        y = 4.5 - ((t * sp + r.random() * 5) % 5); xx = x + 0.15 * math.sin(t + i)
        if z - cam.z < 0.4: continue
        p = cam.P((cam.x + xx, y, z)); rr = cam.f * 0.025 / (z - cam.z)
        c.arc(*p, max(1.5, rr), 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()

# ============================================================ 5. MOON
def moon(c, cam, t, jake):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*hx("#05070F")); c.fill()
    r = rnd(3)
    for i in range(160):
        x, y = r.uniform(0, W), r.uniform(0, H * 0.6); c.arc(x - cam.x * 8, y, r.uniform(1, 2.6), 0, 6.3); c.set_source_rgba(1, 1, 1, r.uniform(0.4, 1)); c.fill()
    e = cam.P((14, 12, 60)); er = cam.f * 6.5 / (60 - cam.z)
    glow(c, e[0], e[1], er * 1.6, hx("#6FA8FF"), 0.5)
    c.arc(*e, er, 0, 6.3); c.set_source_rgb(*hx("#2F6FD6")); c.fill()
    c.save(); c.arc(*e, er, 0, 6.3); c.clip()
    for (dx, dy, rr) in ((-0.3, -0.2, 0.45), (0.35, 0.25, 0.35), (0.1, -0.55, 0.25)):
        c.arc(e[0] + dx * er, e[1] + dy * er, rr * er, 0, 6.3); c.set_source_rgb(*hx("#3E9B5A")); c.fill()
    c.arc(e[0] + 0.45 * er, e[1] - 0.3 * er, er * 1.05, 0, 6.3); c.set_source_rgba(0, 0, 0.05, 0.45); c.fill(); c.restore()
    c.arc(*e, er, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    floor(c, cam, -20, 20, -3, 30, "#9DA3AE")
    poly(c, cam, [(-20, 0, 18), (-8, 1.4, 22), (-2, 0.6, 20), (6, 2.0, 24), (20, 0.8, 22), (20, 0, 30), (-20, 0, 30)], hx("#7F8591"))   # far hills
    for (x, z, rr) in ((-2.5, 3.0, 0.9), (2.4, 4.6, 1.3), (-4.0, 7.5, 1.8), (3.8, 9.0, 1.5), (0.4, 6.2, 0.6), (-1.0, 12, 2.5)):     # craters
        pts = [(x + rr * math.cos(a), 0.003, z + rr * 0.6 * math.sin(a)) for a in np.linspace(0, 6.28, 24)]
        poly(c, cam, pts, hx("#878D99"), lw=4)
        pts2 = [(x + rr * 0.8 * math.cos(a), 0.004, z + rr * 0.48 * math.sin(a) + 0.05 * rr) for a in np.linspace(0, 6.28, 24)]
        poly(c, cam, pts2, hx("#737985"), ol=False)
    # lander
    box(c, cam, 2.0, 0.8, 6.6, 3.4, 1.9, 7.6, "#E8C25A", 5)
    box(c, cam, 2.2, 1.9, 6.8, 3.2, 2.6, 7.4, "#D8DCE3", 5)
    for (lx, lz) in ((1.9, 6.5), (3.5, 6.5)):
        a, b = cam.P((lx, 0, lz)), cam.P((lx + (0.2 if lx < 2.5 else -0.2), 0.85, lz + 0.2)); c.move_to(*a); c.line_to(*b)
        c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    box(c, cam, 1.7, 0, 6.3, 2.2, 0.05, 6.7, "#D8DCE3", 3); box(c, cam, 3.2, 0, 6.3, 3.7, 0.05, 6.7, "#D8DCE3", 3)
    # flag
    a, b = cam.P((0.8, 0, 5.2)), cam.P((0.8, 1.9, 5.2)); c.move_to(*a); c.line_to(*b); c.set_source_rgb(*hx("#D8DCE3")); c.set_line_width(6); c.stroke()
    quad(c, cam, 0.8, 1.35, 1.6, 1.9, 5.2, "#F2C94C", lw=4); wall_text(c, cam, "LUMO", 1.2, 1.68, 5.19, 0.16, "#1B1F2E", 0)
    jake(c, cam)
    for i in range(14):                                                                # foreground rocks
        x = -3 + i * 0.5; z = 0.6 + 0.3 * math.sin(i * 2.3)
        box(c, cam, x, 0, z, x + 0.25 + 0.1 * (i % 3), 0.12 + 0.06 * (i % 2), z + 0.2, "#7F8591", 4)

ASTRO = dict(B.JAKE, top='#F4F4F4', top_d='#C9CED6', legs='#D8DCE3', string='#E24A3B')
def helmet(c, hp, sc):
    r = 128 * sc; c.arc(hp[0], hp[1] + 6 * sc, r, 0, 6.3); c.set_source_rgba(0.75, 0.88, 1.0, 0.18); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7 * sc); c.stroke()
    c.arc(hp[0] - 0.45 * r, hp[1] - 0.45 * r, r * 0.25, 3.4, 4.6); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(10 * sc); c.stroke()

# ============================================================ 6. UNDERWATER
def underwater(c, cam, t, jake):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("#2FA7D6")); g.add_color_stop_rgb(0.55, *hx("#156B9E")); g.add_color_stop_rgb(1, *hx("#0B3A63"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for i in range(6):                                                                 # light rays
        x = 120 + i * 190 + 40 * math.sin(t * 0.6 + i); c.move_to(x, 0); c.line_to(x + 90, 0); c.line_to(x - 120, H * 0.8); c.line_to(x - 230, H * 0.8); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.06); c.fill()
    floor(c, cam, -15, 15, -2, 25, "#E6CC8F")
    c.set_source_rgba(*hx("#CDAE6E"), 0.7); c.set_line_width(3)
    for k in range(14):
        z = 1 + k * 1.2; pts = [cam.P((x, 0.003, z + 0.15 * math.sin(x * 2 + k))) for x in np.linspace(-6, 6, 30)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
    for (x, z, s_, col) in ((-3.2, 8, 1.6, "#5D6B7A"), (3.5, 9, 2.2, "#4F5C6B"), (0.5, 12, 2.6, "#455262")):     # rocks
        poly(c, cam, [(x - s_, 0, z), (x - s_ * 0.6, s_ * 0.8, z), (x + s_ * 0.2, s_ * 1.0, z), (x + s_, s_ * 0.4, z), (x + s_ * 1.1, 0, z)], hx(col), lw=5)
    def kelp(x, z, h, ph):
        pts = [cam.P((x + 0.25 * math.sin(t * 1.4 + ph + y * 1.3) * (y / h), y, z)) for y in np.linspace(0, h, 14)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
        lw = cam.f * 0.12 / max(0.3, z - cam.z); c.set_line_cap(1)
        c.set_source_rgb(*INK); c.set_line_width(lw + 8); c.stroke_preserve(); c.set_source_rgb(*hx("#3E9B5A")); c.set_line_width(lw); c.stroke()
    for i, (x, z, h) in enumerate(((-4, 6, 3.2), (-3.4, 6.5, 2.6), (4.2, 7, 3.5), (4.8, 6.2, 2.4), (-1.5, 9, 3.0), (1.8, 10, 3.6))): kelp(x, z, h, i)
    for (x, z, col) in ((-2.0, 5.0, "#FF7A8A"), (2.2, 4.6, "#F2C94C"), (0.2, 6.5, "#8E6CC8"), (-0.8, 4.2, "#F07A22")):   # coral
        p = cam.P((x, 0, z)); s_ = cam.f * 0.5 / max(0.3, z - cam.z)
        for a in (-0.6, -0.2, 0.25, 0.6):
            c.move_to(*p); c.curve_to(p[0] + s_ * a, p[1] - s_ * 0.5, p[0] + s_ * a * 1.6, p[1] - s_ * 0.7, p[0] + s_ * a * 1.5, p[1] - s_ * 1.0)
        c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(s_ * 0.22 + 7); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.set_line_width(s_ * 0.22); c.stroke()
    for i in range(7):                                                                 # fish school
        z = 5 + (i % 3) * 0.6; x = -5 + ((t * 0.9 + i * 0.55) % 10); y = 2.2 + 0.25 * math.sin(i * 1.7 + t * 2)
        p = cam.P((x, y, z)); s_ = cam.f * 0.22 / max(0.3, z - cam.z)
        c.save(); c.translate(*p); c.scale(s_, s_)
        c.move_to(-1, 0); c.curve_to(-0.4, -0.6, 0.6, -0.5, 1, 0); c.curve_to(0.6, 0.5, -0.4, 0.6, -1, 0); c.close_path()
        c.move_to(-1, 0); c.line_to(-1.5, -0.45); c.line_to(-1.5, 0.45); c.close_path(); c.restore()
        c.set_source_rgb(*hx(["#F2C94C", "#FF7A8A", "#7AD7FF"][i % 3])); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.arc(p[0] + 0.55 * s_, p[1] - 0.1 * s_, 0.1 * s_, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    jake(c, cam)
    r = rnd(5)
    for i in range(40):                                                                # bubbles rising
        x = r.uniform(-3, 3); z = r.uniform(1, 7); y = (t * r.uniform(0.4, 0.9) + r.random() * 5) % 5
        if z - cam.z < 0.4: continue
        p = cam.P((cam.x + x + 0.1 * math.sin(t * 3 + i), y, z)); rr = cam.f * 0.04 / (z - cam.z)
        c.arc(*p, rr, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(2.5); c.stroke()

def mask(c, hp, sc, look=1):
    x, y = hp[0] + 8 * sc, hp[1] - 4 * sc
    c.rectangle(x - 70 * sc, y - 34 * sc, 140 * sc, 62 * sc); c.set_source_rgba(0.7, 0.9, 1.0, 0.35); c.fill_preserve()
    c.set_source_rgb(*hx("#F2C94C")); c.set_line_width(12 * sc); c.stroke()
    c.move_to(x + 75 * sc, y - 20 * sc); c.line_to(x + 95 * sc, y - 20 * sc); c.line_to(x + 95 * sc, y - 150 * sc)
    c.set_source_rgb(*INK); c.set_line_width(22 * sc); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*hx("#F07A22")); c.set_line_width(13 * sc); c.stroke()

# ============================================================ 7. KITCHEN (night, fridge light)
def kitchen(c, cam, t, jake, fridge=1.0):
    floor(c, cam, -3, 3, -2, 5, "#E8E2D6")
    for i in range(-6, 6):
        for k in range(14):
            if (i + k) % 2: continue
            poly(c, cam, [(i * 0.5, 0.002, -2 + k * 0.5), (i * 0.5 + 0.5, 0.002, -2 + k * 0.5), (i * 0.5 + 0.5, 0.002, -1.5 + k * 0.5), (i * 0.5, 0.002, -1.5 + k * 0.5)], hx("#5C6E8A"), ol=False)
    quad(c, cam, -3, 0, 3, 2.8, 5, "#E9C77B")
    for i in range(12):                                                                # splashback tiles
        for j in range(3):
            quad(c, cam, -3 + i * 0.5, 0.95 + j * 0.2, -2.52 + i * 0.5, 1.13 + j * 0.2, 4.99, "#F7F2E6", lw=2)
    poly(c, cam, [(-3, 0, -2), (-3, 0, 5), (-3, 2.8, 5), (-3, 2.8, -2)], hx("#D9B46A"))
    poly(c, cam, [(-3, 2.8, -2), (3, 2.8, -2), (3, 2.8, 5), (-3, 2.8, 5)], hx("#F3EFE6"))
    quad(c, cam, -0.7, 1.6, 0.7, 2.4, 4.99, "#1E2F6B"); p = cam.P((0.35, 2.15, 5.5)); c.arc(*p, cam.f * 0.07 / 5.5, 0, 6.3); c.set_source_rgb(*hx("#F4F1DE")); c.fill()
    for x0 in (-2.9, -1.5, 0.8, 1.9):                                                  # wall cabinets
        box(c, cam, x0, 1.75, 4.6, x0 + 1.0, 2.6, 5.0, "#3F7CC4", 4)
        p = cam.P((x0 + 0.85, 1.9, 4.6)); c.arc(*p, 5, 0, 6.3); c.set_source_rgb(*hx("#F2C94C")); c.fill()
    box(c, cam, -2.95, 0, 4.4, 1.2, 0.9, 5.0, "#3F7CC4", 4)                            # base units
    box(c, cam, -3.0, 0.9, 4.35, 1.25, 0.98, 5.0, "#F4F1EA", 4)                        # worktop
    box(c, cam, -1.2, 0.98, 4.5, -0.6, 1.0, 4.9, "#AEB6C4", 3)                         # sink
    box(c, cam, -0.9, 1.0, 4.85, -0.85, 1.35, 4.9, "#AEB6C4", 3)
    box(c, cam, 0.0, 0.98, 4.55, 0.45, 1.25, 4.85, "#E24A3B", 3)                       # toaster
    for x in (-2.7, -2.0, -0.2, 0.5):
        quad(c, cam, x, 0.15, x + 0.55, 0.8, 4.39, "#3569A8", lw=3)
    # oven
    box(c, cam, -2.1, 0, 4.38, -1.3, 0.9, 4.4, "#2A2F3D", 3); quad(c, cam, -2.0, 0.15, -1.4, 0.6, 4.37, "#FF9F43", lw=3)
    # fridge (door swings open, light spills out)
    box(c, cam, 1.4, 0, 4.2, 2.6, 2.3, 5.0, "#E9EEF5", 5)
    k = fridge; ang = k * 1.7
    if k > 0.02:
        quad(c, cam, 1.5, 0.1, 2.5, 2.2, 4.19, "#FFF6D8")
        for (y, items) in ((1.6, ("#E24A3B", "#F2C94C", "#3E9B5A")), (1.0, ("#FFFFFF", "#F07A22", "#8E6CC8")), (0.45, ("#3F7CC4", "#E24A3B", "#FFFFFF"))):
            quad(c, cam, 1.5, y - 0.03, 2.5, y, 4.18, "#C9CED6", lw=2)
            for i, col in enumerate(items): box(c, cam, 1.6 + i * 0.3, y, 4.3, 1.82 + i * 0.3, y + 0.32, 4.6, col, 3)
        p = cam.P((2.0, 1.2, 4.2)); glow(c, p[0], p[1], cam.f * 2.4 / max(0.3, 4.2 - cam.z) * k, hx("#FFF1C2"), 0.7)
        beam = [(1.5, 0.003, 4.2), (2.5, 0.003, 4.2), (3.0, 0.003, 1.8), (0.4, 0.003, 1.8)]
        poly(c, cam, beam, hx("#FFF1C2"), ol=False, a=0.35 * k)
    ex, ez = 1.4 + 1.1 * (1 - math.cos(ang)) * 0 + (1.1 * math.cos(ang)), 4.2 - 1.1 * math.sin(ang)
    poly(c, cam, [(1.4, 0.02, 4.2), (ex, 0.02, ez), (ex, 2.28, ez), (1.4, 2.28, 4.2)], hx("#DDE3EC") if k > 0.02 else hx("#E9EEF5"), lw=5)
    # table + chairs in middle
    jake(c, cam)
    box(c, cam, -2.4, 0, 1.2, -0.8, 0.75, 2.2, "#B9865A", 4)
    box(c, cam, -2.3, 0.75, 1.3, -0.9, 0.78, 2.1, "#C9965F", 3)
    box(c, cam, -1.8, 0.78, 1.6, -1.6, 0.98, 1.8, "#F4F1EA", 3)
    dark = cairo.RadialGradient(*cam.P((2.0, 1.0, 4.0)), 100, *cam.P((2.0, 1.0, 4.0)), H * 0.9)
    dark.add_color_stop_rgba(0, 0, 0, 0.1, 0.0 if k > 0.1 else 0.25); dark.add_color_stop_rgba(1, 0, 0, 0.12, 0.55)
    c.rectangle(0, 0, W, H); c.set_source(dark); c.fill()

# ============================================================ 8. CITY AT NIGHT
def city(c, cam, t, jake):
    g = cairo.LinearGradient(0, 0, 0, H * 0.6); g.add_color_stop_rgb(0, *hx("#0D1033")); g.add_color_stop_rgb(1, *hx("#3B2A6B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    r = rnd(21)
    for i in range(14):                                                                # far skyline
        x = -14 + i * 2.1; h = r.uniform(5, 12)
        quad(c, cam, x, 0, x + 1.9, h, 30, "#1E2150", ol=False)
        for j in range(int(h / 0.9)):
            for k in range(3):
                if r.random() < 0.35: quad(c, cam, x + 0.3 + k * 0.5, 0.6 + j * 0.9, x + 0.55 + k * 0.5, 0.95 + j * 0.9, 29.9, "#FFD36B", ol=False)
    floor(c, cam, -15, 15, -3, 20, "#3A3F52")
    poly(c, cam, [(-15, 0.12, 5.2), (15, 0.12, 5.2), (15, 0.12, 9), (-15, 0.12, 9)], hx("#8A8FA3"))            # far pavement
    poly(c, cam, [(-15, 0.12, -3), (15, 0.12, -3), (15, 0.12, 1.2), (-15, 0.12, 1.2)], hx("#8A8FA3"))          # near pavement
    box(c, cam, -15, 0, 1.15, 15, 0.12, 1.25, "#B7BCCB", 3)
    for i in range(-8, 9):                                                             # zebra crossing + lane marks
        a, b = cam.P((i * 2.0, 0.005, 3.1)), cam.P((i * 2.0 + 1.0, 0.005, 3.25)); c.rectangle(a[0], b[1], b[0] - a[0], max(3, a[1] - b[1])); c.set_source_rgb(*hx("#E8E2D0")); c.fill()
    for k in range(6):
        poly(c, cam, [(-0.8, 0.006, 1.4 + k * 0.62), (0.8, 0.006, 1.4 + k * 0.62), (0.8, 0.006, 1.7 + k * 0.62), (-0.8, 0.006, 1.7 + k * 0.62)], hx("#F4F1EA"), ol=False)
    shops = [(-9, "#C0663A", "PIZZA"), (-5.4, "#3F6FB0", "24/7"), (-1.8, "#8E3B5B", "ARCADE"), (1.8, "#2F7C8C", "BOOKS"), (5.4, "#B5523B", "DINER"), (9.0, "#5B4A8A", "TOYS")]
    for (x0, col, name) in shops:
        z0 = 9
        box(c, cam, x0, 0, z0, x0 + 3.4, 7.0, z0 + 2, col, 5)
        for j in range(4):
            for k in range(3):
                lit = ((j * 3 + k + int(x0)) % 3) != 0
                quad(c, cam, x0 + 0.4 + k * 1.0, 2.8 + j * 1.0, x0 + 1.0 + k * 1.0, 3.5 + j * 1.0, z0 - 0.01, "#FFD36B" if lit else "#1E2150", lw=3)
        quad(c, cam, x0 + 0.3, 0.12, x0 + 3.1, 1.9, z0 - 0.01, "#FFE9B0", lw=4)        # shop window glowing
        p = cam.P((x0 + 1.7, 1.0, z0)); glow(c, p[0], p[1], cam.f * 1.3 / max(0.3, z0 - cam.z), hx("#FFC870"), 0.35)
        box(c, cam, x0 + 0.3, 2.0, z0 - 0.15, x0 + 3.1, 2.5, z0, "#1B1F2E", 4)
        neon = ["#FF4FA3", "#4FE3FF", "#9BFF8A"][int(x0 + 9) % 3]
        on = (math.sin(t * 9 + x0) > -0.85)
        p = cam.P((x0 + 1.7, 2.25, z0 - 0.16)); sz = cam.f * 0.32 / max(0.3, z0 - 0.16 - cam.z)
        if on: glow(c, p[0], p[1], sz * 2.2, hx(neon), 0.5)
        outline_text(c, name, p[0], p[1] + sz * 0.35, sz, neon if on else "#555A6B", 4)
    for lx in (-6, 0, 6):
        box(c, cam, lx - 0.06, 0.12, 5.6, lx + 0.06, 3.6, 5.72, "#2A2F3D", 3)
        box(c, cam, lx - 0.06, 3.5, 5.6, lx + 0.8, 3.6, 5.72, "#2A2F3D", 3); box(c, cam, lx + 0.5, 3.35, 5.55, lx + 0.85, 3.5, 5.77, "#FFE7A0", 3)
        p = cam.P((lx + 0.67, 3.3, 5.66)); glow(c, p[0], p[1], cam.f * 1.6 / max(0.3, 5.66 - cam.z), hx("#FFD98A"), 0.35)
    # passing car (right to left on the far lane)
    cx = 8 - ((t * 3.2) % 18); z0 = 3.6
    box(c, cam, cx, 0.2, z0, cx + 2.2, 0.8, z0 + 1.0, "#E24A3B", 5)
    box(c, cam, cx + 0.5, 0.8, z0 + 0.1, cx + 1.7, 1.25, z0 + 0.9, "#C73B30", 5)
    quad(c, cam, cx + 0.62, 0.86, cx + 1.58, 1.2, z0 + 0.09, "#9FD8F2", lw=3)
    for wx in (cx + 0.45, cx + 1.75):
        p = cam.P((wx, 0.2, z0 - 0.01)); rr = cam.f * 0.2 / max(0.3, z0 - cam.z); c.arc(*p, rr, 0, 6.3); c.set_source_rgb(*INK); c.fill()
        c.arc(*p, rr * 0.45, 0, 6.3); c.set_source_rgb(*hx("#AEB6C4")); c.fill()
    p = cam.P((cx, 0.5, z0)); glow(c, p[0], p[1], cam.f * 0.9 / max(0.3, z0 - cam.z), hx("#FFF1B0"), 0.6)
    jake(c, cam)
    box(c, cam, 2.6, 0.12, 0.2, 3.0, 1.0, 0.6, "#2E8B57", 5)                            # bin in foreground
    box(c, cam, 2.55, 1.0, 0.15, 3.05, 1.08, 0.65, "#246B44", 4)

# ============================================================ DEMO REEL
SEG = 5.2
def cam_path(keys, t):
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return Cam(*[x + (y - x) * u for x, y in zip(a, b)])
    return Cam(*(keys[0][1:] if t < keys[0][0] else keys[-1][1:]))

def walk(t, t0, t1, x0, x1, z0, z1):
    u = max(0, min(1, (t - t0) / (t1 - t0))); return lerp(x0, x1, u), lerp(z0, z1, u), 0 < u < 1

def seg_school(c, t):
    cam = cam_path([(0, -1.4, 1.6, -1.6, 1100), (SEG, 0.4, 1.35, -0.4, 1100)], t)
    x, z, mv = walk(t, 0.3, 3.6, -1.6, 0.5, 1.3, 1.2)
    def J(c, cam):
        J.h = ch(c, cam, x, z, facing=1 if mv else 0, walk=t * 7 if mv else None, arms=((50, 70), (50, 70)) if mv else ((14, 20), (125, 45)),
                 exp='worried' if mv else 'smug', look=(1, 0.3) if mv else (0.6, -0.5), lean=8 if mv else 0)
    school(c, cam, t, J); hp, sc = J.h
    if t > 3.9: react(c, hp[0] + 130 * sc, hp[1] - 150 * sc, '?', (t - 3.9) / 1.3, 1.0)
    return "LOCKED IN SCHOOL"

def seg_market(c, t):
    cam = cam_path([(0, 0.0, 1.45, 0.5, 1050), (SEG, 0.1, 1.3, 1.6, 1100)], t)
    z = lerp(5.0, 3.5, ease(t / SEG))
    def J(c, cam):
        trolley(c, cam, -0.05, z - 0.25)
        J.h = ch(c, cam, -0.45, z, facing=0, walk=t * 6, arms=((14, 20), (75, 60)), exp='happy', look=(1, 0.2))
    market(c, cam, t, J)
    return "SUPERMARKET AFTER CLOSING"

def seg_airport(c, t):
    cam = cam_path([(0, -2.5, 1.6, -0.6, 1050), (SEG, 0.6, 1.3, 1.0, 1100)], t)
    x, z, mv = walk(t, 0.0, 2.4, -2.4, -0.2, 3.0, 3.4)
    def J(c, cam):
        J.h = ch(c, cam, x, z, facing=1 if mv else 0, walk=t * 7 if mv else None, arms=((40, 60), (40, 60)) if mv else ((14, 20), (14, 20)),
                 exp='idle' if t < 3.4 else 'shock', look=(1, 0) if mv else (-1, 0.3), lean=6 if mv else 0)
    airport(c, cam, t, J); hp, sc = J.h
    if t > 3.4: react(c, hp[0] + 130 * sc, hp[1] - 150 * sc, '!', (t - 3.4) / 1.3, 1.0)
    return "BAGGAGE CLAIM"

def seg_snow(c, t):
    cam = cam_path([(0, -1.2, 1.3, -1.2, 1050), (SEG, 0.8, 1.15, 0.4, 1100)], t)
    throw = t > 2.6
    def J(c, cam):
        J.h = ch(c, cam, 0.2, 2.0, facing=1, arms=((14, 20), (150, 40)) if 2.2 < t < 2.6 else ((14, 20), (100, 10)) if throw else ((30, 40), (30, 40)),
                 exp='happy', look=(1, -0.2), lean=-8 if 2.2 < t < 2.6 else 6 if throw else 0)
        J.c = cam
    snow(c, cam, t, J); hp, sc = J.h
    if throw and t < 3.6:
        u = (t - 2.6) / 1.0; p = J.c.P((lerp(0.6, 2.0, u), 1.3 + 0.9 * math.sin(math.pi * u) * 0.6, lerp(2.0, 5.0, u)))
        rr = J.c.f * 0.12 / max(0.3, lerp(2.0, 5.0, u) - J.c.z); c.arc(*p, rr, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if 3.6 < t < 4.6:
        p = J.c.P((2.0, 1.52, 5.0)); burst(c, p[0], p[1], (t - 3.6), r=140, col="#FFFFFF")
    return "SNOW DAY"

def seg_moon(c, t):
    cam = cam_path([(0, -1.5, 1.2, -1.0, 1050), (SEG, 0.8, 1.6, 0.6, 1100)], t)
    hop = abs(math.sin(t * 1.4)) * 0.9; x = lerp(-1.6, 0.4, t / SEG)
    def J(c, cam):
        J.h = ch(c, cam, x, 2.6, y=hop, st=ASTRO, facing=1, arms=((70, 40), (70, 40)), exp='happy', look=(1, 0), legs_pose=None)
        helmet(c, *J.h)
    moon(c, cam, t, J)
    if 1.0 < t < 4.6: dust(c, *cam.P((x, 0, 2.6)), (t * 1.4 % math.pi) / math.pi)
    return "ON THE MOON"

def seg_under(c, t):
    cam = cam_path([(0, 0.6, 2.4, -1.0, 1050), (SEG, -0.6, 1.6, 0.6, 1100)], t)
    def J(c, cam):
        J.h = ch(c, cam, lerp(1.0, -0.6, t / SEG), 3.0, y=1.3 + 0.15 * math.sin(t * 2.2), facing=-1, walk=t * 4, arms=((140, 20), (140, 20)), exp='happy', look=(-1, 0), tilt=-12)
        mask(c, *J.h)
    underwater(c, cam, t, J)
    return "DEEP UNDERWATER"

def seg_kitchen(c, t):
    cam = cam_path([(0, -0.2, 1.4, -0.4, 1050), (SEG, 1.1, 1.3, 1.5, 1100)], t)
    x, z, mv = walk(t, 0.2, 2.2, -0.4, 1.0, 2.2, 3.4)
    fr = ease((t - 2.3) / 0.5)
    def J(c, cam):
        J.h = ch(c, cam, x, z, facing=1 if mv else 0, walk=t * 7 if mv else None, arms=((50, 70), (50, 70)) if mv else ((14, 20), (90, 30)),
                 exp='worried' if mv else 'happy', look=(1, 0.2), lean=8 if mv else 0)
    kitchen(c, cam, t, J, fridge=fr); hp, sc = J.h
    if t > 3.0: sparkles(c, hp[0] + 120 * sc, hp[1], t, n=4, spread=160)
    return "MIDNIGHT KITCHEN"

def seg_city(c, t):
    cam = cam_path([(0, -2.5, 1.6, -1.4, 1050), (SEG, 1.2, 1.4, -0.6, 1100)], t)
    x = lerp(-2.8, 1.2, t / SEG)
    def J(c, cam): J.h = ch(c, cam, x, 1.7, y=0.12, facing=1, walk=t * 7, arms=((40, 60), (40, 60)), exp='happy', look=(1, 0), lean=4)
    city(c, cam, t, J)
    return "CITY AT NIGHT"

SEGS = [seg_school, seg_market, seg_airport, seg_snow, seg_moon, seg_under, seg_kitchen, seg_city]
END = SEG * len(SEGS)

def frame(t):
    i = min(len(SEGS) - 1, int(t / SEG)); lt = t - i * SEG
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    name = SEGS[i](c, lt)
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    label(c, name, lt, 0.1, "#ffd23f", size=62 if len(name) > 16 else 74)
    if lt < 0.12: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.12)); c.fill()
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 232, 0.18)

def sounds():
    import santavid as S
    SR = S.SR; buf = np.zeros(int((END + 1) * SR), np.float32)
    def put(at, s, g):
        i = int(at * SR); j = min(len(buf), i + len(s)); buf[i:j] += (s[:j - i] * g).astype(np.float32)
    rng = np.random.default_rng(1)
    def noise(d, cut):
        n = rng.standard_normal(int(d * SR)).astype(np.float32); return S.lp(n, cut) if hasattr(S, 'lp') else n * 0.3
    for k, f in enumerate(SEGS):
        t0 = k * SEG; put(t0, S.rustle(0.25), 0.25)
        if f is seg_school:
            for i in range(10): put(t0 + 0.3 + i * 0.33, S.tiptoe(), 0.25)
        if f is seg_market:
            put(t0, noise(SEG, 600) * 0.6, 0.25)                        # trolley rattle
            for i in range(14): put(t0 + i * 0.36, S.tiptoe(), 0.18)
        if f is seg_airport:
            put(t0, noise(SEG, 300), 0.3)
            for i in range(7): put(t0 + i * 0.34, S.tiptoe(), 0.2)
            put(t0 + 3.4, S.ping(), 0.4)
        if f is seg_snow:
            put(t0, noise(SEG, 900), 0.12); put(t0 + 2.6, S.slide(0.6), 0.4); put(t0 + 3.6, S.bump(), 0.6)
        if f is seg_moon:
            for i in range(4): put(t0 + 0.5 + i * 2.24, S.bump(), 0.25)
        if f is seg_under:
            for i in range(16): put(t0 + i * 0.32, S.ping(), 0.08)
        if f is seg_kitchen:
            for i in range(6): put(t0 + 0.2 + i * 0.33, S.tiptoe(), 0.25)
            put(t0 + 2.3, S.stair_creak(), 0.35); put(t0 + 2.5, noise(2.6, 120), 0.35)
        if f is seg_city:
            put(t0, noise(SEG, 250), 0.35)
            for i in range(14): put(t0 + i * 0.36, S.tiptoe(), 0.2)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/WatchLumo Sets Demo.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    from scipy.io import wavfile
    wavfile.write('/tmp/sets_fx.wav', 48000, sounds())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/sets_fx.wav', '-af', 'volume=1.8,alimiter=limit=0.89', '/tmp/sets_mix.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/sets_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', str(END), out], stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
