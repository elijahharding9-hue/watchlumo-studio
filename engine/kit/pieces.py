"""Set pieces, step 1: furniture. Each piece is one parametric function drawn in the locked style
(thick navy outline, bright flat colours, one darker shade for depth). Front view with a hint of top surface.
Every function: piece(ctx, x, floor_y, scale=1.0, col=..., **options) -> draws with its bottom centre at (x, floor_y)."""
import math, sys
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import Art, hexc, dark

OL, OLC = 6, hexc("#1d1b33")
H = hexc

def _A(ctx): return Art(ctx, OL, OLC)

def _box(A, x0, y0, x1, y1, col, top=0, side=0):
    """Box with an optional visible top strip (lighter) for depth."""
    if top:
        A.poly([(x0 + side, y0 - top), (x1 + side, y0 - top), (x1, y0), (x0, y0)], tuple(min(1, v * 1.12) for v in col))
    A.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col)

def bed(ctx, x, fy, s=1.0, col="#7b5cff", sheet="#ffffff", blanket="#3fa7ff", wood="#b07a45", made=True):
    A = _A(ctx); w, h = 420 * s, 150 * s
    _box(A, x - w / 2 - 30 * s, fy - h - 130 * s, x - w / 2, fy, H(wood))                         # headboard (left)
    _box(A, x + w / 2, fy - h - 40 * s, x + w / 2 + 24 * s, fy, H(wood))                           # footboard
    _box(A, x - w / 2, fy - h, x + w / 2, fy - 40 * s, H(sheet), top=18 * s)                        # mattress
    A.ell(x - w / 2 + 70 * s, fy - h - 14 * s, 62 * s, 26 * s, H("#ffffff"))                       # pillow
    if made:
        A.poly([(x - w / 2 + 130 * s, fy - h - 12 * s), (x + w / 2, fy - h - 12 * s), (x + w / 2 + 6 * s, fy - 34 * s), (x - w / 2 + 126 * s, fy - 34 * s)], H(blanket))
        A.poly([(x - w / 2 + 130 * s, fy - h - 12 * s), (x - w / 2 + 172 * s, fy - h - 12 * s), (x - w / 2 + 168 * s, fy - 34 * s), (x - w / 2 + 126 * s, fy - 34 * s)], H(sheet))
    else:   # messy: blanket bunched up
        A.poly([(x - w / 2 + 150 * s, fy - h - 30 * s), (x + 40 * s, fy - h - 60 * s), (x + w / 2, fy - h - 10 * s), (x + w / 2 + 6 * s, fy - 34 * s), (x - w / 2 + 140 * s, fy - 34 * s)], H(blanket), smooth=True)
    for lx in (x - w / 2 + 10 * s, x + w / 2 - 10 * s):
        _box(A, lx - 8 * s, fy - 40 * s, lx + 8 * s, fy, dark(H(wood), 0.8))

def sofa(ctx, x, fy, s=1.0, col="#e85d8a", seats=3, cushion=True):
    A = _A(ctx); c = H(col); w = (110 * seats + 80) * s
    _box(A, x - w / 2 + 30 * s, fy - 220 * s, x + w / 2 - 30 * s, fy - 90 * s, dark(c, 0.88))        # back
    _box(A, x - w / 2 + 30 * s, fy - 110 * s, x + w / 2 - 30 * s, fy - 40 * s, c, top=16 * s)       # seat
    for k in range(seats - 1):
        sx = x - w / 2 + 30 * s + (w - 60 * s) * (k + 1) / seats
        ctx.set_source_rgb(*OLC); ctx.set_line_width(4); ctx.move_to(sx, fy - 120 * s); ctx.line_to(sx, fy - 40 * s); ctx.stroke(); ctx.new_path()
    for sg in (-1, 1):
        ax = x + sg * (w / 2 - 20 * s)
        A.poly([(ax - 34 * s, fy - 160 * s), (ax + 34 * s, fy - 160 * s), (ax + 34 * s, fy - 40 * s), (ax - 34 * s, fy - 40 * s)], c, smooth=False)   # arms
        A.ell(ax, fy - 160 * s, 34 * s, 16 * s, tuple(min(1, v * 1.1) for v in c))
    if cushion:
        A.poly([(x - w / 2 + 70 * s, fy - 180 * s), (x - w / 2 + 150 * s, fy - 188 * s), (x - w / 2 + 156 * s, fy - 116 * s), (x - w / 2 + 74 * s, fy - 112 * s)], H("#ffd23f"), smooth=True)
    for lx in (x - w / 2 + 20 * s, x + w / 2 - 20 * s):
        _box(A, lx - 8 * s, fy - 40 * s, lx + 8 * s, fy, H("#3a2a1a"))

def armchair(ctx, x, fy, s=1.0, col="#2bb5a5"):
    sofa(ctx, x, fy, s, col, seats=1, cushion=False)

def table(ctx, x, fy, s=1.0, col="#b07a45", w=320, h=150, cloth=None):
    A = _A(ctx); c = H(col); w *= s; h *= s
    for lx in (x - w / 2 + 24 * s, x + w / 2 - 24 * s):
        _box(A, lx - 10 * s, fy - h, lx + 10 * s, fy, dark(c, 0.8))
    _box(A, x - w / 2, fy - h - 20 * s, x + w / 2, fy - h, c, top=22 * s)
    if cloth:
        A.poly([(x - w / 2 - 6 * s, fy - h - 22 * s), (x + w / 2 + 6 * s, fy - h - 22 * s), (x + w / 2 + 10 * s, fy - h + 40 * s), (x - w / 2 - 10 * s, fy - h + 40 * s)], H(cloth))

def chair(ctx, x, fy, s=1.0, col="#b07a45", facing=1):
    A = _A(ctx); c = H(col)
    bx = x - facing * 40 * s
    _box(A, bx - 10 * s, fy - 240 * s, bx + 10 * s, fy, dark(c, 0.8))                               # back post + back leg
    _box(A, bx - 10 * s, fy - 240 * s, bx + 10 * s + facing * 0 * s, fy - 150 * s, dark(c, 0.85))
    _box(A, x + facing * 40 * s - 8 * s, fy - 110 * s, x + facing * 40 * s + 8 * s, fy, dark(c, 0.8))  # front leg
    _box(A, x - 52 * s, fy - 124 * s, x + 52 * s, fy - 106 * s, c, top=14 * s)                       # seat

def desk(ctx, x, fy, s=1.0, col="#f4ead8", drawers=True, laptop=True):
    A = _A(ctx); c = H(col); w, h = 360 * s, 160 * s
    _box(A, x - w / 2 + 10 * s, fy - h, x - w / 2 + 30 * s, fy, dark(c, 0.8))
    if drawers:
        _box(A, x + w / 2 - 120 * s, fy - h, x + w / 2 - 10 * s, fy, dark(c, 0.92))
        for k in range(3):
            y = fy - h + 10 * s + k * (h - 20 * s) / 3
            A.poly([(x + w / 2 - 110 * s, y + 6 * s), (x + w / 2 - 20 * s, y + 6 * s), (x + w / 2 - 20 * s, y + (h - 20 * s) / 3 - 4 * s), (x + w / 2 - 110 * s, y + (h - 20 * s) / 3 - 4 * s)], c)
            A.ell(x + w / 2 - 65 * s, y + (h - 20 * s) / 6 + 2 * s, 7 * s, 5 * s, dark(c, 0.6))
    else:
        _box(A, x + w / 2 - 30 * s, fy - h, x + w / 2 - 10 * s, fy, dark(c, 0.8))
    _box(A, x - w / 2, fy - h - 18 * s, x + w / 2, fy - h, c, top=20 * s)
    if laptop:
        A.poly([(x - 80 * s, fy - h - 30 * s), (x + 20 * s, fy - h - 30 * s), (x + 30 * s, fy - h - 18 * s), (x - 90 * s, fy - h - 18 * s)], H("#9aa0aa"))
        A.poly([(x - 70 * s, fy - h - 110 * s), (x + 14 * s, fy - h - 110 * s), (x + 20 * s, fy - h - 30 * s), (x - 76 * s, fy - h - 30 * s)], H("#3a3f4a"))
        A.poly([(x - 62 * s, fy - h - 102 * s), (x + 8 * s, fy - h - 102 * s), (x + 12 * s, fy - h - 38 * s), (x - 66 * s, fy - h - 38 * s)], H("#9fe3ff"), ol=False)

def wardrobe(ctx, x, fy, s=1.0, col="#d9a27a", open_door=False):
    A = _A(ctx); c = H(col); w, h = 240 * s, 420 * s
    _box(A, x - w / 2, fy - h, x + w / 2, fy - 10 * s, c, top=16 * s)
    if open_door:   # right door swung open, clothes inside
        A.poly([(x, fy - h + 10 * s), (x + w / 2 - 8 * s, fy - h + 10 * s), (x + w / 2 - 8 * s, fy - 20 * s), (x, fy - 20 * s)], H("#3a2f2a"))
        for k, cc in enumerate(("#e85d8a", "#3fa7ff", "#ffd23f")):
            A.poly([(x + 14 * s + k * 34 * s, fy - h + 40 * s), (x + 44 * s + k * 34 * s, fy - h + 40 * s), (x + 48 * s + k * 34 * s, fy - h + 200 * s), (x + 10 * s + k * 34 * s, fy - h + 200 * s)], H(cc))
        A.poly([(x + w / 2, fy - h), (x + w / 2 + 70 * s, fy - h + 24 * s), (x + w / 2 + 70 * s, fy - 34 * s), (x + w / 2, fy - 10 * s)], dark(c, 0.9))
    else:
        ctx.set_source_rgb(*OLC); ctx.set_line_width(4); ctx.move_to(x, fy - h + 6 * s); ctx.line_to(x, fy - 14 * s); ctx.stroke(); ctx.new_path()
        for sg in (-1, 1):
            A.ell(x + sg * 16 * s, fy - h / 2, 6 * s, 14 * s, dark(c, 0.6))
    if not open_door:
        pass
    _box(A, x - w / 2 + 10 * s, fy - 10 * s, x - w / 2 + 26 * s, fy, dark(c, 0.7)); _box(A, x + w / 2 - 26 * s, fy - 10 * s, x + w / 2 - 10 * s, fy, dark(c, 0.7))

def bookshelf(ctx, x, fy, s=1.0, col="#b07a45", rows=4):
    A = _A(ctx); c = H(col); w, h = 220 * s, 380 * s
    _box(A, x - w / 2, fy - h, x + w / 2, fy, c, top=14 * s)
    A.poly([(x - w / 2 + 14 * s, fy - h + 14 * s), (x + w / 2 - 14 * s, fy - h + 14 * s), (x + w / 2 - 14 * s, fy - 14 * s), (x - w / 2 + 14 * s, fy - 14 * s)], dark(c, 0.62))
    cols = ["#e23b3b", "#3fa7ff", "#ffd23f", "#2fbf71", "#7b5cff", "#ff7a1a", "#f4f4f2", "#e85d8a"]
    for r in range(rows):
        sy = fy - 14 * s - r * (h - 28 * s) / rows
        A.poly([(x - w / 2 + 14 * s, sy - 10 * s), (x + w / 2 - 14 * s, sy - 10 * s), (x + w / 2 - 14 * s, sy), (x - w / 2 + 14 * s, sy)], c)
        bx = x - w / 2 + 22 * s; k = r * 3
        while bx < x + w / 2 - 46 * s:
            bw = (18 + (k * 7) % 14) * s; bh = (62 + (k * 13) % 26) * s
            if (k + r) % 5 == 4 and bx + bw + 30 * s < x + w / 2 - 16 * s:   # one book leaning, only if it fits
                A.poly([(bx, sy - 10 * s), (bx + bw, sy - 10 * s), (bx + bw + 24 * s, sy - 10 * s - bh * 0.9), (bx + 24 * s, sy - 10 * s - bh * 0.9)], H(cols[k % len(cols)])); bx += bw + 30 * s
            else:
                A.poly([(bx, sy - 10 * s - bh), (bx + bw, sy - 10 * s - bh), (bx + bw, sy - 10 * s), (bx, sy - 10 * s)], H(cols[k % len(cols)])); bx += bw + 4 * s
            k += 1

def drawers(ctx, x, fy, s=1.0, col="#f4ead8", n=3, w=200, h=200, lamp=False):
    A = _A(ctx); c = H(col); w *= s; h *= s
    _box(A, x - w / 2, fy - h, x + w / 2, fy - 10 * s, c, top=14 * s)
    for k in range(n):
        y0 = fy - h + 10 * s + k * (h - 30 * s) / n
        A.poly([(x - w / 2 + 12 * s, y0), (x + w / 2 - 12 * s, y0), (x + w / 2 - 12 * s, y0 + (h - 30 * s) / n - 8 * s), (x - w / 2 + 12 * s, y0 + (h - 30 * s) / n - 8 * s)], tuple(min(1, v * 1.05) for v in c))
        A.ell(x, y0 + (h - 30 * s) / n / 2 - 4 * s, 12 * s, 6 * s, dark(c, 0.6))
    for lx in (x - w / 2 + 14 * s, x + w / 2 - 14 * s):
        _box(A, lx - 7 * s, fy - 10 * s, lx + 7 * s, fy, dark(c, 0.7))
    if lamp:
        ty = fy - h - 14 * s
        _box(A, x - 6 * s, ty - 70 * s, x + 6 * s, ty, H("#555a66"))
        A.poly([(x - 46 * s, ty - 70 * s), (x + 46 * s, ty - 70 * s), (x + 28 * s, ty - 130 * s), (x - 28 * s, ty - 130 * s)], H("#ffd23f"))
        A.ell(x, ty, 26 * s, 8 * s, H("#555a66"))

FURNITURE = [
    ("Bed", lambda c, x, y: bed(c, x, y, 0.8)),
    ("Bed (messy)", lambda c, x, y: bed(c, x, y, 0.8, blanket="#2fbf71", made=False)),
    ("Sofa", lambda c, x, y: sofa(c, x, y, 0.75)),
    ("Armchair", lambda c, x, y: armchair(c, x, y, 0.9)),
    ("Table + chairs", lambda c, x, y: (chair(c, x - 150, y, 0.8, facing=1), table(c, x, y, 0.8, cloth="#ffffff"), chair(c, x + 150, y, 0.8, facing=-1))),
    ("Desk", lambda c, x, y: desk(c, x, y, 0.8)),
    ("Wardrobe", lambda c, x, y: wardrobe(c, x, y, 0.8)),
    ("Wardrobe (open)", lambda c, x, y: wardrobe(c, x - 20, y, 0.8, col="#7fb2e5", open_door=True)),
    ("Bookshelf", lambda c, x, y: bookshelf(c, x, y, 0.85)),
    ("Drawers + lamp", lambda c, x, y: drawers(c, x, y, 0.9, lamp=True)),
]

if __name__ == "__main__":
    cols, cw, ch = 5, 460, 470
    rows = (len(FURNITURE) + cols - 1) // cols
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cw, rows * ch); c = cairo.Context(out); c.set_source_rgb(1, 1, 1); c.paint()
    for i, (lab, fn) in enumerate(FURNITURE):
        r, k = divmod(i, cols); x0, y0 = k * cw, r * ch
        c.save(); c.rectangle(x0 + 4, y0 + 4, cw - 8, ch - 8); c.clip()
        c.set_source_rgb(*H("#f3e3c8")); c.paint()                         # wall
        c.set_source_rgb(*H("#c9a77c")); c.rectangle(x0, y0 + ch - 90, cw, 90); c.fill()   # floor
        fn(c, x0 + cw / 2, y0 + ch - 70); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(24)
        e = c.text_extents(lab); c.move_to(x0 + cw / 2 - e[2] / 2, y0 + 32); c.show_text(lab)
    out.write_to_png("/home/claude/Set Pieces 1 - Furniture.png")
