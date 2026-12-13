"""Old-age add-ons shared by the woman and man bodies: lower (hunched) head, wrinkles, walking stick, flat cap."""
import math
import cairocffi as cairo
from styles import hexc, dark

def wrinkles(ctx, hx, hy, hr, st):
    ctx.set_source_rgb(*dark(st["skin"], 0.62)); ctx.set_line_width(3.5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):                       # crow's feet
        ex = hx + sg * hr * 0.62
        for k in (-1, 0, 1):
            ctx.move_to(ex, hy + hr * 0.1 + k * 7); ctx.line_to(ex + sg * hr * 0.14, hy + hr * 0.1 + k * 11); ctx.stroke()
    for sg in (-1, 1):                       # smile lines
        ctx.move_to(hx + sg * hr * 0.42, hy + hr * 0.38); ctx.curve_to(hx + sg * hr * 0.5, hy + hr * 0.5, hx + sg * hr * 0.48, hy + hr * 0.6, hx + sg * hr * 0.42, hy + hr * 0.66); ctx.stroke()

def cane(A, hand, ground_y, skin, lw, col=hexc("#7a4a24")):
    x, y = hand
    A.limb([(x + 4, y + 4), (x + 10, ground_y)], 12, col)
    A.limb([(x - 26, y + 8), (x - 12, y - 14), (x + 6, y - 4)], 12, col)   # crook handle
    A.ell(x, y + 6, lw * 0.6, lw * 0.7, skin)                             # hand gripping it, on top

def flat_cap(A, hx, hy, hr, col):
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    A.poly([P(-1.04, -0.32), P(-0.95, -0.85), P(-0.3, -1.12), P(0.5, -1.08), P(1.04, -0.7), P(1.06, -0.32)], col, smooth=True)
    A.poly([P(-0.7, -0.4), P(1.0, -0.44), P(1.2, -0.3), P(-0.6, -0.26)], dark(col, 0.85), smooth=True)
