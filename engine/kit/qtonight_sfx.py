"""Sound design for qtonight.py -> /tmp/qtonight_fx.wav. Grown-up night foley, no music, no cartoon noises."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
WIND = "peri winter wind"
# frame 1: the hill, the storm, a fireball; 'next week' struck out
ev(0.0, WIND, .06, 0, 3.9); ev(0.0, "peri space hum", .03, 0, 3.9); ev(0.02, "woosh 22", .12); ev(0.3, "rock 5 low", .1)
ev(0.6, "clicky button 1", .05); ev(0.82, "paper rough handling 1", .05); ev(1.5, "woosh 23", .06)
for i, t in enumerate((2.5, 2.75, 3.0, 3.2, 3.4, 3.6, 3.8)): ev(t, "swoosh 1", .035 + .01 * (i % 2))
ev(2.6, "ding 1", .04)
# the big one across the sky, down to town
ev(3.95, "woosh 11", .14); ev(4.6, "woosh 12", .1); ev(5.6, "woosh 13", .1); ev(5.9, "rock 1 low", .06)
# telescope, red X
ev(6.1, "ambience - woods near suburbs", .04, 0, 2.6); ev(6.2, "metal sliding 1", .04); ev(6.74, "punch soft thud 1", .14); ev(6.9, "el ooh", .03)
# the walk out of town, the blanket
for i in range(4): ev(7.55 + i * .3, "footstep dirt %d" % (1 + i % 5), .07)
ev(8.65, "woosh 14", .1); ev(8.75, WIND, .05, 0, 1.0); ev(8.8, "clothes ruffle 1", .1); ev(9.15, "clothing movement 2", .07)
for i in range(2): ev(8.95 + i * .3, "footstep grass %d" % (1 + i), .07)
# watch, lying back, compass, eyes
ev(9.5, "clothing movement 1", .06); ev(9.95, "beep 2", .05)
ev(10.42, "woosh 15", .08); ev(10.55, "body fall 1", .08); ev(10.6, "clothes ruffle 2", .06); ev(10.42, WIND, .04, 0, 3.3)
ev(11.2, "metal spinning 1", .03); ev(11.95, "ding 2", .05)
ev(12.4, "measuring tape extend 1", .05); ev(13.6, "ding 1", .04)
# POV: nothing... then one streaks over your head
ev(13.74, "peri space hum", .04, 0, 4.0); ev(13.74, WIND, .03, 0, 1.4)
ev(15.1, "woosh 16", .14); ev(15.35, "rock 5 low", .08); ev(16.34, "el ooh", .05); ev(16.4, "woosh 17", .06)
ev(17.48, "woosh 18", .1); ev(17.55, "clothes ruffle 1", .05)
ev(18.2, "woosh 19", .06); ev(18.5, "el snicker", .04)
# wishes
for i, t in enumerate((19.45, 19.85, 20.15, 20.42, 20.62, 20.8, 20.95, 21.08, 21.19, 21.29, 21.37, 21.44)):
    ev(t, "swoosh 1", .04); ev(t + .22, "ding 1", .03 + .004 * i)
ev(21.5, "woosh 20", .07); ev(21.6, "paper handled 2", .05); ev(22.3, "el laugh", .03)
# up into space, the speck, the grain of sand
ev(22.92, "woosh 21", .14); ev(23.0, "peri space hum", .06, 0, 5.6); ev(24.95, "ding 2", .05); ev(26.5, "woosh 24", .06); ev(26.6, "ding 1", .05)
# hitting our air, burning up
ev(28.37, "woosh 25", .14); ev(28.6, "venus wind", .06, 0, 3.4); ev(29.0, "tube expanding 2", .04); ev(29.35, "ding 2", .04)
ev(30.6, "gas leak", .05, 0, 1.4); ev(31.38, "woosh 22", .14); ev(31.9, "rock 1 low", .18); ev(31.92, "rock 5 low", .12)
# dawn on the hill
ev(32.1, WIND, .05, 0, 1.9); ev(32.3, "distand bird", .05, 0, 1.6); ev(32.4, "clothing movement 1", .06); ev(32.8, "ding 1", .04)
# into the bedroom, miss tonight, the calendar
ev(33.95, "woosh 11", .12); ev(34.45, "woosh 13", .1); ev(34.52, "ventilation hum", .025, 0, 4.7); ev(34.6, "sheets rustling", .05, 0, 1.2)
for i in range(8): ev(35.55 + i * .11, "paper handled %d" % (1 + i % 3), .05)
ev(36.45, "ding 2", .05)
# you walk in, yank the duvet, point outside
ev(37.0, "woosh 14", .07)
for i in range(3): ev(37.15 + i * .22, "footstep dirt %d" % (1 + i), .06)
ev(37.95, "sheets rustling", .1, 0, .6); ev(37.98, "throw", .08); ev(38.05, "el ooh", .04)
ev(38.85, "woosh 12", .1); ev(39.1, WIND, .05, 0, .45)
if __name__ == "__main__":
    hyb.mix_sfx(E, 39.55, "/tmp/qtonight_fx.wav"); print("fx ok", len(E))
