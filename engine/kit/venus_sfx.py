"""Sound design for venus.py -> /tmp/venus_fx.wav. Grown-up foley: dawn wind and a bird, cockpit hum and beeps, space hum,
Venus wind, a sizzle, a can crunch, a dive, a duvet yank. No music, no cartoon noises. mixdown.py sits it under the voice."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
WIND, HUM, ROOM = "peri winter wind", "peri space hum", "ventilation hum"
# frame 1: dawn at your window, tilt up to the 'star', it's not a star
ev(0.0, WIND, .05, 0, 4.9); ev(0.05, "ding 2", .05); ev(.6, "distand bird", .03)
ev(2.4, "woosh 11", .08); ev(3.1, "swoosh 1", .04); ev(4.22, "punch soft thud 2", .12); ev(4.6, "woosh 16", .12)
# space: a whole planet
ev(4.95, HUM, .05, 0, 2.2); ev(5.3, "ding 2", .06); ev(7.0, "woosh 12", .1)
# bedroom: the curtain
ev(7.18, ROOM, .02, 0, 1.6); ev(7.25, "clothes ruffle 1", .08); ev(8.6, "woosh 13", .1)
# night sky: 10x brighter
ev(8.83, WIND, .035, 0, 4.9); ev(9.28, "ding 1", .05); ev(9.6, "measuring tape extend 1", .06)
# the airliner, into the cockpit
ev(11.6, "woosh 14", .08); ev(11.75, "ambience - air conditioner", .05, 0, 2.0); ev(13.5, "woosh 15", .1)
ev(13.75, ROOM, .04, 0, 2.65); ev(13.75, "cold storage fan", .02, 0, 2.65)
ev(14.55, "clothes ruffle 2", .08); ev(14.6, "chair squeak 1", .05); ev(15.05, "beep 1", .05); ev(15.5, "beep 2", .04)
# windscreen: another plane?
ev(16.4, "woosh 17", .08); ev(16.4, "ambience - air conditioner", .04, 0, 1.5); ev(16.62, "beep 3", .06); ev(16.95, "beep 3", .06); ev(17.6, "woosh 18", .1)
# the globe turns ominous
ev(17.9, HUM, .06, 0, 3.0); ev(19.97, "rock 1 low", .14); ev(19.99, "punch soft thud 1", .1)
# dawn sky: Sunday, 47 degrees, the moon slides in
ev(20.7, "woosh 19", .1); ev(20.9, WIND, .05, 0, 5.5); ev(21.5, "distand bird", .03); ev(21.05, "ding 2", .05)
ev(22.55, "measuring tape extend 1", .05); ev(22.95, "ding 1", .05); ev(24.8, "woosh 24", .06); ev(25.35, "ding 2", .05)
# the night before: set the alarm; it rings
ev(26.3, "woosh 20", .1); ev(26.45, ROOM, .02, 0, 1.75); ev(26.88, "switch press 1", .08); ev(27.5, "phone ring", .07, 0, .6); ev(27.6, "ding 1", .04); ev(28.0, "woosh 21", .1)
# garden: out the door, look south-east
ev(28.2, WIND, .05, 0, 9.35)
for i, t in enumerate((28.35, 28.62, 28.89)): ev(t, "footstep grass %d" % (1 + i), .07)
ev(29.25, "ding 1", .05)
# fist at arm's length
ev(30.0, "clothing movement 1", .07); ev(31.7, "ding 2", .05); ev(33.2, "swoosh 1", .05); ev(33.22, "ding 1", .04)
ev(34.42, "woosh 22", .06); ev(34.6, "clothing movement 2", .05); ev(36.3, "woosh 11", .06); ev(37.3, "woosh 16", .12)
# lineup: the hottest planet
ev(37.55, HUM, .05, 0, 2.1); ev(37.8, "measuring tape extend 1", .07); ev(38.35, "ding 2", .06)
# Venus surface: lead melts, acid drips, a can crushes
ev(39.5, "woosh 13", .1); ev(39.65, "venus wind", .07, 0, 4.8); ev(39.9, "ding 1", .04); ev(40.2, "gas leak", .03, 0, 1.0); ev(40.35, "squishy and wet 1", .06)
ev(41.3, "woosh 25", .05); ev(41.95, "ding 2", .05)
for t in (41.5, 42.0, 42.4): ev(t, "wet sounds 1", .035)
ev(42.9, "woosh 12", .05); ev(43.42, "metal hit floor small 1", .1); ev(43.43, "bag of tortilla chips 1", .1)
# the dive
ev(44.2, "woosh 14", .1); ev(44.45, "water moving through 1", .1); ev(44.55, "bubbles 1", .08); ev(45.3, "bubbles 3", .06)
ev(44.6, "water moving through 10", .05); ev(46.0, ROOM, .03, 0, 1.2); ev(46.62, "ding 1", .05)
# the shine: sunlight bouncing off acid, all the way to you
ev(47.0, "woosh 15", .1); ev(47.2, HUM, .05, 0, 4.25); ev(47.7, "ding 2", .05); ev(48.6, "glass ding 2", .07)
ev(49.75, "swoosh 1", .07); ev(50.05, "ding 1", .04); ev(50.1, "woosh 23", .08); ev(51.2, "woosh 16", .1)
# garden: days pass, the moon drifts off
ev(51.45, WIND, .04, 0, 3.65)
for t in (52.55, 53.0, 53.45, 53.9): ev(t, "clicky button 1", .04)
ev(54.45, "ding 2", .05)
# your mate's room
ev(54.85, "woosh 17", .1); ev(55.1, ROOM, .02, 0, 2.2); ev(55.75, "sheets rustling", .12, 0, 1.0); ev(55.76, "clothes ruffle 1", .1); ev(55.78, "punch soft thud 1", .06)
ev(56.3, "body get up 1", .08); ev(57.0, "woosh 18", .1); ev(57.3, "woosh 11", .08)
if __name__ == "__main__":
    hyb.mix_sfx(E, 57.6, "/tmp/venus_fx.wav"); print(len(E), "events")
