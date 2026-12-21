"""Bean Jake: simple cartoon build like the burglar/samurai videos (bean body, long stick legs/arms,
dot hands, big white head). Simple shapes = clean motion. Units: head radius 100 at sc=1, feet at (0,0).
draw(c, x, fy, sc, **pose)"""
import math
import cairocffi as cairo

INK = (0.09, 0.08, 0.13)
def hx(h, k=1.0):
    h = h.lstrip('#'); return tuple(min(1, int(h[i:i + 2], 16) / 255 * k) for i in (0, 2, 4))

JAKE = dict(top='#F07A22', top_d='#C9561A', hair='#6B3E22', hair_d='#4E2B16', skin='#F5C9A3', shoe='#F4F4F4', sole='#D0D6DE',
            legs='#1B1F2E', string='#FFFFFF')
LEG, BODY_H, BODY_W, HEAD_R = 160, 150, 118, 100
LW = 11            # stick limb width
HANDS = []         # device-space hand positions of the last draw() (viewer-left first when facing front)

def stroke_fill(c, fill, lw=7):
    c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()

def stick(c, pts, lw=LW):
    c.move_to(*pts[0])
    if len(pts) == 3: c.curve_to(pts[1][0], pts[1][1], pts[1][0], pts[1][1], *pts[2])
    else: [c.line_to(*p) for p in pts[1:]]
    c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1); c.stroke()

def shoe(c, x, y, facing, st, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    if facing == 0:
        c.save(); c.scale(1, 0.62); c.arc(0, -14, 22, 0, 6.3); c.restore(); stroke_fill(c, hx(st['shoe']), 6)
    else:
        c.move_to(-14 * facing, 0); c.curve_to(-18 * facing, -26, 10 * facing, -30, 30 * facing, -10)
        c.curve_to(40 * facing, -4, 36 * facing, 4, 28 * facing, 4); c.close_path(); stroke_fill(c, hx(st['shoe']), 6)
    c.restore()

SKIN = ['#F5C9A3']   # set per character in draw(); real skin tone, never plain white (owner, 21 Dec)
def hand(c, x, y):
    c.arc(x, y, 13, 0, 6.3); stroke_fill(c, hx(SKIN[0]), 6)

def arm(c, sh, a1, a2, L1=78, L2=74):
    """angles in degrees from straight down, + = towards screen right."""
    r1, r2 = math.radians(a1), math.radians(a1 + a2)
    el = (sh[0] + L1 * math.sin(r1), sh[1] + L1 * math.cos(r1))
    hd = (el[0] + L2 * math.sin(r2), el[1] + L2 * math.cos(r2))
    stick(c, [sh, el, hd]); hand(c, *hd); HANDS.append(c.user_to_device(*hd)); return hd

HAND = [None, None]      # device position of [viewer-left, viewer-right] hand after draw()
def ik(sh, tx, ty, side, L1=78, L2=74):
    """2-bone IK in bean units: angles (screen-right convention) so the hand lands on (tx,ty); elbow bends outward."""
    dx, dy = tx - sh[0], ty - sh[1]; d = max(abs(L1 - L2) + 1, min(L1 + L2 - 0.5, math.hypot(dx, dy)))
    base = math.atan2(dx, dy); al = math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    best = None
    for sgn in (1, -1):
        a1 = base + sgn * al; ex, ey = sh[0] + L1 * math.sin(a1), sh[1] + L1 * math.cos(a1)
        a12 = math.atan2(sh[0] + d * math.sin(base) - ex, sh[1] + d * math.cos(base) - ey)
        score = ex * side
        if best is None or score > best[0]: best = (score, math.degrees(a1), math.degrees(a12 - a1))
    return best[1], best[2]
def _arm(c, sh, spec, i):
    if isinstance(spec[0], str):                       # ('ik', device_x, device_y)
        tx, ty = c.device_to_user(spec[1], spec[2]); a1, a2 = ik(sh, tx, ty, -1 if i == 0 else 1)
    else:
        a1, a2 = spec; a1, a2 = (-a1, -a2) if i == 0 else (a1, a2)
    hd = arm(c, sh, a1, a2); HAND[i] = c.user_to_device(*hd)

def face(c, hcx, hcy, R, look, exp, facing, blink, st):
    off = {0: 0.0, 1: 0.28, -1: -0.28}[facing] * R
    ex = 0.33 * R; ey = -0.05 * R
    lx, ly = look[0] * 0.07 * R, look[1] * 0.06 * R
    sizes = dict(shock=(0.17, 0.07), idle=(0.13, 0.065), happy=(0.13, 0.065), worried=(0.14, 0.06), smug=(0.13, 0.065), angry=(0.13, 0.07), scared=(0.16, 0.05))
    er, pr = [v * R for v in sizes.get(exp, sizes['idle'])]
    for s in (-1, 1):
        x = hcx + off + s * ex * (0.8 if (facing and s == -facing) else 1.0); y = hcy + ey
        if blink or exp == 'happy':
            c.new_path(); c.arc(x, y + er * 0.3, er * 0.9, math.pi * 1.15, math.pi * 1.85) if exp == 'happy' and not blink else (c.move_to(x - er, y), c.line_to(x + er, y))
            c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()
        else:
            c.save(); c.translate(x, y); c.scale(1, 1.12); c.arc(0, 0, er, 0, 6.3); c.restore(); stroke_fill(c, (1, 1, 1), 6)
            c.arc(x + lx, y + ly, pr, 0, 6.3); c.set_source_rgb(*INK); c.fill()
        # brows: (inner_dy, outer_dy, arch) in R units, negative = up.  inner end is the one nearer the nose.
        BR = {'idle': (0, 0, 0), 'happy': (-0.03, -0.03, -0.05), 'shock': (-0.13, -0.11, -0.07), 'worried': (-0.13, 0.03, 0),
              'angry': (0.08, -0.06, 0), 'smug': (0, 0, 0) if s == -1 else (-0.08, -0.12, -0.03), 'scared': (-0.15, -0.02, -0.03)}
        di, do, ar = BR.get(exp, BR['idle'])
        by = y - er * 1.6; xi, xo = x - s * er * 1.0, x + s * er * 1.0
        c.move_to(xo, by + do * R); c.curve_to(xo + (xi - xo) * 0.33, by + (do + ar * 2) * R, xo + (xi - xo) * 0.66, by + (di + ar * 2) * R, xi, by + di * R)
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    mx, my = hcx + off * 1.1, hcy + 0.42 * R
    c.new_path()
    if exp == 'shock':
        c.save(); c.translate(mx, my + 4); c.scale(0.8, 1.1); c.arc(0, 0, 0.13 * R, 0, 6.3); c.restore(); stroke_fill(c, hx('#5A1E24'), 6)
    elif exp == 'happy':
        c.arc(mx, my - 0.1 * R, 0.2 * R, 0.15 * math.pi, 0.85 * math.pi); c.close_path(); stroke_fill(c, hx('#5A1E24'), 6)
    elif exp == 'smug':
        c.move_to(mx - 0.14 * R, my); c.curve_to(mx - 0.02 * R, my + 0.08 * R, mx + 0.1 * R, my + 0.02 * R, mx + 0.17 * R, my - 0.07 * R)
        c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    elif exp == 'angry':
        c.move_to(mx - 0.13 * R, my + 0.05 * R); c.curve_to(mx - 0.05 * R, my - 0.04 * R, mx + 0.05 * R, my - 0.04 * R, mx + 0.13 * R, my + 0.05 * R)
        c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    elif exp == 'scared':
        c.save(); c.translate(mx, my + 2); c.scale(1.3, 0.55); c.arc(0, 0, 0.1 * R, 0, 6.3); c.restore(); stroke_fill(c, hx('#5A1E24'), 6)
    elif exp == 'worried':
        c.move_to(mx - 0.13 * R, my + 0.04 * R); c.curve_to(mx - 0.04 * R, my - 0.05 * R, mx + 0.04 * R, my + 0.05 * R, mx + 0.13 * R, my - 0.02 * R)
        c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    else:
        c.move_to(mx - 0.1 * R, my); c.line_to(mx + 0.1 * R, my); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()

def hair(c, hcx, hcy, R, facing, st):
    off = {0: 0.0, 1: 0.2, -1: -0.2}[facing] * R
    c.new_path()
    c.move_to(hcx - R * 0.98, hcy - R * 0.05)
    c.curve_to(hcx - R * 1.05, hcy - R * 1.1, hcx + R * 1.05, hcy - R * 1.15, hcx + R * 0.98, hcy - R * 0.05)
    c.curve_to(hcx + R * 0.7, hcy - R * 0.42, hcx + off + R * 0.3, hcy - R * 0.5, hcx + off + R * 0.05, hcy - R * 0.32)   # fringe swoop
    c.curve_to(hcx + off - R * 0.2, hcy - R * 0.62, hcx - R * 0.7, hcy - R * 0.5, hcx - R * 0.98, hcy - R * 0.05)
    c.close_path(); stroke_fill(c, hx(st['hair']), 7)
    if st.get('zero_g'):                             # zero gravity: hair floats up in tufts
        ph = st.get('zg_t', 0.0)
        for i, a0 in enumerate((-0.75, -0.4, -0.05, 0.3, 0.65)):
            bx, by = hcx + math.sin(a0) * R * 0.92, hcy - math.cos(a0) * R * 0.92; sway = 0.18 * math.sin(ph * 2.2 + i)
            tx, ty = bx + math.sin(a0 * 1.4 + sway) * R * 0.55, by - math.cos(a0 * 1.4 + sway) * R * 0.55
            c.move_to(bx - R * 0.14, by + R * 0.05); c.curve_to(bx - R * 0.1, by - R * 0.2, tx - R * 0.05, ty + R * 0.12, tx, ty)
            c.curve_to(tx + R * 0.05, ty + R * 0.12, bx + R * 0.1, by - R * 0.2, bx + R * 0.14, by + R * 0.05); c.close_path(); stroke_fill(c, hx(st['hair']), 6)
        return
    c.move_to(hcx + R * 0.1, hcy - R * 1.02); c.curve_to(hcx + R * 0.2, hcy - R * 1.3, hcx + R * 0.45, hcy - R * 1.25, hcx + R * 0.5, hcy - R * 1.12)
    c.curve_to(hcx + R * 0.4, hcy - R * 1.05, hcx + R * 0.3, hcy - R * 1.0, hcx + R * 0.1, hcy - R * 1.02); stroke_fill(c, hx(st['hair']), 6)   # tuft

def draw(c, x, fy, sc, facing=0, walk=None, arms=((8, 10), (8, 10)), exp='idle', look=(0, 0), blink=False,
         tilt=0.0, lean=0.0, bob=0.0, squash=1.0, st=JAKE, legs_pose=None):
    """facing: 0 front, 1 three-quarter/side to the right, -1 to the left. walk: phase (radians) or None.
    arms: ((upper, fore) viewer-left, (upper, fore) viewer-right) in degrees from down (+ = outward)."""
    SKIN[0] = st.get('skin') or '#F5C9A3'
    if SKIN[0].upper() in ('#FFFFFF', '#FFF'): SKIN[0] = '#F5C9A3'
    HANDS.clear()
    c.save(); c.translate(x, fy); c.scale(sc, sc)
    hipY = -LEG + bob; bodyTop = hipY - BODY_H * squash
    lf = -1 if facing == 0 else facing
    # legs
    if walk is not None:
        A = 0.42
        for k, s_ in ((0, 1), (1, -1)):
            a = A * math.sin(walk + k * math.pi) * (1 if facing else 0.35)
            hip = (-18 * s_ if facing == 0 else 6 * s_, hipY)
            knee_b = 0.25 * max(0.0, math.sin(walk + k * math.pi + 1.2))
            kn = (hip[0] + math.sin(a) * LEG * 0.5 * (facing or 1) + 12 * knee_b * (facing or 1), hip[1] + math.cos(a) * LEG * 0.5)
            ft = (hip[0] + math.sin(a) * LEG * (facing or 1), hip[1] + math.cos(a) * LEG - (14 * knee_b if facing else 22 * max(0, math.sin(walk + k * math.pi))))
            stick(c, [hip, kn, ft]); shoe(c, ft[0], ft[1], facing, st)
    elif legs_pose == 'float':                       # zero-g: knees drift forward, feet trail back
        for s_ in (1, -1):
            hip = (s_ * 20, hipY); kn = (s_ * 26 + (facing or 0) * 30, hipY + LEG * 0.5); ft = (s_ * 24 - (facing or 0) * 40, hipY + LEG * 0.9)
            stick(c, [hip, kn, ft]); shoe(c, ft[0], ft[1], facing, st)
    elif legs_pose in ('crouch', 'tuck'):
        fy0 = 0 if legs_pose == 'crouch' else hipY + LEG * 0.75
        for s_ in (1, -1):
            hip = (s_ * 20, hipY); ft = (s_ * 34 + facing * 10, fy0)
            kn = (s_ * (30 if facing else 62) + facing * 75, (hipY + fy0) / 2 - (18 if legs_pose == 'crouch' else 30))
            stick(c, [hip, kn, ft]); shoe(c, ft[0], ft[1], facing, st)
    elif legs_pose == 'sit':
        for s_ in (1, -1):
            hip = (s_ * 22, hipY); kn = (s_ * 30 + (facing or 0) * 60, hipY - 6); ft = (kn[0], 0)
            stick(c, [hip, kn, ft]); shoe(c, ft[0], ft[1], facing, st)
    else:
        for s_ in (1, -1):
            hip = (s_ * 20, hipY); ft = (s_ * 30, 0); stick(c, [hip, ((hip[0] + ft[0]) / 2, (hip[1] + ft[1]) / 2), ft]); shoe(c, ft[0] + (facing * 8), 0, facing, st)
    c.save(); c.translate(0, hipY); c.rotate(math.radians(lean)); c.translate(0, -hipY)
    bw_ = st.get('bw', 1.0); shL = (-BODY_W * 0.46 * bw_, bodyTop + 38); shR = (BODY_W * 0.46 * bw_, bodyTop + 38)
    if facing: shL, shR = (shL[0] * 0.7 + facing * 8, shL[1]), (shR[0] * 0.7 + facing * 8, shR[1])
    back_arm, front_arm = ((0, shL), (1, shR)) if facing >= 0 else ((1, shR), (0, shL))
    if facing:   # far arm behind the body
        i, sh = (0, shL) if facing > 0 else (1, shR); _arm(c, sh, arms[i], i)
    # bean body (hoodie)
    w = BODY_W * (0.82 if facing else 1.0) / 2 * st.get('bw', 1.0)
    lay = st.get('layers') or []                     # jumpers worn UNDER the top one: their hems peek out below (innermost = longest)
    for i, col in enumerate(lay):
        k = len(lay) - i; yb = hipY + 12 + 16 * k
        c.new_path(); c.move_to(-w * (0.66 + 0.03 * k), hipY - 30); c.line_to(w * (0.66 + 0.03 * k), hipY - 30)
        c.curve_to(w * (0.7 + 0.03 * k), yb - 4, w * (0.6 + 0.03 * k), yb, w * (0.55 + 0.03 * k), yb)
        c.line_to(-w * (0.55 + 0.03 * k), yb); c.curve_to(-w * (0.6 + 0.03 * k), yb, -w * (0.7 + 0.03 * k), yb - 4, -w * (0.66 + 0.03 * k), hipY - 30); c.close_path()
        stroke_fill(c, hx(col), 6)
        for j in range(-3, 4):                       # knit ribbing so it reads as a jumper hem
            c.move_to(j * w * 0.15, yb - 12); c.line_to(j * w * 0.15, yb - 2); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(3); c.stroke()
    c.new_path(); c.move_to(-w * 0.86, bodyTop + 20)
    c.curve_to(-w * 0.9, bodyTop - 8, w * 0.9, bodyTop - 8, w * 0.86, bodyTop + 20)
    c.curve_to(w * 1.12, hipY - 40, w * 1.05, hipY + 6, w * 0.6, hipY + 12)
    c.line_to(-w * 0.6, hipY + 12); c.curve_to(-w * 1.05, hipY + 6, -w * 1.12, hipY - 40, -w * 0.86, bodyTop + 20)
    c.close_path(); stroke_fill(c, hx(st['top']), 7)
    # shade side + pocket + strings
    c.save(); c.new_path(); c.move_to(w * 0.3, bodyTop + 10); c.curve_to(w * 1.0, bodyTop + 30, w * 1.1, hipY - 30, w * 0.55, hipY + 10)
    c.line_to(w * 0.75, hipY + 8); c.curve_to(w * 1.05, hipY - 30, w * 1.05, bodyTop + 30, w * 0.6, bodyTop + 6); c.close_path()
    c.set_source_rgba(*hx(st['top_d']), 0.55); c.fill(); c.restore()
    px = facing * w * 0.25
    if st.get('belt'):      # santa / uniform: belt + buckle + fur trim, no hoodie pocket
        c.rectangle(-w * 1.02, hipY - 58, w * 2.04, 26); stroke_fill(c, hx(st['belt']), 5)
        c.rectangle(px - 18, hipY - 62, 36, 34); stroke_fill(c, hx('#F2C94C'), 5)
        if st.get('trim'):
            c.move_to(-w * 0.62, hipY + 12); c.line_to(w * 0.62, hipY + 12); c.set_source_rgb(*INK); c.set_line_width(30); c.set_line_cap(1); c.stroke()
            c.move_to(-w * 0.62, hipY + 12); c.line_to(w * 0.62, hipY + 12); c.set_source_rgb(1, 1, 1); c.set_line_width(18); c.stroke()
            c.move_to(px, bodyTop + 4); c.line_to(px, hipY - 60); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
            c.move_to(px, bodyTop + 4); c.line_to(px, hipY - 60); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()
    else:
        c.rectangle(px - w * 0.5, hipY - 52, w * 1.0, 34); stroke_fill(c, hx(st['top_d']), 5)
    for s_ in ((-1, 1) if not st.get('belt') else ()):
        c.move_to(px + s_ * 12, bodyTop + 14); c.line_to(px + s_ * 14, bodyTop + 52)
        c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(1); c.stroke()
        c.move_to(px + s_ * 12, bodyTop + 14); c.line_to(px + s_ * 14, bodyTop + 52)
        c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    # near arm(s)
    for i, sh in ((0, shL), (1, shR)):
        if facing and ((facing > 0 and i == 0) or (facing < 0 and i == 1)): continue
        _arm(c, sh, arms[i], i)
    # head
    hcx, hcy = 0 + facing * 6, bodyTop - HEAD_R * 0.72
    c.save(); c.translate(hcx, hcy + HEAD_R * 0.7); c.rotate(math.radians(tilt)); c.translate(-hcx, -(hcy + HEAD_R * 0.7))
    c.save(); c.translate(hcx, hcy); c.scale(1.0, 0.93); c.arc(0, 0, HEAD_R, 0, 6.3); c.restore(); stroke_fill(c, hx(SKIN[0]), 8)
    if facing:   # ear on the far side hidden; near ear
        c.arc(hcx - facing * HEAD_R * 0.86, hcy + 8, 16, 0, 6.3); stroke_fill(c, hx(SKIN[0]), 6)
    if st.get('hat'): santa_hat(c, hcx, hcy, HEAD_R, facing, st)
    elif st.get('cap'): cap(c, hcx, hcy, HEAD_R, facing, st)
    else: hair(c, hcx, hcy, HEAD_R, facing, st)
    if st.get('cheeks'):
        for s_ in (-1, 1):
            c.save(); c.translate(hcx + s_ * HEAD_R * 0.55 + facing * 20, hcy + HEAD_R * 0.3); c.scale(1, 0.6); c.arc(0, 0, HEAD_R * 0.17, 0, 6.3); c.restore(); c.set_source_rgba(1, 0.45, 0.45, 0.6); c.fill()
    face(c, hcx, hcy + 10, HEAD_R, look, exp, facing, blink, st)
    if st.get('beard'): beard(c, hcx, hcy + 10, HEAD_R, facing, exp)
    c.restore(); c.restore(); c.restore()

def santa_hat(c, hcx, hcy, R, facing, st):
    off = facing * R * 0.15
    c.new_path(); c.move_to(hcx - R * 0.98, hcy - R * 0.35)
    c.curve_to(hcx - R * 0.9, hcy - R * 1.3, hcx + R * 0.3, hcy - R * 1.6, hcx + R * 1.25 + off, hcy - R * 1.05)
    c.curve_to(hcx + R * 0.8, hcy - R * 1.0, hcx + R * 0.95, hcy - R * 0.7, hcx + R * 0.98, hcy - R * 0.35); c.close_path()
    stroke_fill(c, hx('#D62F2F'), 7)
    c.arc(hcx + R * 1.28 + off, hcy - R * 1.02, R * 0.2, 0, 6.3); stroke_fill(c, (1, 1, 1), 6)
    c.save(); c.translate(hcx, hcy - R * 0.38); c.scale(1.0, 0.2); c.arc(0, 0, R * 1.04, 0, 6.3); c.restore(); stroke_fill(c, (1, 1, 1), 6)
    c.save(); c.translate(hcx, hcy - R * 0.38); c.rectangle(-R * 1.02, -R * 0.18, R * 2.04, R * 0.3); c.restore(); stroke_fill(c, (1, 1, 1), 6)

def cap(c, hcx, hcy, R, facing, st):
    c.new_path(); c.move_to(hcx - R * 0.95, hcy - R * 0.3)
    c.curve_to(hcx - R * 0.95, hcy - R * 1.2, hcx + R * 0.95, hcy - R * 1.2, hcx + R * 0.95, hcy - R * 0.3); c.close_path()
    stroke_fill(c, hx(st.get('capcol', '#3B5B3B')), 7)
    c.save(); c.translate(hcx + facing * R * 0.3, hcy - R * 0.3); c.scale(1.0, 0.22); c.arc(0, 0, R * 1.15, 0, 6.3); c.restore(); stroke_fill(c, hx(st.get('capcol2', '#2C462C')), 6)
    c.arc(hcx, hcy - R * 0.75, R * 0.14, 0, 6.3); stroke_fill(c, hx('#F2C94C'), 5)

def beard(c, hcx, hcy, R, facing, exp):
    off = facing * R * 0.2; my = hcy + R * 0.42
    c.new_path(); c.move_to(hcx - R * 0.95, hcy + R * 0.1)
    c.curve_to(hcx - R * 1.02, hcy + R * 0.8, hcx - R * 0.4, hcy + R * 1.2, hcx + off, hcy + R * 1.18)
    c.curve_to(hcx + R * 0.4, hcy + R * 1.2, hcx + R * 1.02, hcy + R * 0.8, hcx + R * 0.95, hcy + R * 0.1)
    c.curve_to(hcx + R * 0.6, hcy + R * 0.5, hcx + off + R * 0.3, my + R * 0.18, hcx + off, my + R * 0.18)
    c.curve_to(hcx + off - R * 0.3, my + R * 0.18, hcx - R * 0.6, hcy + R * 0.5, hcx - R * 0.95, hcy + R * 0.1)
    c.close_path(); stroke_fill(c, (1, 1, 1), 7)
    for s_ in (-1, 1):   # moustache
        c.save(); c.translate(hcx + off + s_ * R * 0.2, my - R * 0.08); c.rotate(s_ * 0.25); c.scale(1.0, 0.5); c.arc(0, 0, R * 0.24, 0, 6.3); c.restore(); stroke_fill(c, (1, 1, 1), 6)

def head_point(x, fy, sc, bob=0.0):
    return (x, fy + sc * (-LEG + bob - BODY_H - HEAD_R * 0.72))

HEIGHT = LEG + BODY_H + HEAD_R * 1.65    # ~ 475 units

if __name__ == '__main__':
    import sys
    W, H = 1600, 700
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0.82, 0.86, 0.92); c.paint()
    poses = [dict(facing=0, exp='idle'), dict(facing=0, exp='happy', arms=((20, 15), (150, 30))), dict(facing=0, exp='shock', arms=((140, 30), (140, 30))),
             dict(facing=-1, walk=0.0, exp='idle', arms=((25, 10), (-15, 12))), dict(facing=-1, walk=math.pi / 2, exp='idle', arms=((-10, 10), (20, 12)), lean=-4),
             dict(facing=1, exp='smug', look=(1, 0), tilt=6), dict(facing=0, exp='worried', look=(-1, -0.5), arms=((30, 100), (30, 100)))]
    for i, p in enumerate(poses):
        draw(c, 120 + i * 225, 640, 1.15, **p)
    surf.write_to_png(sys.argv[1] if len(sys.argv) > 1 else '/tmp/bean.png'); print('ok')
