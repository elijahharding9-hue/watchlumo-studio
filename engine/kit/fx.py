"""On-screen effects for kit videos: reaction icons, impact bursts, speed lines, dust puffs,
sparkles, confetti, hearts, sweat drops, pop-in objects, flash. All take (c, ..., k) with k = 0..1 progress."""
import math, random
from bro import back, ease, H_, OLC, text
from styles import Art

def pop_in(c, x, y, k, draw, s=1.0):
    """Bounce any drawing into place (draw(c) draws around 0,0)."""
    if k <= 0: return
    sc = s * back(min(1, k / 0.35), 2.2)
    c.save(); c.translate(x, y); c.scale(sc, sc); draw(c); c.restore()

def outline_text(c, s, x, y, size, col, ol=12, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(-e[2] / 2 - e[0], e[3] / 2); c.text_path(s); c.set_source_rgb(*OLC); c.set_line_width(ol); c.stroke_preserve()
    c.set_source_rgb(*H_(col)); c.fill(); c.new_path(); c.restore()

def react(c, x, y, kind, k, s=1.0):
    """Little icon above a head: '!', '?', 'sweat', 'heart', 'anger', 'idea', 'zzz'."""
    if k <= 0: return
    a = min(1, k / 0.15) if k < 0.85 else max(0, (1 - k) / 0.15)
    bob = 8 * math.sin(k * 12)
    c.save(); c.translate(x, y + bob); sc = s * back(min(1, k / 0.25), 2.0); c.scale(sc, sc); c.push_group()
    A = Art(c, 6, OLC)
    if kind == "!":   outline_text(c, "!", 0, 0, 150, "#ffd23f", 14)
    elif kind == "?": outline_text(c, "?", 0, 0, 150, "#7fd3ff", 14)
    elif kind == "!?": outline_text(c, "!?", 0, 0, 130, "#ffd23f", 14)
    elif kind == "sweat":
        A.shape(lambda cc: (cc.move_to(0, -50), cc.curve_to(30, -10, 36, 20, 0, 36), cc.curve_to(-36, 20, -30, -10, 0, -50)), H_("#7fd3ff"))
    elif kind == "heart":
        A.shape(lambda cc: (cc.move_to(0, 40), cc.curve_to(-70, -10, -40, -70, 0, -30), cc.curve_to(40, -70, 70, -10, 0, 40)), H_("#ff4f7a"))
    elif kind == "anger":
        c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(14); c.set_line_cap(1)
        for ang in range(4):
            c.save(); c.rotate(ang * math.pi / 2); c.move_to(14, -40); c.curve_to(14, -14, 14, -14, 40, -14); c.stroke(); c.restore()
    elif kind == "idea":
        for r, al in ((80, 0.15), (60, 0.25)): c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(1, 0.92, 0.3, al); c.fill()
        A.ell(0, 0, 44, 48, H_("#ffe066")); A.poly([(-20, 40), (20, 40), (18, 70), (-18, 70)], H_("#b9c2cb"))
    elif kind == "zzz":
        for i in range(3): outline_text(c, "Z", i * 40, -i * 50, 60 + i * 15, "#ffffff", 8)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def burst(c, x, y, k, r=200, col="#ffd23f", n=12, seed=1):
    """Comic impact star + flying lines."""
    if not 0 < k < 1: return
    rnd = random.Random(seed); a = 1 - k
    c.save(); c.translate(x, y)
    pts = []
    for i in range(n * 2):
        ang = i * math.pi / n; rr = r * (0.55 + 0.45 * ease(min(1, k * 3))) * (1 if i % 2 == 0 else 0.55)
        pts.append((rr * math.cos(ang), rr * math.sin(ang)))
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
    c.set_source_rgba(*H_(col), a); c.fill_preserve(); c.set_source_rgba(*OLC, a); c.set_line_width(6); c.stroke()
    for i in range(n):
        ang = rnd.uniform(0, 6.28); r0 = r * (0.8 + 1.2 * k); r1 = r0 + 60
        c.move_to(r0 * math.cos(ang), r0 * math.sin(ang)); c.line_to(r1 * math.cos(ang), r1 * math.sin(ang))
    c.set_source_rgba(*OLC, a); c.set_line_width(8); c.stroke(); c.restore()

def speedlines(c, W, H, t, cx=540, cy=960, a=0.35, n=26, seed=3):
    """Radial anime speed lines (energy / shock)."""
    rnd = random.Random(seed)
    c.save()
    for i in range(n):
        ang = rnd.uniform(0, 6.28) + 0.02 * math.sin(t * 20 + i); r0 = rnd.uniform(420, 620) + 40 * math.sin(t * 13 + i)
        w = rnd.uniform(0.012, 0.03)
        c.move_to(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang))
        c.line_to(cx + 1600 * math.cos(ang - w), cy + 1600 * math.sin(ang - w)); c.line_to(cx + 1600 * math.cos(ang + w), cy + 1600 * math.sin(ang + w)); c.close_path()
    c.set_source_rgba(0.1, 0.08, 0.2, a); c.fill(); c.restore()

def motion_lines(c, x, y, h, k, direction=-1):
    """Horizontal whoosh lines behind something moving fast."""
    c.save(); c.set_source_rgba(*OLC, 0.6); c.set_line_width(10); c.set_line_cap(1)
    for i in range(4):
        yy = y - h / 2 + i * h / 3; ln = 120 + 60 * math.sin(k * 20 + i)
        c.move_to(x + direction * 40, yy); c.line_to(x + direction * (40 + ln), yy)
    c.stroke(); c.restore()

def dust(c, x, y, k, w=180, seed=2):
    """Puffs when something lands or skids."""
    if not 0 < k < 1: return
    rnd = random.Random(seed); a = 0.8 * (1 - k)
    for i in range(7):
        side = -1 if i % 2 else 1; d = (40 + i * 22) * ease(k) * side; r = (22 + rnd.uniform(0, 26)) * (0.6 + k)
        c.arc(x + d * w / 180, y - 10 - 30 * k * rnd.uniform(0.5, 1), r, 0, 6.3)
        c.set_source_rgba(0.93, 0.9, 0.84, a); c.fill_preserve(); c.set_source_rgba(*OLC, a * 0.6); c.set_line_width(4); c.stroke()

def sparkles(c, x, y, t, n=6, spread=220, s=1.0, seed=5):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 1.3 + i / n) % 1; px = x + rnd.uniform(-spread, spread); py = y + rnd.uniform(-spread, spread) * 0.6
        c.save(); c.translate(px, py); sc = s * (0.4 + math.sin(ph * math.pi)); c.scale(sc, sc); c.rotate(ph * 2)
        c.set_source_rgba(1, 0.95, 0.45, math.sin(ph * math.pi))
        for a in range(4):
            c.move_to(0, 0); c.line_to(math.cos(a * 1.5708) * 46, math.sin(a * 1.5708) * 46); c.line_to(math.cos(a * 1.5708 + 0.35) * 11, math.sin(a * 1.5708 + 0.35) * 11)
        c.fill(); c.restore()

def confetti(c, W, H, t, t0, n=70, seed=8):
    if t < t0: return
    rnd = random.Random(seed); dt = t - t0
    cols = ["#ff4f7a", "#ffd23f", "#2bb5a5", "#7b5cff", "#2b7bd6", "#ff8a1e"]
    for i in range(n):
        x0 = rnd.uniform(0, W); vy = rnd.uniform(500, 900); y = -60 + dt * vy - rnd.uniform(0, 600)
        if y < -60 or y > H + 60: continue
        x = x0 + 60 * math.sin(dt * 3 + i); ang = dt * rnd.uniform(4, 9)
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(1, abs(math.cos(dt * 6 + i)) + 0.2)
        c.rectangle(-14, -8, 28, 16); c.set_source_rgb(*H_(rnd.choice(cols))); c.fill(); c.restore()

def hearts_float(c, x, y, t, n=5, seed=4):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 0.7 + i / n) % 1
        react(c, x + rnd.uniform(-160, 160) + 30 * math.sin(t * 3 + i), y - 400 * ph, "heart", 0.3 + 0.5 * ph, 0.6)

def flash(c, W, H, k, col=(1, 1, 1)):
    if 0 < k < 1: c.set_source_rgba(*col, 0.85 * (1 - k)); c.paint()

def shake_offset(t, t0, dur=0.4, amp=18):
    if 0 <= t - t0 < dur:
        a = amp * (1 - (t - t0) / dur); return a * math.sin(t * 90), a * math.cos(t * 77)
    return 0.0, 0.0
