"""Sound design for trees2.py (one forest clearing at night) -> /tmp/trees2_fx.wav. No music."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
WIND = "peri winter wind"; WOODS = "ambience - woods near suburbs"
ev(0.0, WIND, .05, 0, 56.6); ev(0.0, WOODS, .035, 0, 56.6)
ev(0.0, "ding 2", .05); ev(0.02, "punch soft thud 1", .06)                                  # the star that just landed as seven trees
for t0 in (-.3, .15, .6, 1.05, 1.5, 1.95, 2.4, 2.85, 3.3):
    if t0 >= 0: ev(t0, "swoosh 1", .02)
ev(3.75, "woosh 11", .07); ev(3.9, "ding 1", .05)
for i in range(7): ev(4.12 + i * .06, "ding 2", .02 + .004 * i)
ev(5.45, "woosh 12", .08); ev(6.1, "clicky button 1", .04); ev(7.68, "clicky button 1", .04); ev(9.3, "clicky button 1", .05)
ev(9.72, "woosh 13", .06); ev(9.8, "paper handled 1", .05); ev(10.25, "punch soft thud 1", .1); ev(10.3, "metal sliding 1", .05)
ev(10.85, "woosh 14", .08); ev(12.7, "woosh 15", .08)
for i in range(11): ev(13.2 + i * .13, "ding 1", .022)
ev(15.05, "woosh 16", .08); ev(15.7, "measuring tape extend 1", .04); ev(17.7, "ding 2", .05)
ev(18.4, "woosh 21", .08); ev(18.5, "peri space hum", .05, 0, 5.0); ev(19.15, "ding 1", .04); ev(22.8, "ding 2", .05)
ev(23.5, "woosh 17", .08); ev(25.3, "clicky button 1", .04); ev(25.4, "metal sliding 1", .04)
ev(27.85, "woosh 18", .07)
for T in (28.4, 28.75, 29.1): ev(T, "clicky button 1", .05)
ev(29.15, "woosh 19", .07)
for i in range(6): ev(29.4 + i * .3, "paper rough handling 1", .035)
ev(30.4, "woosh 20", .07); ev(32.26, "rock 1 low", .13); ev(32.3, "metal sliding 1", .07); ev(32.35, "ding 2", .06)
ev(33.15, "woosh 22", .07); ev(33.35, "paper handled 2", .05); ev(33.6, "punch soft thud 1", .08); ev(34.3, "ding 1", .06)
ev(35.55, "woosh 23", .08)
for i in range(16): ev(35.8 + i * .08, "clicky button 1", .02)
ev(36.7, "ding 2", .04)
for T in (39.3, 40.25, 41.2): ev(T, "clicky button 1", .045)
ev(38.75, "woosh 24", .06); ev(40.4, "el laugh", .022)
ev(42.45, "woosh 25", .07); ev(42.6, "gas leak", .07, 0, 1.1); ev(43.55, "metal sliding 1", .06); ev(44.45, "rock 5 low", .16); ev(44.5, "rock 1 low", .13)
ev(44.7, "woosh 11", .08); ev(45.0, "peri space hum", .04, 0, 1.8); ev(45.9, "ding 2", .04)
ev(46.75, "woosh 12", .08); ev(47.9, "rock 5 low", .13); ev(48.2, "rock 1 low", .12)
ev(49.15, "woosh 13", .07)
for i in range(10): ev(50.4 + i * .18, "swoosh 1", .015)
ev(51.45, "ding 1", .04)
ev(52.45, "woosh 14", .07); ev(52.6, "peri space hum", .04, 0, 1.4); ev(53.95, "woosh 15", .06)
for i in range(6): ev(54.0 + i * .07, "swoosh 1", .015)
for i in range(8): ev(54.8 + i * .07, "clicky button 1", .02)
ev(55.6, "swoosh 1", .04); ev(55.98, "punch soft thud 1", .05); ev(56.0, "ding 2", .04)
if __name__ == "__main__":
    hyb.mix_sfx(E, 56.6, "/tmp/trees2_fx.wav"); print("fx ok", len(E))
