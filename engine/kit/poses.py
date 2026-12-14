"""Arm poses for the adult bodies (same angle convention as the kid: degrees from straight down, + = out/up)."""
import math
from styles import hexc, dark

def pose_arm(A, sh, side, a1, a2, L1, L2, col, sk, lw, outfit, prop=None, hand=None):
    r1, r2 = math.radians(a1), math.radians(a2)
    el = (sh[0] + side * L1 * math.sin(r1), sh[1] + L1 * math.cos(r1))
    hd = (el[0] + side * L2 * math.sin(r2), el[1] + L2 * math.cos(r2))
    if outfit in ("tee", "dress"):
        A.limb([sh, el, hd], lw * 0.9, sk if side < 0 else dark(sk, 0.95))
        A.limb([sh, (sh[0] + (el[0] - sh[0]) * 0.55, sh[1] + (el[1] - sh[1]) * 0.55)], lw + 8, col)
    else:
        A.limb([sh, el, hd], lw, col)
    if prop == "phone_text":
        px = hd[0] - side * 22
        A.poly([(px - 30, hd[1] - 26), (px + 30, hd[1] - 26), (px + 30, hd[1] + 26), (px - 30, hd[1] + 26)], hexc("#22232b"))
    if prop == "watch":
        A.poly([(hd[0] - side * 30 - 10, hd[1] - 8), (hd[0] - side * 30 + 10, hd[1] - 8), (hd[0] - side * 30 + 10, hd[1] + 18), (hd[0] - side * 30 - 10, hd[1] + 18)], hexc("#5a5f6a"))
    A.ell(hd[0], hd[1] + 6, lw * 0.6, lw * 0.7, hand or sk)
    return hd
