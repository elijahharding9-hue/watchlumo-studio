import re
"""Karaoke captions: the phrase in a dark box near the top, the word being spoken right now in yellow
(with a small pop), the rest white. Drop-in for the old one-colour caption.

    from capk import karaoke
    def caption(c, t): karaoke(c, t, WORDS, CAP, END)

WORDS = [(word, start, end), ...] from alignment; CAP = [(first_word_index, last_word_index), ...] per phrase.
"""
import math

def _ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def _clean(w, last):
    w = w.replace("...", "").replace("\u2026", "")
    return w.rstrip(".,;:") if last else w.rstrip(";:")

STOP = set("a an the and or so but it its it's you your you're i we in of to at for is are was this that here's here do does on up off with like all way then just than".split())
def keyword(ws):
    best, bi = 0, None
    for i, w in enumerate(ws):
        cw = re.sub(r"[^a-z0-9,']", "", w.lower()).replace(",", "")
        if cw in STOP or len(cw) < 3: continue
        sc = len(cw) + (3 if any(ch.isdigit() for ch in cw) else 0)
        if sc >= best: best, bi = sc, i
    return bi
def karaoke(c, t, WORDS, CAP, END, y=440, size=76, maxw=840, hl=(1.0, .824, .247), fg=(1, 1, 1), box=(.03, .03, .10, .93), keys=False, edge=None):
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        ws = [_clean(WORDS[k][0], k == b) for k in range(a, b + 1)]
        cur = a
        for k in range(a, b + 1):
            if WORDS[k][1] - .02 <= t: cur = k
        c.select_font_face("Poppins", 0, 1); c.set_font_size(size); sp = max(c.text_extents(" ")[4], size * .3)
        full = sum(c.text_extents(w)[4] for w in ws) + sp * (len(ws) - 1)
        s = min(size, size * maxw / max(1, full)); c.set_font_size(s); sp = max(c.text_extents(" ")[4], s * .3)
        widths = [c.text_extents(w)[4] for w in ws]; tw = sum(widths) + sp * (len(ws) - 1)
        q = .9 + .1 * _ease((t - t0) / .1)
        c.save(); c.translate(540, y); c.scale(q, q)
        r = 32; x0, x1, y0, y1 = -tw / 2 - 36, tw / 2 + 36, -66, 66
        c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2); c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
        c.set_source_rgba(*box); c.fill_preserve()
        if edge: c.set_source_rgba(*edge); c.set_line_width(4); c.stroke()
        else: c.new_path()
        x = -tw / 2
        kw = keyword(ws) if keys else None
        for k, (w, wd) in enumerate(zip(ws, widths)):
            on = (a + k == cur)
            if keys:
                pop = 1 + .025 * (1 - _ease((t - WORDS[a + k][1]) / .12)) if on else 1.0
                c.save(); c.translate(x + wd / 2, 0); c.scale(pop, pop); c.set_source_rgb(*(hl if k == kw else fg)); c.move_to(-wd / 2, s * .35); c.show_text(w); c.restore()
            elif on:
                pop = 1 + .06 * (1 - _ease((t - WORDS[cur][1]) / .12))
                c.save(); c.translate(x + wd / 2, 0); c.scale(pop, pop); c.set_source_rgb(*hl); c.move_to(-wd / 2, s * .35); c.show_text(w); c.restore()
            else:
                c.set_source_rgb(*fg); c.move_to(x, s * .35); c.show_text(w)
            x += wd + sp
        c.restore(); c.new_path(); return (540 - (tw / 2 + 36) * q, y - 66 * q, 540 + (tw / 2 + 36) * q, y + 66 * q)
    return None
