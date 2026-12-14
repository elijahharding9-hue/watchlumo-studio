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

def stairs(ctx, x, fy, s=1.0, col="#c9a77c", steps=8, up="right", carpet="#c0392b", rail=True, run=1.0):
    """Side-on staircase going up to the right (or left), with a banister. run widens the treads."""
    A = _A(ctx); c = H(col); d = 1 if up == "right" else -1; sw, sh = 54 * s * run, 46 * s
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
    if rail: banister(ctx, x, fy, s, steps, up, run=run)

def banister(ctx, x, fy, s=1.0, steps=8, up="right", spindle="#ffffff", wood="#8a5a2b", run=1.0):
    """The stair rail on its own, so characters can walk BEHIND it (draw it after them)."""
    A = _A(ctx); d = 1 if up == "right" else -1; sw, sh = 54 * s * run, 46 * s
    for k in range(steps + 1):   # spindles
        bx = x + d * (k * sw + sw * 0.5); by = fy - k * sh - sh * 0.2
        A.limb([(bx, by - 10 * s), (bx, by - 130 * s)], 6 * s, H(spindle))
    A.limb([(x + d * sw * 0.5, fy - 140 * s - sh * 0.2), (x + d * (steps * sw + sw * 0.5), fy - steps * sh - 140 * s - sh * 0.2)], 14 * s, H(wood))
    A.ell(x + d * sw * 0.5, fy - 144 * s, 14 * s, 14 * s, H(wood))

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

# ======================= Step 3: things in rooms =======================
def tv(ctx, x, fy, s=1.0, state="on", stand=True, screen=None, wall_mount=False):
    """state: on | off | static. Bottom centre of the TV unit at (x, fy)."""
    A = _A(ctx); w, h = 300 * s, 180 * s
    if wall_mount:   # hung on the wall: fy is the floor, the TV sits at standing eye height
        base = fy - 330 * s + 20 * s
        A.poly([(x - 40 * s, base - 30 * s), (x + 40 * s, base - 30 * s), (x + 40 * s, base - 10 * s), (x - 40 * s, base - 10 * s)], H("#22232b"))   # bracket
    elif stand:
        _box(A, x - 200 * s, fy - 90 * s, x + 200 * s, fy - 10 * s, H("#3a3f4a"), top=12 * s)
        for lx in (x - 180 * s, x + 180 * s): _box(A, lx - 8 * s, fy - 10 * s, lx + 8 * s, fy, H("#22232b"))
        base = fy - 102 * s
    else:
        base = fy
    if not wall_mount:
        _box(A, x - 30 * s, base - 20 * s, x + 30 * s, base, H("#22232b"))
    A.poly([(x - w / 2, base - 20 * s - h), (x + w / 2, base - 20 * s - h), (x + w / 2, base - 20 * s), (x - w / 2, base - 20 * s)], H("#22232b"))
    sx0, sy0, sx1, sy1 = x - w / 2 + 12 * s, base - 8 * s - h, x + w / 2 - 12 * s, base - 32 * s
    ctx.save(); ctx.rectangle(sx0, sy0, sx1 - sx0, sy1 - sy0); ctx.clip()
    if state == "off":
        ctx.set_source_rgb(*H("#2c3140")); ctx.paint()
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.move_to(sx0 + 20 * s, sy1); ctx.line_to(sx0 + 90 * s, sy0); ctx.line_to(sx0 + 130 * s, sy0); ctx.line_to(sx0 + 60 * s, sy1); ctx.fill()
    elif state == "static":
        import random; rnd = random.Random(int(x))
        ctx.set_source_rgb(*H("#8a8f99")); ctx.paint()
        for _ in range(400):
            v = rnd.random(); ctx.set_source_rgb(v, v, v); ctx.rectangle(sx0 + rnd.random() * (sx1 - sx0), sy0 + rnd.random() * (sy1 - sy0), 6 * s, 4 * s); ctx.fill()
    else:   # a simple cartoon on screen
        ctx.set_source_rgb(*H(screen or "#7fd3ff")); ctx.paint()
        ctx.set_source_rgb(*H("#5fc46a")); ctx.rectangle(sx0, sy1 - 40 * s, sx1 - sx0, 40 * s); ctx.fill()
        ctx.set_source_rgb(*H("#ffd23f")); ctx.arc(sx1 - 40 * s, sy0 + 34 * s, 18 * s, 0, 6.3); ctx.fill()
        ctx.set_source_rgb(*H("#e23b3b")); ctx.arc(x - 20 * s, sy1 - 56 * s, 22 * s, 0, 6.3); ctx.fill()
    ctx.restore()
    A.ell(x + w / 2 - 22 * s, base - 22 * s, 4 * s, 4 * s, H("#ff3b3b") if state != "off" else H("#555a66"), ol=False)

def floor_lamp(ctx, x, fy, s=1.0, on=True, shade="#ffd23f"):
    A = _A(ctx)
    if on:   # warm glow
        g = cairo.RadialGradient(x, fy - 390 * s, 10, x, fy - 390 * s, 220 * s)
        g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
        ctx.set_source(g); ctx.arc(x, fy - 390 * s, 220 * s, 0, 6.3); ctx.fill()
    A.ell(x, fy - 6 * s, 50 * s, 12 * s, H("#3a3f4a"))
    _box(A, x - 7 * s, fy - 380 * s, x + 7 * s, fy - 8 * s, H("#3a3f4a"))
    A.poly([(x - 70 * s, fy - 360 * s), (x + 70 * s, fy - 360 * s), (x + 44 * s, fy - 450 * s), (x - 44 * s, fy - 450 * s)], H(shade) if on else dark(H(shade), 0.75))

def ceiling_light(ctx, x, top_y, s=1.0, on=True, swinging=0.0):
    A = _A(ctx)
    bx = x + math.sin(swinging) * 60 * s
    A.limb([(x, top_y), (bx, top_y + 140 * s)], 4 * s, H("#22232b"))
    if on:
        g = cairo.RadialGradient(bx, top_y + 180 * s, 10, bx, top_y + 180 * s, 200 * s)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.6); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(g); ctx.arc(bx, top_y + 180 * s, 200 * s, 0, 6.3); ctx.fill()
    A.poly([(bx - 70 * s, top_y + 200 * s), (bx + 70 * s, top_y + 200 * s), (bx + 26 * s, top_y + 140 * s), (bx - 26 * s, top_y + 140 * s)], H("#f4f4f2"))
    A.ell(bx, top_y + 204 * s, 22 * s, 12 * s, H("#fff4b0") if on else H("#bbbbbb"))

def fridge(ctx, x, fy, s=1.0, col="#e9eef2", open_door=False):
    A = _A(ctx); c = H(col); w, h = 200 * s, 440 * s
    if open_door:
        A.poly([(x - w / 2, fy - h), (x + w / 2, fy - h), (x + w / 2, fy), (x - w / 2, fy)], c)
        ctx.save(); ctx.rectangle(x - w / 2 + 12 * s, fy - h + 12 * s, w - 24 * s, h - 24 * s); ctx.clip()
        ctx.set_source_rgb(*H("#fffbe0")); ctx.paint(); ctx.restore()
        A.poly([(x - w / 2 + 12 * s, fy - h + 12 * s), (x + w / 2 - 12 * s, fy - h + 12 * s), (x + w / 2 - 12 * s, fy - 12 * s), (x - w / 2 + 12 * s, fy - 12 * s)], H("#fffbe0"))
        for k in range(1, 4):
            sy = fy - h + k * h / 4
            A.limb([(x - w / 2 + 14 * s, sy), (x + w / 2 - 14 * s, sy)], 5 * s, H("#cfd8df"))
        A.ell(x - 40 * s, fy - h + h / 4 - 26 * s, 26 * s, 22 * s, H("#e23b3b")); _box(A, x + 10 * s, fy - h + h / 4 - 60 * s, x + 50 * s, fy - h + h / 4, H("#ffffff"))
        _box(A, x - 60 * s, fy - h + h / 2 - 50 * s, x - 20 * s, fy - h + h / 2, H("#2fbf71")); A.ell(x + 40 * s, fy - h + h / 2 - 20 * s, 34 * s, 18 * s, H("#ffd23f"))
        A.poly([(x - w / 2, fy - h), (x - w / 2 - 90 * s, fy - h + 30 * s), (x - w / 2 - 90 * s, fy - 30 * s), (x - w / 2, fy)], dark(c, 0.92))   # door swung open
        g = cairo.LinearGradient(x, fy, x, fy + 60 * s); g.add_color_stop_rgba(0, 1, 0.98, 0.8, 0.5); g.add_color_stop_rgba(1, 1, 0.98, 0.8, 0)
        ctx.set_source(g); ctx.rectangle(x - w, fy, 2 * w, 60 * s); ctx.fill()
    else:
        A.poly([(x - w / 2, fy - h), (x + w / 2, fy - h), (x + w / 2, fy), (x - w / 2, fy)], c)
        ctx.set_source_rgb(*OLC); ctx.set_line_width(4); ctx.move_to(x - w / 2, fy - h * 0.66); ctx.line_to(x + w / 2, fy - h * 0.66); ctx.stroke(); ctx.new_path()
        for y0, y1 in ((fy - h + 30 * s, fy - h * 0.66 - 30 * s), (fy - h * 0.66 + 30 * s, fy - h * 0.66 + 140 * s)):
            _box(A, x + w / 2 - 30 * s, y0, x + w / 2 - 18 * s, y1, H("#9aa0aa"))
        for k, cc in enumerate(("#ff6b6b", "#ffd23f", "#3fa7ff")):   # fridge magnets / drawing
            A.ell(x - 50 * s + k * 34 * s, fy - h * 0.45, 12 * s, 12 * s, H(cc))
        A.poly([(x - 60 * s, fy - h * 0.4), (x + 10 * s, fy - h * 0.4), (x + 10 * s, fy - h * 0.25), (x - 60 * s, fy - h * 0.25)], H("#ffffff"))

def kitchen_unit(ctx, x, fy, s=1.0, col="#2bb5a5", top="#e9e4da", width=520, hob=True, sink=True):
    """Counter with cupboards; optional hob (with oven) and sink + tap."""
    A = _A(ctx); c = H(col); w, h = width * s, 200 * s
    _box(A, x - w / 2, fy - h, x + w / 2, fy - 10 * s, c)
    n = max(2, int(w / (130 * s)))
    for k in range(n):
        dx0 = x - w / 2 + 10 * s + k * (w - 20 * s) / n
        if hob and k == n - 1:   # oven door
            A.poly([(dx0 + 4 * s, fy - h + 30 * s), (dx0 + (w - 20 * s) / n - 4 * s, fy - h + 30 * s), (dx0 + (w - 20 * s) / n - 4 * s, fy - 20 * s), (dx0 + 4 * s, fy - 20 * s)], H("#3a3f4a"))
            A.poly([(dx0 + 18 * s, fy - h + 60 * s), (dx0 + (w - 20 * s) / n - 18 * s, fy - h + 60 * s), (dx0 + (w - 20 * s) / n - 18 * s, fy - 40 * s), (dx0 + 18 * s, fy - 40 * s)], H("#ffb54a"), ol=True)
            continue
        A.poly([(dx0 + 4 * s, fy - h + 14 * s), (dx0 + (w - 20 * s) / n - 4 * s, fy - h + 14 * s), (dx0 + (w - 20 * s) / n - 4 * s, fy - 20 * s), (dx0 + 4 * s, fy - 20 * s)], tuple(min(1, v * 1.06) for v in c))
        A.limb([(dx0 + (w - 20 * s) / n - 22 * s, fy - h + 40 * s), (dx0 + (w - 20 * s) / n - 22 * s, fy - h + 90 * s)], 6 * s, H("#d9dde3"))
    _box(A, x - w / 2 - 10 * s, fy - h - 22 * s, x + w / 2 + 10 * s, fy - h, H(top), top=14 * s)
    if sink:
        sx = x - w / 4
        A.ell(sx, fy - h - 26 * s, 70 * s, 10 * s, H("#cfd8df"))
        A.limb([(sx + 40 * s, fy - h - 30 * s), (sx + 40 * s, fy - h - 90 * s), (sx + 10 * s, fy - h - 90 * s), (sx + 10 * s, fy - h - 74 * s)], 10 * s, H("#9aa0aa"))
    if hob:
        hx = x + w / 2 - (w - 20 * s) / n / 2 - 10 * s
        for dx in (-34, 34):
            A.ell(hx + dx * s, fy - h - 30 * s, 26 * s, 7 * s, H("#22232b"))
        A.poly([(hx - 70 * s, fy - h - 100 * s), (hx + 10 * s, fy - h - 100 * s), (hx + 10 * s, fy - h - 40 * s), (hx - 70 * s, fy - h - 40 * s)], H("#c0392b"))   # pan
        A.limb([(hx + 10 * s, fy - h - 80 * s), (hx + 70 * s, fy - h - 86 * s)], 8 * s, H("#22232b"))

def plant(ctx, x, fy, s=1.0, pot="#e2734a", kind="leafy"):
    A = _A(ctx); g = H("#2f9e5a")
    if kind == "tall":
        A.limb([(x, fy - 80 * s), (x, fy - 300 * s)], 10 * s, H("#6b4a2e"))
        for k, (dx, dy) in enumerate(((-60, -300), (50, -280), (-40, -230), (60, -210), (0, -340))):
            A.ell(x + dx * s, fy + dy * s, 52 * s, 30 * s, g if k % 2 else dark(g, 0.85))
    else:
        for k, a in enumerate((-60, -30, 0, 30, 60)):
            r = math.radians(a); L = 130 * s
            A.poly([(x, fy - 80 * s), (x + math.sin(r) * L - 22 * s, fy - 80 * s - math.cos(r) * L), (x + math.sin(r) * L * 1.1, fy - 80 * s - math.cos(r) * L * 1.15),
                    (x + math.sin(r) * L + 22 * s, fy - 80 * s - math.cos(r) * L)], g if k % 2 else dark(g, 0.85), smooth=True)
    A.poly([(x - 56 * s, fy - 90 * s), (x + 56 * s, fy - 90 * s), (x + 42 * s, fy), (x - 42 * s, fy)], H(pot))
    A.poly([(x - 62 * s, fy - 104 * s), (x + 62 * s, fy - 104 * s), (x + 62 * s, fy - 84 * s), (x - 62 * s, fy - 84 * s)], dark(H(pot), 0.9))

def picture(ctx, x, y, s=1.0, kind="landscape", frame="#b07a45", w=170, h=130):
    """kind: landscape | portrait | poster (text) | family. x, y = centre."""
    A = _A(ctx); w *= s; h *= s
    A.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], H(frame))
    ix0, iy0, ix1, iy1 = x - w / 2 + 12 * s, y - h / 2 + 12 * s, x + w / 2 - 12 * s, y + h / 2 - 12 * s
    ctx.save(); ctx.rectangle(ix0, iy0, ix1 - ix0, iy1 - iy0); ctx.clip()
    if kind == "landscape":
        ctx.set_source_rgb(*H("#9fd8ff")); ctx.paint(); ctx.set_source_rgb(*H("#5fc46a")); ctx.arc(x - 20 * s, iy1 + 30 * s, 90 * s, 0, 6.3); ctx.fill()
        ctx.set_source_rgb(*H("#3fa35a")); ctx.arc(x + 50 * s, iy1 + 40 * s, 80 * s, 0, 6.3); ctx.fill(); ctx.set_source_rgb(*H("#ffd23f")); ctx.arc(ix1 - 24 * s, iy0 + 22 * s, 12 * s, 0, 6.3); ctx.fill()
    elif kind == "family":
        ctx.set_source_rgb(*H("#ffe9b0")); ctx.paint()
        for k, (dx, r, cc) in enumerate(((-40, 20, "#e85d8a"), (0, 22, "#3f8f5a"), (36, 15, "#ff7a1a"))):
            ctx.set_source_rgb(*H("#f2c6a0")); ctx.arc(x + dx * s, y - 8 * s, r * 0.6 * s, 0, 6.3); ctx.fill()
            ctx.set_source_rgb(*H(cc)); ctx.arc(x + dx * s, y + 30 * s, r * s, 0, 6.3); ctx.fill()
    elif kind == "poster":
        ctx.set_source_rgb(*H("#7b5cff")); ctx.paint()
        ctx.set_source_rgb(*H("#ffd23f")); ctx.move_to(x, iy0 + 10 * s); ctx.line_to(ix1 - 10 * s, iy1 - 10 * s); ctx.line_to(ix0 + 10 * s, iy1 - 10 * s); ctx.fill()
    else:
        ctx.set_source_rgb(*H("#bfe6ff")); ctx.paint()
    ctx.restore()

def wall_clock(ctx, x, y, s=1.0, hour=3, minute=0, col="#ffffff"):
    A = _A(ctx); r = 54 * s
    A.ell(x, y, r, r, H(col))
    ctx.set_source_rgb(*OLC)
    for k in range(12):
        a = math.radians(k * 30); ctx.arc(x + math.sin(a) * r * 0.8, y - math.cos(a) * r * 0.8, 3 * s, 0, 6.3); ctx.fill()
    for ang, L, wdt in ((math.radians((hour % 12) * 30 + minute * 0.5), r * 0.5, 7 * s), (math.radians(minute * 6), r * 0.75, 5 * s)):
        ctx.set_line_width(wdt); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x, y); ctx.line_to(x + math.sin(ang) * L, y - math.cos(ang) * L); ctx.stroke()
    ctx.arc(x, y, 6 * s, 0, 6.3); ctx.fill()

def mirror(ctx, x, y, s=1.0, frame="#f2c94c", w=150, h=230):
    A = _A(ctx); w *= s; h *= s
    A.ell(x, y, w / 2, h / 2, H(frame)); A.ell(x, y, w / 2 - 14 * s, h / 2 - 14 * s, H("#cfeaf7"))
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(10 * s); ctx.move_to(x - w * 0.2, y - h * 0.1); ctx.line_to(x - w * 0.02, y - h * 0.3); ctx.stroke(); ctx.new_path()

def bath_toilet(ctx, x, fy, s=1.0):
    A = _A(ctx)
    _box(A, x - 330 * s, fy - 150 * s, x - 30 * s, fy, H("#ffffff"), top=16 * s)                      # bath
    A.limb([(x - 300 * s, fy - 166 * s), (x - 300 * s, fy - 230 * s), (x - 260 * s, fy - 230 * s)], 10 * s, H("#9aa0aa"))
    A.ell(x + 110 * s, fy - 20 * s, 60 * s, 20 * s, H("#ffffff"))                                       # toilet
    A.poly([(x + 60 * s, fy - 120 * s), (x + 160 * s, fy - 120 * s), (x + 140 * s, fy - 20 * s), (x + 80 * s, fy - 20 * s)], H("#ffffff"))
    A.poly([(x + 50 * s, fy - 220 * s), (x + 170 * s, fy - 220 * s), (x + 170 * s, fy - 140 * s), (x + 50 * s, fy - 140 * s)], H("#ffffff"))
    A.ell(x + 110 * s, fy - 128 * s, 66 * s, 14 * s, H("#ffffff"))

ROOM_STUFF = [
    ("TV on wall: on / off", lambda c, x, y: (tv(c, x - 90, y, 0.5, "on", wall_mount=True), tv(c, x + 90, y, 0.5, "off", wall_mount=True), drawers(c, x, y, 0.8, n=2, w=380, h=120))),
    ("TV on wall: static (scary)", lambda c, x, y: (tv(c, x, y, 0.58, "static", wall_mount=True), drawers(c, x, y, 0.8, n=2, w=380, h=120))),
    ("Floor lamp + ceiling light", lambda c, x, y: (floor_lamp(c, x - 110, y, 0.75), ceiling_light(c, x + 90, y - 400, 0.7))),
    ("Fridge: closed / open", lambda c, x, y: (fridge(c, x - 90, y, 0.6), fridge(c, x + 110, y, 0.6, open_door=True))),
    ("Kitchen: sink + hob + oven", lambda c, x, y: kitchen_unit(c, x, y, 0.72)),
    ("Plants", lambda c, x, y: (plant(c, x - 90, y, 0.8), plant(c, x + 90, y, 0.8, "#3fa7ff", "tall"))),
    ("Pictures + clock", lambda c, x, y: (picture(c, x - 110, y - 260, 0.8), picture(c, x + 30, y - 280, 0.7, "family"), picture(c, x + 30, y - 130, 0.6, "poster", "#22232b"), wall_clock(c, x - 110, y - 110, 0.9, 3, 0))),
    ("Mirror", lambda c, x, y: mirror(c, x, y - 200, 0.9)),
    ("Bathroom: bath + toilet", lambda c, x, y: bath_toilet(c, x + 50, y, 0.62)),
]

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "stuff":
    cols, cw, ch = 5, 400, 470
    rows = (len(ROOM_STUFF) + cols - 1) // cols
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cw, rows * ch); c = cairo.Context(out); c.set_source_rgb(1, 1, 1); c.paint()
    for i, (lab, fn) in enumerate(ROOM_STUFF):
        r, k = divmod(i, cols); x0, y0 = k * cw, r * ch
        c.save(); c.rectangle(x0 + 4, y0 + 44, cw - 8, ch - 48); c.clip()
        wall(c, x0, y0 + 44, x0 + cw, y0 + ch - 70, "paint", "#f3e3c8"); floor(c, x0, y0 + ch - 70, x0 + cw, y0 + ch, "wood")
        fn(c, x0 + cw / 2, y0 + ch - 60); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(22)
        e = c.text_extents(lab); c.move_to(x0 + cw / 2 - e[2] / 2, y0 + 32); c.show_text(lab)
    out.write_to_png("/home/claude/Set Pieces 3 - Room Stuff.png")

# ======================= Step 4: outside =======================
def road(ctx, x0, x1, y, s=1.0, pavement="#c9c3b8", tarmac="#4a4f5a"):
    """Pavement (with kerb) at y, road below it with dashed centre line."""
    ctx.set_source_rgb(*H(pavement)); ctx.rectangle(x0, y, x1 - x0, 60 * s); ctx.fill()
    ctx.set_source_rgb(*dark(H(pavement), 0.85)); ctx.set_line_width(3)
    k = x0
    while k < x1: ctx.move_to(k, y); ctx.line_to(k, y + 60 * s); k += 90 * s
    ctx.stroke()
    ctx.set_source_rgb(*H("#e9e4da")); ctx.rectangle(x0, y + 60 * s, x1 - x0, 12 * s); ctx.fill()                # kerb
    ctx.set_source_rgb(*H(tarmac)); ctx.rectangle(x0, y + 72 * s, x1 - x0, 400 * s); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); k = x0 + 20 * s
    while k < x1: ctx.rectangle(k, y + 150 * s, 70 * s, 10 * s); k += 130 * s
    ctx.fill()
    ctx.set_source_rgb(*OLC); ctx.set_line_width(4); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.move_to(x0, y + 72 * s); ctx.line_to(x1, y + 72 * s); ctx.stroke(); ctx.new_path()

def house(ctx, x, gy, s=1.0, col="#e2734a", roof="#5a3a2a", door_col="#2e6fe0", night=False, lights=(True, False, True), storeys=2, width=420):
    """House front. lights = which windows are lit at night (upstairs left, upstairs right, downstairs)."""
    A = _A(ctx); w = width * s; fh = 200 * s; h = fh * storeys
    A.poly([(x - w / 2 - 20 * s, gy - h), (x, gy - h - 170 * s), (x + w / 2 + 20 * s, gy - h)], H(roof))                # roof
    _box(A, x + w / 4, gy - h - 150 * s, x + w / 4 + 40 * s, gy - h - 60 * s, dark(H(col), 0.8))                         # chimney
    A.poly([(x - w / 2, gy - h), (x + w / 2, gy - h), (x + w / 2, gy), (x - w / 2, gy)], H(col))
    lit = lambda on: H("#ffe27a") if (night and on) else (H("#2c3a6e") if night else H("#9fd8ff"))
    def win(cx_, cy_, on):
        A.poly([(cx_ - 50 * s, cy_ - 50 * s), (cx_ + 50 * s, cy_ - 50 * s), (cx_ + 50 * s, cy_ + 50 * s), (cx_ - 50 * s, cy_ + 50 * s)], lit(on))
        ctx.set_source_rgb(*OLC); ctx.set_line_width(5); ctx.move_to(cx_, cy_ - 50 * s); ctx.line_to(cx_, cy_ + 50 * s); ctx.move_to(cx_ - 50 * s, cy_); ctx.line_to(cx_ + 50 * s, cy_); ctx.stroke(); ctx.new_path()
        A.poly([(cx_ - 58 * s, cy_ + 50 * s), (cx_ + 58 * s, cy_ + 50 * s), (cx_ + 58 * s, cy_ + 62 * s), (cx_ - 58 * s, cy_ + 62 * s)], H("#ffffff"))
    if storeys >= 2:
        win(x - w / 4, gy - h + 100 * s, lights[0]); win(x + w / 4, gy - h + 100 * s, lights[1])
    win(x - w / 4, gy - 100 * s, lights[2])
    A.poly([(x + w / 4 - 50 * s, gy - 190 * s), (x + w / 4 + 50 * s, gy - 190 * s), (x + w / 4 + 50 * s, gy), (x + w / 4 - 50 * s, gy)], H(door_col))   # front door
    A.ell(x + w / 4 + 30 * s, gy - 95 * s, 7 * s, 7 * s, H("#f2c94c"))
    A.poly([(x + w / 4 - 30 * s, gy - 170 * s), (x + w / 4 + 30 * s, gy - 170 * s), (x + w / 4 + 30 * s, gy - 140 * s), (x + w / 4 - 30 * s, gy - 140 * s)], lit(True))
    A.poly([(x + w / 4 - 66 * s, gy), (x + w / 4 + 66 * s, gy), (x + w / 4 + 66 * s, gy + 14 * s), (x + w / 4 - 66 * s, gy + 14 * s)], H("#c9c3b8"))   # step

def tree(ctx, x, gy, s=1.0, kind="round", col="#3fa35a"):
    """kind: round | pine | bare (spooky) | autumn."""
    A = _A(ctx); trunk = H("#7a4a24")
    if kind == "pine":
        _box(A, x - 16 * s, gy - 90 * s, x + 16 * s, gy, trunk)
        for k in range(3):
            y = gy - 70 * s - k * 90 * s; wd = (150 - k * 36) * s
            A.poly([(x - wd, y), (x + wd, y), (x, y - 160 * s)], H("#2f7d4f") if k % 2 else H("#3a9160"))
    elif kind == "bare":
        A.poly([(x - 22 * s, gy), (x + 22 * s, gy), (x + 12 * s, gy - 220 * s), (x - 12 * s, gy - 220 * s)], H("#4a3a32"))
        for (ax, ay, bx, by, cx2, cy2) in ((0, -200, -90, -300, -140, -330), (0, -210, 80, -310, 130, -350), (0, -230, -10, -340, 20, -400), (-50, -270, -110, -260, -150, -280), (60, -280, 120, -250, 160, -270)):
            A.limb([(x + ax * s, gy + ay * s), (x + bx * s, gy + by * s), (x + cx2 * s, gy + cy2 * s)], 12 * s, H("#4a3a32"))
    else:
        leaf = H("#e2734a") if kind == "autumn" else H(col)
        _box(A, x - 20 * s, gy - 170 * s, x + 20 * s, gy, trunk)
        for (dx, dy, r) in ((-70, -240, 90), (70, -240, 90), (0, -320, 110), (0, -210, 90)):
            A.ell(x + dx * s, gy + dy * s, r * s, r * 0.9 * s, leaf if dy != -320 else tuple(min(1, v * 1.08) for v in leaf))
        if kind == "autumn":
            for k in range(5):
                A.ell(x + (-120 + k * 60) * s, gy - 8 * s, 10 * s, 5 * s, H("#ffb020"), ol=False)

def car(ctx, x, gy, s=1.0, col="#e23b3b", facing=1, lights=False):
    """Side view car, bottom of the wheels on gy."""
    A = _A(ctx); c = H(col); f = facing
    body = [(x - 200 * s, gy - 40 * s), (x - 205 * s, gy - 110 * s), (x - 90 * s * f if f > 0 else x + 90 * s, gy - 118 * s),
            (x + (-60 if f > 0 else 60) * s, gy - 190 * s), (x + (80 if f > 0 else -80) * s, gy - 190 * s), (x + (140 if f > 0 else -140) * s, gy - 118 * s),
            (x + 205 * s, gy - 110 * s), (x + 200 * s, gy - 40 * s)]
    body = [(x - (px - x), py) if f < 0 else (px, py) for px, py in body] if f < 0 else body
    A.poly(body, c, smooth=True)
    for (a, b) in ((-46, 22), (34, 120)):   # windows
        xa, xb = (x + a * s * f, x + b * s * f)
        A.poly([(xa, gy - 176 * s), (xb - (26 * s * f if b > 100 else 0), gy - 176 * s), (xb, gy - 124 * s), (xa, gy - 124 * s)], H("#bfe6ff"))
    for wx in (x - 120 * s, x + 120 * s):
        A.ell(wx, gy - 36 * s, 36 * s, 36 * s, H("#22232b")); A.ell(wx, gy - 36 * s, 15 * s, 15 * s, H("#cfd8df"))
    A.ell(x + 196 * s * f, gy - 90 * s, 12 * s, 9 * s, H("#fff4b0"))
    if lights:
        g = cairo.LinearGradient(x + 200 * s * f, 0, x + 520 * s * f, 0); g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.6); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0)
        ctx.set_source(g); ctx.move_to(x + 200 * s * f, gy - 96 * s); ctx.line_to(x + 520 * s * f, gy - 150 * s); ctx.line_to(x + 520 * s * f, gy - 10 * s); ctx.line_to(x + 200 * s * f, gy - 84 * s); ctx.fill()
    A.ell(x - 200 * s * f, gy - 90 * s, 8 * s, 10 * s, H("#ff3b3b"))

def street_light(ctx, x, gy, s=1.0, on=False):
    A = _A(ctx)
    if on:
        g = cairo.RadialGradient(x + 50 * s, gy - 400 * s, 10, x + 50 * s, gy - 300 * s, 320 * s)
        g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
        ctx.set_source(g); ctx.move_to(x + 50 * s, gy - 400 * s); ctx.line_to(x + 240 * s, gy); ctx.line_to(x - 140 * s, gy); ctx.fill()
    _box(A, x - 10 * s, gy - 420 * s, x + 10 * s, gy, H("#3a3f4a"))
    A.limb([(x, gy - 410 * s), (x + 30 * s, gy - 440 * s), (x + 70 * s, gy - 430 * s)], 12 * s, H("#3a3f4a"))
    A.poly([(x + 30 * s, gy - 430 * s), (x + 100 * s, gy - 430 * s), (x + 86 * s, gy - 404 * s), (x + 44 * s, gy - 404 * s)], H("#3a3f4a"))
    A.ell(x + 65 * s, gy - 402 * s, 22 * s, 8 * s, H("#fff1a8") if on else H("#9aa0aa"))

def fence(ctx, x0, x1, gy, s=1.0, col="#ffffff", kind="picket"):
    A = _A(ctx); c = H(col)
    A.poly([(x0, gy - 90 * s), (x1, gy - 90 * s), (x1, gy - 74 * s), (x0, gy - 74 * s)], dark(c, 0.92)); A.poly([(x0, gy - 40 * s), (x1, gy - 40 * s), (x1, gy - 24 * s), (x0, gy - 24 * s)], dark(c, 0.92))
    k = x0 + 10 * s
    while k < x1 - 20 * s:
        if kind == "picket":
            A.poly([(k, gy), (k + 26 * s, gy), (k + 26 * s, gy - 110 * s), (k + 13 * s, gy - 126 * s), (k, gy - 110 * s)], c)
        else:
            A.poly([(k, gy), (k + 40 * s, gy), (k + 40 * s, gy - 130 * s), (k, gy - 130 * s)], c)
        k += (40 if kind == "picket" else 44) * s

def bush(ctx, x, gy, s=1.0, col="#3a9160", flowers=None):
    A = _A(ctx)
    for (dx, dy, r) in ((-50, -50, 56), (50, -50, 56), (0, -80, 62)):
        A.ell(x + dx * s, gy + dy * s, r * s, r * 0.85 * s, H(col))
    if flowers:
        for (dx, dy) in ((-40, -70), (10, -110), (50, -60), (-10, -40)):
            A.ell(x + dx * s, gy + dy * s, 9 * s, 9 * s, H(flowers))

def shop_front(ctx, x, gy, s=1.0, name="SHOP", col="#2bb5a5", awning=("#e23b3b", "#ffffff"), night=False):
    A = _A(ctx); w, h = 460 * s, 420 * s
    A.poly([(x - w / 2, gy - h), (x + w / 2, gy - h), (x + w / 2, gy), (x - w / 2, gy)], H(col))
    A.poly([(x - w / 2 + 20 * s, gy - h + 20 * s), (x + w / 2 - 20 * s, gy - h + 20 * s), (x + w / 2 - 20 * s, gy - h + 90 * s), (x - w / 2 + 20 * s, gy - h + 90 * s)], H("#22232b"))
    from wardrobe import _text
    _text(ctx, name, x, gy - h + 55 * s, 44 * s, H("#ffd23f"), maxw=w - 70 * s)
    n = 6; aw = (w + 20 * s) / n                                                                            # striped awning
    for k in range(n):
        A.poly([(x - w / 2 - 10 * s + k * aw, gy - h + 100 * s), (x - w / 2 - 10 * s + (k + 1) * aw, gy - h + 100 * s), (x - w / 2 - 10 * s + (k + 1) * aw, gy - h + 160 * s), (x - w / 2 - 10 * s + k * aw, gy - h + 160 * s)], H(awning[k % 2]))
    win = H("#ffe9a0") if night else H("#bfe6ff")
    A.poly([(x - w / 2 + 20 * s, gy - h + 180 * s), (x + 20 * s, gy - h + 180 * s), (x + 20 * s, gy - 30 * s), (x - w / 2 + 20 * s, gy - 30 * s)], win)
    for k, cc in enumerate(("#e23b3b", "#ffd23f", "#2fbf71", "#3fa7ff")):                                  # things in the window
        _box(A, x - w / 2 + 40 * s + k * 50 * s, gy - 110 * s, x - w / 2 + 80 * s + k * 50 * s, gy - 30 * s, H(cc))
    A.poly([(x + 50 * s, gy - h + 180 * s), (x + w / 2 - 30 * s, gy - h + 180 * s), (x + w / 2 - 30 * s, gy), (x + 50 * s, gy)], dark(H(col), 0.8))   # door
    A.poly([(x + 66 * s, gy - h + 196 * s), (x + w / 2 - 46 * s, gy - h + 196 * s), (x + w / 2 - 46 * s, gy - 120 * s), (x + 66 * s, gy - 120 * s)], win)
    A.poly([(x + 80 * s, gy - 190 * s), (x + 150 * s, gy - 190 * s), (x + 150 * s, gy - 160 * s), (x + 80 * s, gy - 160 * s)], H("#ffffff"))
    _text(ctx, "OPEN", x + 115 * s, gy - 175 * s, 18 * s, H("#2fbf71"))

def bench(ctx, x, gy, s=1.0, col="#8a5a2b"):
    A = _A(ctx); c = H(col)
    for lx in (x - 90 * s, x + 90 * s): _box(A, lx - 8 * s, gy - 80 * s, lx + 8 * s, gy, H("#3a3f4a"))
    _box(A, x - 130 * s, gy - 96 * s, x + 130 * s, gy - 78 * s, c, top=12 * s)
    for y in (-170, -140): A.poly([(x - 130 * s, gy + (y) * s), (x + 130 * s, gy + y * s), (x + 130 * s, gy + (y + 20) * s), (x - 130 * s, gy + (y + 20) * s)], c)
    for lx in (x - 90 * s, x + 90 * s): _box(A, lx - 7 * s, gy - 176 * s, lx + 7 * s, gy - 96 * s, H("#3a3f4a"))

def wheelie_bin(ctx, x, gy, s=1.0, col="#2f7d4f"):
    A = _A(ctx); c = H(col)
    A.poly([(x - 60 * s, gy - 220 * s), (x + 60 * s, gy - 220 * s), (x + 52 * s, gy), (x - 52 * s, gy)], c)
    A.poly([(x - 70 * s, gy - 240 * s), (x + 70 * s, gy - 240 * s), (x + 66 * s, gy - 218 * s), (x - 66 * s, gy - 218 * s)], dark(c, 0.85))
    A.ell(x - 40 * s, gy - 4 * s, 18 * s, 18 * s, H("#22232b"))

OUTSIDE = [
    ("Houses: day / night", lambda c, x, y: (house(c, x - 120, y, 0.42), house(c, x + 110, y, 0.42, col="#7fb2e5", roof="#3a3f4a", door_col="#e23b3b", night=True))),
    ("Trees: round / pine / autumn / spooky", lambda c, x, y: (tree(c, x - 135, y, 0.45), tree(c, x - 45, y, 0.45, "pine"), tree(c, x + 45, y, 0.45, "autumn"), tree(c, x + 135, y, 0.45, "bare"))),
    ("Car (+ headlights)", lambda c, x, y: (car(c, x - 40, y - 120, 0.45), car(c, x - 40, y + 40, 0.45, "#3fa7ff", lights=True))),
    ("Street lights: off / on", lambda c, x, y: (street_light(c, x - 120, y, 0.75), street_light(c, x + 60, y, 0.75, on=True))),
    ("Fences + bushes", lambda c, x, y: (fence(c, x - 200, x - 60, y, 0.8), fence(c, x - 50, x + 50, y, 0.8, "#b07a45", "panel"), bush(c, x + 150, y, 0.55, flowers="#ff6fb0"))),
    ("Shop front", lambda c, x, y: shop_front(c, x, y, 0.7, "CORNER SHOP")),
    ("Bench + bin", lambda c, x, y: (bench(c, x - 50, y, 0.9), wheelie_bin(c, x + 130, y, 0.7))),
]

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "outside":
    cols, cw, ch = 4, 440, 480
    rows = (len(OUTSIDE) + 1 + cols - 1) // cols
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cw, rows * ch); c = cairo.Context(out); c.set_source_rgb(1, 1, 1); c.paint()
    items = OUTSIDE + [("Pavement + road", None)]
    for i, (lab, fn) in enumerate(items):
        r, k = divmod(i, cols); x0, y0 = k * cw, r * ch
        c.save(); c.rectangle(x0 + 4, y0 + 44, cw - 8, ch - 48); c.clip()
        night = "night" in lab or "on" in lab.split(":")[-1] if ":" in lab else False
        c.set_source_rgb(*H("#bfe9ff")); c.paint()
        c.set_source_rgb(*H("#5fc46a")); c.rectangle(x0, y0 + ch - 110, cw, 110); c.fill()
        if fn is None:
            road(c, x0, x0 + cw, y0 + 200)
        else:
            fn(c, x0 + cw / 2, y0 + ch - 80)
        c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(21)
        e = c.text_extents(lab); c.move_to(x0 + cw / 2 - e[2] / 2, y0 + 32); c.show_text(lab)
    out.write_to_png("/home/claude/Set Pieces 4 - Outside.png")
