"""Draw Jake's face decals (front orthographic projection of the head sphere).
Texture spans x,z in [-r, r]; head centre = image centre; r = 512 px."""
import cairocffi as cairo, math, os
S = 1024; R = 512.0
INK = (0.07, 0.07, 0.09)
OUT = os.path.join(os.path.dirname(__file__), 'tex')

def P(x, z):  # head units (fraction of r) -> pixels
    return (S / 2 + x * R, S / 2 - z * R)

def eye(c, x, z, rr=0.19, px=0.0, pz=0.05, pr=0.07, closed=False, happy=False):
    cx, cy = P(x, z); r = rr * R
    c.set_line_width(0.045 * R); c.set_source_rgb(*INK)
    if closed or happy:
        c.new_path()
        if happy:   # upside-down U
            c.arc(cx, cy + r * 0.35, r * 0.8, math.pi * 1.1, math.pi * 1.9)
        else:
            c.arc(cx, cy - r * 0.5, r * 0.85, math.pi * 0.2, math.pi * 0.8)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); return
    c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(*INK); c.stroke()
    qx, qy = P(x + px, z + pz)
    c.arc(qx, qy, pr * R, 0, 2 * math.pi); c.fill()
    c.arc(qx + pr * R * 0.35, qy - pr * R * 0.35, pr * R * 0.28, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()

def brow(c, x, z, tilt=0.0, w=0.2):
    c.set_line_width(0.06 * R); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK)
    x0, y0 = P(x - w / 2, z - tilt); x1, y1 = P(x + w / 2, z + tilt)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()

def face(name, kind):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(surf)
    ex, ez = 0.36, -0.02
    if kind == 'neutral':
        for s in (-1, 1): eye(c, s * ex, ez, px=0.0, pz=0.03); brow(c, s * ex, 0.27, 0.0)
        c.set_line_width(0.05 * R); c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND)
        x0, y0 = P(-0.12, -0.45); x1, y1 = P(0.12, -0.45); mx, my = P(0, -0.52)
        c.move_to(x0, y0); c.curve_to(x0 + 30, my, x1 - 30, my, x1, y1); c.stroke()
    elif kind == 'shock':
        for s in (-1, 1): eye(c, s * ex, ez, rr=0.21, pr=0.05, pz=0.0); brow(c, s * ex, 0.36, s * 0.04)
        cx, cy = P(0, -0.5)
        c.save(); c.translate(cx, cy); c.scale(0.11 * R, 0.16 * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.36, 0.08, 0.1); c.fill_preserve(); c.set_line_width(0.045 * R); c.set_source_rgb(*INK); c.stroke()
    elif kind == 'smile':
        for s in (-1, 1): eye(c, s * ex, ez, px=0.0, pz=0.04); brow(c, s * ex, 0.29, -s * 0.02)
        c.new_path(); cx, cy = P(0, -0.36)
        c.arc(cx, cy, 0.26 * R, math.pi * 0.18, math.pi * 0.82); c.close_path()
        c.set_source_rgb(0.36, 0.08, 0.1); c.fill_preserve(); c.set_line_width(0.045 * R); c.set_source_rgb(*INK); c.stroke()
    elif kind == 'blink':
        for s in (-1, 1): eye(c, s * ex, ez, closed=True); brow(c, s * ex, 0.25, 0.0)
        c.set_line_width(0.05 * R); c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(*P(-0.1, -0.47)); c.line_to(*P(0.1, -0.47)); c.stroke()
    surf.write_to_png(os.path.join(OUT, name + '.png'))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in ('neutral', 'shock', 'smile', 'blink'): face('face_' + k, k)
    print('faces ok')
