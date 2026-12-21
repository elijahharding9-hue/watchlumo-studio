"""Sets demo v2: more detail, background characters, real swimming, and REAL recorded SFX (FilmCow, royalty free)
placed on the exact frames the action happens (footfalls from the walk cycle, throws, hits, doors, bubbles)."""
import sys, math, subprocess
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
import sets25 as S5
from sets25 import (Cam, poly, box, glow, hx, INK, W, H, FPS, quad, wall_text, cam_path, rnd, ASTRO, helmet, mask, trolley,
                    label, ease, lerp, win, outline_text, react, sparkles, burst, dust, grade, bloom)
import bean as B
import dog_bean as D

SEG = 5.2
def tint(h, k):
    r, g, b = hx(h); return '#%02X%02X%02X' % (int(r * k * 255), int(g * k * 255), int(b * k * 255))
def NPC(top, hair, legs='#1B1F2E', **k): return dict(B.JAKE, top=top, top_d=tint(top, 0.8), hair=hair, hair_d=tint(hair, 0.75), legs=legs, **k)
P_BLUE, P_GREEN, P_PURP, P_RED, P_TEAL = NPC('#3F7CC4', '#2B1B12'), NPC('#3E9B5A', '#C98B3E'), NPC('#8E6CC8', '#1B1B1B'), NPC('#E24A3B', '#6B3E22'), NPC('#2F9C9C', '#E8C25A')
JANITOR = NPC('#5C6E8A', '#9AA0A8', cap=True)

def actor(c, cam, x, z, y=0.0, st=None, rot=0.0, shadow=True, **pose):
    if z - cam.z < 0.35: return (0, 0), 1
    feet = cam.P((x, y, z)); sc = cam.f / max(0.3, z - cam.z) * 1.25 / B.HEIGHT
    if shadow:
        g = cam.P((x, 0, z)); c.save(); c.translate(g[0], g[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.25); c.fill()
    if rot:
        c.save(); c.translate(*feet); c.rotate(rot); B.draw(c, 0, 0, sc, st=st or B.JAKE, **pose)
        hp = c.user_to_device(*B.head_point(0, 0, sc)); hands = [c.user_to_device(*c.device_to_user(*h)) for h in B.HANDS]; c.restore()
        return hp, sc
    B.draw(c, feet[0], feet[1], sc, st=st or B.JAKE, **pose)
    return B.head_point(feet[0], feet[1], sc), sc

def dog(c, cam, x, z, **k):
    feet = cam.P((x, 0, z)); sc = cam.f / max(0.3, z - cam.z) * 0.6 / D.HEIGHT_SIT
    c.save(); c.translate(feet[0], feet[1] + 3); c.scale(sc * 120, sc * 18); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.25); c.fill()
    D.draw(c, feet[0], feet[1], sc, **k)

def stick_line(c, a, b, col, w):
    c.move_to(*a); c.line_to(*b); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(w + 7); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.set_line_width(w); c.stroke()

def run_actors(c, cam, acts):
    """acts: list of (z, fn) -> drawn far to near"""
    for z, fn in sorted(acts, key=lambda a: -a[0]): fn()

WALK = 7.0                      # walk phase speed (rad/s) -> a footfall every pi/WALK s
STEPS = []                      # (time, gain, kind) collected while building the sound track
def steps(t0, t1, kind='floor', g=0.5, w=WALK):
    k = 0
    while True:
        tt = t0 + k * math.pi / w
        if tt >= t1: break
        STEPS.append((tt, g, kind)); k += 1

# ============================================================ segments
def seg_school(c, t):
    cam = cam_path([(0, -1.4, 1.6, -1.6, 1100), (SEG, 0.5, 1.35, -0.3, 1100)], t)
    x = lerp(-1.6, 0.5, ease(min(1, max(0, (t - 0.3) / 3.3)))); mv = 0.3 < t < 3.6
    bump = 2.0 < t < 2.4
    mop = math.sin(t * 3.2)
    def J(c, cam):
        # props: bookshelf, globe, backpacks, paper plane, wet floor sign, mop bucket
        box(c, cam, 2.9 - 0.4, 0, 2.2, 2.98, 1.6, 3.4, "#8A5E3C", 4)
        for i in range(3):
            for k in range(6): box(c, cam, 2.6, 0.1 + i * 0.5, 2.3 + k * 0.17, 2.95, 0.42 + i * 0.5 - 0.04 * (k % 2), 2.42 + k * 0.17, ["#E24A3B", "#3F7CC4", "#F2C94C", "#3E9B5A", "#8E6CC8", "#F07A22"][(i + k) % 6], 2)
        p = S5.Cam.P(cam, (2.0, 1.12, 4.55)); r = cam.f * 0.16 / max(0.3, 4.55 - cam.z)
        c.arc(*p, r, 0, 6.3); c.set_source_rgb(*hx("#3F9BD6")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.arc(p[0] - r * 0.2, p[1] - r * 0.1, r * 0.45, 0, 6.3); c.set_source_rgb(*hx("#3E9B5A")); c.fill()
        for (bx, bz, col) in ((-2.1, 3.5, "#E24A3B"), (0.6, 3.5, "#3E9B5A"), (-0.7, 2.25, "#8E6CC8")):
            box(c, cam, bx, 0, bz, bx + 0.3, 0.38, bz + 0.2, col, 3)
        pp = [cam.P(q) for q in ((-0.2, 0.01, 1.9), (0.15, 0.01, 1.75), (0.1, 0.06, 1.95))]
        c.move_to(*pp[0]); c.line_to(*pp[1]); c.line_to(*pp[2]); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        box(c, cam, 1.55, 0, 3.0, 1.75, 0.6, 3.05, "#F2C94C", 3); wall_text(c, cam, "!", 1.65, 0.25, 2.99, 0.3, "#1B1F2E", 0)
        box(c, cam, -2.9, 0, 3.6, -2.6, 0.35, 3.9, "#F2C94C", 3)                       # mop bucket
        acts = []
        def jan():
            hp, sc = actor(c, cam, -2.6, 4.5, st=JANITOR, facing=1, arms=((40 + 25 * mop, 70), (60 + 25 * mop, 60)), exp='idle' if t < 2.1 else 'shock', look=(1, 0) if t > 2.1 else (0, 0.5), lean=10)
            a = cam.P((lerp(-2.3, -2.0, 0.5 + 0.5 * mop), 1.0, 4.4)); b = cam.P((lerp(-2.0, -1.7, 0.5 + 0.5 * mop), 0.02, 4.3))
            stick_line(c, a, b, "#C98B3E", 8)
            c.save(); c.translate(*b); c.scale(1, 0.4); c.arc(0, 0, 22, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#E9E4D8")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            J.jan = (hp, sc)
        acts.append((4.5, jan))
        def jake():
            J.h = actor(c, cam, x, 1.3, facing=1 if mv else 0, walk=t * WALK if mv else None, arms=((50, 70), (50, 70)) if mv else ((14, 20), (125, 45)),
                        exp='shock' if bump else 'worried' if mv else 'smug', look=(1, 0.3) if mv else (0.6, -0.5), lean=8 if mv else 0)
        acts.append((1.3, jake)); run_actors(c, cam, acts)
    S5.school(c, cam, t, J); hp, sc = J.h
    if bump: react(c, hp[0] + 130 * sc, hp[1] - 150 * sc, '!', (t - 2.0) / 0.5, 0.9)
    if t > 2.15 and t < 3.4: react(c, J.jan[0][0] + 110 * J.jan[1], J.jan[0][1] - 140 * J.jan[1], '?', (t - 2.15) / 1.25, 0.9)
    if t > 3.9: react(c, hp[0] + 130 * sc, hp[1] - 150 * sc, '!', (t - 3.9) / 1.3, 1.0)
    return "LOCKED IN SCHOOL"

def seg_market(c, t):
    cam = cam_path([(0, 0.0, 1.45, 0.5, 1050), (SEG, 0.1, 1.3, 1.6, 1100)], t)
    z = lerp(5.0, 3.5, ease(t / SEG))
    def J(c, cam):
        # stacked boxes + worker, shopper reaching, cashier at back-left checkout
        box(c, cam, -1.0, 0, 7.4, 1.0, 0.9, 8.0, "#5A6170", 4); box(c, cam, -1.0, 0.9, 7.4, 1.0, 0.95, 8.0, "#2A2F3D", 3)
        quad(c, cam, -0.4, 0.92, 0.4, 0.96, 7.39, "#F2C94C", ol=False)
        acts = []
        acts.append((8.1, lambda: actor(c, cam, 0.1, 8.15, st=P_RED, facing=0, arms=((14, 20), (70 + 30 * math.sin(t * 6), 70)), exp='idle', look=(-0.6, 0.5))))
        for i in range(3): box(c, cam, 2.3, i * 0.4, 6.0, 2.8, 0.4 + i * 0.4, 6.5, "#C9A46A", 3)
        acts.append((6.3, lambda: actor(c, cam, 2.45, 5.9, st=P_GREEN, facing=1, arms=((14, 20), (150, 20)), exp='happy', look=(1, -0.5))))
        acts.append((4.3, lambda: actor(c, cam, -2.5, 4.3, st=P_BLUE, facing=-1, arms=((14, 20), (100 + 20 * math.sin(t * 2), 40)), exp='idle', look=(-1, -0.2))))
        def jk():
            trolley(c, cam, -0.05, z - 0.25)
            J.h = actor(c, cam, -0.45, z, facing=0, walk=t * WALK * 0.8, arms=((14, 20), (75, 60)), exp='happy', look=(1, 0.2))
        acts.append((z, jk)); run_actors(c, cam, acts)
        p = cam.P((0.1, 1.0, 7.4)); glow(c, p[0], p[1], 60, hx("#FF4A3D"), 0.6 if (t * 1.25) % 1 < 0.15 else 0.0)
    S5.market(c, cam, t, J)
    return "SUPERMARKET AFTER CLOSING"

def seg_airport(c, t):
    cam = cam_path([(0, -2.5, 1.6, -0.6, 1050), (SEG, 0.6, 1.3, 1.0, 1100)], t)
    u = max(0, min(1, t / 2.4)); x, z, mv = lerp(-2.4, -0.2, u), lerp(3.0, 3.4, u), t < 2.4
    def J(c, cam):
        # chute on the left drops bags onto the belt
        box(c, cam, -4.4, 0.45, 4.3, -3.7, 1.6, 5.1, "#5A6170", 4); quad(c, cam, -4.3, 0.6, -3.8, 1.4, 4.29, "#1B1F2E")
        acts = []
        for (sx, sz, st, dirn, ph) in ((-3.0, 6.2, P_PURP, 1, 0.0), (2.5, 5.9, P_TEAL, -1, 1.5), (-1.0, 1.9, P_RED, 1, 0.8)):
            xx = sx + dirn * ((t * 0.9 + ph) % 4.5) - dirn * 1.0
            def f(xx=xx, sz=sz, st=st, dirn=dirn):
                actor(c, cam, xx, sz, st=st, facing=dirn, walk=t * WALK, arms=((40, 60), (20, 15)), exp='idle', look=(dirn, 0))
                bx = xx - dirn * 0.45; box(c, cam, bx - 0.18, 0.08, sz + 0.05, bx + 0.18, 0.7, sz + 0.3, ["#3F7CC4", "#E24A3B", "#2E8B57"][int(sz) % 3], 4)
                a = cam.P((bx + dirn * 0.0, 0.7, sz + 0.15)); b = cam.P((xx - dirn * 0.12, 0.85, sz)); stick_line(c, a, b, "#AEB6C4", 4)
            acts.append((sz, f))
        acts.append((2.3, lambda: actor(c, cam, 3.45, 2.3, st=P_GREEN, facing=0, legs_pose='sit', arms=((14, 20), (110, 40)), exp='idle', look=(0, 0.6), blink=(t % 3) < 0.15)))
        acts.append((z, lambda: setattr(J, 'h', actor(c, cam, x, z, facing=1 if mv else 0, walk=t * WALK if mv else None,
                    arms=((40, 60), (40, 60)) if mv else (((14, 20), (14, 20)) if t < 3.4 else ((14, 20), (120, 40))), exp='idle' if t < 3.4 else 'shock', look=(1, 0) if mv else (-1, 0.3), lean=6 if mv else 0))))
        run_actors(c, cam, acts)
    S5.airport(c, cam, t, J); hp, sc = J.h
    if t > 3.4: react(c, hp[0] + 130 * sc, hp[1] - 150 * sc, '!', (t - 3.4) / 1.3, 1.0)
    return "BAGGAGE CLAIM"

def seg_snow(c, t):
    cam = cam_path([(0, -1.2, 1.3, -1.2, 1050), (SEG, 0.8, 1.15, 0.4, 1100)], t)
    throw = t > 2.6
    def J(c, cam):
        # chimney smoke, wreaths, sledge hill with kids, a kid with a carrot by the snowman
        for (x0, _) in ((-4.4, 0), (-1.6, 0), (1.2, 0)):
            box(c, cam, x0 + 1.9, 2.9, 7.5, x0 + 2.2, 3.6, 7.8, "#7A4E30", 4)
            for i in range(4):
                u = ((t * 0.35 + i * 0.25) % 1); p = cam.P((x0 + 2.05 + u * 0.6, 3.7 + u * 1.6, 7.6)); r = cam.f * (0.12 + 0.2 * u) / max(0.3, 7.6 - cam.z)
                c.arc(*p, r, 0, 6.3); c.set_source_rgba(0.85, 0.88, 0.95, 0.55 * (1 - u)); c.fill()
        poly(c, cam, [(-6, 0, 6.6), (-5.5, 1.2, 6.8), (-4.4, 1.25, 6.8), (-2.6, 0, 6.6)], hx("#F7FAFF"), lw=5)        # sledge hill
        acts = []
        su = (t * 0.45) % 1; sx = lerp(-5.3, -2.4, su); sy = max(0, 1.2 * (1 - su * 1.25))
        def sledge():
            box(c, cam, sx - 0.35, sy, 6.4, sx + 0.35, sy + 0.12, 6.6, "#E24A3B", 4)
            actor(c, cam, sx, 6.5, y=sy + 0.12, st=P_BLUE, shadow=False, legs_pose='sit', facing=1, arms=((150, 30), (150, 30)), exp='happy', look=(1, 0))
        acts.append((6.5, sledge))
        acts.append((5.2, lambda: actor(c, cam, 1.4, 5.2, st=P_PURP, facing=1, arms=((14, 20), (95, 20)), exp='happy' if t < 3.6 else 'shock', look=(1, 0))))
        def jk():
            J.h = actor(c, cam, 0.2, 2.0, facing=1, walk=t * WALK if t < 1.8 else None, arms=((14, 20), (150, 40)) if 2.2 < t < 2.6 else ((14, 20), (100, 10)) if throw else ((30, 40), (30, 40)),
                        exp='happy', look=(1, -0.2), lean=-8 if 2.2 < t < 2.6 else 6 if throw else 0)
            J.c = cam
        acts.append((2.0, jk)); run_actors(c, cam, acts)
    S5.snow(c, cam, t, J)
    if throw and t < 3.6:
        u = (t - 2.6) / 1.0; zz = lerp(2.0, 5.0, u); p = J.c.P((lerp(0.6, 2.0, u), 1.3 + 0.54 * math.sin(math.pi * u), zz))
        rr = J.c.f * 0.12 / max(0.3, zz - J.c.z); c.arc(*p, rr, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if 3.6 < t < 4.6:
        p = J.c.P((2.0, 1.52, 5.0)); burst(c, p[0], p[1], (t - 3.6), r=140, col="#FFFFFF")
    return "SNOW DAY"

def hop_y(t): return abs(math.sin(t * 1.4)) * 0.9
def seg_moon(c, t):
    cam = cam_path([(0, -1.5, 1.2, -1.0, 1050), (SEG, 0.8, 1.6, 0.6, 1100)], t)
    hop = hop_y(t); x = lerp(-1.6, 0.4, t / SEG)
    def J(c, cam):
        # rover + second astronaut waving by the lander
        box(c, cam, -3.6, 0.35, 5.6, -2.2, 0.75, 6.4, "#D8DCE3", 4); box(c, cam, -3.4, 0.75, 5.8, -2.6, 1.15, 6.2, "#AEB6C4", 4)
        for (wx, wz) in ((-3.4, 5.55), (-2.4, 5.55)):
            p = cam.P((wx, 0.2, wz)); r = cam.f * 0.22 / max(0.3, wz - cam.z); c.arc(*p, r, 0, 6.3); c.set_source_rgb(*INK); c.fill(); c.arc(*p, r * 0.5, 0, 6.3); c.set_source_rgb(*hx("#AEB6C4")); c.fill()
        a = cam.P((-2.5, 1.15, 6.0)); b = cam.P((-2.3, 1.9, 6.0)); stick_line(c, a, b, "#AEB6C4", 3); c.arc(*b, 9, 0, 6.3); c.set_source_rgb(*hx("#E24A3B")); c.fill()
        acts = []
        def a2():
            hp, sc = actor(c, cam, 1.6, 6.0, st=dict(ASTRO, top='#F2C94C', top_d='#C9A23A'), facing=0, arms=((14, 20), (150 + 20 * math.sin(t * 7), 20)), exp='happy', look=(-1, 0))
            helmet(c, hp, sc)
        acts.append((6.0, a2))
        def jk():
            J.h = actor(c, cam, x, 2.6, y=hop, st=ASTRO, facing=1, arms=((70, 40), (70, 40)), exp='happy', look=(1, 0)); helmet(c, *J.h)
        acts.append((2.6, jk)); run_actors(c, cam, acts)
    S5.moon(c, cam, t, J)
    ph = (t * 1.4) % math.pi
    if ph < 0.5: dust(c, *cam.P((x, 0, 2.6)), ph / 0.5)
    return "ON THE MOON"

def seg_under(c, t):
    cam = cam_path([(0, 0.6, 2.2, -1.0, 1050), (SEG, -0.8, 1.9, 0.3, 1100)], t)
    sx = lerp(1.6, -1.2, t / SEG); sy = 1.6 + 0.12 * math.sin(t * 2.2)
    ph = t * 4.2
    def J(c, cam):
        # shipwreck, treasure chest, octopus on a rock, turtle, jellyfish
        sp = [(-5.5, 0, 13), (-2.0, 0, 13), (-1.2, 1.6, 13), (-4.6, 2.2, 13), (-6.0, 1.0, 13)]
        poly(c, cam, sp, hx("#2B5577"), lw=5); quad(c, cam, -3.6, 2.0, -3.45, 4.2, 13, "#2B5577", lw=4)
        box(c, cam, 2.4, 0, 4.0, 3.0, 0.35, 4.4, "#8A5E3C", 4); box(c, cam, 2.4, 0.35, 4.0, 3.0, 0.5, 4.4, "#A4704B", 4)
        p = cam.P((2.7, 0.5, 4.0)); glow(c, p[0], p[1], cam.f * 0.5 / max(0.3, 4.0 - cam.z), hx("#FFD36B"), 0.6 + 0.2 * math.sin(t * 5))
        op = cam.P((3.4, 2.15, 9.0)); osc = cam.f * 0.55 / max(0.3, 9.0 - cam.z)
        for i in range(8):
            a = math.pi * (0.1 + 0.8 * i / 7); w_ = 0.25 * math.sin(t * 2 + i)
            c.move_to(op[0], op[1]); c.curve_to(op[0] + osc * math.cos(a) * 0.8, op[1] + osc * 0.6, op[0] + osc * math.cos(a + w_) * 1.4, op[1] + osc * 0.9, op[0] + osc * math.cos(a + w_) * 1.7, op[1] + osc * 1.2)
        c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(osc * 0.22 + 6); c.stroke_preserve(); c.set_source_rgb(*hx("#E85C8A")); c.set_line_width(osc * 0.22); c.stroke()
        c.save(); c.translate(op[0], op[1] - osc * 0.3); c.scale(osc * 0.6, osc * 0.7); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgb(*hx("#E85C8A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        for ex in (-0.25, 0.25): c.arc(op[0] + ex * osc, op[1] - osc * 0.3, osc * 0.12, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(op[0] + ex * osc, op[1] - osc * 0.28, osc * 0.06, 0, 6.3); c.set_source_rgb(*INK); c.fill()
        tx = 4.5 - (t * 0.6) % 10; tp = cam.P((tx, 3.2, 7.0)); ts = cam.f * 0.5 / max(0.3, 7.0 - cam.z)                      # turtle
        fl = 0.4 * math.sin(t * 3)
        for (dx, dy, a) in ((-0.4, -0.45, -0.6 - fl), (-0.4, 0.45, 0.6 + fl), (0.5, -0.4, -0.3), (0.5, 0.4, 0.3)):
            c.save(); c.translate(tp[0] + dx * ts, tp[1] + dy * ts * 0.6); c.rotate(a); c.scale(ts * 0.45, ts * 0.16); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgb(*hx("#6BBF7A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.arc(tp[0] - ts * 0.85, tp[1], ts * 0.22, 0, 6.3); c.set_source_rgb(*hx("#6BBF7A")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.save(); c.translate(*tp); c.scale(ts * 0.7, ts * 0.45); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#8A6A3C")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        for (jx, jz, ph0) in ((-2.6, 6.0, 0), (0.8, 8.0, 1.7)):                                                                     # jellyfish
            jy = 3.0 + 0.3 * math.sin(t * 1.5 + ph0); jp = cam.P((jx, jy, jz)); js = cam.f * 0.35 / max(0.3, jz - cam.z); pu = 1 + 0.12 * math.sin(t * 4 + ph0)
            for i in range(5):
                xx = jp[0] + (i - 2) * js * 0.3; c.move_to(xx, jp[1]); c.curve_to(xx + 10 * math.sin(t * 3 + i), jp[1] + js * 0.6, xx - 10 * math.sin(t * 3 + i), jp[1] + js * 1.0, xx, jp[1] + js * 1.4)
            c.set_source_rgba(1, 0.8, 1, 0.8); c.set_line_width(4); c.stroke()
            c.save(); c.translate(*jp); c.scale(js * 0.8 * pu, js * 0.6 / pu); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.close_path(); c.restore()
            c.set_source_rgba(*hx("#F4A6E8"), 0.85); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        def jk():
            k1 = math.sin(ph); arms = ((95 + 80 * k1, 20), (95 - 80 * k1, 20))
            J.h = actor(c, cam, sx, 3.0, y=sy, rot=-1.1, shadow=False, facing=-1, walk=ph * 1.6, arms=arms, exp='happy', look=(-1, 0))
            hp, sc = J.h; c.save(); c.translate(*hp); c.rotate(-1.1); c.scale(-1, 1); mask(c, (0, 0), sc); c.restore()
        jk()
    S5.underwater(c, cam, t, J)
    hp, sc = J.h
    for i in range(6):                                                                     # snorkel exhale bubbles every 1.3 s
        e = (t % 1.3) / 1.3; k = e * 1.6 - i * 0.12
        if 0 < k < 1:
            c.arc(hp[0] - 150 * sc + 12 * math.sin(i * 2 + t * 6), hp[1] - 110 * sc - k * 380, (6 + 5 * (i % 3)) * (0.6 + k), 0, 6.3)
            c.set_source_rgba(1, 1, 1, 0.85 * (1 - k)); c.set_line_width(3); c.stroke()
    return "DEEP UNDERWATER"

def cat(c, cam, x, y, z, t, look=0):
    p = cam.P((x, y, z)); s = cam.f * 0.22 / max(0.3, z - cam.z)
    c.save(); c.translate(*p); c.scale(s, s)
    c.move_to(0.5, -0.3); c.curve_to(1.4, -0.4 + 0.2 * math.sin(t * 3), 1.3, -1.3, 1.0, -1.4)
    c.set_source_rgb(*INK); c.set_line_width(0.28); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*hx("#F07A22")); c.set_line_width(0.14); c.stroke()
    c.save(); c.scale(0.8, 0.55); c.arc(0, -0.55, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#F07A22")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.08); c.stroke()
    c.arc(-0.55, -1.0, 0.42, 0, 6.3); c.set_source_rgb(*hx("#F07A22")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    for sx in (-0.85, -0.3):
        c.move_to(sx - 0.12, -1.3); c.line_to(sx, -1.6); c.line_to(sx + 0.15, -1.3); c.close_path(); c.set_source_rgb(*hx("#F07A22")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    for ex in (-0.7, -0.4):
        c.arc(ex + 0.05 * look, -1.05, 0.07, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    c.restore()

def seg_kitchen(c, t):
    cam = cam_path([(0, -0.2, 1.4, -0.4, 1050), (SEG, 1.1, 1.3, 1.5, 1100)], t)
    u = max(0, min(1, (t - 0.2) / 2.0)); x, z, mv = lerp(-0.4, 1.0, u), lerp(2.2, 3.4, u), 0.2 < t < 2.2
    fr = ease((t - 2.3) / 0.5); milk = t > 3.3
    def J(c, cam):
        # wall clock, fruit bowl, kettle, plants, magnets, cat on the worktop, dog asleep in its bed
        p = cam.P((-1.9, 2.25, 4.98)); r = cam.f * 0.2 / max(0.3, 4.98 - cam.z)
        c.arc(*p, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.move_to(*p); c.line_to(p[0], p[1] - r * 0.7); c.move_to(*p); c.line_to(p[0] + r * 0.5 * math.cos(t), p[1] + r * 0.5 * math.sin(t)); c.stroke()
        box(c, cam, -2.6, 0.98, 4.55, -2.2, 1.18, 4.85, "#E9E4D8", 3)
        for i, col in enumerate(("#E24A3B", "#F2C94C", "#3E9B5A")):
            q = cam.P((-2.5 + i * 0.12, 1.24, 4.7)); c.arc(*q, cam.f * 0.07 / max(0.3, 4.7 - cam.z), 0, 6.3); c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        box(c, cam, 0.65, 0.98, 4.6, 0.95, 1.3, 4.85, "#AEB6C4", 3)
        for i in range(3):
            box(c, cam, -0.55 + i * 0.4, 1.62, 4.85, -0.35 + i * 0.4, 1.78, 4.98, "#C0663A", 2)
            q = cam.P((-0.45 + i * 0.4, 1.78, 4.9)); c.arc(q[0], q[1] - 10, cam.f * 0.09 / max(0.3, 4.9 - cam.z), 0, 6.3); c.set_source_rgb(*hx("#3E9B5A")); c.fill()
        for (mx, my, col) in ((1.55, 1.9, "#E24A3B"), (1.75, 1.7, "#F2C94C"), (1.6, 1.4, "#3F7CC4")):
            if fr < 0.05: quad(c, cam, mx, my, mx + 0.12, my + 0.12, 4.19, col, lw=2)
        cat(c, cam, -0.3, 0.98, 4.7, t, look=1 if t > 2.5 else 0)
        box(c, cam, -1.3, 0, 3.5, -0.5, 0.22, 4.15, "#C0663A", 4)
        dog(c, cam, -0.9, 3.85, pose='sit', facing=1, exp='idle', blink=t < 2.6, look=(1, 0), wag=math.sin(t * 9) if t > 2.6 else 0)
        J.h = actor(c, cam, x, z, facing=1 if mv else 0, walk=t * WALK if mv else None, arms=((50, 70), (50, 70)) if mv else ((14, 20), (90, 30)),
                    exp='worried' if mv else 'happy', look=(1, 0.2), lean=8 if mv else 0)
        if milk:
            hp, sc = J.h; q = (hp[0] + 175 * sc, hp[1] + 150 * sc)
            c.rectangle(q[0] - 22 * sc * 1.6, q[1] - 70 * sc * 1.6, 44 * sc * 1.6, 90 * sc * 1.6); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.rectangle(q[0] - 22 * sc * 1.6, q[1] - 40 * sc * 1.6, 44 * sc * 1.6, 22 * sc * 1.6); c.set_source_rgb(*hx("#3F7CC4")); c.fill()
    S5.kitchen(c, cam, t, J, fridge=fr); hp, sc = J.h
    if t > 3.3: sparkles(c, hp[0] + 160 * sc, hp[1] + 60 * sc, t, n=4, spread=140)
    return "MIDNIGHT KITCHEN"

def seg_city(c, t):
    cam = cam_path([(0, -2.5, 1.6, -1.4, 1050), (SEG, 1.2, 1.4, -0.6, 1100)], t)
    x = lerp(-2.8, 1.2, t / SEG)
    def J(c, cam):
        acts = []
        for (sx, sz, st, dirn, ph) in ((-6, 7.2, P_BLUE, 1, 0), (5, 7.0, P_GREEN, -1, 1), (8, 6.6, P_RED, -1, 2.4), (-9, 6.8, P_TEAL, 1, 3.1)):
            xx = sx + dirn * (t * 1.0 + ph)
            acts.append((sz, lambda xx=xx, sz=sz, st=st, dirn=dirn: actor(c, cam, xx, sz, y=0.12, st=st, facing=dirn, walk=t * WALK, arms=((40, 60), (40, 60)), exp='idle', look=(dirn, 0))))
        def walker():
            xx = 4.5 - t * 0.8
            actor(c, cam, xx, 6.2, y=0.12, st=P_PURP, facing=-1, walk=t * WALK, arms=((14, 20), (60, 30)), exp='happy', look=(-1, 0))
            dog(c, cam, xx - 0.9, 6.1, pose='stand', facing=-1, exp='happy', wag=math.sin(t * 10))
            a = cam.P((xx - 0.3, 0.75, 6.2)); b = cam.P((xx - 0.75, 0.45, 6.1)); c.move_to(*a); c.line_to(*b); c.set_source_rgb(*hx("#E24A3B")); c.set_line_width(3); c.stroke()
        acts.append((6.2, walker))
        cx2 = -10 + ((t * 4.0) % 20); z0 = 2.0                                               # near-lane taxi, left to right
        def taxi():
            box(c, cam, cx2, 0.2, z0, cx2 + 2.2, 0.8, z0 + 1.0, "#F2C94C", 5); box(c, cam, cx2 + 0.5, 0.8, z0 + 0.1, cx2 + 1.7, 1.25, z0 + 0.9, "#E0B63F", 5)
            quad(c, cam, cx2 + 0.62, 0.86, cx2 + 1.58, 1.2, z0 + 0.09, "#9FD8F2", lw=3); box(c, cam, cx2 + 0.85, 1.25, z0 + 0.4, cx2 + 1.35, 1.4, z0 + 0.6, "#1B1F2E", 3)
            for wx in (cx2 + 0.45, cx2 + 1.75):
                p = cam.P((wx, 0.2, z0 - 0.01)); rr = cam.f * 0.2 / max(0.3, z0 - cam.z); c.arc(*p, rr, 0, 6.3); c.set_source_rgb(*INK); c.fill()
            p = cam.P((cx2 + 2.2, 0.5, z0)); glow(c, p[0], p[1], cam.f * 0.9 / max(0.3, z0 - cam.z), hx("#FFF1B0"), 0.6)
        acts.append((z0, taxi))
        acts.append((1.7, lambda: setattr(J, 'h', actor(c, cam, x, 1.7, y=0.12, facing=1, walk=t * WALK, arms=((40, 60), (40, 60)), exp='happy', look=(1, 0), lean=4))))
        run_actors(c, cam, acts)
        for i in range(3):                                                                   # pigeons on the far pavement
            p = cam.P((-1.5 + i * 0.4, 0.12, 5.6)); s = cam.f * 0.1 / max(0.3, 5.6 - cam.z); bob = 4 * abs(math.sin(t * 6 + i))
            c.save(); c.translate(p[0], p[1] - s - bob); c.scale(s, s * 0.7); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#8A8FA3")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    S5.city(c, cam, t, J)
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

# ============================================================ sound: real recordings, timed to the action
from scipy.io import wavfile
SR = 48000; LIB = "/home/claude/sfx48/"
_cache = {}
def snd(name, a=0.0, d=None):
    if name not in _cache:
        sr, x = wavfile.read(LIB + name + ".wav"); x = x.astype(np.float32); x /= max(1e-6, np.abs(x).max()); _cache[name] = x
    x = _cache[name]; i = int(a * SR); j = len(x) if d is None else min(len(x), i + int(d * SR)); y = x[i:j].copy()
    f = min(len(y) // 4, int(0.02 * SR));
    if f > 0: y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y
def lowpass(x, k=0.08):
    y = np.empty_like(x); acc = 0.0
    b = np.convolve(x, np.ones(int(1 / k)) / int(1 / k), 'same'); return b
FOOT = [23.93, 24.47, 24.99, 25.55, 26.17, 26.72, 33.74, 34.47, 35.1, 35.72, 36.33, 37.03]

def sounds():
    buf = np.zeros(int((END + 1) * SR), np.float32)
    def put(at, s, g):
        i = int(at * SR); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g
    def foot(at, g=0.5, kind='floor', n=[0]):
        n[0] += 1
        if kind == 'snow': put(at - 0.03, snd("footstep dirt %d" % (3 + n[0] % 2), 0, 0.4), g)
        else: put(at - 0.05, snd("walking foley", FOOT[n[0] % len(FOOT)] - 0.05, 0.32), g)
    for k, f in enumerate(SEGS):
        t0 = k * SEG
        put(t0, snd("swoosh 1", 0, 0.5), 0.25)
        if f is seg_school:
            put(t0, snd("ventilation hum", 0, SEG), 0.18)
            for i in range(int(SEG)): put(t0 + i + 0.5, np.sin(np.arange(int(0.02 * SR)) * 2 * np.pi * 2400 / SR).astype(np.float32) * np.linspace(1, 0, int(0.02 * SR)).astype(np.float32), 0.15)   # clock tick
            tt = 0.3
            while tt < 3.6: foot(t0 + tt, 0.35); tt += math.pi / WALK
            put(t0 + 2.0, snd("chair squeak 10"), 0.6)                     # bumps a desk
            for i in range(5): put(t0 + 0.2 + i * 0.98, snd("wet sounds 1", 0, 0.5), 0.25)   # janitor mopping
        if f is seg_market:
            put(t0, snd("cold storage fan", 2, SEG), 0.3)
            put(t0, snd("shelves rattling 1", 0, 3.5), 0.35); put(t0 + 3.4, snd("shelves rattling 1", 0.5, 1.8), 0.35)   # trolley wheels
            tt = 0.0
            while tt < SEG: foot(t0 + tt, 0.3); tt += math.pi / (WALK * 0.8)
            for i in range(7):
                if (i * 0.8) % 1 < 0.15 or True: pass
            for i in range(int(SEG * 1.25)): put(t0 + i / 1.25, snd("beep 1", 0, 0.25), 0.18)   # cashier scanning (matches the red flash)
            put(t0 + 1.0, snd("box of cereal handled 1") if False else snd("zipper 10", 0, 0.3), 0.0)
        if f is seg_airport:
            put(t0, snd("ambience - air conditioner", 5, SEG), 0.3)
            put(t0, snd("metal sliding 1"), 0.3); put(t0 + 2.1, snd("metal sliding 1"), 0.3); put(t0 + 4.2, snd("metal sliding 1", 0, 1.0), 0.3)   # belt
            tt = 0.0
            while tt < 2.4: foot(t0 + tt, 0.4); tt += math.pi / WALK
            put(t0 + 1.2, snd("suitcase dropped to floor 1"), 0.45)          # bag drops out of the chute
            put(t0 + 3.4, snd("ding 1"), 0.5)                                # spots his bag
        if f is seg_snow:
            put(t0, snd("ambience - woods near suburbs", 10, SEG), 0.35)
            tt = 0.0
            while tt < 1.8: foot(t0 + tt, 0.45, 'snow'); tt += math.pi / WALK
            put(t0 + 2.55, snd("woosh 2"), 0.5)                              # throw
            put(t0 + 3.6, snd("land in dirt 1"), 0.7)                        # snowball splats the snowman
            put(t0 + 0.3, snd("woosh 11"), 0.15)                             # sledge swish
        if f is seg_moon:
            for i in range(6):
                land = (i * math.pi) / 1.4
                if land < SEG: put(t0 + land, lowpass(snd("land in dirt 1"), 0.1), 0.45)
            for i in range(4): put(t0 + 0.6 + i * 1.3, snd("air duster 1", 0, 0.35), 0.18)   # suit breathing hiss
            put(t0 + 1.5, snd("beep 2"), 0.25); put(t0 + 3.8, snd("beep 2"), 0.25)          # radio
        if f is seg_under:
            put(t0, snd("water sounds 11", 0, SEG), 0.35)
            for i in range(5): put(t0 + i * 1.3, snd("blowing bubbles 1", 0, 0.7), 0.45)   # snorkel exhale (matches bubbles)
            st = 0.0
            while st < SEG: put(t0 + st, snd("water moving through 11", 0, 0.5), 0.3); st += math.pi / 4.2   # each arm stroke
        if f is seg_kitchen:
            tt = 0.2
            while tt < 2.2: foot(t0 + tt, 0.35); tt += math.pi / WALK
            put(t0 + 2.3, snd("medicine cabinet opening 1"), 0.6)            # fridge door
            put(t0 + 2.5, snd("cold storage fan", 5, 2.7), 0.35)             # fridge hum while open
            put(t0 + 3.3, snd("glass clink 1"), 0.5)                         # grabs the milk
            put(t0 + 2.7, snd("meow 1"), 0.4)                                # cat notices
            put(t0, snd("cat purring", 0, 2.4), 0.15)
        if f is seg_city:
            put(t0, snd("ambience - air conditioner", 20, SEG), 0.15)
            tt = 0.0
            while tt < SEG: foot(t0 + tt, 0.4); tt += math.pi / WALK
            car = snd("ambience - car sedan idling", 3, SEG); env = np.ones_like(car)
            # taxi passes the camera mid-segment, red car on the far lane
            tt_ = np.arange(len(car)) / SR; ctaxi = -10 + (tt_ * 4.0) % 20
            env = 0.15 + 0.85 * np.exp(-((ctaxi + 1.1) / 3.0) ** 2); put(t0, car * env.astype(np.float32), 0.5)
            put(t0 + 2.2, snd("woosh 13"), 0.35)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/WatchLumo Sets Demo v2.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    wavfile.write('/tmp/sets_fx.wav', SR, sounds())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/sets_fx.wav', '-af', 'volume=1.6,alimiter=limit=0.89', '/tmp/sets_mix.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/sets_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', str(END), out], stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
