"""Christmas props: Santa, sleigh, deer, cookie, tree, crab, snow roof."""
import sys; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
from bro import MAN
RD, WH = H_("#d8232f"), H_("#ffffff")
def _hat(ctx, A, st, hx, hy, hr):
    P = lambda a, b: (hx + hr * a, hy + hr * b); r = hr
    A.shape(lambda k: (k.move_to(*P(-.82, .05)), k.curve_to(*P(-1.0, .55), *P(-.75, 1.5), *P(0, 1.62)), k.curve_to(*P(.75, 1.5), *P(1.0, .55), *P(.82, .05)), k.curve_to(*P(.6, .34), *P(.35, .30), *P(0, .34)), k.curve_to(*P(-.35, .30), *P(-.6, .34), *P(-.82, .05))), WH)
    for sg in (-1, 1): A.shape(lambda k: (k.move_to(*P(0, .38)), k.curve_to(*P(sg * .2, .28), *P(sg * .45, .34), *P(sg * .58, .56)), k.curve_to(*P(sg * .35, .62), *P(sg * .12, .58), *P(0, .46)), k.close_path()), H_("#f1f3f8"))
    A.ell(hx, hy + hr * .68, hr * .17, hr * .10, H_("#8a2336"))
    A.shape(lambda k: (k.move_to(*P(-.92, -.42)), k.curve_to(*P(-.85, -1.5), *P(.2, -1.75), *P(1.0, -1.15)), k.curve_to(*P(1.25, -.95), *P(1.3, -.7), *P(1.25, -.45)), k.curve_to(*P(1.1, -.8), *P(.95, -.8), *P(.9, -.42)), k.close_path()), RD); A.ell(hx + hr * 1.25, hy - hr * .36, hr * .22, hr * .22, WH)
    A.poly([P(-1.06, -.60), P(0, -.78), P(1.06, -.60), P(1.04, -.30), P(0, -.46), P(-1.04, -.30)], WH, smooth=True)
def _coat(ctx, A, st, cx, bt, tb, hip_y, g):
    A.ell(cx, (bt + hip_y) / 2 + 30, 98, (hip_y - bt) * .42, RD); A.poly([(cx - 14, bt + 20), (cx + 14, bt + 20), (cx + 14, hip_y), (cx - 14, hip_y)], WH, smooth=False); y = hip_y - 44
    A.poly([(cx - 94, y - 16), (cx + 94, y - 16), (cx + 92, y + 16), (cx - 92, y + 16)], H_("#22232b"), smooth=False); A.poly([(cx - 26, y - 24), (cx + 26, y - 24), (cx + 26, y + 24), (cx - 26, y + 24)], H_("#ffd23f"), smooth=False)
SANTA = dict(guy(14, moutfit="jumper"), top=RD, top2=WH, pants=RD, shoe=H_("#22232b"), sole=H_("#22232b"), hair=WH, skin=H_("#f6c9a0"), over_head=_hat, over_torso=_coat, beard=None, stubble=False, glasses=False)
def santa(c, x, fy, sc, lt, exp="happy", pose=P0, seed=2, **kw): actor(c, "man", SANTA, x, fy, sc, [(0, dict(exp=exp, pose=pose, **kw))], lt, seed)
def deer(c, x, y, s, t, fly=True):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC); b, d = H_("#b0743c"), H_("#8a5528"); w = math.sin(t * 9)
    for dx, p, col in ((-70, 1, d), (60, -1, d), (-50, -1, b), (85, 1, b)): A.limb([(dx, 30), (dx + 26 * w * p + 14, 90), (dx + 44 * w * p - 6, 142)], 24, col); A.ell(dx + 44 * w * p - 4, 146, 16, 11, H_("#3a2420"))
    A.ell(0, 0, 130, 62, b); A.ell(-128, -22, 22, 17, WH); A.limb([(88, -10), (140, -110)], 50, b)
    for ox in (120, 158): A.limb([(ox, -170), (ox - 14, -240), (ox - 44, -276)], 13, H_("#e9d3a4")); A.limb([(ox - 12, -232), (ox + 26, -270)], 13, H_("#e9d3a4"))
    A.ell(160, -138, 56, 46, b); A.ell(206, -122, 32, 26, H_("#d9a877")); A.ell(230, -130, 13, 11, H_("#3a2420")); A.ell(166, -150, 9, 12, OLC, ol=False); A.limb([(96, -62), (146, -42)], 13, RD); A.ell(128, -30, 11, 11, H_("#ffd23f")); c.restore()
def sleigh(c, x, y, s, t, exp="happy", rot=0, herd=2):
    c.save(); c.translate(x, y + 10 * math.sin(t * 3)); c.rotate(rot); c.scale(s, s); A = Art(c, 9, OLC)
    c.set_source_rgb(*H_("#7a4a2a")); c.set_line_width(9); c.move_to(170, 30); c.curve_to(300, 80, 420, 20, 420 + 320 * (herd - 1), -10); c.stroke()
    for i in range(herd): deer(c, 420 + 330 * i, 30 - 14 * math.sin(t * 5 + i), 1.0, t + i * .4)
    A.ell(-150, -130, 120, 130, H_("#8a5a2e")); A.poly([(-196, -268), (-128, -268), (-140, -226), (-184, -226)], H_("#8a5a2e"), smooth=False)
    c.save(); c.rectangle(-500, -900, 1100, 890); c.clip(); santa(c, 40, 360, .88, t, exp, dict(L=(60, 60, False), R=(95, 100, False))); c.restore()
    A.shape(lambda k: (k.move_to(-250, -150), k.curve_to(-210, -60, -60, -20, 60, -30), k.curve_to(130, -40, 140, -120, 190, -120), k.curve_to(230, -60, 200, 110, 90, 120), k.line_to(-130, 120), k.curve_to(-240, 100, -280, -40, -250, -150)), RD); c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(13); c.set_line_cap(1); c.move_to(-200, 20); c.curve_to(-100, 70, 60, 70, 160, 0); c.stroke()
    for xx in (-110, 60): A.limb([(xx, 120), (xx, 170)], 13, H_("#ffd23f"))
    c.move_to(-230, 176); c.line_to(150, 176); c.curve_to(240, 176, 250, 110, 200, 96)
    for w_, col in ((24, OLC), (12, H_("#ffd23f"))): c.set_source_rgb(*col); c.set_line_width(w_); c.stroke_preserve()
    c.new_path(); c.restore()
def cookie(c, x, y, r, rot=0, face=False):
    c.save(); c.translate(x, y); c.rotate(rot); A = Art(c, max(3, r * .07), OLC); A.ell(0, 0, r, r * .96, H_("#d99a55"))
    for dx, dy in ((-.45, -.35), (.35, -.45), (.05, .05), (-.4, .4), (.5, .25), (.1, .62)): A.ell(dx * r, dy * r, r * .14, r * .13, H_("#5a3420"), ol=False)
    c.restore()
def xtree(c, x, y, s, t=0):
    P.tree(c, x, y, s * 1.25, "pine", "#2f8f57"); A = Art(c, 5, OLC); r = random.Random(3)
    for i in range(11): yy = y - s * (70 + i * 27); w = s * (95 - i * 7.6); xx = x + r.uniform(-.5, .5) * w; on = math.sin(t * 5 + i * 1.7) > -.3; A.ell(xx, yy, 11 * s, 11 * s, H_(("#ffd23f", "#ff5a4f", "#7fd3ff", "#ff8fc4")[i % 4]) if on else H_("#c9a04a"))
    pts = [(x + (34 if i % 2 == 0 else 15) * s * math.sin(i * math.pi / 5), y - 392 * s - (34 if i % 2 == 0 else 15) * s * math.cos(i * math.pi / 5)) for i in range(10)]; A.poly(pts, H_("#ffd23f"), smooth=False)
def cosy(c, t, tree=True):
    c.set_source(lin(400, 1640, (0, "#a8434b"), (1, "#c9656a"))); c.paint(); c.rectangle(-200, 1600, W + 400, 700); c.set_source_rgb(*H_("#8a5a3a")); c.fill(); c.rectangle(-200, 1578, W + 400, 24); c.set_source_rgb(1, 1, 1); c.fill()
    for i in range(22): x = -20 + i * 54; y = 800 + 34 * math.sin(i * math.pi / 5.5) ** 2; on = math.sin(t * 5 + i * 2.1) > -.2; c.arc(x, y, 13, 0, 6.3); c.set_source_rgb(*H_(("#ffd23f", "#7fd3ff", "#7be08a", "#ff9f4a")[i % 4]) if on else (.5, .25, .25)); c.fill()
    if tree: xtree(c, 215, 1690, 1.75, t)
def roofs(c, t, sp=0, y=1560, seed=2):
    """Snowy roofs sliding past."""
    r = random.Random(seed); n = 9; off = (t * sp) % 330
    for i in range(-1, 6):
        x = i * 330 - off; j = int((t * sp) // 330) + i; col = ("#7d6cc9", "#c9705a", "#4f8fc9", "#c99a4a")[j % 4]; hh = (0, 60, 25, 90)[(j * 7) % 4]; A = Art(c, 8, OLC); y0 = y - hh
        A.poly([(x + 20, y0), (x + 310, y0), (x + 310, 2100), (x + 20, 2100)], dark(H_(col), .75), smooth=False); A.poly([(x - 10, y0 + 20), (x + 165, y0 - 190), (x + 340, y0 + 20)], (1, 1, 1), smooth=False); A.poly([(x + 215, y0 - 200), (x + 265, y0 - 200), (x + 265, y0 - 60), (x + 215, y0 - 120)], H_("#a3523e"), smooth=False); A.poly([(x + 208, y0 - 222), (x + 272, y0 - 222), (x + 272, y0 - 196), (x + 208, y0 - 196)], (1, 1, 1), smooth=False)
        for wx in (70, 190): A.poly([(x + wx, y0 + 80), (x + wx + 72, y0 + 80), (x + wx + 72, y0 + 160), (x + wx, y0 + 160)], H_("#ffd76a"), smooth=False)
def crab(c, x, y, s, t, col="#e0312f", exp="idle", hat=False, wave=0):
    c.save(); c.translate(x, y + 5 * s * abs(math.sin(t * 7))); c.scale(s, s); A = Art(c, 7, OLC); b = H_(col); d = dark(b, .78)
    for sg in (-1, 1):
        for j in range(3): a = 12 * math.sin(t * 14 + j * 2 + sg); A.limb([(sg * 78, 10 + j * 16), (sg * (142 + j * 6), -14 + j * 24 + a), (sg * (166 + j * 4), 62 + j * 16)], 15, d)
        ar = -18 * math.sin(t * 6 + sg) * (1 + wave); A.limb([(sg * 84, -22), (sg * 148, -66 + ar * .5), (sg * 138, -118 + ar)], 22, b)
        c.save(); c.translate(sg * 138, -146 + ar); c.rotate(sg * .25); A.ell(0, 0, 44, 38, b); A.poly([(-16, -4), (0, -56), (18, -4)], OLC, smooth=False, ol=False); c.restore()
        A.limb([(sg * 34, -50), (sg * 38, -108)], 12, b); A.ell(sg * 39, -120, 27, 29, (1, 1, 1)); A.ell(sg * 39 + 6 * math.sin(t * 1.7), -117, 12, 14, OLC, ol=False)
    A.ell(0, 0, 112, 70, b); c.set_source_rgba(1, 1, 1, .22); c.save(); c.translate(-30, -30); c.scale(52, 16); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill(); c.set_source_rgb(*OLC); c.set_line_width(8); c.set_line_cap(1); c.new_path()
    if exp == "sad": c.arc(0, 40, 22, math.pi + .4, -.4)
    elif exp == "idle": c.arc(0, 8, 24, .35, math.pi - .35)
    else: c.arc(0, 14, 14, 0, 6.3)
    c.stroke()
    if hat:
        A.shape(lambda k: (k.move_to(-58, -76), k.curve_to(-50, -170, 40, -190, 96, -120), k.curve_to(70, -120, 58, -100, 56, -76), k.close_path()), RD); A.ell(100, -114, 18, 18, WH); A.poly([(-68, -88), (66, -88), (66, -62), (-68, -62)], WH, smooth=True)
    c.restore()
def crowd(c, t, y0, y1, n, seed=1, s0=.35, s1=.85, vx=0, gap=None):
    r = random.Random(seed); P_ = sorted([(r.random(), r.random(), r.random() * 9) for _ in range(n)])
    for q, u, ph in P_:
        s = s0 + (s1 - s0) * q; x = -120 + ((u * (W + 240) + vx * t * (.5 + q)) % (W + 240)); y = y0 + (y1 - y0) * q
        if gap and gap[0] < x < gap[1] and y < gap[2]: continue
        crab(c, x, y, s, t + ph, ("#e0312f", "#d32a2a", "#ee4238")[int(ph) % 3])
