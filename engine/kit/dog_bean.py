"""Bean-style dog (matches bean Jake): big round head, floppy ears, white muzzle, stick legs, wagging tail.
draw(c, x, fy, sc, pose='sit'|'stand', facing=0|1|-1, exp, look, talk(0..1 mouth open), wag(t), blink, tilt). Feet at fy."""
import math
from bean import stroke_fill, stick, hx, INK

DOG = dict(fur='#E0A15E', fur_d='#B87A3E', ear='#7A4A22', muzzle='#FFF6EA', nose='#1B1416')
HEIGHT_SIT = 330      # units, for scaling against the world

def eye(c, x, y, r, look, exp, blink):
    if blink:
        c.move_to(x - r, y); c.line_to(x + r, y); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke(); return
    if exp == 'happy':
        c.new_path(); c.arc(x, y + r * 0.35, r * 0.85, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke(); return
    rr = r * (1.15 if exp == 'shock' else 1.0)
    c.save(); c.translate(x, y); c.scale(1, 1.1); c.arc(0, 0, rr, 0, 6.3); c.restore(); stroke_fill(c, (1, 1, 1), 5)
    pr = rr * (0.42 if exp == 'shock' else 0.55)
    c.arc(x + look[0] * rr * 0.35, y + look[1] * rr * 0.3, pr, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    c.arc(x + look[0] * rr * 0.35 - pr * 0.35, y + look[1] * rr * 0.3 - pr * 0.4, pr * 0.3, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    if exp == 'smug':
        c.rectangle(x - rr * 1.2, y - rr * 1.3, rr * 2.4, rr * 0.75); c.set_source_rgb(*hx(DOG['fur'])); c.fill()
        c.move_to(x - rr * 1.05, y - rr * 0.55); c.line_to(x + rr * 1.05, y - rr * 0.55); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def head(c, hx_, hy, R, facing, exp, look, talk, blink, st):
    off = facing * R * 0.22
    c.save(); c.translate(hx_, hy); c.scale(1.08, 0.96); c.arc(0, 0, R, 0, 6.3); c.restore(); stroke_fill(c, hx(st['fur']), 7)
    for s in (-1, 1):   # floppy ears hanging over the sides
        c.save(); c.translate(hx_ + s * R * 0.92, hy - R * 0.05); c.rotate(s * (0.22 + (0.25 if exp == 'shock' else 0)))
        c.save(); c.scale(0.36, 0.72); c.arc(0, R * 0.42, R * 0.85, 0, 6.3); c.restore(); stroke_fill(c, hx(st['ear']), 6); c.restore()
    c.save(); c.translate(hx_ + off, hy + R * 0.38); c.scale(1.0, 0.72); c.arc(0, 0, R * 0.58, 0, 6.3); c.restore(); stroke_fill(c, hx(st['muzzle']), 6)
    # brows
    for s in (-1, 1):
        ex = hx_ + off + s * R * 0.36; ey = hy - R * 0.12
        eye(c, ex, ey, R * 0.2, look, exp, blink)
        by = ey - R * 0.34 - (R * 0.06 if exp == 'shock' else 0)
        tl = {'worried': 0.1, 'smug': -0.06, 'angry': -0.12}.get(exp, 0.0) * R * -s
        c.move_to(ex - R * 0.17, by + tl); c.line_to(ex + R * 0.17, by - tl); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    nx, ny = hx_ + off * 1.2, hy + R * 0.22
    c.save(); c.translate(nx, ny); c.scale(1.3, 0.9); c.arc(0, 0, R * 0.13, 0, 6.3); c.restore(); c.set_source_rgb(*hx(st['nose'])); c.fill()
    c.arc(nx - R * 0.05, ny - R * 0.05, R * 0.04, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    my = ny + R * 0.17
    if talk > 0.05:
        h = R * (0.08 + 0.3 * talk)
        c.save(); c.translate(nx, my + h * 0.5); c.scale(1.0, h / (R * 0.22)); c.arc(0, 0, R * 0.22, 0, 6.3); c.restore(); stroke_fill(c, hx('#5A1E24'), 6)
        c.save(); c.translate(nx, my + h * 0.85); c.scale(1.0, 0.6); c.arc(0, 0, R * 0.13, 0, 6.3); c.restore(); c.set_source_rgb(*hx('#F27C8C')); c.fill()
    else:
        c.move_to(nx - R * 0.2, my); c.curve_to(nx - R * 0.1, my + R * 0.1, nx, my + R * 0.04, nx, my - R * 0.02)
        c.curve_to(nx, my + R * 0.04, nx + R * 0.1, my + R * 0.1, nx + R * 0.2, my)
        c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_cap(1); c.stroke()
        if exp == 'happy':
            c.save(); c.translate(nx + R * 0.05, my + R * 0.12); c.scale(0.8, 1.0); c.arc(0, 0, R * 0.08, 0, 3.14); c.restore(); stroke_fill(c, hx('#F27C8C'), 4)

def draw(c, x, fy, sc, pose='sit', facing=0, exp='idle', look=(0, 0), talk=0.0, wag=0.0, blink=False, tilt=0.0, hop=0.0, st=DOG):
    c.save(); c.translate(x, fy - hop * sc); c.scale(sc, sc)
    R = 72
    wagA = 0.5 * math.sin(wag * 14)
    if pose == 'sit':
        # tail behind
        c.save(); c.translate(48, -40); c.rotate(-0.6 + wagA)
        c.move_to(0, 0); c.curve_to(30, -20, 55, -40, 50, -80); c.set_source_rgb(*INK); c.set_line_width(26); c.set_line_cap(1); c.stroke_preserve()
        c.set_source_rgb(*hx(st['fur'])); c.set_line_width(14); c.stroke(); c.restore()
        # body
        c.move_to(-55, 0); c.curve_to(-75, -60, -50, -150, 0, -150); c.curve_to(50, -150, 75, -60, 55, 0); c.close_path(); stroke_fill(c, hx(st['fur']), 7)
        c.save(); c.translate(0, -70); c.scale(0.7, 1.0); c.arc(0, 0, 38, 0, 6.3); c.restore(); c.set_source_rgb(*hx(st['muzzle'])); c.fill()
        for s in (-1, 1):
            stick(c, [(s * 22, -60), (s * 24, -30), (s * 24, -6)], 10)
            c.save(); c.translate(s * 26, -4); c.scale(1.3, 0.7); c.arc(0, 0, 13, 0, 6.3); c.restore(); stroke_fill(c, hx(st['muzzle']), 5)
        hx_, hy = 0, -150 - R * 0.62
    else:
        f = facing or 1
        c.save(); c.translate(-f * 70, -95); c.rotate(f * (-0.5 + wagA))
        c.move_to(0, 0); c.curve_to(-f * 30, -20, -f * 40, -50, -f * 30, -80); c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_cap(1); c.stroke_preserve()
        c.set_source_rgb(*hx(st['fur'])); c.set_line_width(12); c.stroke(); c.restore()
        for k, lx in enumerate((-50, -30, 35, 55)):
            ph = math.sin(wag * 10 + k * 1.6) * (8 if hop else 0)
            stick(c, [(lx * f, -70), (lx * f + ph, -35), (lx * f + ph, -6)], 10)
            c.save(); c.translate(lx * f + ph + f * 4, -4); c.scale(1.3, 0.7); c.arc(0, 0, 12, 0, 6.3); c.restore(); stroke_fill(c, hx(st['muzzle']), 5)
        c.save(); c.translate(0, -95); c.scale(1.0, 0.55); c.arc(0, 0, 85, 0, 6.3); c.restore(); stroke_fill(c, hx(st['fur']), 7)
        hx_, hy = f * 75, -175
    c.save(); c.translate(hx_, hy + R); c.rotate(math.radians(tilt)); c.translate(-hx_, -(hy + R))
    head(c, hx_, hy, R, facing, exp, look, talk, blink, st)
    c.restore(); c.restore()

def head_point(x, fy, sc, pose='sit', facing=0):
    if pose == 'sit': return (x, fy - sc * (150 + 72 * 0.62))
    return (x + sc * (facing or 1) * 75, fy - sc * 175)

if __name__ == '__main__':
    import cairocffi as cairo, sys
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1400, 500); c = cairo.Context(s); c.set_source_rgb(0.85, 0.88, 0.93); c.paint()
    for i, kw in enumerate([dict(), dict(exp='smug', talk=0.0), dict(talk=0.8, exp='idle'), dict(exp='happy'), dict(pose='stand', facing=1, talk=0.6, hop=10, wag=0.3),
                            dict(pose='stand', facing=-1, exp='angry', talk=1.0)]):
        draw(c, 120 + i * 230, 450, 1.0, **kw)
    s.write_to_png(sys.argv[1] if len(sys.argv) > 1 else '/tmp/dog.png'); print('ok')
