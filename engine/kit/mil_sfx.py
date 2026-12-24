"""Sound design for mil.py -> /tmp/mil_fx.wav. Grown-up foley: soft whooshes on the camera flights, real water, wind,
room tone indoors, a quiet hiss for the pod. No music. mixdown.py sits it under the voice."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
# frame 1: the plaza, the pod still venting
ev(0.0, "gas leak", .035, 0, 3.0); ev(0.0, "peri space hum", .025, 0, 4.0); ev(0.0, "walking foley", .03, 0, 3.0); ev(0.05, "ding 2", .05)
# crane up, the counter rewinds
ev(2.92, "woosh 11", .12); ev(3.05, "metal spinning 10", .05, 0, 2.2); ev(3.6, "woosh 12", .06)
# a million years ago
ev(3.97, "woosh 16", .12); ev(4.0, "venus wind", .045, 0, 7.6); ev(4.6, "distand bird", .03, 0, 3.0); ev(5.38, "ding 1", .05); ev(6.1, "ding 2", .05)
for i, t in enumerate((6.9, 7.4)): ev(t, "clothing movement %d" % (1 + i), .05)
ev(8.45, "measuring tape extend 1", .06); ev(8.5, "woosh 14", .06); ev(9.6, "ding 2", .05)
# the future again
ev(11.57, "woosh 13", .12); ev(11.6, "walking foley", .05, 0, 2.3); ev(11.6, "peri space hum", .02, 0, 4.4)
ev(13.88, "woosh 15", .07); ev(14.05, "punch soft thud 2", .07); ev(14.1, "ding 1", .04)
# today's street, the 1880s, the bus stop
ev(16.05, "woosh 17", .12); ev(16.2, "ambience - car sedan idling", .025, 0, 2.8); ev(16.3, "walking foley", .05, 0, 2.7); ev(17.35, "ding 2", .05)
ev(19.0, "woosh 18", .11); ev(19.35, "paper handled 1", .06); ev(19.4, "ding 1", .04)
ev(20.45, "punch soft thud 1", .1); ev(20.5, "ding 2", .05); ev(21.25, "clothes ruffle 1", .04)
ev(22.0, "beep 3", .04); ev(22.05, "woosh 23", .05); ev(22.6, "beep 1", .03)
ev(24.25, "woosh 19", .1); ev(24.4, "ding 2", .05); ev(24.6, "punch soft thud 2", .06)
# the sea village, the dive
ev(26.35, "woosh 20", .12); ev(26.4, "peri waves", .06, 0, 3.0); ev(26.7, "distand bird", .03, 0, 2.4); ev(26.7, "ding 1", .04)
ev(27.95, "clothing movement 1", .06); ev(28.05, "throw", .05); ev(28.85, "water sounds 12", .12); ev(29.0, "bubbles 2", .07)
ev(29.2, "water moving through 1", .06, 0, 6.1)
for t in (30.0, 31.2, 32.6, 33.9, 34.8): ev(t, "bubbles %d" % (1 + int(t) % 4), .045)
ev(29.75, "ding 1", .04); ev(31.5, "beep 2", .04); ev(32.1, "punch soft thud 2", .07); ev(32.2, "ding 2", .05); ev(33.8, "ding 1", .04)
# up into space, on to Mars
ev(35.35, "water sounds 15", .07); ev(35.4, "woosh 21", .13); ev(35.65, "ding 2", .05); ev(36.0, "peri space hum", .05, 0, 2.6)
ev(37.4, "woosh 22", .1); ev(37.55, "ding 1", .04); ev(38.2, "woosh 24", .09)
# the ship's cabin
ev(38.58, "woosh 25", .11); ev(38.6, "ventilation hum", .035, 0, 6.85); ev(38.8, "beep 3", .04); ev(39.0, "ding 1", .04)
for k in range(6): ev(40.9 + k * .72, "clicky button 1", .045)
ev(41.4, "clothes ruffle 2", .04); ev(43.6, "clothing movement 2", .04); ev(42.6, "beep 1", .03)
# space by Mars: gravity
ev(45.42, "woosh 13", .11); ev(45.45, "peri space hum", .05, 0, 2.7); ev(45.85, "measuring tape extend 1", .06); ev(46.6, "ding 2", .05)
# the lab
ev(48.1, "woosh 14", .1); ev(48.12, "cold storage fan", .03, 0, 1.0); ev(48.3, "mouse click 1", .05); ev(48.55, "beep 1", .04)
# the Mars dome
ev(49.1, "woosh 15", .11); ev(49.13, "venus wind", .03, 0, 9.4); ev(49.2, "ventilation hum", .02, 0, 9.3); ev(49.3, "walking foley", .035, 0, 2.5)
ev(50.0, "ding 1", .04); ev(50.4, "punch soft thud 2", .05)
ev(52.5, "air duster 1", .04); ev(52.6, "ding 2", .04)
for t in (52.9, 53.4, 53.9, 54.4): ev(t, "glass clink 1", .025)
ev(54.9, "woosh 16", .08)
for i in range(5): ev(55.0 + i * .25, "ding 1", .03)
ev(56.8, "ding 2", .05)
# back to the pod: you wake up
ev(58.53, "woosh 17", .11); ev(58.6, "peri space hum", .025, 0, 4.0); ev(58.65, "gas leak", .09, 0, 1.6); ev(58.7, "metal sliding 1", .07)
ev(59.4, "body get up 1", .05); ev(59.75, "footstep grass 1", .04); ev(60.0, "footstep grass 2", .04)
ev(61.45, "punch soft thud 1", .09); ev(61.5, "el snicker", .04); ev(62.05, "ding 2", .04)
if __name__ == "__main__":
    hyb.mix_sfx(E, 62.6, "/tmp/mil_fx.wav"); print("fx ok", len(E))
