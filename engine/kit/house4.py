"""Practice round 3 (engine v2): stairs + height. 3 AM, a clank downstairs. Jake tiptoes from his bedroom down the stairs
(feet on every step, creaks), one step CREAKS and he freezes, the dog bursts up the stairs, Jake slips and bumps down
the last steps on his bum, the dog licks him... lights on: Mum. BUSTED.
New: ground heights (stairs), floor objects, falls/slides, custom-drawn dog actor, lights switching on, camera follows height."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor, gridlines
from sets26 import NPC, stick_line
import dog_bean as D
from fx import sparkles, burst

DUR = 15.0
MUM = NPC('#8E6CC8', '#5A2E1A', legs='#2A2F3D')
UP = 2.9                     # upstairs floor height
SX0, SX1, NST = 1.0, 4.5, 14
RUN, RISE = (SX1 - SX0) / NST, UP / NST
SZ0, SZ1 = 3.6, 4.95         # stairs run against the back wall (handrail on the wall, behind Jake)
T_WAKE, T_CREAK, T_DOG, T_SLIP, T_LAND, T_LIGHT = 1.9, 8.4, 10.0, 10.5, 11.5, 13.7
DUR = 16.5
ZW = 4.25                     # Jake's walking line
JAKE_Y = {}

def stair_y(x):
    k = int((x - SX0) / RUN); f = (x - SX0) / RUN - k
    top_prev = UP - k * RISE; top = UP - (k + 1) * RISE
    return top_prev - RISE * ease(min(1, f / 0.35))
def ground(x, z, t=0):
    if x < SX0 and 1.0 < z < 5.0: return UP
    if SX0 <= x < SX1 and SZ0 - 0.05 < z < SZ1 + 0.05: return stair_y(x)
    return 0.0

# ------------------------------------------------------------------ background: house cutaway
def background(c, cam, t):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*hx("#0B0E1A")); c.fill()
    # downstairs hall (x>1) + living room under the bedroom
    floor(c, cam, -4.5, 8.5, 1.0, 5.0, "#8A5A3C")
    c.set_source_rgba(*hx("#6E4630"), 0.8); c.set_line_width(2.5)
    for i in range(-22, 43): a, b = cam.P((i * 0.2, 0.002, 1.0)), cam.P((i * 0.2, 0.002, 5.0)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    quad(c, cam, -4.5, 0, 8.5, 2.7, 5.0, "#3F5E8C")                                 # back wall downstairs
    quad(c, cam, -4.5, 2.9, 4.5, 5.6, 5.0, "#46679A")                                # back wall upstairs + stairwell
    quad(c, cam, 4.5, 2.9, 9.5, 5.6, 5.0, "#46679A")                                 # upstairs landing wall over the hall
    if cam.y > UP - 0.2: poly(c, cam, [(4.5, UP, 1.0), (9.5, UP, 1.0), (9.5, UP, 5.0), (4.5, UP, 5.0)], hx("#9A6A46"))
    for (x, col) in ((5.6, "#E57562"), (7.4, "#5FA8D3")): quad(c, cam, x - 0.35, UP + 1.0, x + 0.35, UP + 1.6, 4.99, "#F4F1EA", lw=4); quad(c, cam, x - 0.28, UP + 1.06, x + 0.28, UP + 1.54, 4.985, col, lw=3)
    box(c, cam, 6.3, UP, 4.3, 6.9, UP + 0.9, 4.95, "#8A5E3C", 4); box(c, cam, 6.45, UP + 0.9, 4.5, 6.75, UP + 1.3, 4.75, "#3E9B5A", 3)
    for x in range(-4, 9): quad(c, cam, x * 1.0 - 0.02, 0.1, x * 1.0 + 0.02, 2.6, 4.99, "#365380", ol=False)     # wallpaper stripes
    poly(c, cam, [(3.0, 2.7, 1.0), (9.5, 2.7, 1.0), (9.5, 2.7, 5.0), (3.0, 2.7, 5.0)], hx("#C9CFD9" if t > T_LIGHT else "#2A3552"))   # hall ceiling
    box(c, cam, 6.0, 2.55, 2.9, 6.6, 2.7, 3.3, "#F4F1EA" if t > T_LIGHT else "#5A6170", 3)                         # ceiling lamp
    # living room bits under the bedroom (sofa, lamp, TV)
    box(c, cam, -3.8, 0, 3.9, -1.6, 0.45, 4.8, "#5B4A8A", 4); box(c, cam, -3.8, 0.45, 4.55, -1.6, 0.95, 4.8, "#5B4A8A", 4)
    box(c, cam, -0.9, 0.5, 4.75, 0.5, 1.3, 4.85, "#1B1F2E", 4); quad(c, cam, -0.85, 0.55, 0.45, 1.25, 4.74, "#2A3552", lw=3)
    box(c, cam, -0.9, 0, 4.5, 0.5, 0.5, 4.9, "#8A5E3C", 4)
    # hall: front door, coat rack, pictures, light switch, radiator, shoes, dog bed + knocked bowl
    box(c, cam, 7.6, 0, 4.95, 8.5, 2.1, 5.0, "#C0663A", 4); quad(c, cam, 7.8, 1.3, 8.3, 1.85, 4.94, "#1E2F6B", lw=3)       # front door
    p = cam.P((8.38, 1.0, 4.94)); c.arc(*p, 7, 0, 6.3); c.set_source_rgb(*hx("#F2C94C")); c.fill()
    box(c, cam, 6.75, 1.9, 4.85, 7.45, 1.95, 5.0, "#7A4E30", 3)                       # coat rack with real coats
    for i, col in enumerate(("#E24A3B", "#3F7CC4", "#F2C94C")):
        x = 6.9 + i * 0.24; pts = [cam.P(q) for q in ((x - 0.05, 1.92, 4.9), (x + 0.05, 1.92, 4.9), (x + 0.12, 1.05, 4.86), (x - 0.12, 1.05, 4.86))]
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # kitchen doorway on the right, warm light spilling out
    quad(c, cam, 8.8, 0, 9.5, 2.1, 4.99, "#FFD98A", lw=4)
    poly(c, cam, [(9.5, 0, 1.0), (9.5, 0, 5.0), (9.5, 2.7, 5.0), (9.5, 2.7, 1.0)], hx("#35507E"))
    box(c, cam, 5.85, 1.05, 4.97, 6.05, 1.3, 5.0, "#F4F1EA", 2)                      # light switch
    box(c, cam, 4.9, 0.15, 4.85, 5.6, 0.75, 5.0, "#E9E4D8", 3)                        # radiator
    for i in range(5): quad(c, cam, 4.95 + i * 0.13, 0.18, 5.0 + i * 0.13, 0.72, 4.84, "#CFC8B8", ol=False)
    for (x, col) in ((5.3, "#F2C94C"), (6.5, "#3E9B5A")): quad(c, cam, x - 0.25, 1.5, x + 0.25, 1.95, 4.99, col, lw=4)
    for i in range(3): box(c, cam, 7.65 + i * 0.25, 0, 4.4, 7.85 + i * 0.25, 0.1, 4.7, ["#1B1F2E", "#E24A3B", "#F4F4F4"][i], 2)
    # bedroom upstairs (floor slab + room)
    if cam.y > UP - 0.2:                                              # upstairs floor only when we can see its top
        poly(c, cam, [(-4.5, UP, 1.0), (SX0, UP, 1.0), (SX0, UP, 5.0), (-4.5, UP, 5.0)], hx("#9A6A46"))
        c.set_source_rgba(*hx("#7A4E30"), 0.8); c.set_line_width(2.5)
        for i in range(-22, 6): a, b = cam.P((i * 0.2, UP + 0.002, 1.0)), cam.P((i * 0.2, UP + 0.002, 5.0)); c.move_to(*a); c.line_to(*b)
        c.stroke()
    if cam.y > 2.4: poly(c, cam, [(-4.5, 5.6, 1.0), (SX1, 5.6, 1.0), (SX1, 5.6, 5.0), (-4.5, 5.6, 5.0)], hx("#2E3F66"))
    quad(c, cam, -3.4, UP + 1.0, -2.0, UP + 2.1, 4.99, "#14204D"); mp = cam.P((-2.4, UP + 1.8, 7)); c.arc(*mp, cam.f * 0.12 / max(0.3, 7 - cam.z), 0, 6.3); c.set_source_rgb(*hx("#F4F1DE")); c.fill()
    for (a0, a1, b0, b1) in ((-3.45, -1.95, UP + 2.05, UP + 2.12), (-3.45, -1.95, UP + 0.95, UP + 1.0), (-2.72, -2.68, UP + 1.0, UP + 2.05)):
        box(c, cam, a0, b0, 4.94, a1, b1, 5.0, "#ECE6D6", 3)
    for (x, col) in ((-1.4, "#E24A3B"), (-0.6, "#F2C94C")): quad(c, cam, x - 0.25, UP + 1.3, x + 0.25, UP + 1.9, 4.99, col, lw=4)       # posters
    poly(c, cam, [(-2.1, UP + 0.004, 3.5), (-0.9, UP + 0.004, 3.5), (-0.9, UP + 0.004, 4.4), (-2.1, UP + 0.004, 4.4)], hx("#7A5CCF"), lw=3)   # rug
    box(c, cam, -1.4, UP, 4.5, -0.5, UP + 0.75, 4.95, "#B9865A", 4); box(c, cam, -1.2, UP + 0.75, 4.75, -0.95, UP + 1.0, 4.9, "#3A3A44", 3)   # desk + lamp
    # stair wall picture frames (go down with the stairs)
    a = cam.P((SX0 - 0.1, UP + 0.5, 4.96)); b = cam.P((SX1 - 0.7, 0.5 + 0.8 * RISE / RUN, 4.96)); stick_line(c, a, b, "#7A4E30", cam.f * 0.035 / max(0.3, 4.96 - cam.z))   # wall handrail
    for i, col in enumerate(("#F2C94C", "#5FA8D3", "#E57562", "#9BCF7A")):
        x = 1.6 + i * 0.8; y = stair_y(x) + 1.7
        quad(c, cam, x - 0.22, y - 0.28, x + 0.22, y + 0.28, 4.99, "#F4F1EA", lw=4); quad(c, cam, x - 0.16, y - 0.22, x + 0.16, y + 0.22, 4.985, col, lw=3)
    # cutaway section between floors (front edge) + under-stairs wall
    if cam.z < 0.95: poly(c, cam, [(-4.5, 2.7, 1.0), (SX0, 2.7, 1.0), (SX0, UP, 1.0), (-4.5, UP, 1.0)], hx("#1B1F2E"))

def stairs_draw(c, cam, t):
    order = sorted(range(NST), key=lambda k: -abs((SX0 + (k + 0.5) * RUN) - cam.x))
    for k in order:
        x0 = SX0 + k * RUN; top = UP - (k + 1) * RISE
        box(c, cam, x0, 0, SZ0, x0 + RUN + 0.002, top, SZ1, "#6E4630", 3)
        poly(c, cam, [(x0, top, SZ0), (x0 + RUN, top, SZ0), (x0 + RUN, top, SZ1), (x0, top, SZ1)], hx("#D29A62"), lw=3)
        quad(c, cam, x0, top - 0.03, x0 + RUN, top, SZ0 - 0.002, "#F0C08A", ol=False)
STAIRS = Thing('stairs', SX0, SZ0, SX1, SZ1, stairs_draw, 0, UP); STAIRS.floor = True
def landing_draw(c, cam, t):
    box(c, cam, SX0 - 0.12, UP, SZ0 - 0.1, SX0 - 0.04, UP + 0.6, SZ0 - 0.02, "#5A3A26", 3)        # newel post top
def banister_draw(c, cam, t):
    for k in range(0, NST + 1, 2):
        x = SX0 + k * RUN; y = UP - k * RISE; a = cam.P((x, y, SZ0 - 0.04)); b = cam.P((x, y + 0.5, SZ0 - 0.04)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgb(*hx("#5A3A26")); c.set_line_width(cam.f * 0.025 / max(0.3, SZ0 - cam.z)); c.stroke()
    a = cam.P((SX0 - 0.1, UP + 0.58, SZ0 - 0.04)); b = cam.P((SX1 + 0.1, 0.5, SZ0 - 0.04)); stick_line(c, a, b, "#7A4E30", cam.f * 0.03 / max(0.3, SZ0 - cam.z))
    a = cam.P((SX1 + 0.1, 0, SZ0 - 0.04)); b = cam.P((SX1 + 0.1, 0.9, SZ0 - 0.04)); stick_line(c, a, b, "#5A3A26", cam.f * 0.05 / max(0.3, SZ0 - cam.z))
BANISTER = Thing('banister', SX0, SZ0 - 0.08, SX1 + 0.15, SZ0 - 0.01, banister_draw, 0, UP + 0.6); BANISTER.solid = False; BANISTER.see_through = True
T_CLANK = 0.35
BOWL_X = 5.62
def dogbed_draw(c, cam, t):
    box(c, cam, 6.3, 0, 4.0, 7.3, 0.22, 4.7, "#C0663A", 4); box(c, cam, 6.4, 0.12, 4.1, 7.2, 0.2, 4.6, "#E8B04A", 2)
    u = ease((t - T_CLANK) / 0.25); bx = lerp(BOWL_X, BOWL_X + 0.35, u); p = cam.P((bx, 0.0 + 0.18 * math.sin(math.pi * u), 3.85)); r = cam.f * 0.14 / max(0.3, 3.85 - cam.z)
    c.save(); c.translate(*p); c.rotate(u * math.pi)                          # a dish: flat rim on top, round bottom; flips upside down
    c.move_to(-r, -r * 0.55); c.line_to(r, -r * 0.55); c.curve_to(r * 0.85, 0, r * 0.5, 0.05 * r, 0, 0.05 * r); c.curve_to(-r * 0.5, 0.05 * r, -r * 0.85, 0, -r, -r * 0.55); c.close_path()
    c.restore(); c.set_source_rgb(*hx("#3F7CC4")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for i in range(7):
        k = min(1, max(0, (t - T_CLANK) / 0.3)); q = cam.P((BOWL_X + 0.1 * i * k, 0.01 + 0.1 * (1 - k) * (t > T_CLANK), 3.85 + 0.06 * (i % 3) * k)); c.arc(*q, 6, 0, 6.3); c.set_source_rgb(*hx("#8A5A3C")); c.fill()
DOGBED = Thing('dog bed', 6.3, 4.0, 7.3, 4.7, dogbed_draw, 0, 0.3)

# bedroom furniture as things: the bed (Jake lies on it), duvet (over him), clock, door wall
BED_X0, BED_X1, BED_Z0, BED_Z1 = -3.9, -2.3, 3.95, 4.95
def bed_draw(c, cam, t):
    box(c, cam, BED_X0, UP, BED_Z0, BED_X1, UP + 0.32, BED_Z1, "#6B4A33", 4)
    box(c, cam, BED_X0 + 0.05, UP + 0.32, BED_Z0 + 0.05, BED_X1 - 0.05, UP + 0.45, BED_Z1 - 0.05, "#EDEAF2", 3)
    p0 = cam.P((BED_X0 + 0.33, UP + 0.54, 4.45)); rr = cam.f * 0.22 / max(0.3, 4.45 - cam.z)                   # round pillow
    c.save(); c.translate(*p0); c.scale(1, 0.55); c.arc(0, 0, rr, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#F7F5FA")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    box(c, cam, BED_X1 - 0.08, UP, BED_Z0, BED_X1 + 0.02, UP + 0.62, BED_Z1, "#6B4A33", 3)                      # footboard
    box(c, cam, BED_X0 - 0.08, UP, BED_Z1 - 0.06, BED_X0 + 0.02, UP + 0.95, BED_Z1, "#6B4A33", 3)                # headboard
    box(c, cam, -4.45, UP, 4.35, -3.98, UP + 0.5, 4.9, "#A4704B", 4)                                             # bedside table
    box(c, cam, -4.4, UP + 0.5, 4.45, -4.02, UP + 0.74, 4.6, "#22252E", 4)                                        # alarm clock
    a = cam.P((-4.38, UP + 0.72, 4.44)); b = cam.P((-4.04, UP + 0.52, 4.44)); cx_, cy_ = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; hh = abs(b[1] - a[1])
    glow(c, cx_, cy_, hh * 2.4, hx("#FF3B30"), 0.6); outline_text(c, "3:00" if (t * 2) % 1 < 0.75 else "3 00", cx_, cy_ + hh * 0.32, hh * 0.85, "#FF4A3D", 3)
BED = Thing('bed', -4.5, BED_Z0, BED_X1, BED_Z1, bed_draw, UP, UP + 0.95); BED.floor = True
def duvet_draw(c, cam, t):
    if t > 2.45:                                                  # thrown back: lies folded flat at the foot of the bed
        poly(c, cam, [(-2.95, UP + 0.47, 4.0), (BED_X1 - 0.1, UP + 0.47, 4.0), (BED_X1 - 0.1, UP + 0.6, 4.0), (-2.95, UP + 0.6, 4.0)], hx("#3F7CC4"), lw=4)
        poly(c, cam, [(-2.95, UP + 0.6, 4.0), (BED_X1 - 0.1, UP + 0.6, 4.0), (BED_X1 - 0.1, UP + 0.6, 4.9), (-2.95, UP + 0.6, 4.9)], hx("#5B97DE"), lw=4); return
    u = ease((t - 2.35) / 0.1); x0 = lerp(-3.15, -2.65, u); y1 = lerp(UP + 0.72, UP + 0.86, u)
    poly(c, cam, [(x0, UP + 0.4, 4.3), (BED_X1 - 0.02, UP + 0.4, 4.3), (BED_X1 - 0.02, y1, 4.3), (x0, y1, 4.3)], hx("#3F7CC4"), lw=5)
    poly(c, cam, [(x0, y1, 4.3), (BED_X1 - 0.02, y1, 4.3), (BED_X1 - 0.02, y1, 4.9), (x0, y1, 4.9)], hx("#5B97DE"), lw=4)
    for i in range(3):
        x = x0 + 0.2 + i * 0.25; a, b = cam.P((x, y1, 4.3)), cam.P((x + 0.04, UP + 0.45, 4.3)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#2E5FA8"), 0.9); c.set_line_width(4); c.stroke()
DUVET = Thing('duvet', -3.2, 4.28, BED_X1, 4.3, duvet_draw, UP, UP + 0.9); DUVET.solid = False; DUVET.see_through = True
DOORX, HINGE_Z, OPEN_Z = 0.3, 4.75, 3.7       # bedroom wall (x=0.3) with a real door: hinge at the back, swings into the bedroom
def door_ang(t):
    if t < 4.68: return 0.0
    if t < 4.98: return 0.55 * ease((t - 4.68) / 0.3)                            # Jake pulls it open
    return 0.55 + 0.95 * (1 - math.exp(-(t - 4.98) * 6))                       # ...lets go, it swings the rest of the way
def door_pt(t, r): a = door_ang(t); return (DOORX - r * math.sin(a), HINGE_Z - r * math.cos(a))
def doorwall_draw(c, cam, t):
    box(c, cam, DOORX - 0.06, UP, HINGE_Z + 0.03, DOORX + 0.06, UP + 2.7, 5.0, "#6A86B8", 4)                   # wall behind the hinge
    box(c, cam, DOORX - 0.06, UP + 2.15, OPEN_Z, DOORX + 0.06, UP + 2.7, HINGE_Z + 0.03, "#6A86B8", 4)          # header over the door
    for (a_, b_) in (((DOORX - 0.065, UP + 2.15, OPEN_Z), (DOORX - 0.065, UP + 2.15, HINGE_Z)), ((DOORX - 0.065, UP, HINGE_Z), (DOORX - 0.065, UP + 2.15, HINGE_Z))):
        stick_line(c, cam.P(a_), cam.P(b_), "#F4F1EA", cam.f * 0.04 / max(0.3, a_[2] - cam.z))                  # white door-frame trim
    tx, tz = door_pt(t, 1.05)                                                                                    # the door leaf
    poly(c, cam, [(DOORX, UP, HINGE_Z), (tx, UP, tz), (tx, UP + 2.1, tz), (DOORX, UP + 2.1, HINGE_Z)], hx("#C88B55"), lw=5)
    for (y0, y1) in ((UP + 0.25, UP + 0.95), (UP + 1.15, UP + 1.9)):                                           # door panels
        pts = [(DOORX + (tx - DOORX) * f, y, HINGE_Z + (tz - HINGE_Z) * f) for (f, y) in ((0.18, y0), (0.82, y0), (0.82, y1), (0.18, y1))]
        poly(c, cam, pts, hx("#B37A47"), lw=3)
    hx_, hz_ = door_pt(t, 0.9); p = cam.P((hx_, UP + 0.6, hz_)); c.arc(*p, cam.f * 0.035 / max(0.3, hz_ - cam.z), 0, 6.3)
    c.set_source_rgb(*hx("#F2C94C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
DOORWALL = Thing('door wall', DOORX - 0.06, OPEN_Z, DOORX + 0.06, 5.0, doorwall_draw, UP, UP + 2.7); DOORWALL.solid = False
DOORBACK = Thing('wall', DOORX - 0.06, HINGE_Z + 0.03, DOORX + 0.06, 5.0, lambda c, cam, t: None, UP, UP + 2.7)
THINGS = [STAIRS, DOGBED, BED, DUVET, DOORWALL, DOORBACK]

# ------------------------------------------------------------------ Jake
S = lambda k: SX0 + k * RUN
JR = [(0, -2.35, 4.45), (2.35, -2.35, 4.45), (2.351, -2.9, 4.45), (2.6, -2.9, 4.45), (2.85, -2.6, 4.05), (3.05, -2.45, 3.8), (3.2, -2.45, 3.8), (4.6, -0.02, 3.6), (5.05, -0.02, 3.6), (5.4, 0.1, 4.2), (5.9, 0.9, ZW), (T_CREAK, S(8), ZW),
      (9.4, S(8), ZW), (T_DOG, S(10), ZW), (T_SLIP, S(10), ZW), (T_LAND, 4.95, ZW), (DUR + 1, 4.95, ZW)]
def jake_y(t):
    if t < 2.35: return 0.55
    if t < 2.85: return 0.47
    if t < 3.05: u = (t - 2.85) / 0.2; return lerp(0.47, 0.0, u) + 0.2 * math.sin(math.pi * u)
    return 0.0
def jake_poses(t, moving, facing):
    if t < 2.35:                                                    # asleep -> eyes pop open on the CLANK echo
        awake = t > T_WAKE
        return dict(pose('idle', t), facing=0, arms=((3, 4), (3, 4)), exp='scared' if awake else 'idle', blink=not awake, look=(1, 0.6) if awake else (0, 0), rot=-math.pi / 2)
    if t < 2.6:                                                     # sits bolt upright in bed, duvet flies off
        u = ease((t - 2.35) / 0.25); return dict(pose('sit', t), facing=1, bob=150, arms=((40, 40), (40, 40)), exp='scared', look=(1, 0.2), rot=-0.5 * (1 - u))
    if t < 2.85: return dict(pose('sit', t), facing=0, bob=150, arms=((30, 30), (30, 30)), exp='worried', look=(1, 0.4))    # swings legs off the edge
    if t < 3.05: return dict(pose('jump', t), facing=1, exp='worried', look=(1, 0.2))                                      # hops down
    if t < 3.2: return dict(pose('crouch', t), facing=1, exp='worried', look=(1, 0.3), bob=60)
    if 4.6 <= t < 5.05:                                             # hand on the handle, pulls the door open
        hx_, hz_ = door_pt(t, 0.9); p = dict(pose('idle', t), facing=1, exp='worried', look=(1, 0.2), lean=-6 * ease((t - 4.68) / 0.3))
        p['reach'] = {1: (hx_, UP + 0.6, hz_)}; p['reach_w'] = min(1, (t - 4.6) / 0.08) if t < 4.98 else max(0, 1 - (t - 4.98) / 0.07); return p
    if t < T_CREAK: p = pose('sneak', t, True, 7, 1); p['exp'] = 'worried'; p['look'] = (1, 0.5 if t > 5.9 else 0.2); return p
    if t < 9.4: return dict(pose('shock', t), facing=0, arms=((45, 70), (45, 70)), exp='scared', look=(0, 0))     # freeze, stares at us
    if t < T_DOG: p = pose('sneak', t, moving, 7, 1); p['exp'] = 'worried'; return p
    if t < T_SLIP: return dict(pose('shock', t), facing=1, look=(1, 0.6), lean=-12)
    if t < T_SLIP + 0.2:                                            # feet fly up: tips backwards, arms flail
        u = (t - T_SLIP) / 0.2; return dict(pose('jump', t), facing=1, exp='scared', look=(0, -0.6), rot=-0.9 * u, arms=((160, 30 + 40 * math.sin(t * 40)), (150, 20)))
    if t < T_LAND:                                                  # bumps down the steps on his bum
        u = (t - T_SLIP - 0.2) / (T_LAND - T_SLIP - 0.2); bump = abs(math.sin(u * math.pi * 4))
        return dict(pose('sit', t), facing=1, arms=((150, 20), (150, 20)), exp='scared', look=(0, -0.4), bob=150 - bump * 12, rot=-0.3 + 0.1 * bump)
    if t < T_LIGHT - 0.9: return dict(pose('sit', t), facing=1, arms=((20, 30), (70, 40)), exp='happy', blink=(t * 3) % 1 < 0.5, tilt=-10 + 6 * math.sin(t * 9), bob=150)
    if t < T_LIGHT: return dict(pose('sit', t), facing=1, arms=((20, 30), (20, 30)), exp='worried', look=(1, -0.1), bob=150)
    if t < T_LIGHT + 0.6: return dict(pose('sit', t), facing=1, arms=((30, 30), (30, 30)), exp='scared', look=(1, -0.2), bob=150)
    return dict(pose('sit', t), facing=1, arms=((20, 30), (155 + 8 * math.sin(t * 10), 120)), exp='worried', look=(1, -0.3), bob=150, tilt=-6)   # sheepish: rubs his head
def jake_step(t): return 'creak' if SX0 <= JAKE.pos(t)[0] < SX1 else 'floor'
JAKE = Actor('Jake', B.JAKE, JR, poses=jake_poses, hero=True, gain=0.3, step=jake_step)
JAKE.ground = ground; JAKE.yoff = jake_y
JAKE.light_from = None

# ------------------------------------------------------------------ the dog (custom drawn, bigger, lit)
DOGZ = 3.85
DR = [(0, 5.22, 3.85), (T_CLANK - 0.05, 5.3, 3.85), (T_DOG - 0.6, 5.3, 3.85), (T_DOG + 0.35, S(12) + 0.05, DOGZ), (T_SLIP + 0.05, S(12) + 0.05, DOGZ),
      (T_SLIP + 0.45, 5.9, 3.8), (T_LAND + 0.35, 5.9, 3.8), (T_LAND + 0.6, 5.42, 4.65), (DUR + 1, 5.42, 4.65)]
def dog_draw(c, feet, sc, t, p):
    D.draw(c, feet[0], feet[1], sc * B.HEIGHT / D.HEIGHT_SIT * 0.72, **p)
def dog_poses(t, moving, facing):
    if t < T_CLANK + 0.1: return dict(pose='stand', facing=1, exp='idle', look=(1, 0.8), wag=t, tilt=-14 - 8 * math.sin(t * 20))     # nose in the bowl, shoves it              # nosing the bowl
    if t < T_DOG - 0.6: return dict(pose='sit', facing=1, exp='shock' if t < 1.2 else 'idle', look=(1, 0.3), wag=0)
    if moving: return dict(pose='stand', facing=facing or -1, exp='happy', look=(facing or -1, 0), wag=t, hop=22 * abs(math.sin(t * 16)), talk=0.6 if T_DOG < t < T_DOG + 0.3 else 0)
    if t < T_LAND + 0.35: return dict(pose='stand', facing=-1, exp='happy', look=(-1, -0.4), wag=t, hop=30 * abs(math.sin(t * 9)), talk=0.7 if t < T_SLIP else 0)
    if t < T_LIGHT - 0.9: return dict(pose='stand', facing=-1, exp='happy', look=(-1, -0.2), wag=t, talk=0.5 + 0.5 * abs(math.sin(t * 12)), hop=25 + 20 * abs(math.sin(t * 6)))
    if t < T_LIGHT: return dict(pose='sit', facing=1, exp='idle', look=(1, 0), wag=t)
    return dict(pose='sit', facing=1, exp='shock', look=(1, -0.3), wag=0)
DOG = Actor('dog', None, DR, poses=dog_poses, r=0.18); DOG.drawer = dog_draw; DOG.ground = ground

# ------------------------------------------------------------------ Mum (adult = bigger), backlit by the kitchen
MR = [(0, 9.3, 3.6), (12.3, 9.3, 3.6), (13.1, 5.95, 3.62), (13.4, 5.95, 4.5), (DUR + 1, 5.95, 4.5)]
def mum_poses(t, moving, facing):
    if moving: p = pose('walk', t, True, 5.5, -1); p['exp'] = 'idle'; return p
    if t < T_LIGHT + 0.2: p = dict(pose('idle', t), facing=-1, exp='idle'); p['reach'] = {0: (5.95, 1.18, 4.96)}; p['reach_w'] = min(1, (t - 13.4) / 0.25); return p
    tap = abs(math.sin(t * 7)) * 6
    p = dict(pose('idle', t), facing=0, exp='angry', look=(-1, 0.3), bob=-tap * 0.3, tilt=-5)
    mx = MUMA.pos(t)[0]; p['reach'] = {0: (mx + 0.12, 0.72, 4.4), 1: (mx - 0.12, 0.76, 4.4)}       # arms folded
    return p
MUMA = Actor('mum', MUM, MR, poses=mum_poses, gain=0.5, scale=1.22)
ACTORS = [JAKE, DOG, MUMA]

BEDCAM = (-3.55, 4.3, UP)
CAM = FollowCam(JAKE, frac=0.34, sx=0.5, eye=1.0, f=1100, stiff=3.2, cues=[
    (0.0, {'at': (5.9, 4.0, 0.0), 'frac': 0.36, 'eye': 0.7}),                    # open on the dog knocking the bowl
    (0.65, {'at': BEDCAM, 'frac': 0.34, 'eye': 0.75, 'k': 7.0}),                   # crane up to Jake asleep upstairs
    (2.3, dict(frac=0.32, sx=0.45, eye=1.0, k=4.0)),
    (4.2, dict(frac=0.31, sx=0.3, eye=1.05, k=4.0)), (5.4, dict(frac=0.31, sx=0.42, eye=1.05, k=4.0)),
    (T_CREAK, dict(frac=0.52, sx=0.5, eye=0.8, k=7.0)),                          # CREAK: snap close
    (9.4, dict(frac=0.31, sx=0.4, eye=1.0, k=3.5)),
    (T_DOG - 0.4, {'frac': 0.33, 'eye': 0.95, 'with': [DOG], 'k': 4.5}),
    (T_SLIP, dict(frac=0.34, sx=0.42, eye=0.95, k=6.0)),
    (T_LAND + 0.1, dict(frac=0.42, sx=0.38, eye=0.6, k=4.0)),                    # the landing + licks, close
    (T_LIGHT - 1.2, {'frac': 0.35, 'eye': 0.8, 'with': [MUMA], 'k': 3.2}), (T_LIGHT + 0.2, {'frac': 0.36, 'eye': 1.25, 'with': [MUMA, DOG], 'k': 3.2})])
SCENE_HERO_LYING = (0, 2.75)

def darkness(t): return 0.7 if t < T_LIGHT else max(0.04, 0.7 - (t - T_LIGHT) / 0.12 * 0.66)
def lights(c, cam, t, sc):
    L = [point_light(cam, (-2.7, UP + 1.3, 4.9), 1.3, (0.7, 0.8, 1.0), 0.85),            # moonlight through the bedroom window
         point_light(cam, (-2.9, UP + 0.6, 4.4), 1.0, (0.7, 0.8, 1.0), 0.55),            # ...onto the bed
         point_light(cam, (-4.2, UP + 0.65, 4.4), 0.45, (1, 0.3, 0.25), 0.9),            # alarm clock glow
         point_light(cam, (2.2, 3.4, 4.9), 1.0, (1.0, 0.85, 0.6), 0.45),                 # landing night light
         point_light(cam, (5.3, 0.4, 4.9), 1.2, (1.0, 0.8, 0.5), 0.7),                   # hall plug-in night light
         point_light(cam, (9.1, 1.1, 4.8), 1.6, (1.0, 0.85, 0.55), 0.9)]                 # kitchen light spilling into the hall
    if hasattr(JAKE, '_head'):                                                           # soft key light that follows the hero
        L.append(('point', JAKE._head[0], JAKE._head[1] + 120 * JAKE._sc, 420 * JAKE._sc, (0.85, 0.9, 1.0), 0.55))
    return L

def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if T_CLANK < t < T_CLANK + 0.8:
        k = min(1, (t - T_CLANK) / 0.08); p = cam.P((5.6, 0.5, 3.85)); outline_text(c, "CLANK!", min(W - 200, max(200, p[0])), max(420, p[1] - 220), 110 * (0.7 + 0.3 * k), "#ffd23f", 11)
    if t < T_WAKE - 0.1 and t > 0.9:
        for i in range(3):
            u = ((t * 0.6) + i / 3) % 1; outline_text(c, "Z", hx_ - 40 + 80 * u, hy_ - 120 - 220 * u, 44 + 36 * u, "#ffffff", 6)
    if T_WAKE < t < T_WAKE + 0.8: react(c, hx_ + 60 * s, hy_ - 170 * s, '!', (t - T_WAKE) / 0.8, 1.1)
    if T_CREAK < t < T_CREAK + 0.9:
        k = min(1, (t - T_CREAK) / 0.1); c.save(); c.translate(W / 2 + 8 * math.sin(t * 50), 1450); c.rotate(-0.08); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        outline_text(c, "CREEEAK", 0, 0, 120, "#ffd23f", 12); c.restore()
    if T_DOG < t < T_SLIP and hasattr(DOG, '_feet'):
        outline_text(c, "WOOF!", DOG._feet[0] + 20, DOG._feet[1] - 330 * DOG._sc, 84, "#ffffff", 9)
    if T_SLIP < t < T_SLIP + 0.6: react(c, hx_ + 100 * s, hy_ - 160 * s, '!', (t - T_SLIP) / 0.6, 1.0)
    for k in range(4):                                                                   # "bump" on every step
        tb = T_SLIP + 0.32 + k * 0.2
        if tb < t < tb + 0.3 and hasattr(a, '_feet'): outline_text(c, "bump", a._feet[0] - 170 * s - 20 * k, a._feet[1] - 40 * s - 30 * k, 52, "#ffffff", 7)
    if T_LAND < t < T_LAND + 0.4: burst(c, a._feet[0], a._feet[1] - 30, (t - T_LAND) / 0.4, r=170, col="#ffd23f")
    if T_LAND + 0.65 < t < T_LIGHT - 0.9:                                                # the dog's tongue on his cheek + hearts
        if (t * 5) % 1 < 0.6:
            c.save(); c.translate(hx_ + 95 * s, hy_ + 25 * s); c.rotate(0.5); c.scale(26 * s, 40 * s); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgb(*hx("#FF7A9A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        for i in range(3):
            u = ((t * 0.8) + i / 3) % 1; hp = (hx_ - 60 * s + 30 * math.sin(u * 7), hy_ - 120 * s - 200 * u * s)
            c.save(); c.translate(*hp); c.scale(60 * s, 60 * s)
            c.move_to(0, 0.35); c.curve_to(-1.2, -0.4, -0.6, -1.3, 0, -0.6); c.curve_to(0.6, -1.3, 1.2, -0.4, 0, 0.35); c.close_path(); c.restore()
            c.set_source_rgba(1, 0.35, 0.45, 1 - u); c.fill()
    if t < 2.4: label(c, "3 AM", t, 0.05, "#ffd23f", size=84)
    if t > T_LIGHT + 0.3: label(c, "BUSTED.", t, T_LIGHT + 0.3, "#ff6b5b", size=92)

def bark():
    n = int(0.16 * SR); tt = np.arange(n) / SR; f = 520 - 900 * tt; ph = np.cumsum(2 * np.pi * f / SR)
    rng = np.random.default_rng(5); x = (np.sign(np.sin(ph)) * 0.5 + 0.6 * rng.standard_normal(n)) * np.exp(-tt * 18) * np.minimum(1, tt * 200)
    y = np.convolve(x, np.ones(6) / 6, 'same')
    return np.concatenate([y, np.zeros(int(0.07 * SR)), y * 0.85]).astype(np.float32)
def tick(): n = int(0.015 * SR); return (np.sin(np.arange(n) * 2 * np.pi * 2600 / SR) * np.linspace(1, 0, n)).astype(np.float32)
def taps(): return snd("wood hit 2", 0, 0.3)
EV = [(4.7, lambda: (__import__('santavid').stair_creak() * 0.5).astype(np.float32), 0.5), (4.66, ('switch press 1', 0, 0.3), 0.3),
      (T_CLANK, ('metal cup on metal tray 1', 0, 0.8), 0.7), (T_CLANK + 0.04, ('metal hit floor small 1', 0, 1.0), 0.6),
      (2.35, ('sheets rustling', 0, 0.6), 0.5), (2.72, ('punch soft thud 1', 0, 0.3), 0.45), 
      (T_CREAK, lambda: (__import__('santavid').stair_creak() * 1.0).astype(np.float32), 1.3), (T_CREAK + 0.05, ('wood hit 1', 0, 0.2), 0.45),
      (T_DOG, bark, 0.55), (T_DOG + 0.45, bark, 0.45), (T_SLIP - 0.02, 'swoosh 1', 0.55), (T_LAND - 0.05, ('body fall 2', 0, 1.0), 0.75), (T_LIGHT, 'light switch on', 0.9),
      (T_LIGHT - 0.9, ('cold storage fan', 3, 3.0), 0.0)]
for k in range(4): EV.append((T_SLIP + 0.32 + k * 0.2, ('punch soft thud %d' % (1 + k % 2), 0, 0.3), 0.65))   # bum on each step
for k in range(8): EV.append((T_DOG - 0.6 + k * 0.1, ('wood hit 1', 0, 0.12), 0.15))                         # dog claws
for k in range(4): EV.append((T_LAND + 0.7 + k * 0.32, ('wet sounds 1', k * 0.1, 0.25), 0.4))                # licks
for k in range(6): EV.append((T_LIGHT + 0.6 + k * 0.42, taps, 0.35))                                         # Mum taps her foot
for k in range(5): EV.append((k * 1.0 + 0.5, tick, 0.12))                                                   # bedroom clock
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('ventilation hum', 0, 0.06), ('cold storage fan', 2, 0.07)], sfx_events=EV,
              name='house v2', darkness=darkness, lights=lights)
SCENE.wipes = [(5.15, 5.75, DOORWALL)]                 # walking through the doorway: the wall wipes past
SCENE.allow_overlap = [(T_LAND + 0.5, T_LIGHT - 0.8, DOG)]           # the lick is a contact beat
SCENE.must_see = [(0.2, 0.6, DOG), (T_DOG + 0.1, T_SLIP, DOG), (T_LAND + 0.5, T_LIGHT - 1.0, DOG), (T_LIGHT + 0.3, DUR, MUMA), (T_LIGHT + 0.8, DUR, DOG)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Stairs v2.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/hs_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
