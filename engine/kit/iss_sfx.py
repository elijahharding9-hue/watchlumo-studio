"""Sound design for the space station Short (issjump.py). No music. python3 iss_sfx.py -> /tmp/iss_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "peri space hum", .1, 0, 22.6); ev(0.02, "woosh 14", .14); ev(0.08, "metal clang 1", .1)
ev(1.8, "woosh 12", .12); ev(2.6, "woosh 13", .1)
for i in range(4): ev(3.3 + .1 * i, "clicky button %d" % (1 + i % 3), .08)
for i in range(3): ev(5.0 + .7 * i, "tube expanding 2", .12)
ev(7.52, "woosh 22", .22); ev(7.7, "swoosh 1", .14)
for i in range(5): ev(9.2 + .11 * i, "clicky button %d" % (1 + i % 3), .08)
ev(11.45, "woosh 23", .2); ev(12.4, "ding 1", .1)
for i in range(5): ev(13.95 + .09 * i, "clicky button %d" % (1 + i % 3), .07)
for i in range(16): ev(16.98 + i * .37 / 15, "balloon bounce %d" % (1 + i % 3), .05)
ev(18.55, "woosh 16", .18); ev(19.0, "metal sliding 1", .1); ev(19.95, "woosh 15", .1)
ev(21.15, "woosh 12", .14); ev(21.6, "peri winter wind", .07, 0, 1.2)
ev(22.4, "woosh 21", .18); ev(22.95, "ding 2", .12); ev(6.55, "woosh 19", .14); ev(9.2, "woosh 17", .12); ev(10.3, "woosh 18", .12); ev(15.36, "woosh 15", .14); ev(16.95, "woosh 16", .14); ev(22.9, "peri space hum", .08, 0, 3.4); ev(24.4, "clothes ruffle 1", .16)
ev(25.75, "woosh 24", .2); ev(26.3, "swoosh 1", .14); ev(26.35, "ambience - woods near suburbs", .06, 0, 1.3); ev(27.6, "clicky button 2", .1)
ev(28.45, "woosh 13", .18); ev(28.75, "peri space hum", .1, 0, 8.2); ev(29.9, "orange hit soft 10", .2)
ev(29.93, "metal clang 1", .16); ev(29.96, "woosh 14", .16)
ev(31.1, "woosh 23", .18)
for i in range(5): ev(31.65 + .13 * i, "clicky button %d" % (1 + i % 3), .07)
ev(32.3, "woosh 16", .16); ev(33.3, "metal sliding 2", .1)
ev(34.0, "woosh 12", .12); ev(34.95, "metal clang 1", .12); ev(35.55, "woosh 14", .12); ev(36.38, "woosh 13", .14)
if __name__ == "__main__":
    import os
    if os.environ.get("WARP"):
        import isswarp; anc, endn = isswarp.build("/home/claude/issjump/words.json", os.environ["WARP"], 37.0)
        E[:] = [(isswarp.inv(anc, t), x, g) for t, x, g in E]; hyb.mix_sfx(E, endn, "/tmp/iss_fx_liam.wav"); print("fx ok (warped)", len(E), endn)
    else:
        hyb.mix_sfx(E, 37.0, "/tmp/iss_fx.wav"); print("fx ok", len(E))
