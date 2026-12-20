"""Nine designed thumbnails (big subject, 2-4 words)."""
import sys; sys.path.insert(0, "/home/claude/kit")
import quicksand as Q, reactions as R_, whale as WH_, crabs as CR, dogtalk as DG, santa as SA, mind as MI, moonleave as MO, offswitch as OF
from xmas import *
def T(c, a, ya, sa, b, yb, sb, ca="#ffffff", cb="#ffd23f"): outline_text(c, a, 540, ya, sa, ca, 38); outline_text(c, b, 540, yb, sb, cb, 42)
def vig(c, a=.45): g = cairo.RadialGradient(540, 1050, 560, 540, 1050, 1250); g.add_color_stop_rgba(0, 0, 0, .05, 0); g.add_color_stop_rgba(1, 0, 0, .05, a); c.set_source(g); c.paint()
def big(c, x, fy, sc, exp, pose, st=ME, lt=.45): actor(c, "kid", st, x, fy, sc, [(0, dict(exp=exp, pose=pose))], lt, 1)
def quick(c): Q.jungle(c, 1180); Q.pit(c, 540, 1600, 620, 300); Q.insand(c, .5, "shocked", dict(L=(150, 168, False), R=(150, 168, False)), y=1600, depth=372, sc=1.75, w=230); vig(c); T(c, "YOU CAN'T", 420, 178, "SINK", 640, 290)
def react_(c): R_.park(c); big(c, 350, 2330, 2.0, "tired", P0); R_.trail(c, lambda a, b: R_.ball(c, a, b, 175, -.4), 1250, 1080, 850, 1180, 5, .3); R_.ball(c, 850, 1180, 175, -.5); vig(c); T(c, "10x FASTER", 430, 182, "REACTIONS", 630, 178, "#ffd23f", "#ffffff")
def whale_(c): WH_.sea(c, 1560, 1); WH_.whale(c, 420, 1370, 1.45, 1.05, 0, 1, inner=lambda q: actor(q, "kid", ME, 130, 290, .56, [(0, dict(exp="scared", pose=UP))], .45, 1)); waves(c, 1790, 3, "#2f7db8", 16, 380, -50); vig(c); T(c, "IT CAN'T", 330, 178, "SWALLOW YOU", 520, 128, "#ffd23f", "#ffffff")
def crabs_(c): CR.jungle2(c, 1, 1150); crowd(c, 1, 1180, 1500, 60, 2, .3, .7); crab(c, 540, 1500, 2.9, .2, wave=.6); crowd(c, 2, 1800, 2000, 16, 5, 1.0, 1.3); vig(c); T(c, "100 MILLION", 400, 164, "CRABS", 610, 278, "#ffd23f", "#ffffff")
def dog_(c): DG.lounge(c, 1); c.save(); c.translate(330, 1960); c.scale(2.75, 2.75); dog_f(c); c.restore(); bubble(c, 560, 930, "I've always known.", 1, 92, (1.2, 1)); vig(c, .35); T(c, "YOUR DOG KNOWS", 410, 106, "89 WORDS", 600, 182)
def dog_f(c): DG.dog(c, DG.D, (0, 0), "happy")
def santa_(c): SA.nsky(c, 1); SA.streak(c, -60, 420, 1230, 16, 3, .9); sleigh(c, 350, 1400, 1.2, .4, "shocked", -.08, 1); roofs(c, 1, 900, 1800); vig(c); T(c, "900 HOUSES", 400, 160, "A SECOND", 600, 200, "#ffd23f", "#ffffff")
def mind_t(c): cosy(c, 1, False); A_(c, "mom", MI.GRAN, 235, 2150, 1.5, .45, "angry", HIP, 5); big(c, 790, 2110, 1.45, "scared", dict(L=(35, -83, True), R=(35, -83, True))); MI.sweater(c, 790, 1720, 1.35); MI.mind_(c, "a duck?!", 770, 930, 1, 0, 100, "#d8232f", dx=20); vig(c, .4); T(c, "GRANDMA", 400, 190, "SAW THAT", 610, 186)
def moon_(c): MO.hill(c, 1, 1640); MO.mface(c, 600, 1130, 330, .3, "smug"); big_n(c); vig(c); T(c, "THE MOON IS", 350, 152, "LEAVING", 560, 224)
def big_n(c): njake(c, 230, 1870, .95, .45, "sad", mul=(.95, .88, .86), L=(20, 10, False), R=(140, 160, False))
def sleep_(c): OF.room_(c, True, False); lit(c, lambda q: OF.coat_(q, 900, 1580, 1.0), (.22, .14, .14)); OF.inbed(c, .5, "scared", x=470, y=1620, s=1.75); vig(c, .6); T(c, "CAN'T", 360, 220, "MOVE", 590, 270)
import neversleep as NSL
def never(c):
    NSL.rm(c, 1, 4, "bored", pic=False); g = cairo.RadialGradient(540, 1250, 60, 540, 1250, 620); g.add_color_stop_rgba(0, 1, .85, .6, .38); g.add_color_stop_rgba(1, 1, .85, .6, 0); c.set_source(g); c.paint(); sc = 2.05; x, fy = 540, 2400; big(c, x, fy, sc, "shocked", P0); x0, hy = x + 4 * math.sin(1.45 * .9) + 4 * sc, fy - 572 * sc; [NSL.bags(c, x0 - 8 * sc, fy + (13 + j * 7) * sc, sc, 1 - .45 * j) for j in (0, 1)]
    c.set_source_rgba(.85, .1, .15, .8); c.set_line_width(5); c.set_line_cap(1)
    vig(c, .6); T(c, "11 DAYS", 400, 220, "NO SLEEP", 620, 200)
L = (("0_Never_Slept", never), ("1_Quicksand", quick), ("2_Reactions", react_), ("3_Whale", whale_), ("4_Dog", dog_), ("5_Santa", santa_), ("6_Crabs", crabs_), ("7_Read_Your_Mind", mind_t), ("8_Moon_Leaving", moon_), ("9_Sleep_Paralysis", sleep_)); t = []
for n, f in L:
    if len(sys.argv) > 1 and n[0] not in sys.argv[1]: continue
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1); f(c); s.flush(); im = np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, :3].copy(); cv2.imwrite(f"/home/claude/thumbs/{n}.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 93]); t.append(cv2.resize(im, (324, 576), interpolation=cv2.INTER_AREA))
while len(t) % 5: t.append(np.zeros_like(t[0]))
cv2.imwrite("/home/claude/thumbs/sheet.png", np.vstack([np.hstack(t[i:i + 5]) for i in range(0, len(t), 5)]))
