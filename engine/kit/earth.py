"""Real globe: Natural Earth 110m land outlines (public domain), orthographic projection with tilt,
proper clipping at the edge of the visible half, soft 3D shading and an atmosphere glow.

    from earth import globe
    P = globe(c, 540, 1080, 460, lon0=-160, lat0=10, t=t, pins=[(-157.4, 1.9, "KIRITIMATI", 1.0, "#ff5a7a")])
    x, y, visible = P(lon, lat)        # screen position of any place, for labels or effects

shade_fn(lon, lat) -> True paints that part of the ocean (e.g. "already 2027") under the land.
"""
import json, math, os
from y3026 import cairo
from y3026 import Art, OLC, H_

RINGS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "land110.json")))
IDL = [(180, 90), (180, 72), (-169, 65.5), (-169, 63), (180, 52), (180, 5), (-150, 5), (-150, -10), (-171, -10), (-171, -16), (180, -45), (180, -90)]

def proj(lon, lat, lon0, lat0):
    l = math.radians(lon - lon0); p = math.radians(lat); p0 = math.radians(lat0)
    return (math.cos(p) * math.sin(l), math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l),
            math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l))

def _cross(p, q):
    f = p[2] / (p[2] - q[2]); x = p[0] + (q[0] - p[0]) * f; y = p[1] + (q[1] - p[1]) * f; d = math.hypot(x, y) or 1
    return (x / d, y / d, True)

def _clip(pts):
    out = []
    for i in range(len(pts)):
        p, q = pts[i - 1], pts[i]
        if p[2] >= 0 and q[2] >= 0: out.append((q[0], q[1], False))
        elif p[2] >= 0: out.append(_cross(p, q))
        elif q[2] >= 0: out.append(_cross(p, q)); out.append((q[0], q[1], False))
    return out

def _ring_path(c, ring, cx, cy, r):
    n = len(ring)
    if n < 3: return False
    c.move_to(cx + r * ring[0][0], cy - r * ring[0][1])
    for i in range(1, n + 1):
        x, y, lb = ring[i % n]; px, py, plb = ring[i - 1]
        if lb and plb:                                                    # both on the edge: follow the edge of the disc
            a0 = math.atan2(py, px); da = (math.atan2(y, x) - a0 + math.pi) % (2 * math.pi) - math.pi
            for k in range(1, max(1, int(abs(da) / .04)) + 1): a = a0 + da * k / max(1, int(abs(da) / .04)); c.line_to(cx + r * math.cos(a), cy - r * math.sin(a))
        else: c.line_to(cx + r * x, cy - r * y)
    c.close_path(); return True

def _dense(path, step=2.0):
    out = []
    for (a, b), (c_, d) in zip(path, path[1:]):
        dl = (c_ - a + 180) % 360 - 180; n = max(1, int(max(abs(dl), abs(d - b)) / step))
        out += [(a + dl * k / n, b + (d - b) * k / n) for k in range(n)]
    return out + [path[-1]]

def globe(c, cx, cy, r, lon0, lat0=10.0, t=0.0, land="#3fa35a", ocean="#2a7fc9", shade_fn=None, shade_col="#f5a623",
          dateline=False, pins=(), atmosphere=True, graticule=True, front=None):
    P = lambda lon, lat: (lambda x, y, v: (cx + r * x, cy - r * y, v))(*proj(lon, lat, lon0, lat0))
    if atmosphere:
        g = cairo.RadialGradient(cx, cy, r * .9, cx, cy, r * 1.22); g.add_color_stop_rgba(0, .45, .75, 1, .35); g.add_color_stop_rgba(1, .45, .75, 1, 0)
        c.set_source(g); c.new_path(); c.arc(cx, cy, r * 1.22, 0, 6.3); c.fill()
    c.save(); c.new_path(); c.arc(cx, cy, r + 12, 0, 6.3); c.set_source_rgb(*OLC); c.fill()
    c.new_path(); c.arc(cx, cy, r, 0, 6.3); c.set_source_rgb(*H_(ocean)); c.fill_preserve(); c.clip()
    if shade_fn is not None:                                              # e.g. the part of the world already in the new year
        c.push_group(); c.set_source_rgb(*H_(shade_col))
        for lon in range(-180, 180, 3):
            for lat in range(-88, 88, 6):
                if not shade_fn(lon + 1.5, lat + 3): continue
                q = [proj(lon, lat, lon0, lat0), proj(lon + 3.3, lat, lon0, lat0), proj(lon + 3.3, lat + 6.3, lon0, lat0), proj(lon, lat + 6.3, lon0, lat0)]
                if max(p[2] for p in q) < 0: continue
                c.new_path(); _ring_path(c, _clip(q), cx, cy, r); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(.92)
    if graticule:
        c.set_source_rgba(1, 1, 1, .07); c.set_line_width(2)
        for lon in range(-180, 180, 30):
            c.new_path(); pen = False
            for lat in range(-90, 91, 3):
                x, y, v = P(lon, lat)
                if v > 0: (c.line_to(x, y) if pen else c.move_to(x, y)); pen = True
                else: pen = False
            c.stroke()
        for lat in range(-60, 61, 30):
            c.new_path(); pen = False
            for lon in range(-180, 181, 3):
                x, y, v = P(lon, lat)
                if v > 0: (c.line_to(x, y) if pen else c.move_to(x, y)); pen = True
                else: pen = False
            c.stroke()
    c.set_source_rgb(*H_(land)); c.new_path()
    for ring in RINGS:
        pts = [proj(lon, lat, lon0, lat0) for lon, lat in ring]
        if max(p[2] for p in pts) < 0: continue
        _ring_path(c, _clip(pts), cx, cy, r)
    c.set_fill_rule(cairo.FILL_RULE_WINDING); c.fill_preserve(); c.set_source_rgba(*OLC, .35); c.set_line_width(2.5); c.stroke()
    if front is not None:                                                 # list of (lon, lat): a glowing line, e.g. the edge of the new-year wave
        c.set_source_rgba(1, .92, .45, .95); c.set_line_width(9); c.set_line_cap(1); c.new_path(); pen = False
        for lon, lat in front:
            x, y, v = P(lon, lat)
            if v > 0: (c.line_to(x, y) if pen else c.move_to(x, y)); pen = True
            else: pen = False
        c.stroke()
    if dateline:
        c.set_source_rgba(1, .3, .3, .95); c.set_line_width(7); c.set_dash([18, 12]); c.new_path(); pen = False
        for lon, lat in _dense(IDL):
            x, y, v = P(lon, lat)
            if v > 0: (c.line_to(x, y) if pen else c.move_to(x, y)); pen = True
            else: pen = False
        c.stroke(); c.set_dash([])
    g = cairo.RadialGradient(cx - r * .35, cy - r * .4, r * .1, cx, cy, r * 1.05)            # 3D shading: lit top-left, darker edge
    g.add_color_stop_rgba(0, 1, 1, 1, .14); g.add_color_stop_rgba(.6, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, .1, .28)
    c.set_source(g); c.paint(); c.restore()
    for pin in pins:
        lon, lat, label, k, col = pin[:5]; dx = pin[5] if len(pin) > 5 else 0
        x, y, v = P(lon, lat)
        if v <= 0 or k <= 0: continue
        q = _back(min(1.0, max(.01, k))); c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 6, OLC)
        A.poly([(-26, -70), (26, -70), (0, 0)], H_(col), smooth=False); A.ell(0, -78, 30, 30, H_(col)); A.ell(0, -78, 11, 11, (1, 1, 1)); c.restore()
        if label: tag(c, x + dx, y - 150, label, min(1.0, k), 40, col)
    return P

def _back(u, s=1.7): u -= 1; return 1 + u * u * ((s + 1) * u + s)

def tag(c, x, y, txt, k, size, col):
    """Dark pill label with coloured text (pops in with k 0..1)."""
    if k <= 0: return
    q = max(.01, _back(min(1.0, k / .4), 1.6)); c.save(); c.translate(x, y); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt)
    w0, w1, h0, h1, rad = -e[2] / 2 - 26, e[2] / 2 + 26, -size * .8, size * .45, size * .6
    c.new_path(); c.arc(w1 - rad, h0 + rad, rad, -math.pi / 2, 0); c.arc(w1 - rad, h1 - rad, rad, 0, math.pi / 2); c.arc(w0 + rad, h1 - rad, rad, math.pi / 2, math.pi); c.arc(w0 + rad, h0 + rad, rad, math.pi, 1.5 * math.pi); c.close_path()
    c.set_source_rgba(.04, .06, .15, .92); c.fill(); c.set_source_rgb(*H_(col)); c.move_to(-e[2] / 2 - e[0], size * .15); c.show_text(txt); c.restore(); c.new_path()
