"""Shadow story sets, warm golden-hour low-poly (Motion Detected v2 look, warm). One script, several plates:
town, kitchen, kitchen_stove, lake_day, road, dock_sunset, dock_end."""
import bpy, math, os, random, sys
HERE = "/home/claude/v3d/sh"; os.makedirs(HERE, exist_ok=True); R = random.Random(9)
ONLY = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, col, rough=0.8, em=0.0, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if em: b.inputs["Emission Color"].default_value = col + (1,); b.inputs["Emission Strength"].default_value = em
    return m
C = {"grass": (0.18, 0.32, 0.1), "road": (0.16, 0.15, 0.15), "pave": (0.55, 0.5, 0.45), "wallA": (0.85, 0.72, 0.55), "wallB": (0.6, 0.75, 0.85), "wallC": (0.9, 0.85, 0.75),
     "roof": (0.35, 0.15, 0.1), "door": (0.3, 0.15, 0.08), "win": (0.55, 0.75, 0.9), "white": (0.9, 0.88, 0.85), "leaf": (0.15, 0.35, 0.08), "leaf2": (0.25, 0.45, 0.1), "bark": (0.3, 0.18, 0.1),
     "wood": (0.45, 0.28, 0.14), "wood2": (0.6, 0.4, 0.2), "tile": (0.8, 0.78, 0.72), "counter": (0.25, 0.3, 0.32), "cab": (0.4, 0.55, 0.5), "steel": (0.7, 0.7, 0.72), "fridge": (0.85, 0.86, 0.88),
     "water": (0.1, 0.3, 0.45), "mount": (0.35, 0.4, 0.5), "rug": (0.7, 0.3, 0.2), "plant": (0.2, 0.5, 0.2), "pot": (0.6, 0.3, 0.15), "chair": (0.5, 0.3, 0.15), "kwall": (0.95, 0.85, 0.65)}
M = {k: mat(k, v) for k, v in C.items()}; M["water"] = mat("waterg", C["water"], 0.05); M["steel"] = mat("steelm", C["steel"], 0.3, 0, 0.8); M["win"] = mat("wing", C["win"], 0.05)
def box(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); return o
def cyl(loc, r, h, m, v=12, rot=(0, 0, 0)): bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.data.materials.append(m); return o
def blob(loc, r, m, sc_=(1, 1, 1)): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r, location=loc); o = bpy.context.object; o.scale = sc_; o.data.materials.append(m); return o
def tree(x, y, s=1.0, pine=False):
    cyl((x, y, 1.0 * s), 0.16 * s, 2.0 * s, M["bark"])
    if pine:
        for k, (r, z) in enumerate(((1.4, 2.2), (1.1, 3.1), (0.75, 3.9))): bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=r * s, depth=1.4 * s, location=(x, y, z * s)); bpy.context.object.data.materials.append(M["leaf"])
    else:
        for k, (r, z) in enumerate(((1.5, 2.6), (1.2, 3.4), (0.9, 4.1))): blob((x + 0.25 * k - 0.25, y, z * s), r * s, M["leaf" if k % 2 else "leaf2"])
# ---------------- town street (x along street)
box((0, 0, -0.05), (90, 7, 0.1), M["road"]); box((0, 4.6, 0.05), (90, 2.2, 0.1), M["pave"]); box((0, -4.6, 0.05), (90, 2.2, 0.1), M["pave"]); box((0, 20, 0), (90, 28, 0.08), M["grass"]); box((0, -20, 0), (90, 28, 0.08), M["grass"])
for i, x in enumerate(range(-30, 31, 10)):
    for side in (1, -1):
        y = side * 11; wall = (M["wallA"], M["wallB"], M["wallC"])[(i + (side > 0)) % 3]
        box((x, y, 2.5), (7, 6, 5), wall); bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=5.2, depth=2.4, location=(x, y, 6.2), rotation=(0, 0, math.pi / 4)); o = bpy.context.object; o.scale = (1.0, 0.9, 1); o.data.materials.append(M["roof"])
        fy = y - side * 3.02
        box((x, fy, 1.1), (1.0, 0.06, 2.2), M["door"])
        for wx in (-2.2, 2.2):
            for wz in (1.5, 3.7): box((x + wx, fy, wz), (1.2, 0.06, 1.2), M["win"]); box((x + wx, fy - side * 0.02, wz), (1.35, 0.04, 1.35), M["white"])
        tree(x + 4.5, side * 7.5, 1.0); blob((x - 2.5, side * 7.8, 0.4), 0.6, M["leaf2"], (1.4, 1, 0.8))
for x in range(-40, 41, 4): box((x, 6.0, 0.45), (0.08, 0.08, 0.9), M["white"]); box((x, -6.0, 0.45), (0.08, 0.08, 0.9), M["white"])
box((0, 6.0, 0.8), (90, 0.05, 0.08), M["white"]); box((0, -6.0, 0.8), (90, 0.05, 0.08), M["white"])
# ---------------- kitchen at x=200 (sunbeam through the window on the left wall)
KX = 200
box((KX, 0, -0.05), (10, 10, 0.1), M["tile"]); box((KX, 5, 1.7), (10, 0.2, 3.4), M["kwall"]); box((KX + 5, 0, 1.7), (0.2, 10, 3.4), M["kwall"]); box((KX, 0, 3.4), (10, 10, 0.1), M["white"])
for z0, z1 in ((0, 1.1), (2.6, 3.4)): box((KX - 5, 0, (z0 + z1) / 2), (0.2, 10, z1 - z0), M["kwall"])
for y0, y1 in ((-5, -1.2), (1.2, 5)): box((KX - 5, (y0 + y1) / 2, 1.85), (0.2, y1 - y0, 1.5), M["kwall"])   # window hole y -1.2..1.2, z 1.1..2.6
box((KX - 5.05, 0, 1.85), (0.06, 2.5, 0.08), M["white"]); box((KX - 5.05, 0, 1.85), (0.06, 0.08, 1.5), M["white"])
box((KX, 4.6, 0.45), (6, 0.7, 0.9), M["cab"]); box((KX, 4.6, 0.93), (6.1, 0.8, 0.06), M["counter"]); box((KX, 4.75, 2.6), (6, 0.45, 0.9), M["cab"])
box((KX + 1.0, 4.6, 0.97), (0.8, 0.6, 0.04), M["steel"]); cyl((KX + 1.0, 4.5, 1.02), 0.22, 0.05, M["steel"], 16)   # stove + pan
box((KX + 3.8, 4.3, 1.0), (1.0, 0.8, 2.0), M["fridge"]); box((KX - 1.6, 4.55, 1.1), (0.25, 0.25, 0.35), M["pot"]); blob((KX - 1.6, 4.55, 1.4), 0.25, M["plant"])
box((KX + 0.5, 0.5, 0.75), (1.8, 1.1, 0.06), M["wood2"]); [box((KX + 0.5 + dx, 0.5 + dy, 0.37), (0.07, 0.07, 0.74), M["wood"]) for dx in (-0.8, 0.8) for dy in (-0.45, 0.45)]
for dx in (-0.6, 0.9):
    box((KX + 0.5 + dx, -0.3, 0.45), (0.45, 0.45, 0.06), M["chair"]); box((KX + 0.5 + dx, -0.5, 0.75), (0.45, 0.06, 0.6), M["chair"])
cyl((KX + 0.2, 0.4, 0.84), 0.06, 0.12, M["white"]); box((KX, 0, 0.0), (3, 2, 0.01), M["rug"])
box((KX + 4.9, 1.0, 2.3), (0.04, 0.5, 0.5), M["white"]); cyl((KX + 4.85, -1.5, 2.3), 0.25, 0.04, M["white"], 16, (0, math.pi / 2, 0))   # picture + clock
# ---------------- lake at x=400: water, dock out to the west (sunset), pines, mountains; road along the shore
LX = 400
box((LX, -20, -0.15), (120, 60, 0.1), M["water"]); box((LX, 25, 0), (120, 40, 0.3), M["grass"])
for k in range(28): box((LX - 0.2 - k * 0.0, 4.5 - k * 0.55, 0.32), (2.0, 0.5, 0.08), M["wood"] if k % 2 else M["wood2"])
for k in range(8): cyl((LX - 1.0, 4.0 - k * 2.0, 0.0), 0.1, 0.8, M["bark"]); cyl((LX + 0.6, 4.0 - k * 2.0, 0.0), 0.1, 0.8, M["bark"])
for k in range(40):
    x = LX + R.uniform(-55, 55); y = R.uniform(8, 40)
    tree(x, y, R.uniform(1.2, 2.0), True)
for k in range(10): blob((LX - 60 + k * 13, -70, 0), R.uniform(10, 16), M["mount"], (1.4, 0.6, 0.8))
box((LX, 9, 0.16), (120, 4, 0.02), M["road"])
# ---------------- lighting / world
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]
gr = nt.nodes.new("ShaderNodeTexGradient"); tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, math.pi / 2, 0)
cr = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0]); nt.links.new(gr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0])
bpy.ops.object.light_add(type="SUN"); SUN = bpy.context.object; SUN.data.angle = math.radians(1.5)
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 20)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0.0
def light_mode(mode):
    e = cr.color_ramp.elements
    if mode == "golden": SUN.rotation_euler = (math.radians(70), 0, math.radians(-60)); SUN.data.energy = 3.2; SUN.data.color = (1.0, 0.78, 0.5); e[0].color = (1.0, 0.72, 0.45, 1); e[1].position = 0.6; e[1].color = (0.35, 0.55, 0.85, 1); bg.inputs[1].default_value = 0.9
    if mode == "morning": SUN.rotation_euler = (math.radians(62), 0, math.radians(-95)); SUN.data.energy = 4.5; SUN.data.color = (1.0, 0.85, 0.6); e[0].color = (1.0, 0.85, 0.6, 1); e[1].color = (0.5, 0.7, 0.95, 1); bg.inputs[1].default_value = 0.8
    if mode == "day": SUN.rotation_euler = (math.radians(45), 0, math.radians(-30)); SUN.data.energy = 3.5; SUN.data.color = (1.0, 0.95, 0.85); e[0].color = (0.75, 0.88, 1.0, 1); e[1].color = (0.35, 0.6, 0.95, 1); bg.inputs[1].default_value = 1.0
    if mode == "sunset": SUN.rotation_euler = (math.radians(84), 0, math.radians(180)); SUN.data.energy = 3.0; SUN.data.color = (1.0, 0.55, 0.25); e[0].color = (1.0, 0.55, 0.2, 1); e[1].position = 0.5; e[1].color = (0.45, 0.25, 0.45, 1); bg.inputs[1].default_value = 1.2
SUNDISC = blob((LX - 0.5, -110, 6), 7, mat("sundisc", (1.0, 0.75, 0.35), 0.5, 12))
def shot(name, mode, loc, rot, lens, res=(1080, 1920)):
    if ONLY and name not in ONLY: return
    light_mode(mode); SUNDISC.hide_render = mode != "sunset"
    bpy.ops.object.camera_add(location=loc, rotation=tuple(math.radians(a) for a in rot)); cam = bpy.context.object; cam.data.lens = lens; sc.camera = cam
    r.resolution_x, r.resolution_y = res; r.resolution_percentage = int(os.environ.get("PCT", 100)); r.filepath = f"{HERE}/{name}.png"; bpy.ops.render.render(write_still=True)
shot("town", "golden", (-6, -4.4, 1.6), (86, 0, -58), 26)
shot("kitchen", "morning", (KX + 3.6, -4.2, 1.6), (84, 0, 32), 20)
shot("kitchen_stove", "morning", (KX - 0.6, -0.8, 1.5), (84, 0, -14), 24)
shot("lake_day", "day", (LX + 6, 7.5, 1.7), (84, 0, 125), 22)
shot("road", "golden", (LX + 2, 2.5, 1.2), (88, 0, 0), 24)
shot("dock_sunset", "sunset", (LX - 0.2, 7.5, 1.6), (86, 0, 180), 24)
shot("dock_low", "sunset", (LX - 0.2, -2.0, 0.75), (80, 0, 180), 22)
