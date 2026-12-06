"""Blender style test for Days Later: classroom, You + Maya, 3 s. python3 test.py ENGINE PCT FRAMES..."""
import bpy, math, sys, os, time
ENG = sys.argv[1]; PCT = int(sys.argv[2]); FR = [int(x) for x in sys.argv[3:]]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.frame_start, S.frame_end, S.render.fps = 1, 72, 24; C = S.collection
MATS = {}
def mat(rgb, rough=0.7, emit=0):
    k = (rgb, rough, emit)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; m.diffuse_color = (*rgb, 1)
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    MATS[k] = m; return m
def fin(o, m, parent=None, smooth=False):
    if m: o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent; o.matrix_parent_inverse.identity()
    return o
def box(size, loc, m, parent=None, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel: b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 3; [setattr(p, "use_smooth", True) for p in o.data.polygons]
    return fin(o, m, parent)
def sph(r, loc, m, parent=None, sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=32, ring_count=16); o = bpy.context.object; o.scale = sc; return fin(o, m, parent, True)
def cyl(r, h, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=24); return fin(bpy.context.object, m, parent, True)
def capsule(r, h, loc, m, parent=None):
    o = cyl(r, h, loc, m, parent); sph(r, (loc[0], loc[1], loc[2] - h / 2), m, parent); sph(r, (loc[0], loc[1], loc[2] + h / 2), m, parent); return o
def empty(loc, parent=None):
    o = bpy.data.objects.new("e", None); o.location = loc; C.objects.link(o)
    if parent: o.parent = parent
    return o
def key(o, f, loc=None, rot=None):
    if loc is not None: o.location = loc; o.keyframe_insert("location", frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=f)
INK = mat((0.02, 0.02, 0.025), 0.4); WHITE = mat((0.95, 0.95, 0.95), 0.4); SKIN = mat((0.98, 0.78, 0.62), 0.6)
# ---------------- classroom (camera looks +Y toward the board)
WALL = mat((0.72, 0.80, 0.70)); FLOOR = mat((0.55, 0.45, 0.35), 0.6); CEIL = mat((0.92, 0.92, 0.9))
box((12, 14, 0.1), (0, 5, -0.05), FLOOR); box((12, 14, 0.1), (0, 5, 3.3), CEIL)
box((12, 0.1, 3.4), (0, 12, 1.65), WALL); box((0.1, 14, 3.4), (6, 5, 1.65), mat((0.68, 0.76, 0.66))); box((0.1, 14, 3.4), (-6, 5, 1.65), WALL)
for y in (2, 5.5, 9):   # windows on the left wall with daylight
    box((0.12, 2.2, 1.6), (-5.98, y, 1.8), mat((0.75, 0.88, 1.0), 0.2, 2.0)); box((0.14, 2.3, 0.08), (-5.96, y, 1.8), WHITE); box((0.14, 0.08, 1.7), (-5.96, y, 1.8), WHITE)
box((5.2, 0.08, 1.5), (0, 11.94, 1.8), mat((0.12, 0.25, 0.18), 0.8)); box((5.4, 0.12, 0.08), (0, 11.9, 1.03), mat((0.5, 0.35, 0.2)))
for i in range(4): box((1.5 + i * 0.3, 0.02, 0.05), (-1.2 + i * 0.2, 11.88, 2.3 - i * 0.22), mat((0.9, 0.92, 0.88), 0.9))
cyl(0.32, 0.05, (3.8, 11.93, 2.65), WHITE, rot=(math.pi / 2, 0, 0)); box((0.03, 0.02, 0.22), (3.8, 11.89, 2.72), INK); box((0.17, 0.02, 0.03), (3.88, 11.89, 2.64), INK)
for x in (-2.5, 2.5):
    for y in (3, 7, 10.5): box((0.9, 0.9, 0.04), (x, y, 3.24), mat((1, 1, 0.95), 0.5, 3.0))
WOOD = mat((0.75, 0.55, 0.32), 0.6); METAL = mat((0.35, 0.36, 0.4), 0.4); SEAT = mat((0.15, 0.3, 0.6), 0.6)
def desk(x, y):
    box((1.2, 0.65, 0.05), (x, y, 0.76), WOOD, bevel=0.01)
    for dx in (-0.55, 0.55):
        for dy in (-0.27, 0.27): cyl(0.025, 0.74, (x + dx, y + dy, 0.37), METAL)
    box((0.48, 0.45, 0.04), (x, y - 0.62, 0.46), SEAT, bevel=0.01); box((0.48, 0.04, 0.45), (x, y - 0.85, 0.72), SEAT, bevel=0.01)
    for dx in (-0.2, 0.2): cyl(0.02, 0.45, (x + dx, y - 0.62, 0.22), METAL)
for y in (3.0, 5.0, 7.0, 9.0):
    for x in (-3.6, -1.2, 1.2, 3.6): desk(x, y)
box((2.0, 0.9, 0.8), (-2.0, 10.6, 0.4), mat((0.55, 0.38, 0.22)), bevel=0.02)
# ---------------- character rig
class Char:
    def __init__(s, loc, rot, top, pants, hair, hairstyle, scarf=None, h=1.0):
        s.root = empty(loc); s.root.rotation_euler = (0, 0, rot); s.root.scale = (h, h, h)
        s.body = empty((0, 0, 0), s.root); b = s.body
        T = mat(top); P = mat(pants); HM = mat(hair, 0.8)
        s.legs = []
        for sd in (-1, 1):
            hip = empty((0.12 * sd, 0, 0.78), b); capsule(0.085, 0.6, (0, 0, -0.38), P, hip); sph(0.1, (0, -0.05, -0.74), mat((0.95, 0.95, 0.95)), hip, (1, 1.5, 0.6)); s.legs.append(hip)
        tor = box((0.5, 0.32, 0.6), (0, 0, 1.1), T, b, bevel=0.12)
        s.arms = []
        for sd in (-1, 1):
            sh = empty((0.3 * sd, 0, 1.33), b); capsule(0.07, 0.46, (0, 0, -0.26), T, sh); sph(0.075, (0, 0, -0.55), SKIN, sh); s.arms.append(sh)
        if scarf: box((0.46, 0.36, 0.1), (0, 0, 1.42), mat(scarf), b, bevel=0.04); box((0.1, 0.06, 0.32), (0.1, -0.18, 1.25), mat(scarf), b, bevel=0.03)
        s.head = empty((0, 0, 1.45), b); hd = s.head
        sph(0.36, (0, 0, 0.36), SKIN, hd, (1, 0.95, 1))   # big round head (cartoon proportions)
        if hairstyle == "short": sph(0.375, (0, 0.04, 0.44), HM, hd, (1.02, 0.98, 0.82))
        else:
            sph(0.385, (0, 0.05, 0.44), HM, hd, (1.04, 1.0, 0.85)); box((0.74, 0.25, 0.62), (0, 0.18, 0.18), HM, hd, bevel=0.12)
        fy = -0.33
        s.eyes = []
        for sd in (-1, 1):
            e = sph(0.075, (0.13 * sd, fy, 0.38), WHITE, hd, (1, 0.35, 1.25)); p = sph(0.04, (0.13 * sd, fy - 0.03, 0.37), INK, hd, (1, 0.4, 1.2)); s.eyes += [e, p]
            box((0.11, 0.02, 0.022), (0.13 * sd, fy - 0.01, 0.5), INK, hd, rot=(0, -0.15 * sd, 0))
        s.mouth = box((0.09, 0.02, 0.02), (0, fy - 0.01, 0.22), INK, hd)
    def walk(s, f0, f1, p0, p1, step=7):
        for f in range(f0, f1 + 1):
            t = (f - f0) / (f1 - f0); key(s.root, f, loc=tuple(a + (b - a) * t for a, b in zip(p0, p1)))
            ph = math.sin((f - f0) / step * math.pi) * 0.5 * min(1, (f - f0) / 4, (f1 - f) / 4 + 0.01)
            key(s.legs[0], f, rot=(ph, 0, 0)); key(s.legs[1], f, rot=(-ph, 0, 0)); key(s.arms[0], f, rot=(-ph * 0.8, 0, 0)); key(s.arms[1], f, rot=(ph * 0.8, 0, 0))
            key(s.body, f, loc=(0, 0, 0.03 * abs(math.sin((f - f0) / step * math.pi))))
TEAL = (0.08, 0.52, 0.55)
you = Char((-1.2, 2.45, 0), 0, TEAL, (0.12, 0.16, 0.3), (0.03, 0.03, 0.04), "short")
maya = Char((-2.5, 10.2, 0), math.pi, (0.95, 0.72, 0.25), (0.15, 0.15, 0.22), (0.1, 0.06, 0.05), "long", scarf=(0.8, 0.1, 0.1))
# you: seated (legs forward, body lowered), head turns to follow her
key(you.root, 1, loc=(-1.2, 2.38, -0.33))
for l in you.legs: key(l, 1, rot=(-1.45, 0, 0))
for a in you.arms: key(a, 1, rot=(-0.9, 0, 0))
key(you.head, 1, rot=(0, 0, 0)); key(you.head, 30, rot=(0, 0, 0)); key(you.head, 50, rot=(0.1, 0, 0.35)); key(you.head, 72, rot=(0.1, 0, 0.4))
# maya walks across the front, then turns to face the room
maya.walk(1, 48, (-2.5, 10.2, 0), (0.6, 10.2, 0))
key(maya.root, 1, rot=(0, 0, -math.pi / 2)); key(maya.root, 46, rot=(0, 0, -math.pi / 2)); key(maya.root, 56, rot=(0, 0, math.pi)); key(maya.root, 72, rot=(0, 0, math.pi))
key(maya.arms[1], 56, rot=(0, 0, 0)); key(maya.arms[1], 64, rot=(-1.2, 0, 0.3)); key(maya.arms[1], 72, rot=(-1.25, 0, 0.3))
for e in (you, maya): key(e.head, 2, rot=e.head.rotation_euler[:]) if False else None
# ---------------- camera, light, render
cd = bpy.data.cameras.new("c"); cd.lens = 32; cam = bpy.data.objects.new("c", cd); C.objects.link(cam); S.camera = cam
key(cam, 1, loc=(1.8, -1.4, 2.3), rot=(math.radians(80), 0, math.radians(12))); key(cam, 72, loc=(1.2, 0.2, 2.1), rot=(math.radians(82), 0, math.radians(9)))
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.85, 0.95, 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), math.radians(-30), math.radians(-60))); bpy.context.object.data.energy = 2.5
bpy.ops.object.light_add(type="AREA", location=(0, 5, 3.1)); L = bpy.context.object; L.data.energy = 900; L.data.size = 8
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1920, 1080, PCT
if ENG == "CYCLES":
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 4; S.cycles.use_denoising = True; S.view_settings.exposure = -0.6; S.cycles.max_bounces = 3; S.render.use_persistent_data = True
elif ENG == "EEVEE":
    S.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in S.render.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
else:
    S.render.engine = "BLENDER_WORKBENCH"; sh = S.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_shadows = True; sh.show_cavity = True; sh.show_object_outline = True; sh.object_outline_color = (0, 0, 0); S.display.render_aa = "8"; sh.cavity_type = "BOTH"; sh.curvature_ridge_factor = 1.5; S.view_settings.exposure = 0.9
S.view_settings.view_transform = "Standard"; S.view_settings.exposure = -0.6 if ENG == "CYCLES" else 0.9
if ENG == "WORKBENCH": S.view_settings.exposure = 0.9
S.render.film_transparent = False
os.makedirs("/home/claude/bl/out", exist_ok=True)
for f in FR:
    S.frame_set(f); S.render.filepath = f"/home/claude/bl/out/{ENG}_{f}.png"; t = time.time(); bpy.ops.render.render(write_still=True); print("TIME", ENG, f, round(time.time() - t, 1), flush=True)
