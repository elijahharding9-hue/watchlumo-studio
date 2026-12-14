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

if __name__ == "__main__" and len(sys.argv) == 1:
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

# ======================= Step 2: room parts =======================
def wall(ctx, x0, y0, x1, y1, style="paint", col="#f3e3c8", col2=None):
    """Fills a wall area. style: paint | stripes | brick | tiles | panels."""
    c = H(col); c2 = H(col2) if col2 else dark(c, 0.9)
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    ctx.set_source_rgb(*c); ctx.paint()
    ctx.set_source_rgb(*c2)
    if style == "stripes":
        k = x0
        while k < x1: ctx.rectangle(k, y0, 26, y1 - y0); k += 64
        ctx.fill()
    elif style == "brick":
        ctx.set_source_rgb(*dark(c, 0.78)); ctx.set_line_width(4); r = 0; y = y0
        while y < y1:
            ctx.move_to(x0, y); ctx.line_to(x1, y)
            k = x0 - (40 if r % 2 else 0)
            while k < x1: ctx.move_to(k, y); ctx.line_to(k, y + 40); k += 80
            y += 40; r += 1
        ctx.stroke()
    elif style == "tiles":
        ctx.set_source_rgb(*dark(c, 0.82)); ctx.set_line_width(3)
        k = x0
        while k < x1: ctx.move_to(k, y0); ctx.line_to(k, y1); k += 50
        k = y0
        while k < y1: ctx.move_to(x0, k); ctx.line_to(x1, k); k += 50
        ctx.stroke()
    elif style == "panels":
        A = _A(ctx); A.ol = 4
        mid = y0 + (y1 - y0) * 0.55
        ctx.set_source_rgb(*c2); ctx.rectangle(x0, mid, x1 - x0, y1 - mid); ctx.fill()
        k = x0 + 20
        while k < x1 - 60:
            A.poly([(k, mid + 20), (k + 90, mid + 20), (k + 90, y1 - 20), (k, y1 - 20)], dark(c2, 0.95)); k += 120
        A.poly([(x0, mid - 8), (x1, mid - 8), (x1, mid + 6), (x0, mid + 6)], H("#ffffff"))
    ctx.restore()

def floor(ctx, x0, y0, x1, y1, style="wood", col="#c9a77c"):
    """style: wood | carpet | tiles | lino."""
    c = H(col); ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip(); ctx.set_source_rgb(*c); ctx.paint()
    if style == "wood":
        ctx.set_source_rgb(*dark(c, 0.85)); ctx.set_line_width(3); y = y0 + 22; r = 0
        while y < y1:
            ctx.move_to(x0, y); ctx.line_to(x1, y)
            k = x0 + (r % 3) * 70
            while k < x1: ctx.move_to(k, y - 22); ctx.line_to(k, y); k += 210
            y += 22; r += 1
        ctx.stroke()
    elif style == "tiles":
        ctx.set_source_rgb(*dark(c, 0.8))
        sz = 50; r = 0; y = y0
        while y < y1:
            k = x0 + (sz if r % 2 else 0)
            while k < x1: ctx.rectangle(k, y, sz, sz); k += 2 * sz
            y += sz; r += 1
        ctx.fill()
    elif style == "carpet":
        A = _A(ctx); A.ell((x0 + x1) / 2, (y0 + y1) / 2 + 6, (x1 - x0) * 0.32, (y1 - y0) * 0.36, H("#e85d8a"))
        A.ell((x0 + x1) / 2, (y0 + y1) / 2 + 6, (x1 - x0) * 0.22, (y1 - y0) * 0.22, H("#ffd23f"), ol=False)
    ctx.restore()
    ctx.set_source_rgb(*H("#ffffff")); ctx.rectangle(x0, y0 - 14, x1 - x0, 14); ctx.fill()             # skirting board
    ctx.set_source_rgb(*OLC); ctx.set_line_width(4); ctx.move_to(x0, y0 - 14); ctx.line_to(x1, y0 - 14); ctx.move_to(x0, y0); ctx.line_to(x1, y0); ctx.stroke(); ctx.new_path()

def door(ctx, x, fy, s=1.0, col="#b07a45", state="closed", inside="#1b1a24"):
    """state: closed | ajar | open. Open/ajar shows the dark room beyond (or `inside` colour)."""
    A = _A(ctx); c = H(col); w, h = 190 * s, 400 * s
    A.poly([(x - w / 2 - 16 * s, fy - h - 16 * s), (x + w / 2 + 16 * s, fy - h - 16 * s), (x + w / 2 + 16 * s, fy), (x - w / 2 - 16 * s, fy)], H("#ffffff"))   # frame
    if state == "closed":
        A.poly([(x - w / 2, fy - h), (x + w / 2, fy - h), (x + w / 2, fy), (x - w / 2, fy)], c)
        for (a, b) in ((0.08, 0.45), (0.55, 0.92)):
            A.poly([(x - w / 2 + 24 * s, fy - h + h * a), (x + w / 2 - 24 * s, fy - h + h * a), (x + w / 2 - 24 * s, fy - h + h * b), (x - w / 2 + 24 * s, fy - h + h * b)], dark(c, 0.9))
        A.ell(x + w / 2 - 26 * s, fy - h * 0.5, 11 * s, 11 * s, H("#f2c94c"))
    else:
        A.poly([(x - w / 2, fy - h), (x + w / 2, fy - h), (x + w / 2, fy), (x - w / 2, fy)], H(inside))
        sw = w * (0.55 if state == "ajar" else 0.2)                                                  # door swung toward us
        A.poly([(x - w / 2, fy - h), (x - w / 2 + sw, fy - h - 24 * s), (x - w / 2 + sw, fy + 20 * s), (x - w / 2, fy)], c)
        A.ell(x - w / 2 + sw - 16 * s, fy - h * 0.5, 9 * s, 11 * s, H("#f2c94c"))
        if state == "ajar":   # a sliver of light on the floor
            ctx.set_source_rgba(1, 0.95, 0.7, 0.5); ctx.move_to(x - w / 2 + sw, fy); ctx.line_to(x + w / 2, fy); ctx.line_to(x + w / 2 + 60 * s, fy + 40 * s); ctx.line_to(x - w / 2 + sw + 30 * s, fy + 40 * s); ctx.fill()

def window(ctx, x, y, s=1.0, time="day", curtains="#e85d8a", open_curtains=True, frame="#ffffff"):
    """x, y = centre of the window. time: day | sunset | night."""
    A = _A(ctx); w, h = 230 * s, 200 * s
    sky = {"day": ("#7fd3ff", "#bfe9ff"), "sunset": ("#ff9a5c", "#ffd27a"), "night": ("#1b2347", "#2c3a6e")}[time]
    A.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], H(sky[0]))
    ctx.save(); ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.clip()
    ctx.set_source_rgb(*H(sky[1])); ctx.rectangle(x - w / 2, y + h * 0.1, w, h); ctx.fill()
    if time == "day":
        for cx_, cy_ in ((x - 40 * s, y - 40 * s), (x + 10 * s, y - 50 * s)):
            ctx.set_source_rgb(1, 1, 1); ctx.arc(cx_, cy_, 26 * s, 0, 6.3); ctx.fill()
        ctx.set_source_rgb(*H("#ffd23f")); ctx.arc(x + 70 * s, y - 50 * s, 22 * s, 0, 6.3); ctx.fill()
    elif time == "sunset":
        ctx.set_source_rgb(*H("#ff5c3a")); ctx.arc(x + 20 * s, y + 40 * s, 40 * s, 0, 6.3); ctx.fill()
    else:
        ctx.set_source_rgb(*H("#f4f0d0")); ctx.arc(x + 60 * s, y - 50 * s, 24 * s, 0, 6.3); ctx.fill()
        ctx.set_source_rgb(*H(sky[0])); ctx.arc(x + 72 * s, y - 58 * s, 22 * s, 0, 6.3); ctx.fill()
        ctx.set_source_rgb(1, 1, 1)
        for sx, sy in ((-80, -60), (-30, -20), (10, -70), (-60, 20), (40, 0)):
            ctx.arc(x + sx * s, y + sy * s, 3 * s, 0, 6.3); ctx.fill()
    # rooftops silhouette in the distance
    ctx.set_source_rgb(*dark(H(sky[1]), 0.7)); ctx.rectangle(x - w / 2, y + h * 0.3, w, h); ctx.fill()
    ctx.restore()
    fr = H(frame)
    for (ax, ay, bx, by) in ((x - 6 * s, y - h / 2, x + 6 * s, y + h / 2), (x - w / 2, y - 6 * s, x + w / 2, y + 6 * s)):
        A.poly([(ax, ay), (bx, ay), (bx, by), (ax, by)], fr)
    ctx.set_source_rgb(*OLC); ctx.set_line_width(14 * s); ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.stroke()
    ctx.set_source_rgb(*fr); ctx.set_line_width(8 * s); ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.stroke(); ctx.new_path()
    A.poly([(x - w / 2 - 20 * s, y + h / 2 + 4 * s), (x + w / 2 + 20 * s, y + h / 2 + 4 * s), (x + w / 2 + 20 * s, y + h / 2 + 20 * s), (x - w / 2 - 20 * s, y + h / 2 + 20 * s)], fr)   # sill
    if curtains:
        cc = H(curtains); A.limb([(x - w / 2 - 40 * s, y - h / 2 - 22 * s), (x + w / 2 + 40 * s, y - h / 2 - 22 * s)], 8 * s, H("#555a66"))
        if open_curtains:
            for sg in (-1, 1):
                ex = x + sg * (w / 2 + 6 * s)
                A.poly([(ex - 34 * s, y - h / 2 - 22 * s), (ex + 34 * s, y - h / 2 - 22 * s), (ex + sg * 10 * s + 26 * s, y + h / 2 + 30 * s), (ex + sg * 10 * s - 26 * s, y + h / 2 + 30 * s)], cc, smooth=False)
        else:
            A.poly([(x - w / 2 - 30 * s, y - h / 2 - 22 * s), (x + w / 2 + 30 * s, y - h / 2 - 22 * s), (x + w / 2 + 30 * s, y + h / 2 + 30 * s), (x - w / 2 - 30 * s, y + h / 2 + 30 * s)], cc)
            ctx.set_source_rgb(*OLC); ctx.set_line_width(4); ctx.move_to(x, y - h / 2 - 22 * s); ctx.line_to(x, y + h / 2 + 30 * s); ctx.stroke(); ctx.new_path()

def stairs(ctx, x, fy, s=1.0, col="#c9a77c", steps=8, up="right", carpet="#c0392b"):
    """Side-on staircase going up to the right (or left), with a banister."""
    A = _A(ctx); c = H(col); d = 1 if up == "right" else -1; sw, sh = 54 * s, 46 * s
    pts = [(x, fy)]
    for k in range(steps):
        px, py = pts[-1]; pts += [(px, py - sh), (px + d * sw, py - sh)]
    pts += [(pts[-1][0], fy)]
    A.poly(pts, dark(c, 0.85))
    for k in range(steps):
        tx = x + d * k * sw; ty = fy - (k + 1) * sh
        A.poly([(tx, ty), (tx + d * sw, ty), (tx + d * sw, ty + 10 * s), (tx, ty + 10 * s)], c)
        if carpet:
            A.poly([(tx, ty - 2), (tx + d * sw * 0.9, ty - 2), (tx + d * sw * 0.9, ty + sh * 0.5), (tx, ty + sh * 0.5)], H(carpet), ol=False)
    for k in range(steps + 1):   # spindles
        bx = x + d * (k * sw + sw * 0.5); by = fy - k * sh - sh * 0.2
        A.limb([(bx, by - 10 * s), (bx, by - 130 * s)], 6 * s, H("#ffffff"))
    A.limb([(x + d * sw * 0.5, fy - 140 * s - sh * 0.2), (x + d * (steps * sw + sw * 0.5), fy - steps * sh - 140 * s - sh * 0.2)], 14 * s, H("#8a5a2b"))
    A.ell(x + d * sw * 0.5, fy - 144 * s, 14 * s, 14 * s, H("#8a5a2b"))

def light_switch(ctx, x, y, s=1.0, on=True):
    A = _A(ctx); A.ol = 4
    A.poly([(x - 18 * s, y - 26 * s), (x + 18 * s, y - 26 * s), (x + 18 * s, y + 26 * s), (x - 18 * s, y + 26 * s)], H("#ffffff"))
    A.poly([(x - 6 * s, y - (14 if on else 0) * s), (x + 6 * s, y - (14 if on else 0) * s), (x + 6 * s, y + (0 if on else 14) * s), (x - 6 * s, y + (0 if on else 14) * s)], H("#d9dde3"))

ROOM_PARTS = [
    ("Walls: paint / stripes", lambda c, x0, y0, x1, y1: (wall(c, x0, y0, (x0 + x1) / 2, y1, "paint", "#bfe6ff"), wall(c, (x0 + x1) / 2, y0, x1, y1, "stripes", "#ffe9b0", "#ffd27a"))),
    ("Walls: brick / tiles", lambda c, x0, y0, x1, y1: (wall(c, x0, y0, (x0 + x1) / 2, y1, "brick", "#d9845a"), wall(c, (x0 + x1) / 2, y0, x1, y1, "tiles", "#e9f4f2"))),
    ("Wall: panels", lambda c, x0, y0, x1, y1: wall(c, x0, y0, x1, y1, "panels", "#d6ecd2", "#7fb38a")),
    ("Floors: wood / tiles / rug", lambda c, x0, y0, x1, y1: (wall(c, x0, y0, x1, y1 - 140, "paint", "#f3e3c8"), floor(c, x0, y1 - 140, x0 + (x1 - x0) / 3, y1, "wood"),
                                                              floor(c, x0 + (x1 - x0) / 3, y1 - 140, x0 + 2 * (x1 - x0) / 3, y1, "tiles", "#e9e4da"), floor(c, x0 + 2 * (x1 - x0) / 3, y1 - 140, x1, y1, "carpet", "#7fb2e5"))),
    ("Door: closed / ajar / open", lambda c, x0, y0, x1, y1: (wall(c, x0, y0, x1, y1, "paint", "#f3e3c8"), door(c, x0 + 80, y1 - 20, 0.55), door(c, x0 + 230, y1 - 20, 0.55, state="ajar"), door(c, x0 + 380, y1 - 20, 0.55, col="#7fb2e5", state="open"))),
    ("Windows: day / sunset / night", lambda c, x0, y0, x1, y1: (wall(c, x0, y0, x1, y1, "paint", "#f3e3c8"), window(c, x0 + 78, y0 + 190, 0.4), window(c, x0 + 226, y0 + 190, 0.4, "sunset", "#2bb5a5"), window(c, x0 + 374, y0 + 190, 0.4, "night", "#3f4a8a"))),
    ("Stairs + switch", lambda c, x0, y0, x1, y1: (wall(c, x0, y0, x1, y1, "stripes", "#f3e3c8", "#ead6b4"), floor(c, x0, y1 - 50, x1, y1, "wood"), stairs(c, x0 + 60, y1 - 50, 0.85), light_switch(c, x0 + 40, y0 + 200))),
]

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "room":
    cols, cw, ch = 4, 460, 470
    rows = (len(ROOM_PARTS) + cols - 1) // cols
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cw, rows * ch); c = cairo.Context(out); c.set_source_rgb(1, 1, 1); c.paint()
    for i, (lab, fn) in enumerate(ROOM_PARTS):
        r, k = divmod(i, cols); x0, y0 = k * cw + 4, r * ch + 44
        c.save(); c.rectangle(x0, y0, cw - 8, ch - 48); c.clip(); fn(c, x0, y0, x0 + cw - 8, y0 + ch - 48); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(24)
        e = c.text_extents(lab); c.move_to(k * cw + cw / 2 - e[2] / 2, r * ch + 32); c.show_text(lab)
    out.write_to_png("/home/claude/Set Pieces 2 - Room Parts.png")
