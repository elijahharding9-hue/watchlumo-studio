"""Sound design for thoughts.py -> /tmp/thoughts_fx.wav. Grown-up: real foley, room tones, soft whooshes and dings.
No cartoon noises (no slide whistles, rubber wobbles, novelty horns). mixdown.py sits it ~14 dB under the voice."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
# frame 1: the circle, everyone hears you
ev(0.0, "glass ding 2", .12); ev(0.0, "peri space hum", .05, 0, 3.3); ev(0.3, "el ooh", .07); ev(0.0, "ambience - car sedan idling", .03, 0, 3.3)
# crane up to the map
ev(3.25, "woosh 11", .12); ev(3.6, "peri waves", .04, 0, 5.0)
for i in range(10): ev(5.55 + i * .1, "footstep dirt %d" % (1 + i % 5), .05)
ev(6.3, "ding 1", .07)
# the switch that won't turn off, the timer starts
ev(8.95, "switch press 1", .12); ev(9.25, "switch press 1", .1); ev(9.45, "switch press 1", .1); ev(9.6, "clicky button 2", .08)
ev(9.96, "beep 3", .1)
for k in range(1, 2): ev(10.6 + k, "clicky button 1", .05)
# bedroom
ev(11.3, "woosh 12", .12); ev(11.6, "distand bird", .05, 0, 5.3); ev(11.9, "sheets rustling", .06, 0, 1.5); ev(15.0, "glass ding 2", .07)
# mom, through the wall
ev(16.85, "woosh 13", .07); ev(17.0, "walking foley", .05, 0, .8); ev(19.55, "sheets rustling", .08, 0, 1.0); ev(20.6, "peri space hum", .05, 0, 2.6)
# hall: lies, all caught, out the door
ev(23.05, "woosh 14", .1); ev(26.62, "punch soft thud 1", .16); ev(27.55, "wood hit 1", .06); ev(27.6, "walking foley", .08, 0, .9)
# bus stop, the name
ev(28.3, "woosh 15", .12); ev(28.5, "ambience - car sedan idling", .035, 0, 7.3); ev(29.3, "clothing movement 1", .06)
for t in (33.05, 33.68, 34.36): ev(t, "mouse click 1", .08)
# class: burger, pie chart, the teacher turns
ev(35.7, "woosh 16", .12); ev(35.9, "ambience - air conditioner", .03, 0, 9.0); ev(37.6, "ding 1", .07); ev(39.6, "measuring tape extend 1", .06)
ev(42.25, "chair squeak 1", .06); ev(43.2, "el snicker", .06)
# shop: PIN, the queue
ev(44.8, "woosh 17", .12); ev(45.2, "small object placed on table 1", .06)
for t in (46.85, 47.25, 47.65, 48.05): ev(t, "beep 1", .1)
ev(48.72, "punch soft thud 2", .14); ev(48.8, "el ooh", .1)
# park: the secret
ev(50.6, "woosh 18", .12); ev(50.85, "ambience - woods near suburbs", .05, 0, 5.2); ev(51.4, "ding 2", .06); ev(55.04, "rock 1 low", .12)
# lab 1987: the bell
ev(55.9, "woosh 19", .12); ev(56.1, "ventilation hum", .04, 0, 5.4); ev(56.6, "paper handled 1", .05)
for t in (58.15, 58.85, 59.5, 60.15, 60.8): ev(t, "glass ding 2", .14)
# park: everyone knows
ev(61.35, "woosh 20", .12); ev(61.59, "punch soft thud 1", .14); ev(61.7, "el ooh", .12); ev(61.6, "ambience - woods near suburbs", .04, 0, 2.0)
# evening street: everyone the same
ev(63.5, "woosh 21", .14); ev(63.8, "ambience - car sedan idling", .03, 0, 10.0); ev(64.2, "peri waves", .04, 0, 7.0)
for i in range(4): ev(69.0 + i * .2, "ding 1", .05)
ev(73.0, "el ooh", .07)
if __name__ == "__main__":
    hyb.mix_sfx(E, 74.6, "/tmp/thoughts_fx.wav"); print("fx ok", len(E))
