"""Acting kit for the flat 2D engine (y3026 characters): named poses, jumps with squash and stretch,
hat wobble, eyes on the action, contact shadows. One call draws a fully acted character:

    from acting import *
    act(c, "kid", ME, x, fy, 1.0, t, "happy", POSE["CHEER"], seed=1,
        jump=(34.3, 80), look_at=(x + 300, 700), hat="#e23b5a")

Poses are front view; L = screen-left arm, R = screen-right arm. mirror(p) swaps them.
"""
import math
from y3026 import A_, Art, OLC, H_
from y3026 import cairo

HEAD = {"kid": 694, "man": 852, "mom": 832}          # head-top height above the feet at sc=1
FACE = {"kid": (640, 440, 112), "man": (800, 590, 118), "mom": (790, 580, 118)}   # face top, face bottom (above feet), half width

POSE = {
    "IDLE":       dict(L=(20, 10, False), R=(20, 10, False)),
    "CHEER":      dict(L=(60, 120, False), R=(60, 120, False)),     # both arms up
    "FIST_PUMP":  dict(L=(20, 10, False), R=(150, 160, False)),     # one arm straight up
    "ONE_UP":     dict(L=(10, 15, False), R=(60, 120, False)),      # one arm raised, counting down
    "WAVE":       dict(L=(20, 10, False), R=(160, 120, False)),
    "WAVE_BIG_L": dict(L=(70, 160, False), R=(10, 15, False)),
    "WAVE_BIG_R": dict(L=(10, 15, False), R=(70, 160, False)),
    "HANDS_UP":   dict(L=(110, 160, True), R=(110, 160, True)),     # whoa / surprised
    "FISTS_UP":   dict(L=(70, 175, True), R=(70, 175, True)),       # yes! / tense
    "CHEEKS":     dict(L=(25, 165, True), R=(25, 165, True)),       # hands up by the face: shock (never over it)
    "HIPS":       dict(L=(55, -40, True), R=(55, -40, True)),       # hands on hips
    "SHRUG":      dict(L=(45, 100, True), R=(45, 100, True)),       # palms out low
    "NERVOUS":    dict(L=(40, -60, True), R=(40, -60, True)),       # hands together in front
    # (no CROSSED / HEAD_HANDS: on this rig they read as broken Z-arms and teddy-bear ears, reviewer 22 Dec)
    "REACH":      dict(L=(80, 80, False), R=(80, 80, False)),       # arms wide
    "POINT_R":    dict(L=(20, 10, False), R=(90, 90, False)),       # point at something screen-right (only at a real thing)
    "HEART":      dict(L=(20, 10, False), R=(-30, 150, True)),      # hand on chest
    "HUG_L":      dict(L=(70, 160, False), R=(40, 30, False)),      # left partner of a side hug (inner arm round the other)
    "HUG_R":      dict(L=(40, 30, False), R=(70, 160, False)),      # right partner
}
# Expressions the rig can draw. Anything else draws a BLANK face, so act() maps common words onto these.
EXPS = {"idle", "happy", "unsure", "smug", "shocked", "tired", "sad", "angry", "scared", "sleep"}
EXP_ALIAS = {"bored": "unsure", "worried": "scared", "nervous": "scared", "annoyed": "angry", "surprised": "shocked", "excited": "happy",
             "laugh": "happy", "love": "happy", "proud": "happy", "suspicious": "smug", "embarrassed": "scared", "confused": "unsure", "panic": "scared"}
def fix_exp(e): return e if e in EXPS else EXP_ALIAS.get(e, "idle")
def mirror(p):
    q = dict(p); q["L"], q["R"] = p["R"], p["L"]; return q
POSE["POINT_L"] = mirror(POSE["POINT_R"]); POSE["WAVE_L"] = mirror(POSE["WAVE"]); POSE["FIST_PUMP_L"] = mirror(POSE["FIST_PUMP"])

def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def hop(t, t0, h=80, d=.55):
    """A jump starting at t0: crouch (anticipation), arc, landing squash. Returns (lift_px, squash)."""
    u = t - t0
    if -.09 < u < 0: return 0.0, .10 * (1 + u / .09)                  # crouch: squashed
    if 0 <= u < d: return h * math.sin(math.pi * u / d), -.08 * math.cos(math.pi * u / d)   # stretched going up, back to normal at the top
    if d <= u < d + .12: return 0.0, .12 * (1 - (u - d) / .12)        # land: squash and settle
    return 0.0, 0.0

def bob(t, seed=0, amp=10, rate=6.0):
    """Party bounce: small hops on the beat."""
    return amp * abs(math.sin(t * rate + seed * 1.7))

class squash:
    """with squash(c, x, fy, s): scale around the feet. s > 0 squashes (wider, shorter), s < 0 stretches."""
    def __init__(s, c, x, fy, amt): s.c, s.x, s.fy, s.a = c, x, fy, amt
    def __enter__(s): s.c.save(); s.c.translate(s.x, s.fy); s.c.scale(1 + s.a, 1 - s.a); s.c.translate(-s.x, -s.fy); return s
    def __exit__(s, *a): s.c.restore()

def look_dict(st, eye_xy, target_xy, amt=9):
    """Style dict with the pupils turned toward target_xy (world coords)."""
    if target_xy is None: return st
    dx, dy = target_xy[0] - eye_xy[0], target_xy[1] - eye_xy[1]; d = math.hypot(dx, dy) or 1
    return dict(st, look=(amt * dx / d, amt * dy / d))

def shadow(c, x, fy, w=120, a=.22):
    """Soft contact shadow under the feet: grounds a flat character."""
    c.save(); c.translate(x, fy + 4); c.scale(w, w * .18)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

def party_hat(c, x, top, col="#e23b5a", s=1.0, tilt=0.0):
    c.save(); c.translate(x, top + 22 * s); c.rotate(tilt); c.translate(-x, -(top + 22 * s))
    A = Art(c, 5, OLC); A.poly([(x - 46 * s, top + 22 * s), (x + 46 * s, top + 22 * s), (x + 6 * s, top - 110 * s)], H_(col), smooth=False)
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(6 * s)
    for k in (.35, .65): c.new_path(); c.move_to(x - 46 * s * (1 - k) + 6 * s * k - 4, top + 22 * s - 132 * s * k); c.line_to(x + 46 * s * (1 - k) + 6 * s * k + 4, top + 22 * s - 132 * s * k); c.stroke()
    A.ell(x + 6 * s, top - 112 * s, 16 * s, 16 * s, H_("#ffd23f")); c.restore()

LIGHT = None   # grown-up look: dict(x=light_world_x, shade=.2, rim=(1,.86,.62), rim_a=.55): two-tone shading + rim light on every character
def _lit_group(c, x, y, ht):
    L = LIGHT; pat = c.pop_group(); c.set_source(pat); c.paint()
    side = 1 if L.get("x", 1e9) > x else -1
    g = cairo.LinearGradient(x - side * 160, 0, x + side * 40, 0); g.add_color_stop_rgba(0, .08, .06, .16, L.get("shade", .2)); g.add_color_stop_rgba(1, .08, .06, .16, 0)
    c.set_source(g); c.mask(pat)
    if L.get("rim_a", 0) > 0:
        c.push_group(); c.set_source_rgba(*L.get("rim", (1, .86, .62)), L["rim_a"]); c.mask(pat); c.set_operator(cairo.OPERATOR_DEST_OUT)
        c.save(); c.translate(-side * L.get("rim_w", 7), 0); c.set_source(pat); c.paint(); c.restore(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def act(c, kind, st, x, fy, sc, t, exp, pose, seed=0, jump=None, bounce=0, look_at=None, hat=None, hat_s=1.0, shadow_w=None, view="front", face=None, **kw):
    """Draw one acted character. jump=(t0, height) for a jump with squash; bounce=amp for party hopping;
    look_at=(wx, wy) turns the eyes; hat=colour adds a party hat that wobbles with the motion."""
    lift, sq = 0.0, 0.0
    if jump: lift, sq = hop(t, jump[0], jump[1] if len(jump) > 1 else 80)
    if bounce and not lift: lift = bob(t, seed, bounce)
    if shadow_w is not False: shadow(c, x, fy, (shadow_w or 120) * sc * (1 - min(.5, lift / 300)), .22 * (1 - min(.6, lift / 200)))
    y = fy - lift; ht = HEAD.get(kind, 694) * sc
    st2 = look_dict(st, (x, y - ht + 150 * sc), look_at) if (look_at and view == "front") else st
    if face in ("left", "right") and view == "front": view = "3q"                  # head and body turned toward someone (3/4 view)
    flip = face == "left"
    if LIGHT: c.push_group()
    if flip: c.save(); c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
    with squash(c, x, y, sq):
        A_(c, kind, st2 if not flip else dict(st2, look=(-st2.get("look", (0, 0))[0], st2.get("look", (0, 0))[1])), x, y, sc, t, fix_exp(exp), pose, seed, view=view, **kw)
        if hat: party_hat(c, x + 6 * sc, y - ht, hat, sc * hat_s, .12 * math.sin(t * 9 + seed) * (1 + lift / 60))
    if flip: c.restore()
    if LIGHT: _lit_group(c, x, y, ht)
    return y

def face_box(kind, x, fy, sc):
    """Face rectangle (world coords) for checks and for keeping labels off faces."""
    ft, fb, hw = FACE.get(kind, FACE["kid"]); return (x - hw * sc, fy - ft * sc, x + hw * sc, fy - fb * sc)
