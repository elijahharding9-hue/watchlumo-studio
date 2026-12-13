"""Hook 3D shots. B: you drop down and wiggle backwards under the bed (camera swings low). D: close-up under the bed, whispering, slow push-in."""
import sys, math
SHOTS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["B", "D"]
sys.argv = ["x", "--", "none"]
exec(open("/home/claude/p2/look.py").read())
import os
FPS = 24; sc.render.resolution_percentage = 100; sc.cycles.samples = int(os.environ.get("SAMP", 10))
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def L3(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))
R = math.radians
FS, FF = FACES["scared"], FACES["flat"]
def set_face(m): PY["face"].data.materials[0] = m
def place_phone(lift=0.0):
    bpy.context.view_layer.update(); hx, hy, hz = PY["neck"].matrix_world.translation
    PH.location = (hx + 0.32, hy + 0.16, hz - 0.06 + lift); PHL.location = (hx + 0.3, hy - 0.1, hz + 0.1 + lift)
def pose_B(t):
    """t in seconds from shot start (0..1.8). Stand facing +x -> drop forward -> prone -> slide backwards (-x) under the bed."""
    x0 = 2.55; y0 = BY - 0.15
    if t < 0.25:      # flinch / glance back
        u = t / 0.25; YOU.location = (x0, y0, 0.62); YOU.rotation_euler = (0, 0, R(90)); PY["neck"].rotation_euler = (0, 0, R(-25 * u))
        for nm, s in (("L", 1), ("R", -1)): PY["arm" + nm].rotation_euler = (R(-20 * u), R(s * 10), 0)
        for nm in ("L", "R"): PY["leg" + nm].rotation_euler = (0, 0, 0)
    elif t < 0.7:     # quick drop: knees first, arms reach out to catch the floor, then belly down
        u = ease((t - 0.25) / 0.45); k = math.sin(min(1, u * 1.6) * math.pi / 2)
        YOU.location = (x0 + 0.18 * u, y0, lerp(0.62, 0.14, u ** 0.7)); YOU.rotation_euler = (R(90 * u ** 1.4), 0, R(90))
        PY["neck"].rotation_euler = (R(-45 * u), 0, R(-25 * (1 - u)))
        for nm in ("L", "R"): PY["arm" + nm].rotation_euler = (R(lerp(-20, -95, k) if u < 0.8 else lerp(-95, -60, (u - 0.8) / 0.2)), 0, 0)
        for nm in ("L", "R"): PY["leg" + nm].rotation_euler = (R(-90 * u ** 1.4 * (1 - u) * 1.3), 0, 0)
    else:             # army-crawl backwards under the bed: 4 pushes, alternating arms and legs, body rocks
        tt = t - 0.7; steps = 4; dur = 1.1; ph = min(steps, tt / dur * steps); i = int(ph); f = ph - i
        prog = (i + ease(min(1, f * 1.6))) / steps if ph < steps else 1.0; side = 1 if i % 2 == 0 else -1; push = math.sin(min(1, f) * math.pi) if ph < steps else 0
        YOU.location = (lerp(x0 + 0.18, BX - 0.45, prog), y0, 0.14 + 0.025 * push); YOU.rotation_euler = (R(90), R(7 * side * push), R(90))
        PY["neck"].rotation_euler = (R(-45 - 5 * push), 0, R(4 * side * push))
        PY["armL"].rotation_euler = (R(-60 - 50 * push * (side > 0) - 15 * (side < 0) * push), 0, R(-10)); PY["armR"].rotation_euler = (R(-60 - 50 * push * (side < 0) - 15 * (side > 0) * push), 0, R(10))
        PY["legL"].rotation_euler = (R(25 * push * (side > 0)), 0, 0); PY["legR"].rotation_euler = (R(25 * push * (side < 0)), 0, 0)
        if ph >= steps:
            for nm in ("L", "R"): PY["arm" + nm].rotation_euler = (R(-150), 0, 0)
    set_face(FS); place_phone(0.0 if t > 0.7 else -5)
def cam_set(loc, rot, lens):
    sc.camera.location = loc; sc.camera.rotation_euler = tuple(R(a) for a in rot); sc.camera.data.lens = lens
bpy.ops.object.camera_add(); sc.camera = bpy.context.object
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
os.makedirs(f"{D}/fB", exist_ok=True); os.makedirs(f"{D}/fD", exist_ok=True)
FR = os.environ.get("FRAMES")   # e.g. "0,20,40" for test stills
if "B" in SHOTS:
    N = int(1.8 * FPS)
    for f in range(N):
        if FR and str(f) not in FR.split(","): continue
        if os.path.exists(f"{D}/fB/{f:04d}.png"): continue
        t = f / FPS; pose_B(t); u = ease(t / 1.8)
        cl = L3((3.9, 0.45, 1.3), (3.1, 0.9, 0.3), u); tx = YOU.location[0] + 0.3; ty = BY - 0.15
        yaw = math.degrees(math.atan2(-(tx - cl[0]), ty - cl[1])); cam_set(cl, (lerp(72, 87, u), 0, yaw), lerp(18, 22, u))
        sc.render.filepath = f"{D}/fB/{f:04d}.png"; bpy.ops.render.render(write_still=True)
if "D" in SHOTS:
    pose_B(3.0); YOU.location = (BX - 0.45, BY - 0.15, 0.14); YOU.rotation_euler = (R(90), 0, R(90)); PY["neck"].rotation_euler = (R(-50), 0, 0)
    for nm in ("L", "R"): PY["arm" + nm].rotation_euler = (R(-150), 0, 0)
    place_phone()
    for k, m in (("scared", FS), ("flat", FF)):
        set_face(m); cam_set((BX + 1.4, BY - 0.38, 0.11), (88, 0, 82), 26); sc.render.filepath = f"{D}/d_{k}.png"; bpy.ops.render.render(write_still=True)
    N = 0
    for f in range(N):
        if FR and str(f) not in FR.split(","): continue
        t = f / FPS; u = ease(t / 3.2)
        set_face(FS if (t < 1.4 or int(t * 7) % 2 == 0) else FF)   # mouth moves on the whisper
        PHL.data.energy = 14 * (0.92 + 0.08 * math.sin(t * 23))
        cam_set(L3((BX + 1.55, BY - 0.42, 0.11), (BX + 0.95, BY - 0.25, 0.1), u), (88, 0, 82), lerp(24, 30, u))
        sc.render.filepath = f"{D}/fD/{f:04d}.png"; bpy.ops.render.render(write_still=True)
