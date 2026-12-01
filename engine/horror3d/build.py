"""Three Knocks: blocky 3D hallway, rendered as one sharp still per shot (fast pipeline).
python3 build.py [shot ...] [--samples 24] [--pct 100]"""
import bpy, math, os, sys
args = sys.argv[1:]
def arg(n, d): return args[args.index(n) + 1] if n in args else d
ONLY = [a for a in args if not a.startswith("--") and not a.replace(".", "").isdigit()]
HERE = os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection
MATS = {}
def pmat(name, rgb, rough=0.6, emit=None, es=0.0, img=None, alpha=False, metal=0.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*rgb, 1); bs.inputs["Roughness"].default_value = rough; bs.inputs["Metallic"].default_value = metal
    if emit: bs.inputs["Emission Color"].default_value = (*emit, 1); bs.inputs["Emission Strength"].default_value = es
    if img:
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{HERE}/{img}"); L.new(t.outputs["Color"], bs.inputs["Base Color"])
        if alpha: L.new(t.outputs["Alpha"], bs.inputs["Alpha"]); m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
        if emit: L.new(t.outputs["Color"], bs.inputs["Emission Color"])
    MATS[name] = m; return m
def obj_finish(o, m, parent=None):
    if m: o.data.materials.append(m)
    if parent: o.parent = parent; o.matrix_parent_inverse.identity()
    return o
def box(name, size, loc, m, parent=None, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); o = bpy.context.object; o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    o.location = loc; o.rotation_euler = rot
    if bevel: b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 3
    return obj_finish(o, m, parent)
def cyl(name, r, h, loc, m, parent=None, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(0, 0, 0), vertices=verts); o = bpy.context.object; o.name = name; o.location = loc; o.rotation_euler = rot
    for p in o.data.polygons: p.use_smooth = True
    return obj_finish(o, m, parent)
def plane(name, size, loc, m, parent=None, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); o = bpy.context.object; o.name = name; o.scale = (size[0], size[1], 1); bpy.ops.object.transform_apply(scale=True)
    o.location = loc; o.rotation_euler = rot; return obj_finish(o, m, parent)
def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); C.objects.link(o); o.location = loc
    if parent: o.parent = parent; o.matrix_parent_inverse.identity()
    return o

# ---------------- render settings
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = int(arg("--samples", 24)); S.cycles.use_denoising = True
try: S.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
S.cycles.max_bounces = 4; S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = 0.05
S.view_settings.view_transform = "AgX"
try: S.view_settings.look = "AgX - Punchy"
except Exception: pass
S.view_settings.exposure = float(arg("--exp", 1.0))
S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.render.resolution_percentage = int(arg("--pct", 67))
W_ = bpy.data.worlds.new("w"); S.world = W_; W_.use_nodes = True; W_.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.006, 0.012, 1); W_.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0

# ---------------- the hallway (door on the back wall at y=6, facing -Y into the house)
WALL = pmat("wall", (0.20, 0.30, 0.30), 0.9); FLOOR = pmat("floor", (0.22, 0.13, 0.07), 0.55); TRIM = pmat("trim", (0.75, 0.72, 0.66), 0.6)
DOOR = pmat("door", (0.30, 0.14, 0.07), 0.55); BRASS = pmat("brass", (0.8, 0.6, 0.25), 0.3, metal=0.9)
box("floor", (6, 14, 0.2), (0, 0, -0.1), FLOOR)
for i in range(-6, 7): box(f"plank{i}", (0.02, 14, 0.01), (i * 0.45, 0, 0.003), pmat("seam", (0.12, 0.07, 0.04), 0.7))
box("wallL", (0.2, 14, 4.5), (-2.6, 0, 2.25), WALL); box("wallR", (0.2, 14, 4.5), (2.6, 0, 2.25), WALL); box("ceil", (6, 14, 0.2), (0, 0, 4.5), pmat("ceil", (0.5, 0.5, 0.5), 0.9))
# back wall with a door-shaped gap
box("backL", (1.85, 0.2, 4.5), (-1.62, 6.1, 2.25), WALL); box("backR", (1.85, 0.2, 4.5), (1.62, 6.1, 2.25), WALL); box("backT", (1.4, 0.2, 1.35), (0, 6.1, 3.82), WALL)
for x in (-2.5, 2.5): box(f"skirt{x}", (0.05, 14, 0.25), (x * 0.99, 0, 0.12), TRIM)
box("frameL", (0.12, 0.26, 3.2), (-0.76, 6.0, 1.6), TRIM); box("frameR", (0.12, 0.26, 3.2), (0.76, 6.0, 1.6), TRIM); box("frameT", (1.64, 0.26, 0.14), (0, 6.0, 3.17), TRIM)
door = empty("door", (0, 6.08, 0))
box("doorslab", (1.4, 0.1, 3.0), (0, 0, 1.58), DOOR, door, 0.01)   # bottom edge at z=0.08: a gap that lets the porch light in
for zz in (0.8, 2.2):
    for xx in (-0.33, 0.33): box(f"panel{zz}{xx}", (0.5, 0.03, 0.95), (xx, -0.06, zz), pmat("doorpanel", (0.25, 0.11, 0.05), 0.6), door, 0.01)
KH = pmat("keyhole", (1, 1, 1), 0.5, img="tex/keyhole.png"); KHE = pmat("keyhole_eye", (1, 1, 1), 0.5, img="tex/keyhole_eye.png")
khp = plane("khplate", (0.12, 0.24), (0.52, -0.065, 1.35), KH, door)
knob = cyl("knob", 0.07, 0.1, (0.52, -0.1, 1.15), BRASS, door, rot=(math.pi / 2, 0, 0))
bolt = cyl("bolt", 0.06, 0.06, (0.52, -0.08, 1.62), BRASS, door, rot=(math.pi / 2, 0, 0)); box("boltlatch", (0.03, 0.04, 0.1), (0.52, -0.12, 1.62), BRASS, door)
# the porch outside: light + the shadow of two feet right behind the door
plane("porch", (4, 3), (0, 7.6, 0.001), pmat("porchfloor", (0.25, 0.25, 0.28), 0.8), rot=(0, 0, 0))
bpy.ops.object.light_add(type="POINT", location=(0, 7.0, 0.35)); porch = bpy.context.object; porch.data.energy = 140; porch.data.color = (0.75, 0.85, 1.0); porch.data.shadow_soft_size = 0.4
feet = [box(f"foot{i}", (0.22, 0.4, 0.12), (x, 6.45, 0.06), pmat("shoeblack", (0.01, 0.01, 0.01), 0.8)) for i, x in enumerate((-0.18, 0.18))]
# clutter: coats, shoes, rug, side table + lamp, pictures, stairs
for i, (y, col) in enumerate(((3.6, (0.5, 0.15, 0.12)), (4.1, (0.15, 0.25, 0.4)), (4.6, (0.6, 0.5, 0.3)))):
    box(f"hook{i}", (0.06, 0.06, 0.1), (-2.45, y, 2.6), BRASS); box(f"coat{i}", (0.25, 0.5, 1.1), (-2.33, y, 2.0), pmat(f"coat{i}", col, 0.9), bevel=0.08)
for i, (x, y, col) in enumerate(((-1.9, 4.9, (0.8, 0.8, 0.8)), (-1.5, 5.1, (0.2, 0.2, 0.6)), (1.8, 5.2, (0.9, 0.3, 0.3)))):
    box(f"shoe{i}", (0.25, 0.5, 0.18), (x, y, 0.09), pmat(f"sh{i}", col, 0.6), bevel=0.05)
box("rug", (1.6, 3.2, 0.02), (0, 3.6, 0.01), pmat("rug", (0.35, 0.1, 0.12), 0.95))
box("table", (0.6, 1.2, 0.08), (2.15, 2.0, 1.0), pmat("tablewood", (0.35, 0.2, 0.1), 0.5))
for dx in (-0.25, 0.25):
    for dy in (-0.5, 0.5): box(f"tleg{dx}{dy}", (0.06, 0.06, 1.0), (2.15 + dx, 2.0 + dy, 0.5), pmat("tablewood", (0.35, 0.2, 0.1), 0.5))
cyl("lampbase", 0.12, 0.5, (2.15, 2.2, 1.3), pmat("lampb", (0.8, 0.75, 0.6), 0.5)); cyl("lampshade", 0.3, 0.4, (2.15, 2.2, 1.75), pmat("shade", (1, 0.8, 0.5), 0.6, emit=(1, 0.7, 0.4), es=2.5))
bpy.ops.object.light_add(type="POINT", location=(2.0, 2.2, 1.75)); lamp = bpy.context.object; lamp.data.energy = 220; lamp.data.color = (1.0, 0.7, 0.42); lamp.data.shadow_soft_size = 0.25
box("clock", (0.05, 0.6, 0.6), (2.47, 0.5, 2.6), pmat("clockface", (0.9, 0.9, 0.85), 0.4))
for i, y in enumerate((-1.0, 1.0, 3.0)): box(f"pic{i}", (0.05, 0.7, 0.55), (-2.47, y, 2.3), pmat(f"pic{i}", [(0.2, 0.4, 0.5), (0.5, 0.35, 0.2), (0.3, 0.45, 0.25)][i], 0.6), bevel=0.02)
for i in range(8): box(f"step{i}", (1.3, 0.35, 0.22 * (i + 1)), (1.9, -2.0 - i * 0.35, 0.11 * (i + 1)), pmat("stairs", (0.3, 0.17, 0.09), 0.6))
bpy.ops.object.light_add(type="AREA", location=(0, -3, 4.3)); fill = bpy.context.object; fill.data.energy = 70; fill.data.size = 3; fill.data.color = (0.5, 0.6, 1.0)

# ---------------- the kid (blocky, Roblox-like, decal face)
SKIN = pmat("skin", (0.95, 0.78, 0.25), 0.5); HOOD = pmat("hoodie", (0.75, 0.12, 0.12), 0.85); JEANS = pmat("jeans", (0.12, 0.2, 0.4), 0.8); SHOE = pmat("kshoe", (0.9, 0.9, 0.9), 0.5)
FACES = {n: pmat(f"face_{n}", (1, 1, 1), 0.6, img=f"tex/face_{n}.png", alpha=True) for n in ("neutral", "worried", "listen", "terror")}
class Kid:
    def __init__(self):
        self.root = empty("kid", (0, 0, 0)); r = self.root
        box("torso", (1.0, 0.5, 1.0), (0, 0, 1.5), HOOD, r, 0.05); box("pocket", (0.6, 0.02, 0.25), (0, -0.26, 1.25), pmat("pocket", (0.6, 0.08, 0.08), 0.85), r)
        self.legs = []; self.arms = []
        for s in (-1, 1):
            hp = empty(f"hip{s}", (0.25 * s, 0, 1.0), r); box(f"leg{s}", (0.48, 0.48, 0.92), (0, 0, -0.46), JEANS, hp, 0.03); box(f"kshoe{s}", (0.5, 0.58, 0.14), (0, -0.04, -0.93), SHOE, hp, 0.04); self.legs.append(hp)
            sh = empty(f"sho{s}", (0.75 * s, 0, 1.92), r); box(f"slv{s}", (0.48, 0.48, 0.6), (0, 0, -0.28), HOOD, sh, 0.04); box(f"hand{s}", (0.42, 0.42, 0.42), (0, 0, -0.78), SKIN, sh, 0.06); self.arms.append(sh)
        self.head = empty("head", (0, 0, 2.0), r); h = self.head
        box("headm", (0.8, 0.76, 0.76), (0, 0, 0.42), SKIN, h, 0.16)
        HM = pmat("hair", (0.12, 0.07, 0.04), 0.8)
        box("hairtop", (0.86, 0.82, 0.24), (0, 0.03, 0.78), HM, h, 0.08); box("hairback", (0.86, 0.24, 0.55), (0, 0.32, 0.52), HM, h, 0.06); box("fringe", (0.72, 0.12, 0.16), (-0.04, -0.37, 0.7), HM, h, 0.04)
        self.faces = {n: plane(f"fp_{n}", (0.68, 0.68), (0, -0.385, 0.4), m, h) for n, m in FACES.items()}
    def face(self, n):
        for k, o in self.faces.items(): o.hide_render = (k != n)
    def pose(self, loc, rotz, armR=(0, 0, 0), armL=(0, 0, 0), legR=(0, 0, 0), legL=(0, 0, 0), head=(0, 0, 0), face="neutral"):
        self.root.location = loc; self.root.rotation_euler = (0, 0, rotz)
        self.arms[1].rotation_euler = armR; self.arms[0].rotation_euler = armL; self.legs[1].rotation_euler = legR; self.legs[0].rotation_euler = legL
        self.head.rotation_euler = head; self.face(face)
kid = Kid()
# phone in the kid's right hand (only shown when needed)
phone = empty("phone", (0, 0, 0)); box("phbody", (0.36, 0.05, 0.7), (0, 0, 0), pmat("phbody", (0.05, 0.05, 0.06), 0.3), phone, 0.03)
PHON = pmat("phonescreen", (1, 1, 1), 0.3, emit=(1, 1, 1), es=1.6, img="tex/phone.png"); PHOFF = pmat("phoneoff", (0.02, 0.02, 0.03), 0.3)
phscr = plane("phscreen", (0.32, 0.64), (0, -0.03, 0), PHOFF, phone)
bpy.ops.object.light_add(type="AREA", location=(0, 0, 0)); phlight = bpy.context.object; phlight.data.energy = 0; phlight.data.size = 0.4; phlight.data.color = (0.8, 0.9, 1.0)

def camera(pos, look, lens=30):
    cd = bpy.data.cameras.new("c"); cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 24; cd.clip_start = 0.02
    c = bpy.data.objects.new("c", cd); C.objects.link(c); c.location = pos
    t = empty("t", look); tc = c.constraints.new("TRACK_TO"); tc.target = t; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
    S.camera = c; return c
TO_DOOR, TO_CAM = math.pi, 0.0
def set_phone(on, loc=None, rot=(0, 0, 0)):
    phone.hide_render = loc is None
    for ch in phone.children: ch.hide_render = loc is None
    if loc: phone.location = loc; phone.rotation_euler = rot
    phscr.data.materials[0] = PHON if on else PHOFF; phlight.data.energy = 25 if on else 0
    if loc: phlight.location = (loc[0], loc[1] - 0.6, loc[2] + 0.1); phlight.rotation_euler = (math.pi / 2, 0, 0)
def keyhole(eye): khp.data.materials[0] = KHE if eye else KH
def feet_on(v):
    for f in feet: f.hide_render = not v

# ---------------- shots: name -> setup
SHOTS = {}
def shot(fn): SHOTS[fn.__name__] = fn; return fn
@shot
def hook():   # low angle at the door: light under the door, two feet standing outside
    kid.pose((0, -40, 0), 0); set_phone(False); keyhole(False); feet_on(True); camera((0.3, 4.0, 0.55), (0, 6.0, 0.5), 22)
@shot
def rule():   # kid, medium, facing camera, smiling: "my mom has one rule"
    kid.pose((0, 2.4, 0), TO_CAM, armR=(0, 0, 0.15), armL=(0, 0, -0.15), face="neutral"); set_phone(False); keyhole(False); feet_on(False); camera((0.6, -2.6, 2.1), (0, 2.4, 1.9), 30)
@shot
def alone():  # wide down the hallway: home alone
    kid.pose((0.3, 1.0, 0), TO_DOOR + 0.3, face="neutral"); set_phone(False); keyhole(False); feet_on(False); camera((-1.6, -5.5, 3.2), (0.3, 3.0, 1.2), 22)
@shot
def knock():  # the door, slightly low: knocks
    kid.pose((0, -40, 0), 0); set_phone(False); keyhole(False); feet_on(True); camera((0.4, 2.6, 1.3), (0, 6.0, 1.6), 26)
@shot
def listen(): # close-up: kid listening, worried
    kid.pose((0.2, 3.2, 0), TO_CAM + 0.5, head=(0, 0, -0.35), face="listen"); set_phone(False); keyhole(False); feet_on(True); camera((1.3, 0.3, 2.5), (0.2, 3.2, 2.3), 32)
@shot
def reach():  # over the shoulder: hand reaching for the lock
    kid.pose((0.45, 5.0, 0), TO_DOOR, armR=(-1.55, 0, 0.2), face="worried"); set_phone(False); keyhole(False); feet_on(True); camera((2.1, 2.2, 3.0), (0.4, 6.0, 1.5), 28)
@shot
def text():   # phone insert: Mom's text
    kid.pose((0.2, 4.3, 0), TO_CAM, armR=(-1.2, 0, 0.25), face="worried"); set_phone(True, (0.25, 3.62, 2.02), (0.35, 0, 0)); keyhole(False); feet_on(True); camera((0.25, 2.65, 2.35), (0.25, 3.62, 2.02), 40)
@shot
def backaway(): # kid backing away down the hall, terrified, door behind
    kid.pose((0.1, 2.0, 0), TO_CAM, armR=(-0.6, 0, 0.5), armL=(-0.6, 0, -0.5), legR=(-0.3, 0, 0), legL=(0.3, 0, 0), face="terror"); set_phone(False); keyhole(False); feet_on(True); camera((0.6, -2.3, 1.4), (0.1, 3.5, 1.9), 26)
@shot
def keyh():   # extreme close-up: the keyhole
    kid.pose((0, -40, 0), 0); set_phone(False); keyhole(False); feet_on(True); camera((0.52, 5.62, 1.38), (0.52, 6.0, 1.35), 40)
@shot
def eye():    # extreme close-up: an eye in the keyhole
    kid.pose((0, -40, 0), 0); set_phone(False); keyhole(True); feet_on(True); camera((0.52, 5.62, 1.38), (0.52, 6.0, 1.35), 40)
@shot
def terror(): # close-up: kid's face, terror
    kid.pose((0, 2.0, 0), TO_CAM, head=(-0.08, 0, 0), face="terror"); set_phone(False); keyhole(False); feet_on(True); camera((0.15, -0.2, 2.4), (0, 2.0, 2.3), 34)

os.makedirs("shots", exist_ok=True)
for name, fn in SHOTS.items():
    if ONLY and name not in ONLY: continue
    fn(); S.render.filepath = f"{HERE}/shots/{name}.png"; bpy.ops.render.render(write_still=True); print("SHOT", name, flush=True)
