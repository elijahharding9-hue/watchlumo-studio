"""Night suburb + house interior, flat low-poly look (Nightmare POV style). Renders several plates in one go:
street (establishing), cam_front_on / cam_front_off (doorbell CCTV), cam_back (back gate CCTV), bedroom, cam_stairs (living-room CCTV up the stairs)."""
import bpy, math, os, random, sys
HERE = "/home/claude/v3d/nm"; os.makedirs(HERE, exist_ok=True); R = random.Random(3)
ONLY = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, col, rough=0.8, em=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough
    if em: b.inputs["Emission Color"].default_value = col + (1,); b.inputs["Emission Strength"].default_value = em
    return m
M = {k: mat(k, *v) for k, v in {"road": ((0.05, 0.055, 0.07),), "pave": ((0.16, 0.17, 0.2),), "grass": ((0.03, 0.07, 0.05),), "wall": ((0.32, 0.3, 0.33),), "wall2": ((0.22, 0.25, 0.32),),
     "roof": ((0.07, 0.07, 0.09),), "door": ((0.18, 0.06, 0.05),), "win": ((1.0, 0.72, 0.35), 0.5, 2.5), "dark": ((0.02, 0.025, 0.04),), "trim": ((0.7, 0.7, 0.72),),
     "lamp": ((1.0, 0.8, 0.5), 0.5, 15), "glamp": ((0.5, 1.0, 0.6), 0.5, 12), "metal": ((0.12, 0.12, 0.14), 0.4), "car": ((0.75, 0.75, 0.72), 0.4), "glass": ((0.05, 0.07, 0.1), 0.1),
     "fence": ((0.2, 0.15, 0.1),), "iwall": ((0.42, 0.45, 0.55),), "floor": ((0.25, 0.16, 0.1),), "bed": ((0.2, 0.3, 0.55),), "sheet": ((0.75, 0.78, 0.85),), "rug": ((0.4, 0.12, 0.12),),
     "moon": ((0.6, 0.75, 1.0), 0.5, 3), "wood": ((0.3, 0.18, 0.1),), "sofa": ((0.15, 0.25, 0.22),), "screen": ((0.3, 0.5, 1.0), 0.5, 2)}.items()}
def box(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); return o
def cyl(loc, r, h, m, v=10): bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc); o = bpy.context.object; o.data.materials.append(m); return o
def light(kind, loc, e, col, size=0.3, rot=(0, 0, 0)):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot); L = bpy.context.object; L.data.energy = e; L.data.color = col
    if kind in ("POINT", "SPOT"): L.data.shadow_soft_size = size
    return L
# ---------------- exterior: street runs along x; our house faces the street (-y)
box((0, 0, -0.05), (80, 8, 0.1), M["road"]); box((0, 5, 0.05), (80, 2, 0.1), M["pave"]); box((0, -5, 0.05), (80, 2, 0.1), M["pave"]); box((0, 18, 0), (80, 24, 0.08), M["grass"]); box((0, -18, 0), (80, 24, 0.08), M["grass"])
def house(x, y, w, d, h, wall, lit, face=1):
    box((x, y, h / 2), (w, d, h), wall)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=max(w, d) * 0.75, depth=2.2, location=(x, y, h + 1.1), rotation=(0, 0, math.pi / 4)); o = bpy.context.object; o.scale = (w / max(w, d) * 1.05, d / max(w, d) * 1.05, 1); o.data.materials.append(M["roof"])
    fy = y - face * d / 2 - face * 0.03
    for k, (wx, wz) in enumerate(((-w * 0.3, 1.4), (w * 0.3, 1.4), (-w * 0.3, 4.0), (w * 0.3, 4.0))):
        if wz > h - 0.5: continue
        box((x + wx, fy, wz), (1.2, 0.05, 1.3), M["win"] if lit[k % len(lit)] else M["dark"])
    return fy
fy = house(0, 11, 9, 7, 6.4, M["wall"], (False, True, False, False))
box((0.4, fy - 0.02, 1.15), (1.1, 0.06, 2.3), M["door"]); box((0.4, fy - 0.7, 0.12), (2.4, 1.4, 0.24), M["pave"])   # door + porch step
PORCH_LAMP = box((1.3, fy - 0.08, 2.4), (0.22, 0.16, 0.32), M["lamp"]); PL = light("POINT", (1.3, fy - 0.5, 2.3), 140, (1.0, 0.75, 0.45))
box((-0.6, fy - 0.08, 1.6), (0.14, 0.06, 0.22), M["metal"])   # doorbell camera
for x, y, w, h, wall, lit in ((-13, 11, 8, 6, M["wall2"], (True, False, False, True)), (13, 11, 8, 6.4, M["wall2"], (False, False, True, False)), (-12, -11, 9, 6, M["wall"], (False, True, False, False)), (12, -11, 8, 6, M["wall2"], (True, False, False, False))):
    house(x, y, w, 7, h, wall, lit, 1 if y > 0 else -1)
# side fence + locked back gate (right side of our house)
for k in range(7): box((5.2 + k * 0.0, 8.0 + k * 0.9, 0.9), (0.08, 0.85, 1.8), M["fence"])
GATE = box((5.2, 7.2, 0.9), (0.1, 1.2, 1.8), M["fence"]); box((5.1, 7.2, 1.0), (0.12, 0.25, 0.08), M["metal"])
box((7.0, 11, 0.9), (0.08, 8, 1.8), M["fence"])
# street lamps (sodium + one sickly green like the reference), parked car
for x, col, m in ((-9, (1.0, 0.65, 0.3), M["lamp"]), (8, (0.55, 1.0, 0.6), M["glamp"])):
    cyl((x, 4.2, 2.6), 0.07, 5.2, M["metal"]); box((x, 3.7, 5.2), (0.5, 1.0, 0.15), M["metal"]); box((x, 3.3, 5.1), (0.4, 0.4, 0.06), m)
    light("SPOT", (x, 3.3, 5.0), 900, col, 0.4, (0, 0, 0))
def car(x, y):
    box((x, y, 0.6), (4.2, 1.8, 0.7), M["car"]); box((x - 0.2, y, 1.15), (2.2, 1.6, 0.55), M["glass"]); box((x - 0.2, y, 1.45), (2.3, 1.7, 0.08), M["car"])
    for dx in (-1.3, 1.3):
        for dy in (-0.9, 0.9): c = cyl((x + dx, y + dy, 0.35), 0.35, 0.2, M["dark"], 12); c.rotation_euler = (math.pi / 2, 0, 0)
car(-4.5, 2.6)
# ---------------- interior at x=100: bedroom (left) and hall with stairs up to the bedroom door (right)
IX = 100
box((IX, 0, -0.05), (14, 10, 0.1), M["floor"]); box((IX, 5, 1.6), (14, 0.2, 3.4), M["iwall"]); box((IX - 7, 0, 1.6), (0.2, 10, 3.4), M["iwall"]); box((IX + 7, 0, 1.6), (0.2, 10, 3.4), M["iwall"])
box((IX - 0.5, 0, 1.6), (0.2, 10, 3.4), M["iwall"]); box((IX, 0, 3.35), (14, 10, 0.1), M["iwall"])
# bedroom (x < IX-0.5): bed, window with moonlight, door, rug, posters
box((IX - 3.8, 3.4, 0.3), (2.2, 3.0, 0.6), M["bed"]); box((IX - 3.8, 3.2, 0.66), (2.1, 2.4, 0.12), M["sheet"]); box((IX - 3.8, 4.7, 0.8), (2.2, 0.15, 1.2), M["wood"])
box((IX - 5.0, 4.88, 1.9), (1.6, 0.06, 1.4), M["moon"]); box((IX - 5.0, 4.86, 1.9), (1.75, 0.05, 1.55), M["trim"])
light("AREA", (IX - 5.0, 4.4, 1.9), 80, (0.55, 0.7, 1.0), rot=(math.radians(90), 0, 0))
box((IX - 0.62, 1.5, 1.1), (0.06, 1.0, 2.2), M["door"]); box((IX - 3.6, 1.5, 0.02), (2.6, 1.8, 0.03), M["rug"])
box((IX - 6.88, 1.0, 1.9), (0.04, 0.8, 1.1), M["screen"]); box((IX - 2.2, 4.88, 2.0), (0.7, 0.04, 0.95), M["door"])
# hall: stairs going up toward a landing with the (outside of the) bedroom door
for k in range(9): box((IX + 3.0, -2.6 + k * 0.45, 0.17 + k * 0.32), (1.6, 0.45, 0.34 + k * 0.64), M["wood"])
box((IX + 3.0, 2.0, 2.9), (1.8, 2.0, 0.1), M["wood"]); box((IX + 3.0, 2.98, 2.0), (1.0, 0.06, 2.0) , M["door"])   # landing + bedroom door at top
box((IX + 5.2, -2.5, 0.45), (2.2, 0.9, 0.9), M["sofa"]); box((IX + 5.2, -2.9, 1.0), (2.2, 0.2, 0.6), M["sofa"])
light("POINT", (IX + 3.0, 2.2, 3.1), 90, (1.0, 0.85, 0.6)); light("AREA", (IX + 4.5, -1.0, 3.2), 120, (0.6, 0.7, 1.0), 2.0, (0, 0, 0))

# ---------------- DETAIL PASS (owner: "0 details, all plain")
M.update({k: mat(k, *v) for k, v in {"leaf": ((0.03, 0.1, 0.05),), "leaf2": ((0.05, 0.14, 0.07),), "bark": ((0.12, 0.08, 0.05),), "bin": ((0.1, 0.2, 0.12), 0.5), "curtain": ((0.45, 0.2, 0.18),),
     "pot": ((0.5, 0.25, 0.15),), "mail": ((0.15, 0.2, 0.4), 0.4), "white": ((0.8, 0.8, 0.82),), "poster1": ((0.9, 0.3, 0.2),), "poster2": ((0.2, 0.5, 0.9),), "poster3": ((0.95, 0.8, 0.2),),
     "pc": ((0.3, 0.9, 1.0), 0.4, 4), "red": ((1.0, 0.05, 0.05), 0.3, 25), "tv": ((0.02, 0.02, 0.03), 0.2), "carpet": ((0.35, 0.12, 0.12),), "cushion": ((0.6, 0.5, 0.3),), "lampshade": ((1.0, 0.85, 0.6), 0.5, 3)}.items()})
def tree(x, y, s=1.0):
    cyl((x, y, 1.2 * s), 0.18 * s, 2.4 * s, M["bark"])
    for k, (r, z) in enumerate(((1.6, 2.8), (1.3, 3.7), (0.9, 4.5))): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r * s, location=(x + 0.2 * k, y, z * s)); o = bpy.context.object; o.data.materials.append(M["leaf" if k % 2 else "leaf2"])
def bush(x, y, r=0.6): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r, location=(x, y, r * 0.6)); o = bpy.context.object; o.scale = (1.3, 1, 0.8); o.data.materials.append(M["leaf2"])
for x, y, sc_ in ((-6, 9, 1.0), (-19, 8.5, 1.2), (18, 9, 1.1), (-5, -9, 0.9), (19, -9, 1.0), (4.0, 15, 1.2)): tree(x, y, sc_)
for x in (-3.5, -2.3, 2.6, 3.6): bush(x, fy - 0.6, 0.55)
for x, y in ((6.2, 6.6), (6.9, 6.6)): box((x, y, 0.55), (0.6, 0.6, 1.1), M["bin"]); box((x, y, 1.13), (0.66, 0.66, 0.08), M["bin"])
cyl((-3.2, 4.6, 0.6), 0.05, 1.2, M["metal"]); box((-3.2, 4.6, 1.3), (0.5, 0.3, 0.32), M["mail"])
for x in (-0.6, 1.4): box((x, fy - 1.3, 0.5), (0.08, 0.08, 0.8), M["white"])
box((0.4, fy - 1.3, 0.9), (2.2, 0.08, 0.06), M["white"]); box((-1.1, fy - 0.9, 0.25), (0.4, 0.4, 0.5), M["pot"]); bush(-1.1, fy - 0.9, 0.3)
box((0, 3.6, 0.07), (3.2, 7.0, 0.02), M["pave"])   # empty driveway (parents' car gone)
box((-3.0, fy - 0.03, 1.0), (2.6, 0.05, 2.0), M["dark"]); [box((-3.0, fy - 0.05, 0.25 + k * 0.4), (2.5, 0.02, 0.03), M["metal"]) for k in range(5)]   # garage door
for k in range(4):   # window frames + curtains on our house
    wx, wz = ((-2.7, 1.4), (2.7, 1.4), (-2.7, 4.0), (2.7, 4.0))[k]
    box((wx, fy - 0.06, wz), (1.35, 0.04, 1.45), M["white"]); box((wx, fy - 0.08, wz), (1.2, 0.03, 1.3), M["win"] if k == 3 else M["dark"])
    box((wx - 0.45, fy - 0.1, wz), (0.3, 0.03, 1.3), M["curtain"]); box((wx + 0.45, fy - 0.1, wz), (0.3, 0.03, 1.3), M["curtain"])
# padlocked gate close-up detail
box((5.12, 7.2, 1.0), (0.14, 0.3, 0.12), M["metal"]); bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.025, location=(5.04, 7.2, 1.13), rotation=(0, math.pi / 2, 0)); bpy.context.object.data.materials.append(M["metal"])
box((5.04, 7.2, 0.96), (0.06, 0.2, 0.18), mat("lock", (0.75, 0.6, 0.2), 0.3))
for k in range(5): box((5.16, 6.7 + k * 0.25, 0.9), (0.04, 0.2, 1.75), M["fence"])
# bedroom detail
box((IX - 6.6, -1.2, 0.75), (0.7, 1.6, 0.06), M["wood"]); box((IX - 6.6, -1.2, 0.38), (0.6, 1.5, 0.74), M["wood"]); box((IX - 6.82, -1.2, 1.25), (0.05, 0.9, 0.55), M["pc"])
box((IX - 6.0, -1.0, 0.5), (0.5, 0.5, 0.06), M["wood"]); box((IX - 6.0, -1.0, 0.9), (0.5, 0.08, 0.8), M["wood"]); box((IX - 6.0, -1.0, 0.62), (0.45, 0.4, 0.15), M["curtain"])   # chair + clothes
for k, m in enumerate(("poster1", "poster2", "poster3")): box((IX - 6.88, 2.4 - k * 0.9, 2.1 + 0.1 * (k % 2)), (0.03, 0.6, 0.85), M[m])
box((IX - 5.0, 4.85, 2.65), (2.2, 0.06, 0.12), M["metal"]); box((IX - 6.0, 4.82, 1.9), (0.45, 0.04, 1.8), M["curtain"]); box((IX - 4.0, 4.82, 1.9), (0.45, 0.04, 1.8), M["curtain"])
box((IX - 2.3, 3.6, 0.35), (0.6, 0.6, 0.7), M["wood"]); cyl((IX - 2.3, 3.6, 0.95), 0.18, 0.5, M["lampshade"]); light("POINT", (IX - 2.3, 3.6, 1.0), 6, (1.0, 0.8, 0.5))
for k in range(3): box((IX - 1.0, 4.85, 1.0 + k * 0.5), (1.2, 0.25, 0.04), M["wood"]); box((IX - 1.2 + 0.25 * k, 4.8, 1.15 + k * 0.5), (0.15, 0.15, 0.25), M["poster" + str(k + 1)])
box((IX - 0.6, 1.5, 0.03), (0.02, 0.9, 0.02), M["lampshade"])   # light strip under the bedroom door (from the hall)
# living room detail: TV, cushions, shelf with the little camera (red light), picture frames, carpet + banister on stairs
box((IX + 6.85, -0.5, 1.4), (0.05, 1.8, 1.0), M["tv"]); box((IX + 5.2, -2.3, 0.95), (0.5, 0.25, 0.4), M["cushion"]); box((IX + 4.6, -2.3, 0.95), (0.5, 0.25, 0.4), M["cushion"])
box((IX + 6.7, 2.0, 1.6), (0.5, 1.2, 0.05), M["wood"]); CAM_BODY = box((IX + 6.65, 2.0, 1.72), (0.16, 0.16, 0.18), M["white"]); box((IX + 6.56, 2.0, 1.74), (0.02, 0.08, 0.08), M["tv"])
box((IX + 6.56, 2.06, 1.8), (0.02, 0.025, 0.025), M["red"]); light("POINT", (IX + 6.4, 2.06, 1.8), 2, (1, 0.1, 0.1))
for k in range(9): box((IX + 3.0, -2.6 + k * 0.45, 0.35 + k * 0.32 + 0.01), (1.2, 0.47, 0.02), M["carpet"])
for k in range(10): box((IX + 2.15, -2.6 + k * 0.45, 0.8 + k * 0.32), (0.05, 0.05, 0.9), M["white"])
box((IX + 2.15, -0.6, 2.2), (0.08, 4.5, 0.08), M["wood"]).rotation_euler = (math.atan2(0.32, 0.45), 0, 0)
bpy.ops.object.text_add(location=(IX + 3.0, 2.94, 2.5), rotation=(math.pi / 2, 0, 0)); t = bpy.context.object; t.data.body = "KEEP OUT"; t.data.align_x = "CENTER"; t.data.size = 0.16; t.data.materials.append(M["white"])
for k in range(3): box((IX + 6.88, -2.2 + k * 1.1, 2.2), (0.03, 0.5, 0.4), M["poster" + str(k + 1)])

# ---------------- world, cameras, render
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.03, 0.07, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
SUN = light("SUN", (0, 0, 10), 0.25, (0.5, 0.6, 1.0), rot=(math.radians(55), 0, math.radians(30)))
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 24)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0.3
def shot(name, loc, rot_deg, lens, res, setup=None):
    if ONLY and name not in ONLY: return
    bpy.ops.object.camera_add(location=loc, rotation=tuple(math.radians(a) for a in rot_deg)); cam = bpy.context.object; cam.data.lens = lens; sc.camera = cam
    r.resolution_x, r.resolution_y = res; r.resolution_percentage = int(os.environ.get("PCT", 100))
    if setup: setup()
    r.filepath = f"{HERE}/{name}.png"; bpy.ops.render.render(write_still=True)
def porch_off(): PL.data.energy = 0; PORCH_LAMP.data.materials[0] = M["dark"]
shot("street", (2.0, -3.5, 1.3), (88, 0, 6), 20, (1080, 1920))
shot("cam_front_on", (-0.6, fy - 0.2, 2.2), (68, 0, 180 + 12), 12, (1280, 720))
shot("cam_back", (6.4, 13.5, 2.6), (60, 0, 168), 14, (1280, 720))
shot("cam_front_off", (-0.6, fy - 0.2, 2.2), (68, 0, 180 + 12), 12, (1280, 720), porch_off)
shot("bedroom", (IX - 1.2, -3.8, 1.5), (82, 0, 25), 20, (1080, 1920))
shot("house_wide", (0.6, -6.0, 1.5), (86, 0, 3), 30, (1080, 1920))
shot("gate_close", (4.3, 5.9, 1.25), (85, 0, -40), 28, (1080, 1920))
shot("cam_sofa", (IX + 6.55, 2.0, 1.75), (75, 0, 125), 13, (1280, 720))
shot("shelf_cam", (IX + 5.4, 1.4, 1.75), (88, 0, -65), 35, (1080, 1920))
shot("bedroom_door", (IX - 3.6, 3.3, 1.1), (88, 0, -115), 22, (1080, 1920))
shot("cam_stairs", (IX + 5.8, -4.4, 2.4), (78, 0, 24), 14, (1280, 720))
