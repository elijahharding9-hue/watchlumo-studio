"""Motion Detected Part 2, LOOK TEST: blocky 3D 'you' inside a lit night bedroom (Blender, Cycles)."""
import bpy, math, os, sys
D = "/home/claude/p2"; ONLY = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, col, rough=0.7, em=0.0, img=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough
    if em: b.inputs["Emission Color"].default_value = col + (1,); b.inputs["Emission Strength"].default_value = em
    if img:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(img); nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
        m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    return m
def srgb(*c): return tuple((v / 255) ** 2.2 for v in c)
M = {k: mat(k, srgb(*v)) for k, v in dict(floor=(120, 84, 58), wall=(70, 86, 120), wall2=(60, 74, 104), ceil=(200, 200, 205), bed=(52, 44, 40), sheet=(170, 60, 60), pillow=(230, 228, 220),
     rug=(40, 70, 110), shelf=(110, 72, 44), skin=(214, 160, 112), hood=(38, 42, 58), pants=(30, 32, 40), beanie=(30, 30, 38), shoe=(220, 220, 220), door=(150, 110, 70), frame=(240, 240, 240),
     poster1=(200, 70, 40), poster2=(40, 150, 140), poster3=(230, 190, 40), desk=(90, 60, 40), black=(15, 15, 18), lampshade=(240, 210, 150), box=(160, 120, 70), box2=(80, 120, 160), clothes=(90, 140, 90)).items()}
M["phone"] = mat("phonescr", (0.55, 0.7, 1.0), 0.3, 6.0); M["red"] = mat("redled", (1, 0.05, 0.03), 0.3, 25.0); M["moon"] = mat("moonwin", (0.35, 0.45, 0.8), 0.3, 1.5)
M["lampglow"] = mat("lampglow", (1, 0.7, 0.35), 0.3, 6.0)
def box(loc, size, m, rot=(0, 0, 0), parent=None, name=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bev = o.modifiers.new("b", "BEVEL"); bev.width = min(size) * 0.08; bev.segments = 2; o.data.materials.append(m)
    if parent: o.parent = parent; o.matrix_parent_inverse.identity(); o.location = loc
    if name: o.name = name
    return o
def plane(loc, size, m, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = (size[0] / 2, size[1] / 2, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if parent: o.parent = parent; o.matrix_parent_inverse.identity(); o.location = loc
    return o
def empty(loc=(0, 0, 0), parent=None, name="e"):
    bpy.ops.object.empty_add(location=loc); e = bpy.context.object; e.name = name
    if parent: e.parent = parent; e.matrix_parent_inverse.identity(); e.location = loc
    return e
# ---------------------------------------------------------------- room (x 0..4.2, y 0..4.6, z 0..2.7); camera side is -y (open)
box((2.1, 2.3, -0.05), (4.4, 4.8, 0.1), M["floor"]); box((2.1, 4.65, 1.35), (4.4, 0.1, 2.7), M["wall"]); box((-0.05, 2.3, 1.35), (0.1, 4.8, 2.7), M["wall2"]); box((4.25, 2.3, 1.35), (0.1, 4.8, 2.7), M["wall2"])
box((2.1, 2.3, 2.75), (4.4, 4.8, 0.1), M["ceil"])
for k in range(9): box((2.1, 0.25 + k * 0.5, 0.004), (4.3, 0.015, 0.008), M["bed"])   # floorboards
box((2.4, 2.1, 0.005), (2.2, 1.6, 0.012), M["rug"])
# window on left wall with moonlight
box((-0.02, 3.2, 1.6), (0.06, 1.3, 1.1), M["frame"]); plane((0.02, 3.2, 1.6), (1.15, 0.95), M["moon"], rot=(0, math.pi / 2, 0)); box((0.03, 3.2, 1.6), (0.04, 0.05, 1.0), M["frame"]); box((0.03, 3.2, 1.6), (0.04, 1.2, 0.05), M["frame"])
# bed along y against the left wall, high frame so you fit under (clear height 0.42)
BX, BY = 1.15, 2.35
for dx in (-0.75, 0.75):
    for dy in (-1.05, 1.05): box((BX + dx, BY + dy, 0.22), (0.1, 0.1, 0.44), M["bed"])
box((BX, BY, 0.5), (1.6, 2.2, 0.12), M["bed"]); box((BX, BY, 0.66), (1.5, 2.1, 0.2), M["pillow"]); box((BX, BY - 0.25, 0.78), (1.56, 1.55, 0.06), M["sheet"])
box((BX, BY + 0.8, 0.82), (0.9, 0.38, 0.14), M["pillow"]); box((BX, BY + 1.14, 0.85), (1.6, 0.1, 0.9), M["bed"])
box((BX + 0.79, BY - 0.25, 0.6), (0.03, 1.55, 0.36), M["sheet"])   # sheet hanging down the side
# under-bed clutter
box((BX - 0.4, BY + 0.7, 0.1), (0.45, 0.35, 0.2), M["box"]); box((BX - 0.45, BY - 0.8, 0.08), (0.4, 0.3, 0.16), M["box2"])
# nightstand + lamp
box((BX, 3.75 + 0.05, 0.3), (0.5, 0.45, 0.6), M["desk"]); bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.17, radius2=0.1, depth=0.22, location=(BX, 3.8, 0.85)); bpy.context.object.data.materials.append(M["lampshade"])
box((BX, 3.8, 0.66), (0.04, 0.04, 0.14), M["black"])
# shelf on the back wall right, with the CAMERA + red light
SH = (3.25, 4.5, 1.75)
box(SH, (1.3, 0.25, 0.05), M["shelf"]); box((SH[0] - 0.4, SH[1], SH[2] + 0.15), (0.12, 0.18, 0.25), M["poster3"]); box((SH[0] - 0.2, SH[1], SH[2] + 0.12), (0.1, 0.18, 0.2), M["poster2"])
CAM = empty((SH[0] + 0.25, SH[1] - 0.02, SH[2] + 0.1), name="secam"); CAM.rotation_euler = (0, 0, math.radians(-42))
box((0, 0, 0), (0.16, 0.12, 0.14), M["frame"], parent=CAM); bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.045, depth=0.04, location=(0, -0.07, 0), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.data.materials.append(M["black"]); o.parent = CAM; o.matrix_parent_inverse.identity(); o.location = (0, -0.07, 0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012, location=(0.05, -0.065, 0.045)); o = bpy.context.object; o.data.materials.append(M["red"]); o.parent = CAM; o.matrix_parent_inverse.identity(); o.location = (0.05, -0.065, 0.045)
# desk + chair + posters + door
box((3.6, 3.2, 0.38), (1.1, 0.6, 0.06), M["desk"], rot=(0, 0, math.pi / 2)); [box((3.6 + dx, 3.2 + dy, 0.18), (0.05, 0.05, 0.36), M["desk"]) for dx in (-0.25, 0.25) for dy in (-0.5, 0.5)]
box((3.55, 3.2, 0.46), (0.5, 0.35, 0.03), M["black"]); box((3.0, 3.2, 0.25), (0.4, 0.4, 0.05), M["shelf"]); box((2.82, 3.2, 0.5), (0.05, 0.4, 0.5), M["shelf"])
box((3.5, 0.7, 0.08), (0.5, 0.4, 0.16), M["clothes"], rot=(0, 0, 0.4))
for k, (y, c) in enumerate(((1.0, "poster1"), (2.0, "poster2"))): box((4.19, y, 1.6), (0.02, 0.6, 0.8), M[c])
box((2.4, 4.58, 1.5), (0.6, 0.02, 0.8), M["poster1"])
box((4.18, 0.8, 1.0), (0.06, 0.9, 2.0), M["door"]); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(4.13, 1.12, 0.95)); bpy.context.object.data.materials.append(M["frame"])

# wardrobe, books, fairy lights, posters, clutter
box((3.9, 4.2, 1.0), (0.6, 0.8, 2.0), M["desk"]); box((3.59, 4.0, 1.0), (0.02, 0.02, 1.8), M["black"]); box((3.59, 4.4, 1.0), (0.02, 0.02, 1.8), M["black"])
for k, c in enumerate(("poster1", "poster2", "poster3", "box2", "clothes", "poster1")): box((SH[0] - 0.62 + k * 0.07, SH[1], SH[2] + 0.1), (0.05, 0.18, 0.18 + 0.03 * (k % 3)), M[c])
for k in range(14):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(0.08, BY - 1.1 + k * 0.17, 1.95 + 0.08 * math.sin(k * 0.9))); bpy.context.object.data.materials.append(M["lampglow"])
box((1.2, 4.58, 1.45), (0.5, 0.02, 0.7), M["poster3"]); box((0.6, 4.58, 1.2), (0.35, 0.02, 0.45), M["poster2"])
box((0.6, 1.6, 0.03), (0.4, 0.3, 0.04), M["clothes"]); box((2.2, 0.9, 0.06), (0.3, 0.2, 0.12), M["shoe"])
# ---------------------------------------------------------------- blocky 'you' (Roblox-style): root at hips. Front = -Y.
FACES = {k: mat("face_" + k, (1, 1, 1), 0.6, img=f"{D}/face_{k}.png") for k in ("scared", "flat")}
def blocky(name, loc, face="scared"):
    R = empty(loc, name=name); P = {}
    P["torso"] = box((0, 0, 0.32), (0.5, 0.26, 0.56), M["hood"], parent=R); box((0, -0.135, 0.2), (0.3, 0.02, 0.14), M["beanie"], parent=R)   # hoodie pocket
    for sx, nm in ((-1, "L"), (1, "R")):
        sh = empty((sx * 0.34, 0, 0.55), R, f"{name}_arm{nm}"); box((0, 0, -0.22), (0.18, 0.2, 0.5), M["hood"], parent=sh); box((0, 0, -0.5), (0.16, 0.18, 0.1), M["skin"], parent=sh); P["arm" + nm] = sh
        hp = empty((sx * 0.13, 0, 0.04), R, f"{name}_leg{nm}"); box((0, 0, -0.27), (0.22, 0.22, 0.5), M["pants"], parent=hp); box((0, -0.03, -0.56), (0.23, 0.28, 0.1), M["shoe"], parent=hp); P["leg" + nm] = hp
    nk = empty((0, 0, 0.62), R, f"{name}_neck"); P["neck"] = nk
    box((0, 0, 0.21), (0.42, 0.4, 0.4), M["skin"], parent=nk); box((0, 0, 0.42), (0.46, 0.44, 0.16), M["beanie"], parent=nk); box((0, 0, 0.36), (0.48, 0.46, 0.06), M["beanie"], parent=nk)
    fp = plane((0, -0.202, 0.2), (0.4, 0.4), FACES[face], rot=(math.pi / 2, 0, 0), parent=nk); P["face"] = fp
    return R, P
# ---------------------------------------------------------------- lights + world
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.012, 0.025, 1)
def light(kind, loc, e, col, size=0.3, rot=(0, 0, 0)):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot); l = bpy.context.object; l.data.energy = e; l.data.color = col
    if kind == "AREA": l.data.size = size
    else: l.data.shadow_soft_size = size
    return l
light("AREA", (0.3, 3.2, 1.6), 160, (0.55, 0.65, 1.0), 1.1, (0, math.radians(90), 0))          # moonlight from window
light("POINT", (BX, 3.8, 0.85), 18, (1.0, 0.62, 0.3), 0.08)                                   # bedside lamp (dim)
light("AREA", (2.1, 1.0, 2.6), 70, (0.5, 0.55, 0.8), 3.0)                                      # soft fill
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 32)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = 1.1
def shot(name, loc, rot, lens, res=(720, 1280), setup=None):
    if ONLY and name not in ONLY: return
    if setup: setup()
    bpy.ops.object.camera_add(location=loc, rotation=tuple(math.radians(a) for a in rot)); c = bpy.context.object; c.data.lens = lens; sc.camera = c
    r.resolution_x, r.resolution_y = res; r.resolution_percentage = 100; r.filepath = f"{D}/{name}.png"; bpy.ops.render.render(write_still=True)
# ---------------------------------------------------------------- pose: 'you' lying under the bed on your front, head toward the open side (+x), phone in front of face
YOU, PY = blocky("you", (BX - 0.45, BY - 0.15, 0.13))
YOU.rotation_euler = (0, math.radians(-90), 0)   # lie along +x... head points +x, front faces down
YOU.rotation_euler = (math.radians(0), math.radians(90), math.radians(0))
# after Y+90: local +z (head) -> +x ; local -y (front) stays -y ; turn so the front faces down
YOU.rotation_euler = (math.radians(90), 0, math.radians(90))
PY["neck"].rotation_euler = (math.radians(-50), 0, 0)   # lift head to look at the phone
for nm in ("L", "R"): PY["arm" + nm].rotation_euler = (math.radians(-150), 0, 0)
PH = empty((0, 0, 0), name="phone"); box((0, 0, 0), (0.08, 0.15, 0.012), M["black"], parent=PH); plane((0, 0, 0.007), (0.07, 0.135), M["phone"], parent=PH)
bpy.context.view_layer.update()
hx, hy, hz = PY["neck"].matrix_world.translation; PH.location = (hx + 0.32, hy + 0.16, hz - 0.06); PH.rotation_euler = (0, math.radians(-70), math.radians(70))
PHL = light("POINT", (hx + 0.3, hy - 0.1, hz + 0.1), 14, (0.6, 0.72, 1.0), 0.05); light("AREA", (BX, BY, 0.4), 6, (0.4, 0.45, 0.7), 1.2, (math.pi, 0, 0))
PH2 = empty((0.5, BY + 0.75, 0.02), name="phone2"); box((0, 0, 0), (0.08, 0.15, 0.012), M["black"], parent=PH2); plane((0, 0, 0.007), (0.07, 0.135), M["phone"], parent=PH2); PH2.rotation_euler = (0, 0, 0.5)
box((0.57, BY + 0.88, 0.05), (0.1, 0.12, 0.08), mat("palehand", srgb(200, 200, 205))); light("POINT", (0.5, BY + 0.75, 0.12), 4, (0.6, 0.72, 1.0), 0.05)
shot("look_room", (3.95, 0.25, 1.75), (74, 0, 53), 15)
shot("look_under", (BX + 1.35, BY - 0.3, 0.13), (87, 0, 82), 24)
def secam_view(): sc.view_settings.exposure = 1.4
shot("look_secam", (BX + 0.25, 0.7, 0.2), (88, 0, 8), 16, (1280, 720), secam_view)
