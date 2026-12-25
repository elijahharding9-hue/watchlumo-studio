"""Sound design for trees.py -> /tmp/trees_fx.wav. Grown-up foley, no music."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
WIND = "peri winter wind"
# frame 1 / 7x
ev(0.0, WIND, .06, 0, 6.5); ev(0.0, "ambience - woods near suburbs", .04, 0, 6.5); ev(0.05, "woosh 22", .08)
ev(0.0, "ding 2", .05); ev(0.02, "punch soft thud 1", .05)                                 # the star that just landed as 7 trees
for t0 in (0.3, 0.75, 1.2, 1.65, 2.1, 2.55, 3.0): ev(t0, "swoosh 1", .025); ev(t0 + .38, "clicky button 1", .03); ev(t0 + .4, "ding 1", .018)
ev(62.98, "swoosh 1", .04); ev(63.33, "punch soft thud 1", .045)                           # loop: the hook star falls again
ev(3.85, "ding 1", .05); ev(5.05, "clicky button 1", .04)
for i in range(7): ev(5.05 + i * .15, "ding 2", .025 + .004 * i)
# up to the globe, people pins, tree dots
ev(6.5, "woosh 11", .12); ev(7.0, "peri space hum", .05, 0, 3.6)
for i in range(8): ev(8.45 + i * .2, "clicky button 1", .03)
ev(9.3, "swoosh 1", .05); ev(10.4, "woosh 12", .1)
# the guess, the padlock
ev(10.5, WIND, .04, 0, 4.0); ev(10.55, "paper handled 1", .05); ev(11.35, "clicky button 1", .05); ev(11.95, "punch soft thud 1", .1); ev(12.0, "metal sliding 1", .05)
# phone, the city, counting stars
ev(14.5, "woosh 13", .1); ev(14.55, "ambience - woods near suburbs", .05, 0, 5.0); ev(15.0, "clothes ruffle 1", .06)
for i in range(11): ev(17.3 + i * .14, "ding 1", .025)
ev(19.45, "woosh 14", .1); ev(19.7, "measuring tape extend 1", .04); ev(21.85, "ding 2", .05)
# the galaxy, back to Earth
ev(22.85, "woosh 21", .14); ev(22.9, "peri space hum", .07, 0, 4.2); ev(23.3, "ding 1", .04); ev(24.85, "ding 2", .05)
ev(25.85, "woosh 15", .1)
# the lab: tie, satellite, counting by hand, three trillion
ev(27.1, "ventilation hum", .03, 0, 4.3); ev(27.15, "woosh 16", .08); ev(28.6, "metal sliding 1", .04); ev(30.0, "ding 1", .04)
ev(30.6, "woosh 17", .1)
for T in (31.0, 31.45, 31.9): ev(T, "clicky button 1", .06)
ev(32.5, "woosh 18", .08); ev(32.5, "ambience - woods near suburbs", .05, 0, 1.9)
for i in range(5): ev(32.75 + i * .28, "paper rough handling 1", .04)
ev(34.4, "woosh 19", .08); ev(34.4, "ventilation hum", .03, 0, 2.4); ev(35.65, "rock 1 low", .14); ev(35.7, "metal sliding 1", .07); ev(36.1, "ding 2", .06); ev(36.2, "el ooh", .04)
# your 300 trees
ev(36.85, "woosh 20", .1); ev(36.9, WIND, .05, 0, 8.5)
for i in range(14): ev(37.0 + i * .09, "clicky button 1", .025)
ev(37.8, "ding 1", .05)
ev(39.3, "woosh 21", .08); ev(39.9, "punch soft thud 1", .1); ev(40.0, "el snicker", .03)
# friend / ex / teacher
ev(40.95, "woosh 22", .08); ev(42.05, "clicky button 1", .04); ev(43.05, "clicky button 1", .04); ev(43.3, "el laugh", .025); ev(44.0, "clicky button 1", .04)
# you own a forest; never seen it; someone's chopping it
ev(45.3, "woosh 23", .08); ev(45.45, "paper handled 2", .05); ev(46.95, "woosh 24", .1)
ev(48.2, "woosh 12", .08); ev(48.3, "gas leak", .06, 0, .9); ev(48.95, "metal sliding 1", .06); ev(49.35, "rock 5 low", .14); ev(49.4, "rock 1 low", .1)
# fifteen billion a year
ev(49.9, "woosh 13", .1); ev(50.0, "peri space hum", .05, 0, 3.2); ev(51.4, "ding 2", .04)
# two of yours, every year
ev(53.1, "woosh 14", .08); ev(53.1, WIND, .05, 0, 2.8)
for T in (53.55, 53.75, 54.95, 55.15): ev(T + .3, "rock 5 low", .07)
ev(54.5, "paper handled 1", .05)
# farmland, almost half
ev(55.9, "woosh 25", .1); ev(56.0, "ambience - woods near suburbs", .04, 0, 3.4); ev(57.65, "ding 1", .04)
# night; the trees are; loop
ev(59.4, "woosh 15", .08); ev(59.4, WIND, .05, 0, 4.2); ev(59.45, "peri space hum", .03, 0, 4.1); ev(60.9, "swoosh 1", .04); ev(61.6, "woosh 16", .08)
if __name__ == "__main__":
    hyb.mix_sfx(E, 63.6, "/tmp/trees_fx.wav"); print("fx ok", len(E))
