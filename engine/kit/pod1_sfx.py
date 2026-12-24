"""Sound for pod1.py -> /tmp/pod1_fx.wav: hum of the city, pod hiss + pressure release, footsteps, whooshes on the camera moves. No music."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
import pod1
def ev(t, name, g, a=0.0, d=None):
    tn = pod1.new_of(t); dn = (pod1.new_of(t + d) - tn) if d else None; E.append((tn, (name, a, dn), g))
ev(0.0, "peri space hum", .045, 0, 1.3); ev(0.25, "woosh 12", .05); ev(0.05, "ding 2", .04)
ev(1.27, "woosh 11", .07); ev(1.3, "ventilation hum", .03, 0, 6.7); ev(1.5, "beep 3", .05); ev(3.0, "beep 1", .04); ev(4.3, "beep 2", .04)
ev(5.2, "woosh 13", .07); ev(5.3, "distand bird", .03, 0, 1.6)
ev(6.86, "woosh 14", .07); ev(6.9, "ambience - woods near suburbs", .04, 0, 1.05)
ev(7.9, "woosh 15", .08); ev(7.95, "ventilation hum", .035, 0, 23.9); ev(8.1, "beep 1", .05)
ev(8.3, "gas leak", .16, 0, 2.2); ev(8.3, "air duster 1", .09); ev(8.35, "metal sliding 1", .09); ev(8.32, "punch soft thud 2", .06)
ev(9.9, "clothes ruffle 1", .04); ev(10.4, "clothing movement 1", .04)
for i, t in enumerate((11.4, 11.75, 12.1)): ev(t, "footstep dirt %d" % (1 + i), .06)
ev(13.55, "woosh 16", .11); ev(15.35, "woosh 17", .1); ev(16.2, "rock 5 low", .05)
for a, b in ((17.7, 18.9), (20.35, 21.55), (22.45, 23.75)):
    t = a + .1; k = 0
    while t < b: ev(t, "footstep dirt %d" % (1 + k % 5), .05); t += .42; k += 1
ev(19.0, "clothes ruffle 2", .05)
ev(21.5, "woosh 18", .08); ev(22.42, "woosh 19", .08)
ev(23.72, "woosh 20", .06); ev(24.7, "clothing movement 2", .04)
ev(26.5, "woosh 21", .06); ev(28.42, "woosh 22", .07); ev(28.6, "measuring tape extend 1", .05)
for k in range(6): ev(28.7 + k * .27, "beep 3", .025)
ev(30.33, "punch soft thud 1", .12); ev(30.36, "ding 2", .06)
ev(31.82, "woosh 23", .1); ev(31.9, "peri space hum", .045, 0, 1.7); ev(33.0, "ding 2", .04)
if __name__ == "__main__":
    hyb.mix_sfx(E, 44.0, "/tmp/pod1_fx.wav"); print("fx ok", len(E))
