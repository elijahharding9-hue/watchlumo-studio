"""You Just Caught Santa v2 (fixes): proper depth (Santa behind the table), real-size cookies he eats from the plate,
both characters framed, finger to lips, real fist bump, clean stairs with stepping, decorated ceiling, and a 1955 story
section that MOVES the whole time (kid dials -> call runs down the phone line -> base -> colonel -> radar -> years flip)."""
import sys, math, subprocess
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B
import santavid as S
from santavid import T, ease, lerp, win, WORDS, END, SANTA, COLONEL, cookie, tree
from polish import grade, bloom
from fx import outline_text, react, sparkles, burst
from dogvid import bubble, label

KID55 = dict(B.JAKE, top='#3F7CC4', top_d='#2F5F99', hair='#C98B3E')
SX0, SX1 = S.SX0, 6.1
NST, SXA, SXB = 14, 3.0, 5.6
RUN = (SXB - SXA) / NST

# ---------------- upstairs bedroom (room25 room minus its bed/desk, offset to sit above the living room)
import inspect, room25 as R
_src = inspect.getsource(R.room)
_src = _src[:_src.index('    # bed (left')] + _src[_src.index('    # rug'):]
_src = _src.replace('def room(', 'def _bedshell(').replace(', -3)', ', 1.0)')
_src = _src.replace('#7A5CCF', '#4B3F7A').replace('"#F2C94C"), ol=False, a=0.85', '"#B8964A"), ol=False, a=0.6');
_ns = dict(vars(R)); exec(_src, _ns); _bedshell = _ns['_bedshell']
OX, OY = -0.05, 2.9
def bcam(cam): return Cam(cam.x - OX, cam.y - OY, cam.z, cam.f)
def door_open(t): return ease((t - 4.15) / 0.35)
def bedroom(c, cam, t):
    bc = bcam(cam)
    _bedshell(c, bc, t, right=False, left=True)
    box(c, bc, -0.3, 0, 4.0, -0.2, 0.9, 4.95, "#6B4A33")                 # headboard
    box(c, bc, -0.2, 0, 4.0, 1.9, 0.4, 4.95, "#6B4A33")                  # frame
    box(c, bc, -0.15, 0.4, 4.05, 1.85, 0.56, 4.9, "#EDEAF2")             # mattress
    box(c, bc, -0.15, 0.56, 4.15, 0.75, 0.7, 4.8, "#F7F5FA")              # pillow
    box(c, bc, -0.85, 0, 4.35, -0.4, 0.55, 4.9, "#A4704B")               # bedside table
    box(c, bc, -0.8, 0.22, 4.33, -0.45, 0.24, 4.35, "#7A4E30", 2)
    box(c, bc, -0.78, 0.55, 4.45, -0.42, 0.78, 4.6, "#22252E", 4)        # alarm clock
    a = bc.P((-0.76, 0.76, 4.45)); b = bc.P((-0.44, 0.57, 4.45))
    cx_, cy_ = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; hgt = abs(b[1] - a[1])
    glow(c, cx_, cy_, hgt * 2.2, hx("#FF3B30"), 0.55)
    outline_text(c, "3:00" if (t * 2) % 1 < 0.75 else "3 00", cx_, cy_ + hgt * 0.32, hgt * 0.8, "#FF4A3D", 3)
    k = door_open(t); hz = 3.5; ang = k * 1.35
    ex, ez = 2.4 - 0.9 * math.sin(ang), hz - 0.9 * math.cos(ang)
    poly(c, bc, [(2.4, 0, 2.6), (2.4, 0, 3.5), (2.4, 2.05, 3.5), (2.4, 2.05, 2.6)], hx("#151A2E") if k > 0 else hx("#C88B55"), lw=5)
    if k > 0:
        poly(c, bc, [(2.4, 0, hz), (ex, 0, ez), (ex, 2.05, ez), (2.4, 2.05, hz)], hx("#C88B55"), lw=5)
    else:
        p = bc.P((2.39, 1.0, 2.75)); c.arc(p[0], p[1], 9, 0, 6.3); c.set_source_rgb(*hx("#F2C14E")); c.fill()

def duvet(c, cam, t):
    bc = bcam(cam); u = ease((t - 3.0) / 0.35)
    x0 = lerp(0.8, 1.3, u); y1 = lerp(0.82, 1.0, u)
    box(c, bc, x0, 0.5, 4.0, 1.9, y1, 4.95, "#4F8FD9")
    if u < 0.5:
        for i in range(4):
            x = x0 + 0.2 + i * 0.35; a = bc.P((x, y1, 4.0)); b = bc.P((x, 0.5, 4.0))
            c.move_to(*a); c.line_to(*b); c.set_source_rgba(*hx("#3A6FB0"), 0.9); c.set_line_width(4); c.stroke()

def flap(c, cam, t):        # duvet top over Jake's body (keeps his head out on the pillow)
    bc = bcam(cam)
    poly(c, bc, [(0.92, 0.45, 4.44), (1.9, 0.45, 4.44), (1.9, 0.84, 4.44), (0.92, 0.84, 4.44)], hx("#4F8FD9"), lw=5)
    for i in range(3):
        x = 1.15 + i * 0.25; a = bc.P((x, 0.84, 4.44)); b = bc.P((x + 0.05, 0.5, 4.44))
        c.move_to(*a); c.line_to(*b); c.set_source_rgba(*hx("#3A6FB0"), 0.9); c.set_line_width(4); c.stroke()

def upper_wall(c, cam, t):
    col = "#3B4C7E"
    box(c, cam, 2.35, 2.9, 1.0, 2.45, 5.6, 2.6, col, 5); box(c, cam, 2.35, 2.9, 3.5, 2.45, 5.6, 5.0, col, 5)
    box(c, cam, 2.35, 4.95, 2.6, 2.45, 5.6, 3.5, col, 5)

def stairwell(c, cam, t):
    poly(c, cam, [(SX0, 0, 5), (SX1, 0, 5), (SX1, 5.6, 5), (SX0, 5.6, 5)], hx("#3B4C7E"))
    poly(c, cam, [(SX1, 0, -3), (SX1, 0, 5), (SX1, 5.6, 5), (SX1, 5.6, -3)], hx("#334370"))
    poly(c, cam, [(SX0, 0, -3), (SX1, 0, -3), (SX1, 0, 5), (SX0, 0, 5)], hx("#6B4A33"))
    for i in range(16):      # wallpaper stripes
        x = SX0 + i * 0.15; poly(c, cam, [(x, 0, 4.99), (x + 0.05, 0, 4.99), (x + 0.05, 5.6, 4.99), (x, 5.6, 4.99)], hx("#35467A"), ol=False)
    for (px, py, col) in ((3.5, 3.9, "#F2C94C"), (4.4, 3.0, "#5FA8D3"), (5.3, 2.0, "#E57562")):
        poly(c, cam, [(px - 0.22, py - 0.28, 4.98), (px + 0.22, py - 0.28, 4.98), (px + 0.22, py + 0.28, 4.98), (px - 0.22, py + 0.28, 4.98)], hx("#F4F1EA"), lw=4)
        poly(c, cam, [(px - 0.16, py - 0.22, 4.975), (px + 0.16, py - 0.22, 4.975), (px + 0.16, py + 0.22, 4.975), (px - 0.16, py + 0.22, 4.975)], hx(col), lw=3)
    box(c, cam, SX0, 2.7, 2.3, 3.0, 2.9, 3.8, "#8A5E3C", 4)
    for k in range(NST):      # each step: riser + tread, alternating tones so they read as steps
        x0 = SXA + k * RUN; ytop = 2.9 * (1 - (k + 1) / NST)
        box(c, cam, x0, max(0, ytop - 0.26), 2.3, x0 + RUN + 0.005, ytop, 3.8, "#B07A48" if k % 2 else "#9C6B3E", 3)
    p = cam.P((2.7, 3.3, 4.95)); glow(c, p[0], p[1], cam.f * 0.9 / max(0.3, 4.9 - cam.z), hx("#FFC870"), 0.28)

def banister(c, cam):
    for k in range(0, NST + 1, 2):
        x = SXA + k * RUN; y = 2.9 * (1 - k / NST)
        a = cam.P((x, y, 2.32)); b = cam.P((x, y + 0.55, 2.32)); c.move_to(*a); c.line_to(*b)
    a = cam.P((2.5, 3.45, 2.32)); b = cam.P((3.0, 3.45, 2.32)); e = cam.P((SXB, 0.55, 2.32)); c.move_to(*a); c.line_to(*b); c.line_to(*e)
    c.set_source_rgb(*hx("#5A3A26")); c.set_line_width(cam.f * 0.035 / max(0.3, 2.5 - cam.z)); c.set_line_cap(1); c.stroke()

def step_y(x):
    if x < 3.0: return 2.9
    if x >= SXB: return 0.0
    k = int((x - SXA) / RUN); return 2.9 * (1 - (k + 1) / NST)

def living_back(c, cam, t):
    S.living.__wrapped__(c, cam, t) if hasattr(S.living, '__wrapped__') else None

def living(c, cam, t):
    RX, RZ, RH = 2.4, 5.0, 2.7
    # draw the original room but without its coffee table: easiest is to draw it and then cover the table later in depth order
    S.living(c, cam, t, tbl=False)
    # paper chain along the top of the back wall + hanging stars from the ceiling
    cols = [hx("#E24A3B"), hx("#2E8B57"), hx("#F2C94C")]
    for i in range(24):
        x0 = -2.3 + i * 0.2; sag = 0.12 * math.sin((i % 6) / 6 * math.pi)
        p = cam.P((x0 + 0.1, 2.5 - sag, RZ - 0.02)); r = cam.f * 0.06 / max(0.3, RZ - cam.z)
        c.save(); c.translate(*p); c.scale(1, 0.6); c.arc(0, 0, r, 0, 6.3); c.restore(); c.set_source_rgb(*cols[i % 3]); c.set_line_width(5); c.stroke()
    for i, (sx, sz) in enumerate(((-1.6, 3.2), (-0.6, 4.0), (0.5, 3.0), (1.6, 3.6), (-1.1, 1.8), (0.9, 1.6))):
        top = cam.P((sx, RH, sz)); bot = cam.P((sx, RH - 0.35 - 0.1 * (i % 2), sz))
        c.move_to(*top); c.line_to(*bot); c.set_source_rgba(*INK, 0.7); c.set_line_width(2); c.stroke()
        r = cam.f * 0.07 / max(0.3, sz - cam.z); sw = 0.3 * math.sin(t * 1.5 + i)
        c.save(); c.translate(bot[0], bot[1] + r); c.rotate(sw); c.move_to(0, -r)
        for k in range(1, 10):
            a = k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45; c.line_to(rr * math.sin(a), -rr * math.cos(a))
        c.close_path(); c.set_source_rgb(*hx("#FFD23F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.restore()
        glow(c, bot[0], bot[1] + r, r * 2.5, hx("#FFE27A"), 0.25)

def table(c, cam, t, plate_n):
    box(c, cam, -0.55, 0, 2.55, 0.55, 0.38, 3.15, "#9C6B3E")
    box(c, cam, -0.35, 0.38, 2.75, 0.05, 0.4, 3.0, "#F4F1EA", 3)
    box(c, cam, 0.28, 0.38, 2.8, 0.4, 0.6, 2.92, "#F4F1EA", 3)
    k = cam.f / max(0.3, 2.85 - cam.z)
    for i in range(plate_n):
        p = cam.P((-0.25 + i * 0.1, 0.43 + 0.02 * (i % 2), 2.85)); cookie(c, p[0], p[1], 0.06 * k)

# ---------------- the 1955 story: one long moving canvas
SW = W * 4
def story(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, H); c = cairo.Context(s)
    c.set_source_rgb(*hx("#F2E4C4")); c.paint()
    # 0..1080: the newspaper ad
    c.select_font_face("Georgia", 0, 1); c.set_font_size(70); c.move_to(90, 360); c.set_source_rgb(*INK); c.show_text("THE DAILY GAZETTE")
    c.set_font_size(40); c.move_to(90, 420); c.show_text("DECEMBER 1955  -  COLORADO SPRINGS")
    c.rectangle(80, 450, W - 160, 8); c.fill(); c.rectangle(110, 520, W - 220, 1080); c.set_line_width(8); c.stroke()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(78)
    for k, l in enumerate(("HEY KIDS!", "CALL SANTA", "ON HIS PRIVATE", "PHONE!")):
        e = c.text_extents(l); c.move_to(W / 2 - e[4] / 2, 640 + k * 92); c.show_text(l)
    wave = 30 * math.sin(t * 8) if win(t, T(15.8), T(17.4)) else 0
    B.draw(c, W / 2, 1450, 0.95, st=SANTA, exp='happy', arms=((14, 20), (150 + wave, 40)))
    num = "ME 2-6681"; c.set_font_size(66); e = c.text_extents(num)
    c.rectangle(W / 2 - e[4] / 2 - 30, 1470, e[4] + 60, 90); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(W / 2 - e[4] / 2, 1538); c.show_text(num)
    # 1080..2160: a 1955 kid at home dialling
    x0 = W
    c.rectangle(x0, 0, W, H); c.set_source_rgb(*hx("#E9C9A0")); c.fill()
    for i in range(14): c.rectangle(x0 + i * 80, 0, 26, 1300); c.set_source_rgb(*hx("#E0B98C")); c.fill()
    c.rectangle(x0, 1300, W, H - 1300); c.set_source_rgb(*hx("#8A5A3C")); c.fill()
    c.rectangle(x0 + 600, 1050, 300, 26); c.set_source_rgb(*hx("#6B4A33")); c.fill(); c.rectangle(x0 + 620, 1076, 20, 300); c.fill(); c.rectangle(x0 + 860, 1076, 20, 300); c.fill()
    dial = (t - T(17.3)) * 4 if win(t, T(17.3), T(19.3)) else 0
    c.save(); c.translate(x0 + 750, 1010); c.rectangle(-110, -50, 220, 90); c.set_source_rgb(*INK); c.fill()
    c.arc(0, 0, 44, 0, 6.3); c.set_source_rgb(*hx("#F4F1EA")); c.fill(); c.rotate(math.sin(dial * 3) * 1.2)
    for k in range(10): c.arc(30 * math.cos(k * 0.6), 30 * math.sin(k * 0.6), 6, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    c.restore()
    holding = t > T(16.9)
    B.draw(c, x0 + 400, 1600, 1.5, st=KID55, exp='happy' if t < T(19.6) else 'shock', look=(1, 0),
           arms=((14, 20), (125, 45) if holding else (14, 20)), tilt=-6 if holding else 0)
    if holding:
        hp = B.head_point(x0 + 400, 1600, 1.5); hx_, hy_ = hp[0] + 165, hp[1] + 40
        c.save(); c.translate(hx_, hy_); c.rotate(0.15); c.rectangle(-24, -90, 48, 180); c.set_source_rgb(*INK); c.fill(); c.restore()
        c.move_to(hx_, hy_ + 80); c.curve_to(hx_ + 150, hy_ + 300, x0 + 650, 1200, x0 + 700, 1030); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if win(t, T(17.4), T(21.5)):
        digits = "ME 2-6681"; c.set_font_size(90); c.select_font_face("Poppins", 0, 1)
        shown = digits[:max(0, min(len(digits), int((t - T(17.4)) * 6)))]
        if t > T(19.6): shown = "ME 2-6687"
        e = c.text_extents(shown); outline_text(c, shown, x0 + 680, 760, 96, "#E23B3B" if t > T(19.6) else "#ffffff", 10)
    # 2160..3240: night town, the call racing down the phone line
    x0 = W * 2
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("#0E1640")); g.add_color_stop_rgb(1, *hx("#2B4FA0")); c.rectangle(x0, 0, W, H); c.set_source(g); c.fill()
    for i in range(60):
        c.arc(x0 + (i * 173) % W, (i * 97) % 700, 3, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    c.rectangle(x0, 1400, W, H - 1400); c.set_source_rgb(*hx("#E8EEF6")); c.fill()
    for i in range(5):
        hxp = x0 + 40 + i * 220; c.rectangle(hxp, 1150, 180, 250); c.set_source_rgb(*hx(["#B5462F", "#5FA8D3", "#F2C94C", "#8E6CC8", "#2E8B57"][i])); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.move_to(hxp - 15, 1150); c.line_to(hxp + 90, 1060); c.line_to(hxp + 195, 1150); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.rectangle(hxp + 60, 1220, 50, 50); c.set_source_rgb(*hx("#FFD36B")); c.fill()
    poles = [W * 1.92, W * 2.15, W * 2.45, W * 2.75, W * 3.05]
    for px in poles:
        c.rectangle(px - 10, 700, 20, 760); c.set_source_rgb(*hx("#5A3A26")); c.fill(); c.rectangle(px - 70, 700, 140, 16); c.fill()
    c.move_to(poles[0], 708)
    for a, b in zip(poles, poles[1:]): c.curve_to(a + (b - a) * 0.3, 780, a + (b - a) * 0.7, 780, b, 708)
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    u = ease((t - T(20.2)) / (T(22.3) - T(20.2)))
    if 0 < u < 1:
        px = lerp(poles[0], poles[-1], u); seg = min(3, int((px - poles[0]) / (poles[1] - poles[0]) * 0 + (u * 4)))
        py = 708 + 72 * math.sin(((px - poles[0]) / ((poles[-1] - poles[0]) / 4) % 1) * math.pi)
        glow(c, px, py, 90, hx("#FFE27A"), 0.9); c.arc(px, py, 18, 0, 6.3); c.set_source_rgb(1, 1, 0.8); c.fill()
    # 3240..4320: the base: TOP SECRET, red phone, colonel, radar, calendar
    x0 = W * 3
    c.rectangle(x0, 0, W, H); c.set_source_rgb(*hx("#5C6B4E")); c.fill()
    c.rectangle(x0, 1400, W, H - 1400); c.set_source_rgb(*hx("#4A3A2A")); c.fill()
    c.rectangle(x0 + 80, 300, 420, 110); c.set_source_rgb(*hx("#E9E4D8")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(62); c.move_to(x0 + 112, 378); c.set_source_rgb(*hx("#C0392B")); c.show_text("TOP SECRET")
    # radar on the wall
    cx, cy, rr = x0 + 760, 640, 250
    c.arc(cx, cy, rr + 20, 0, 6.3); c.set_source_rgb(*hx("#2A2F2A")); c.fill()
    c.arc(cx, cy, rr, 0, 6.3); c.set_source_rgb(*hx("#0E3B1E")); c.fill_preserve(); c.set_source_rgb(*hx("#6BFF8A")); c.set_line_width(6); c.stroke()
    for k in (0.33, 0.66): c.arc(cx, cy, rr * k, 0, 6.3); c.set_source_rgba(0.42, 1, 0.54, 0.5); c.set_line_width(3); c.stroke()
    a = t * 2.5
    for k in range(16):
        aa = a - k * 0.04; c.move_to(cx, cy); c.line_to(cx + rr * math.cos(aa), cy + rr * math.sin(aa)); c.set_source_rgba(0.42, 1, 0.54, 0.5 * (1 - k / 16)); c.set_line_width(5); c.stroke()
    su = ((t - T(25.8)) * 0.1) % 1 if t > T(25.8) else 0
    bx, by = cx - rr * 0.7 + rr * 1.3 * su, cy + rr * 0.35 - rr * 0.6 * su
    for k in range(4):   # reindeer dots then the sleigh
        dx_ = 30 * (k + 1); glow(c, bx + dx_, by - dx_ * 0.45, 22, (0.42, 1, 0.54), 0.6); c.arc(bx + dx_, by - dx_ * 0.45, 6, 0, 6.3); c.set_source_rgb(*hx("#D9FFE0")); c.fill()
    glow(c, bx, by, 50, (0.42, 1, 0.54), 0.7); c.arc(bx, by, 12, 0, 6.3); c.set_source_rgb(*hx("#D9FFE0")); c.fill()
    # calendar flipping the years
    yrs = [1955, 1966, 1977, 1988, 1999, 2010, 2021, 2026]
    yi = 0 if t < T(28.3) else min(len(yrs) - 1, int((t - T(28.3)) / 0.32))
    c.rectangle(x0 + 120, 560, 300, 360); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.rectangle(x0 + 120, 560, 300, 90); c.set_source_rgb(*hx("#C0392B")); c.fill()
    c.set_font_size(46); c.move_to(x0 + 175, 625); c.set_source_rgb(1, 1, 1); c.show_text("DEC 24")
    c.set_font_size(96); ys = str(yrs[yi]); e = c.text_extents(ys); c.move_to(x0 + 270 - e[4] / 2, 830); c.set_source_rgb(*INK); c.show_text(ys)
    if t > T(28.3) and (t - T(28.3)) % 0.32 < 0.16 and yi < len(yrs) - 1:
        c.save(); c.translate(x0 + 270, 650); c.rotate(-0.6 * ((t - T(28.3)) % 0.32) / 0.16); c.rectangle(-150, 0, 300, 270); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()
    # desk + phone + colonel
    c.rectangle(x0 + 120, 1250, 600, 40); c.set_source_rgb(*hx("#7A5236")); c.fill(); c.rectangle(x0 + 150, 1290, 30, 200); c.fill(); c.rectangle(x0 + 660, 1290, 30, 200); c.fill()
    ringing = win(t, T(21.2), T(23.65))
    shake = 10 * math.sin(t * 60) if ringing else 0
    picked = t > T(23.7)
    c.save(); c.translate(x0 + 330 + shake, 1205)
    c.rectangle(-120, -30, 240, 75); c.set_source_rgb(*hx("#D62F2F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    if not picked: c.rectangle(-150, -85, 300, 55); c.set_source_rgb(*hx("#B82424")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.restore()
    if ringing:
        for s_ in (-1, 1):
            for k in range(3):
                c.arc(x0 + 330 + s_ * (190 + k * 35), 1180, 25 + k * 25, -0.6 + (0 if s_ > 0 else math.pi), 0.6 + (0 if s_ > 0 else math.pi)); c.set_source_rgba(*INK, 0.8); c.set_line_width(7); c.stroke()
    jump = 80 * math.sin(min(1, (t - T(21.3)) / 0.35) * math.pi) if win(t, T(21.3), T(21.65)) else 0
    if t < T(21.3): cp = dict(exp='idle', blink=True, arms=((14, 20), (14, 20)), legs_pose='sit', st=COLONEL)
    elif t < T(23.7): cp = dict(exp='shock', arms=((130, 30), (130, 30)), st=COLONEL, bob=-jump)
    elif t < T(25.8): cp = dict(exp='shock' if t < T(24.6) else 'happy', arms=((14, 20), (125, 45)), st=COLONEL, tilt=-6)
    else: cp = dict(exp='happy', facing=0, look=(1, -0.6), arms=((14, 20), (125, 45)), st=COLONEL, tilt=-6)
    B.draw(c, x0 + 560, 1640, 1.35, **cp)
    if picked:
        hp = B.head_point(x0 + 560, 1640, 1.35); hx_, hy_ = hp[0] + 150, hp[1] + 40; c.save(); c.translate(hx_, hy_); c.rotate(0.15)
        c.rectangle(-26, -95, 52, 190); c.set_source_rgb(*hx("#D62F2F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
    if t < T(21.3): outline_text(c, "Z z z", x0 + 680, 980, 64, "#ffffff", 7)
    return s

SKEYS = [(T(14.3), 540, 960, 1.0), (T(16.8), 540, 900, 1.1), (T(17.3), 1620, 960, 1.0), (T(19.5), 1640, 930, 1.06), (T(20.3), 2300, 960, 1.0),
         (T(22.3), 3240, 960, 1.0), (T(22.9), 3780, 960, 1.0), (T(25.6), 3760, 1000, 1.05), (T(26.6), 3880, 900, 1.08), (T(28.1), 3900, 900, 1.08),
         (T(28.5), 3720, 860, 1.12), (T(31.0), 3700, 860, 1.15)]
def story_cam(t):
    for (t0, *a), (t1, *b) in zip(SKEYS, SKEYS[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return [x + (y - x) * u for x, y in zip(a, b)]
    return SKEYS[0][1:] if t < SKEYS[0][0] else SKEYS[-1][1:]

# ---------------- room camera + cast
KEYS = [(0.0, 0.2, 3.58, 2.2, 1100), (2.7, 0.24, 3.58, 2.45, 1100), (3.5, 0.9, 3.8, 1.5, 1100), (4.5, 2.1, 3.9, 0.6, 1100),
        (5.1, 3.5, 3.5, -0.5, 1100), (5.8, 4.0, 3.0, -0.7, 1100), (6.6, 4.5, 1.7, -0.8, 1080), (T(7.6), 0.45, 1.15, -0.5, 1080),
        (T(8.3), 0.35, 1.2, 0.0, 1100), (T(9.6), 0.5, 1.15, -0.2, 1100), (T(11.4), 0.3, 1.25, 0.6, 1150), (T(12.3), 0.4, 1.2, 0.3, 1150),
        (T(13.9), 0.3, 1.25, 0.6, 1150), (T(31.4), 0.3, 1.25, 0.6, 1150), (T(32.2), 0.45, 1.15, -0.2, 1100), (T(34.3), 0.35, 1.25, 0.6, 1150),
        (T(36.4), 0.45, 1.15, 0.55, 1150), (END, 0.45, 1.15, 0.25, 1120)]
def camera(t):
    for (t0, *a), (t1, *b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return Cam(*[x + (y - x) * u for x, y in zip(a, b)])
    return Cam(*KEYS[-1][1:])

EAT = (160, 133)          # viewer-right arm: cookie at the mouth
def cast(t):
    sx, sz = -0.15, 3.55
    if t < T(8.2): sp = dict(facing=0, exp='happy', look=(0, 0), arms=((14, 20), EAT if (t * 1.2) % 1 < 0.6 else (60, 60)), tilt=4 * math.sin(t * 8))
    elif t < T(12.1): sp = dict(facing=0, exp='shock', look=(1, 0.2), arms=((14, 20), EAT))
    elif t < T(14.2): sp = dict(facing=0, exp='smug', look=(1, 0.2), arms=((14, 20), (14, 20)), tilt=6)
    elif t < T(31.6): sp = dict(facing=0, exp='smug', arms=((115, 45), (115, 45)))
    elif t < T(33.4): sp = dict(facing=0, exp='idle', look=(1, 0.2), arms=((14, 20), (14, 20)))
    elif t < T(35.0): sp = dict(facing=0, exp='smug', look=(1, 0.2), arms=((14, 20), EAT), tilt=-5)
    elif t < T(37.0): sp = dict(facing=0, exp='happy', look=(1, 0.2), arms=((14, 20), (60, 30)))
    else:
        u = ease((t - T(37.0)) / 0.25); sp = dict(facing=0, exp='happy', look=(1, 0), arms=((14, 20), (lerp(60, 88, u), lerp(30, 5, u))))
    sp['st'] = SANTA
    if t < 3.05:                                     # asleep, then eyes snap open
        jx, jy, jz = 1.6, 3.52, 4.45
        jp = dict(facing=0, exp='shock' if t > 2.78 else 'idle', blink=t <= 2.78, look=(1, -0.5) if t > 2.78 else (0, 0), arms=((2, 4), (2, 4)), lie=-math.pi / 2)
    elif t < 3.6:                                    # jumps out of bed
        u = ease(min(1, (t - 3.05) / 0.42)); jx, jz = lerp(1.6, 1.25, u), lerp(4.45, 3.4, u); jy = lerp(3.52, 2.9, u) + 0.45 * math.sin(math.pi * u)
        jp = dict(facing=0, exp='shock', look=(1, 0), arms=((130, 30), (130, 30)), lie=-math.pi / 2 * (1 - u))
    elif t < 4.95:                                   # tiptoes to the door, out onto the landing
        u = (t - 3.6) / 1.35; ph = 2 * math.pi * (t - 3.6) / 0.9
        if u < 0.7: v = u / 0.7; jx, jz = lerp(1.25, 2.2, v), lerp(3.4, 3.05, v)
        else: v = (u - 0.7) / 0.3; jx, jz = lerp(2.2, 2.95, v), 3.05
        jy = 2.9 + 0.03 * abs(math.sin(ph))
        jp = dict(facing=1, walk=ph, arms=((50, 70), (50, 70)), lean=8, exp='worried', look=(1, 0.3))
    elif t < 7.45:
        u = (t - 4.95) / 2.5; ph = 2 * math.pi * (t - 4.95) / 1.0
        if u < 0.72:
            x = lerp(2.95, SXB + 0.05, u / 0.72); jx, jy, jz = x, step_y(x) + 0.03 * abs(math.sin(ph)), 3.05
            jp = dict(facing=1, walk=ph, arms=((50, 70), (50, 70)), lean=8, exp='worried', look=(1, 0.5))
        else:
            v = (u - 0.72) / 0.28; jx, jy, jz = lerp(SXB + 0.05, 2.6, v), 0, lerp(3.05, 2.9, v)
            jp = dict(facing=-1, walk=ph, arms=((50, 70), (50, 70)), lean=-8, exp='worried', look=(-1, 0))
    else:
        jx, jy, jz = 1.0, 0, 2.55
        if t < T(9.0):
            u = ease((t - 7.45) / (T(9.0) - 7.45)); jx, jz = lerp(2.6, 1.0, u), lerp(2.9, 2.55, u); ph = 2 * math.pi * t
            jp = dict(facing=-1, walk=ph, arms=((50, 70), (50, 70)), lean=-6, exp='worried', look=(-1, 0))
        elif t < T(12.1): jp = dict(facing=0, exp='shock', look=(-1, 0), arms=((130, 30), (130, 30)) if t > T(9.85) else ((50, 70), (50, 70)))
        elif t < T(31.6): jp = dict(facing=0, exp='worried', look=(-1, 0), arms=((14, 20), (14, 20)))
        elif t < T(35.0): jp = dict(facing=0, exp='shock', look=(-1, 0), arms=((14, 20), (14, 20)))
        elif t < T(37.0): jp = dict(facing=0, exp='happy', look=(-1, 0.3), arms=((14, 20), (14, 20)), tilt=-5)
        else:
            u = ease((t - T(37.0)) / 0.25); jp = dict(facing=0, exp='happy', look=(-1, 0), arms=((lerp(14, 88, u), lerp(20, 5, u)), (14, 20)))
    return (sx, 0, sz, sp), (jx, jy, jz, jp)

def draw_char(c, cam, x, y, z, p):
    if z - cam.z < 0.35: return None
    feet = cam.P((x, y, z)); sc = cam.f / max(0.3, z - cam.z) * 1.25 / B.HEIGHT
    if not p.get('lie'): c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
    p = dict(p); lie = p.pop('lie', 0)
    if lie:
        c.save(); c.translate(*feet); c.rotate(lie); B.draw(c, 0, 0, sc, **p); hp = c.user_to_device(*B.head_point(0, 0, sc)); c.restore()
        return hp, sc, list(B.HANDS)
    B.draw(c, feet[0], feet[1], sc, **p)
    return B.head_point(feet[0], feet[1], sc), sc, list(B.HANDS)

def room_frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    cam = camera(t)
    (sx, sy, sz, sp), (jx, jy, jz, jp) = cast(t)
    plate = 3 if t < T(35.0) else 2
    in_stair = cam.x >= 2.4
    upstairs = t < 4.95 and not in_stair
    up = cam.y > 2.95
    Jd = None; Sd = None; jake_stair = jx > 2.4
    if upstairs:
        if cam.z < 1.2:
            living(c, cam, t); Sd = draw_char(c, cam, sx, sy, sz, sp); table(c, cam, t, plate)
        stairwell(c, cam, t)
        if jake_stair: Jd = draw_char(c, cam, jx, jy, jz, jp); banister(c, cam)
        box(c, cam, -2.4, 2.7, 1.0, 2.35, 2.9, 5.0, "#1B1F2E", 4); box(c, cam, 2.35, 2.7, 1.0, 2.45, 2.9, 5.0, "#3B4C7E", 5)
        bedroom(c, cam, t)
        duvet(c, cam, t)
        upper_wall(c, cam, t)
        if not jake_stair: Jd = draw_char(c, cam, jx, jy, jz, jp)
        if t < 3.05: flap(c, cam, t)
    else:
        if in_stair:
            living(c, cam, t); table(c, cam, t, plate)
            if up: box(c, cam, -2.4, 2.7, 1.0, 2.35, 2.9, 5.0, "#1B1F2E", 4); bedroom(c, cam, t)
        stairwell(c, cam, t)
        if not in_stair:
            living(c, cam, t)
            if up: box(c, cam, -2.4, 2.7, 1.0, 2.35, 2.9, 5.0, "#1B1F2E", 4); bedroom(c, cam, t)
        if not in_stair and jake_stair: Jd = draw_char(c, cam, jx, jy, jz, jp); banister(c, cam)
        col = "#33467A" if cam.x < 2.4 else "#3B4C7E"
        box(c, cam, 2.35, 0, 1.0, 2.45, 2.7, 2.6, col, 5); box(c, cam, 2.35, 0, 3.5, 2.45, 2.7, 5.0, col, 5); box(c, cam, 2.35, 2.05, 2.6, 2.45, 2.7, 3.5, col, 5)
        box(c, cam, 2.35, 2.7, 1.0, 2.45, 2.9, 5.0, "#3B4C7E", 5); upper_wall(c, cam, t)
        if not up: box(c, cam, -2.4, 2.7, 1.0, 2.35, 2.9, 5.0, "#1B1F2E", 4)
        if jake_stair and in_stair: Jd = draw_char(c, cam, jx, jy, jz, jp); banister(c, cam)
        if not in_stair:
            Sd = draw_char(c, cam, sx, sy, sz, sp)       # Santa BEHIND the table
            table(c, cam, t, plate)                      # table in front of his legs
        if not jake_stair: Jd = draw_char(c, cam, jx, jy, jz, jp)
    (sh, ssc, shands) = Sd if Sd else ((0, 0), 1, [])
    (jh, jsc, jhands) = Jd if Jd else ((0, 0), 1, [])
    k_s = cam.f / max(0.3, sz - cam.z)
    if Sd and shands:
        hxp, hyp = shands[-1]
        if t < T(12.1) and sp['arms'][1] == EAT: cookie(c, hxp - 6 * ssc, hyp - 12 * ssc, 0.065 * k_s, bite=min(1, (t % 1.2) / 0.6))
        if win(t, T(33.4), T(35.0)):          # finger to his lips
            fx_, fy_ = sh[0] + 6 * ssc, sh[1] + 95 * ssc
            c.arc(fx_, fy_ + 10 * ssc, 16 * ssc, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6 * ssc); c.stroke()
            c.move_to(fx_, fy_); c.line_to(fx_, fy_ - 70 * ssc); c.set_source_rgb(*INK); c.set_line_width(22 * ssc); c.set_line_cap(1); c.stroke()
            c.move_to(fx_, fy_); c.line_to(fx_, fy_ - 70 * ssc); c.set_source_rgb(1, 1, 1); c.set_line_width(12 * ssc); c.stroke()
        if 5.5 < t < T(8.2) and sp['arms'][1] == EAT and (t * 1.2) % 1 < 0.35: outline_text(c, "CRUNCH", hxp + 150 * ssc, hyp - 160 * ssc, 70, "#ffd23f", 8)
    if win(t, T(10.5), T(12.8)) and Sd:
        for i in range(18):
            u = ((t - T(10.5)) * 0.9 + i * 0.11) % 1
            px = sh[0] + (i - 9) * 9 * ssc * 2.2 + 10 * math.sin(i); py = sh[1] + 120 * ssc + u * 330 * ssc
            c.arc(px, py, 6 * ssc * 2.2, 0, 6.3); c.set_source_rgb(*hx("#C9853F")); c.fill()
    # the last cookie slides across the table, then Jake takes it
    if win(t, T(35.0), END):
        u = ease((t - T(35.1)) / 1.1); p0 = cam.P((-0.05, 0.42, 2.85)); p1 = cam.P((0.5, 0.42, 2.75)); kk = cam.f / max(0.3, 2.85 - cam.z)
        x_, y_ = lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)
        if t > T(37.6) and jhands:
            v = ease((t - T(37.6)) / 0.3); x_, y_ = lerp(x_, jhands[-1][0], v), lerp(y_, jhands[-1][1], v)
        cookie(c, x_, y_, 0.06 * kk)
    if win(t, T(37.15), T(37.9)) and shands and jhands:
        a_, b_ = shands[-1], jhands[0]; mid = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
        burst(c, mid[0], mid[1], (t - T(37.15)) / 0.75, r=160)
    # reactions / bubbles
    if t < 2.75:
        for i in range(3):
            u = ((t * 0.55) + i / 3) % 1
            outline_text(c, "Z", jh[0] - 60 + 90 * u + 25 * math.sin(u * 7), jh[1] - 140 - 260 * u, 50 + 40 * u, "#ffffff", 7)
    if win(t, 2.7, 3.12):
        k = min(1, (t - 2.7) / 0.1); c.save(); c.translate(W / 2 + 10 * math.sin(t * 60), 430); c.rotate(-0.12); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        outline_text(c, "CRUNCH!", 0, 0, 120, "#ffd23f", 12); c.restore()
    if win(t, 2.8, 3.6): react(c, jh[0] + 110 * jsc, jh[1] - 150 * jsc, '!', (t - T(2.9)) / 1.3, 1.1)
    if win(t, T(8.2), T(9.4)) and Sd: react(c, sh[0] + 160 * ssc, sh[1] - 170 * ssc, '!', (t - T(8.2)) / 1.2, 1.0)
    if win(t, T(9.85), T(11.2)): react(c, jh[0] + 110 * jsc, jh[1] - 160 * jsc, '!', (t - T(9.85)) / 1.35, 1.1)
    if win(t, T(8.4), T(11.0)):
        k = min(1, (t - T(8.4)) / 0.15); outline_text(c, "FREEZE!", W / 2, 520, 120 * (0.7 + 0.3 * k), "#7FD3FF", 12)
    if win(t, T(33.5), T(35.0)) and Sd: bubble(c, sh[0] - 170, sh[1] - 300, "Shhh...", t - T(33.5), tail=(120, 190), w=360, size=64)
    if t > T(36.0): sparkles(c, jh[0], jh[1], t, n=5, spread=260)
    return surf, c, cam, Sd

def frame(t):
    t = t / S.TEMPO
    # newspaper: Santa lifts it (12.4-14.3), camera pushes into it, the story moves, then pulls back out (31.0-31.6)
    surf, c, cam, Sd = room_frame(t)
    z_in = ease((t - T(13.9)) / 0.6) * (1 - ease((t - T(31.0)) / 0.6))
    if win(t, T(12.4), T(31.9)) and Sd and len(Sd[2]) >= 2:
        (ax, ay), (bx, by) = Sd[2][0], Sd[2][-1]
        nw = abs(bx - ax) * 1.15 + 60; nh = nw * H / W; ncx = (ax + bx) / 2; ncy = min(ay, by) + nh * 0.18
        ncy = lerp(ncy + nh * 0.7, ncy, ease((t - T(12.4)) / 0.45))
        st_ = story(t); scx, scy, sz_ = story_cam(t)
        full = 1.0 / sz_            # how much of the story canvas the screen shows
        sc_ = lerp(nw / W, 1.0, z_in)
        cx_, cy_ = lerp(ncx, W / 2, z_in), lerp(ncy, H / 2, z_in)
        c.save(); c.translate(cx_, cy_); c.scale(sc_, sc_)
        c.rectangle(-W / 2, -H / 2, W, H); c.clip_preserve(); c.set_source_rgb(*hx("#F2E4C4")); c.fill()
        c.save(); c.scale(sz_, sz_); c.set_source_surface(st_, -scx, -scy); c.paint(); c.restore()
        c.restore()
        c.save(); c.translate(cx_, cy_); c.scale(sc_, sc_); c.rectangle(-W / 2, -H / 2, W, H); c.restore(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        if z_in > 0.9:
            if win(t, T(19.6), T(21.0)):
                k = min(1, (t - T(19.6)) / 0.2); c.save(); c.translate(W / 2, 1250); c.rotate(-0.15); c.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
                outline_text(c, "WRONG NUMBER!", 0, 0, 104, "#E23B3B", 12); c.restore()
            if win(t, T(21.2), T(23.6)): outline_text(c, "RING! RING!", W / 2 + 18 * math.sin(t * 40), 1380, 100, "#ffd23f", 11)
            if win(t, T(24.6), T(25.8)): bubble(c, W / 2 + 80, 470, "...Santa? Uh... HO HO HO!", t - T(24.6), tail=(-40, 260), w=760, size=62)
            if win(t, T(26.0), T(28.2)): bubble(c, W / 2 - 60, 1150, "He's flying over Canada right now!", t - T(26.0), tail=(60, 230), w=720, size=58)
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.35)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for a, b, txt, colr in ((0.05, T(2.4), "3:00 AM", "#ffd23f"), (T(2.4), T(4.4), "CHRISTMAS EVE", "#ffffff"), (T(12.1), T(13.95), "NOT THE FIRST KID", "#ffd23f"),
                            (T(14.36), T(17.2), "1955", "#ffd23f"), (T(21.2), T(23.6), "SECRET MILITARY HOTLINE", "#ff6b5b"),
                            (T(28.2), T(31.0), "TRACKING SANTA EVER SINCE", "#ffd23f"), (T(37.25), T(38.05), "DEAL.", "#ffd23f"),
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

def sounds():
    buf = S.sounds()
    SR = S.SR
    def put(at, s, g):
        i = int(at * SR); j = min(len(buf), i + len(s)); buf[i:j] += (s[:j - i] * g).astype(np.float32)
    for k in range(9):                                   # rotary dial clicks
        put(T(17.4) + k * 0.2, S.tiptoe(), 0.4)
    put(T(21.3), S.bump(), 0.5)                          # colonel jumps
    put(3.0, S.rustle(0.4), 0.45); put(3.47, S.bump(), 0.45)          # duvet flies, lands on the floor
    for k in range(3): put(3.7 + k * 0.17, S.tiptoe(), 0.22)
    put(4.15, S.stair_creak(), 0.35)                                   # door creaks open
    for k in range(7): put(T(28.3) + k * 0.32, S.rustle(0.15), 0.25)   # calendar flips
    return buf

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/You Just Caught Santa v4.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    from scipy.io import wavfile
    wavfile.write('/tmp/santa_fx0.wav', S.SR, sounds()); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/santa_fx0.wav', '-af', 'atempo=%f' % (1 / S.TEMPO), '/tmp/santa_fx.wav'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/home/claude/santa/vo10.wav', '-i', '/tmp/santa_fx.wav', '-filter_complex',
                    '[0]loudnorm=I=-15:TP=-1.5,apad,atrim=0:%s[v]' % (END * S.TEMPO) + ';[1]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89', '-ar', '48000', '/tmp/santa_mix.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/santa_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', str(END * S.TEMPO), out], stdin=subprocess.PIPE)
    for i in range(int(END * S.TEMPO * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
