"""Sound design for quads.py -> /tmp/quads_fx.wav. Grown-up night foley: wind on the hill, soft meteor swishes, a real rumble
for the fireballs, room tone indoors. No cartoon noises. mixdown.py sits it under the voice."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
WIND = "peri winter wind"
# frame 1: the hill, shooting stars, a fireball
ev(0.0, WIND, .06, 0, 3.9); ev(0.0, "peri space hum", .03, 0, 3.9); ev(0.02, "ding 2", .06); ev(0.1, "paper handled 2", .05)
ev(0.9, "woosh 11", .1); ev(0.98, "woosh 22", .12); ev(1.25, "rock 5 low", .11); ev(1.6, "woosh 23", .06); ev(2.1, "woosh 13", .07); ev(3.1, "swoosh 1", .04)
# to town, into the window, the sleeper
ev(3.85, "woosh 11", .12); ev(4.5, "woosh 12", .08); ev(4.95, "woosh 13", .1)
ev(5.0, "ventilation hum", .025, 0, 8.4); ev(5.3, "sheets rustling", .06, 0, 1.4)
ev(6.45, "clicky button 1", .06)                                        # the bedside clock
ev(7.35, "woosh 14", .07)
for i in range(5): ev(7.75 + i * .28, "ding 1", .035)                   # five days light up
ev(9.7, "woosh 15", .07); ev(10.3, "ding 2", .05)
ev(12.0, "measuring tape extend 1", .07); ev(12.45, "ding 2", .06)       # the six-hour slice sweeps
# out the window into the storm
ev(13.35, "woosh 16", .12); ev(13.47, WIND, .06, 0, 3.3)
for i, t in enumerate((13.7, 14.0, 14.3, 14.6, 14.9, 15.2, 15.5)): ev(t, "swoosh 1", .035 + .01 * (i % 2))
ev(13.9, "ding 1", .05); ev(15.95, "punch soft thud 2", .05)
# space: Earth into the dust, the rock
ev(16.7, "woosh 17", .13); ev(16.9, "peri space hum", .05, 0, 6.1); ev(17.8, "air duster 1", .03); ev(19.8, "woosh 18", .08)
ev(22.0, "ding 2", .05)
# observatory 1922
ev(22.95, "woosh 19", .12); ev(23.1, "ventilation hum", .025, 0, 6.8); ev(23.4, "paper handled 1", .07); ev(24.6, "book handled 1", .05)
ev(27.95, "paper rough handling 1", .08); ev(28.7, "punch soft thud 1", .14)
# hill: moon, then dark, the fireball
ev(29.85, "woosh 20", .12); ev(29.95, WIND, .06, 0, 6.3); ev(32.25, "woosh 24", .06)
for t in (32.6, 33.3, 34.0, 34.6): ev(t, "swoosh 1", .04)
ev(35.25, "woosh 22", .13); ev(35.45, "rock 1 low", .14); ev(35.5, "el ooh", .05)
# northern half
ev(36.25, "woosh 21", .12); ev(36.4, "peri space hum", .05, 0, 2.0); ev(36.75, "ding 2", .05)
# out of town, past the streetlights
ev(38.4, "woosh 25", .12); ev(38.5, "ambience - car sedan idling", .025, 0, 1.4)
for i in range(4): ev(38.55 + i * .33, "footstep dirt %d" % (1 + i % 5), .07)
# the hill again: north-east, before dawn
ev(39.8, "woosh 11", .08); ev(39.85, WIND, .06, 0, 4.4)
for i in range(3): ev(40.0 + i * .3, "footstep grass %d" % (1 + i % 3), .07)
ev(40.05, "ding 2", .05); ev(41.5, "distand bird", .04, 0, 2.6)
for t in (42.0, 42.8, 43.5): ev(t, "swoosh 1", .04)
# the phone
ev(44.25, "clothes ruffle 1", .08); ev(44.8, "clothing movement 1", .07); ev(45.6, "clothes ruffle 2", .06); ev(45.78, "clicky button 2", .08)
ev(46.4, "beep 3", .04); ev(47.75, "clicky button 1", .06); ev(48.2, "clothing movement 2", .05); ev(48.42, "switch press 1", .09); ev(48.5, "beep 1", .05)
# back to frame 1
ev(48.85, "woosh 12", .1); ev(49.0, WIND, .05, 0, 1.0); ev(49.4, "paper handled 2", .04)
if __name__ == "__main__":
    hyb.mix_sfx(E, 50.0, "/tmp/quads_fx.wav"); print("fx ok", len(E))
