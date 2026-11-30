"""Shot-variety toolkit (owner, 30 Nov 2026: 'camera don't move, plain, characters just stand').
Every video must mix these. Import: from shots import *
  cam(im, t, d, move, pt)      real camera moves: push, pull, pan_l, pan_r, tilt_up, tilt_down, dutch, crash (fast push)
  zoom_through(o, t, d, pt)    end of a shot: dive into a point (window, eye, planet); start of next: arrive zoomed and settle
  closeup(T, **rig kw)         a face that fills the screen (big reaction); returns a layer
  pov_hands(c, T, hold=None)   first-person hands coming up from the bottom of the frame
  run_pose / fall_pose / jump_pose / cower_pose    characters DOING things
  flash(o, k)  shake via zoom(... shake=)  speedlines(o, T)  splash(c, x, y, k)  debris(c, T, ...)  fg_blur(o, layer)  depth layers
"""
from eng import *
import meteor3 as M
blink = M.blink

def _crop(im, z, cx, cy, rot=0.0):
    cw, ch = W / z, H / z; cx = clamp(cx, cw / 2, W - cw / 2); cy = clamp(cy, ch / 2, H - ch / 2)
    out = im.resize((W, H), Image.BICUBIC, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    return out.rotate(rot, resample=Image.BICUBIC, fillcolor=(10, 10, 20)) if rot else out
def cam(im, t, d, move="push", pt=(540, 960), amt=1.0):
    """move the camera over a shot of length d. Big enough to FEEL (zoom up to ~1.35)."""
    k = ease(clamp(t / max(d, 0.01))); px, py = pt
    if move == "push": return _crop(im, 1.0 + 0.28 * amt * k, lerp(540, px, k), lerp(960, py, k))
    if move == "pull": return _crop(im, 1.0 + 0.28 * amt * (1 - k), lerp(px, 540, k), lerp(py, 960, k))
    if move == "crash": kk = eout(clamp(t / 0.35)); return _crop(im, 1.0 + 0.45 * amt * kk, lerp(540, px, kk), lerp(960, py, kk))
    if move == "pan_l": return _crop(im, 1.25, lerp(W * 0.6, W * 0.4, k), py)
    if move == "pan_r": return _crop(im, 1.25, lerp(W * 0.4, W * 0.6, k), py)
    if move == "tilt_up": return _crop(im, 1.25, px, lerp(H * 0.62, H * 0.38, k))
    if move == "tilt_down": return _crop(im, 1.25, px, lerp(H * 0.38, H * 0.62, k))
    if move == "dutch": return _crop(im, 1.12 + 0.08 * k, px, py, rot=lerp(-6, 6, k) * amt)
    return im
def zoom_through(o, t, d, pt_out=None, pt_in=None, dur=0.32):
    """last `dur` s of a shot dive into pt_out; first `dur` s of a shot arrive from deep zoom on pt_in"""
    if pt_out is not None and t > d - dur:
        k = ease((t - (d - dur)) / dur); o = _crop(o, 1.0 + 3.0 * k * k, pt_out[0], pt_out[1])
        o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.6 * k * k).convert("RGBA")
    if pt_in is not None and t < dur:
        k = 1 - ease(t / dur); o = _crop(o, 1.0 + 2.2 * k * k, pt_in[0], pt_in[1])
        o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.5 * k * k).convert("RGBA")
    return o
def closeup(T, x=540, y=1150, s=5.2, **kw):
    """a face filling the screen. kw go to Rig (mouth, brow, look, face, col, hat...)."""
    c = Cv(); r = Rig(x=x, fy=y + 640 * s, s=s, face=kw.pop("face", 1)); r.look = (0.3, 0); r.mouth = "open"; r.__dict__.update(kw)
    r.handR = (40, 236); r.handL = (-40, 236); r.blink = kw.get("blink", blink(T, 0.4)); r.draw(c); return c.out()
def pov_hands(c, T, hold=None, col=(46, 96, 210), spread=1.0, lift=0.0):
    """first-person: sleeves + hands from the bottom corners. hold: callable(c, x, y) drawn in the right hand"""
    for sg in (-1, 1):
        bx = 540 + sg * 330 * spread; by = H + 40; hx = 540 + sg * 230 * spread + 12 * math.sin(T * 2 + sg); hy = 1500 - lift + 18 * math.sin(T * 1.6 + sg)
        c.line([(bx, by), (hx, hy + 60)], col, 150); c.line([(bx, by), (hx, hy + 60)], shade(col, 0.82), 40)
        c.rect(hx - 70, hy + 20, hx + 70, hy + 90, shade(col, 0.75), 30)   # cuff
        c.circ(hx, hy, 72, INK); c.circ(hx + sg * 60, hy - 40, 26, INK); c.circ(hx - sg * 10, hy - 70, 24, INK); c.circ(hx - sg * 50, hy - 60, 22, INK)
        if hold and sg > 0: hold(c, hx, hy - 120)
def run_pose(r, T, speed=1.0):
    p = T * 9 * speed; r.lean = 0.35; r.bob = 18 * abs(math.sin(p))
    r.footR = (60 * math.sin(p), 40 * max(0, math.sin(p))); r.footL = (-60 * math.sin(p), 40 * max(0, -math.sin(p))); r.kneeR = 0.4; r.kneeL = 0.4
    r.handR = (60 * -math.sin(p) + 30, 160); r.handL = (60 * math.sin(p) - 30, 160); r.mouth = "open"
def fall_pose(r, T):
    r.tilt = 0.4 * math.sin(T * 3); r.handR = (140, -160 + 30 * math.sin(T * 8)); r.handL = (-140, -150 + 30 * math.sin(T * 8 + 1))
    r.footR = (50, 80 + 20 * math.sin(T * 6)); r.footL = (-50, 40); r.kneeR = 0.5; r.kneeL = -0.4; r.mouth = "open"; r.mouth_k = 1.5; r.brow = 1.0
def jump_pose(r, T, t0, h=260):
    q = clamp((T - t0) / 0.6); r.bob = h * math.sin(math.pi * q); r.handR = (120, -170); r.handL = (-120, -170); r.footR = (40, 40); r.footL = (-40, 20); r.mouth = "grin"
def cower_pose(r, T):
    r.squash = 0.86; r.handR = (40, -120); r.handL = (-40, -120); r.handshapeR = "open"; r.handshapeL = "open"; r.mouth = "open"; r.brow = 1.0; r.look = (0, -1)
    r.bob = -4 * abs(math.sin(T * 30))
def flash(o, k, col=(235, 240, 255)):
    if k <= 0: return o
    return Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), col), clamp(k) * 0.85).convert("RGBA")
def lightning_k(T, every=3.1, off=0.0):
    q = (T + off) % every; return 1.0 if q < 0.06 else (0.5 if 0.12 < q < 0.16 else 0.0)
def bolt(c, x, y0, y1, seed, w_=14):
    rr = np.random.default_rng(seed); pts = [(x, y0)]; y = y0
    while y < y1: y += rr.uniform(60, 140); pts.append((pts[-1][0] + rr.uniform(-90, 90), min(y, y1)))
    c.line(pts, (255, 255, 230), w_); c.line(pts, (255, 255, 255), w_ * 0.4)
def speedlines(o, T, n=36, col=(255, 255, 255), cx=540, cy=960):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(int(T * 12))
    for i in range(n):
        a = rr.uniform(0, 2 * math.pi); r0 = rr.uniform(380, 700); r1 = r0 + rr.uniform(200, 600)
        d.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1)], fill=col + (140,), width=int(rr.uniform(3, 9)))
    o.alpha_composite(lay); return o
def splash(c, x, y, k, col=(190, 220, 255), n=16, size=1.0):
    for i in range(n):
        a = math.pi + (i + 0.5) / n * math.pi; v = (240 + 120 * ((i * 37) % 7) / 7) * size
        px = x + math.cos(a) * v * k; py = y + math.sin(a) * v * k + 600 * k * k * size
        c.circ(px, py, (16 - 8 * k) * size, col + (int(255 * (1 - k * 0.6)),))
def debris(c, T, cx, cy, n=14, seed=1, spread=700, cols=((150, 120, 90), (120, 120, 130), (200, 180, 140))):
    rr = np.random.default_rng(seed)
    for i in range(n):
        a = rr.uniform(-math.pi, 0); v = rr.uniform(0.4, 1.0) * spread; q = (T * rr.uniform(0.6, 1.1) + rr.uniform()) % 1
        px = cx + math.cos(a) * v * q; py = cy + math.sin(a) * v * q + 900 * q * q; s_ = rr.uniform(14, 40)
        c.poly([(px - s_, py), (px, py - s_ * 0.7), (px + s_, py + s_ * 0.3), (px - s_ * 0.2, py + s_)], cols[i % len(cols)])
def fg_layer(o, draw_fn, blur=10):
    """out-of-focus foreground object for depth (raindrops on a lens, a branch, a window frame)"""
    c = Cv(); draw_fn(c); lay = c.out().filter(ImageFilter.GaussianBlur(blur)); o.alpha_composite(lay); return o
def lens_drops(o, T, n=14, seed=3):
    """drops on the 'lens', kept to the edges so they never sit on a face"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(seed)
    for i in range(n):
        x, y0, r_ = rr.choice([rr.uniform(0, 220), rr.uniform(860, W)]), rr.uniform(0, H), rr.uniform(14, 40); y = (y0 + T * rr.uniform(10, 60)) % H
        d.ellipse([x - r_, y - r_ * 1.2, x + r_, y + r_ * 1.2], fill=(220, 235, 255, 60), outline=(255, 255, 255, 120), width=3)
    o.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5))); return o

if __name__ == "__main__":   # demo sheet of the new shot types
    import iron3 as I
    def bg(): return I.vgrad((90, 110, 140), (40, 50, 70))
    outs = []
    # 1 close-up shocked face, dutch angle, lightning
    im = bg(); im.alpha_composite(closeup(1.0, mouth="open", brow=1.0, look=(0.2, -0.4), mouth_k=1.6)); c = Cv(); bolt(c, 860, 0, 700, 4); im.alpha_composite(c.out())
    o = cam(im, 1.0, 2.0, "dutch"); o = flash(o, 0.25); lens_drops(o, 1.0); kinetic(o, "THE WATER'S COMING IN", 0.6, 230, 60, red=("WATER'S",)); outs.append(o)
    # 2 POV hands at a window, rain outside
    im = I.vgrad((60, 70, 90), (30, 34, 46)); c = Cv(); c.rect(140, 300, 940, 1300, (230, 230, 226), 20); c.rect(170, 330, 910, 1270, (120, 150, 190)); c.rect(530, 330, 550, 1270, (230, 230, 226)); im.alpha_composite(c.out())
    c = Cv(); pov_hands(c, 1.0, spread=1.1); im.alpha_composite(c.out()); o = cam(im, 1.0, 2.0, "push", (540, 800)); lens_drops(o, 1.0); kinetic(o, "YOU WAKE UP TO RAIN", 0.6, 230, 62, red=("RAIN",)); outs.append(o)
    # 3 running from a wave, action + debris + speed lines
    im = I.vgrad((150, 160, 180), (90, 100, 120)); c = Cv(); c.rect(0, 1600, W, H, (90, 90, 96))
    c.poly([(0, 1700), (0, 900)] + [(x, 900 + 60 * math.sin(x / 90)) for x in range(0, 700, 30)] + [(700, 1700)], (60, 110, 160)); splash(c, 650, 1000, 0.5, size=1.4)
    r = Rig(x=760, fy=1800, s=1.3, face=1, look=(-1, 0), brow=1.0); run_pose(r, 1.3); r.draw(c); debris(c, 1.3, 600, 1500, seed=2); im.alpha_composite(c.out())
    o = cam(im, 1.0, 2.0, "pan_r", (540, 1300)); speedlines(o, 1.0, 20); kinetic(o, "RUN!", 0.6, 230, 100, red=("RUN!",)); outs.append(o)
    # 4 overhead/top-down street flooding + zoom-through
    im = I.vgrad((90, 96, 100), (80, 86, 90)); c = Cv()
    for i in range(6): c.rect(60 + (i % 2) * 560, 200 + (i // 2) * 560, 460 + (i % 2) * 560, 660 + (i // 2) * 560, [(180, 90, 70), (90, 100, 130), (170, 150, 110)][i % 3], 10)
    c.rect(470, 0, 610, H, (60, 110, 160, 220)); r = Rig(x=540, fy=1150, s=0.5, face=1); r.draw(c); im.alpha_composite(c.out())
    o = cam(im, 0.0, 2.0, "push", (540, 1000)); o = zoom_through(o, 1.85, 2.0, pt_out=(540, 1000)); kinetic(o, "FROM ABOVE", 0.6, 230, 76, red=("ABOVE",)); outs.append(o)
    sheet = Image.new("RGB", (4 * 360, 640))
    for i, o in enumerate(outs): sheet.paste(finish(o, 0).resize((360, 640)), (i * 360, 0))
    sheet.save("/tmp/shots_demo.png"); print("ok")
