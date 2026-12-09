"""Pub set: rendered ONCE as a sharp plate (+ a separate foreground layer) and a projection map for placing 2D characters."""
import bpy, math, random, sys, os, json
from bpy_extras.object_utils import world_to_camera_view
HERE = "/home/claude/v3d"; R = random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, fn):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(fn(nt).outputs[0], o.inputs[0]); return m
def bsdf(nt, col, rough=0.6):
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough; return b
def boards(c1, c2, mortar, w=1.6, hgt=0.16, scale=1.0, rough=0.45):
    def f(nt):
        tc = nt.nodes.new("ShaderNodeTexCoord"); b = nt.nodes.new("ShaderNodeTexBrick"); b.offset = 0.37
        b.inputs["Color1"].default_value = c1 + (1,); b.inputs["Color2"].default_value = c2 + (1,); b.inputs["Mortar"].default_value = mortar + (1,)
        b.inputs["Scale"].default_value = scale; b.inputs["Mortar Size"].default_value = 0.006; b.inputs["Brick Width"].default_value = w; b.inputs["Row Height"].default_value = hgt; b.inputs["Bias"].default_value = 0.3
        nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18; mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 12, 1)
        nt.links.new(tc.outputs["Object"], b.inputs["Vector"]); nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
        mx = nt.nodes.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 0.25; nt.links.new(b.outputs["Color"], mx.inputs[1]); nt.links.new(nz.outputs["Color"], mx.inputs[2])
        s = bsdf(nt, (1, 1, 1), rough); nt.links.new(mx.outputs[0], s.inputs["Base Color"]); bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = 0.25; nt.links.new(b.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs[0], s.inputs["Normal"]); return s
    return f
def emis(col, k):
    def f(nt): e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = col + (1,); e.inputs["Strength"].default_value = k; return e
    return f
def glass(col):
    def f(nt): b = bsdf(nt, col, 0.1); b.inputs["Emission Color"].default_value = col + (1,); b.inputs["Emission Strength"].default_value = 0.25; return b
    return f
def img(path, rough=0.7):
    def f(nt): tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path); s = bsdf(nt, (1, 1, 1), rough); nt.links.new(tx.outputs["Color"], s.inputs["Base Color"]); return s
    return f
M = {"floor": mat("floor", boards((0.20, 0.09, 0.035), (0.27, 0.125, 0.05), (0.04, 0.015, 0.01), 0.13, 1.4)),
     "wallv": mat("wallv", boards((0.30, 0.12, 0.05), (0.36, 0.15, 0.06), (0.08, 0.03, 0.01), 0.12, 2.0)),
     "panel": mat("panel", lambda nt: bsdf(nt, (0.16, 0.06, 0.025), 0.35)), "frame": mat("frame", lambda nt: bsdf(nt, (0.09, 0.035, 0.015), 0.4)),
     "barf": mat("barf", boards((0.15, 0.06, 0.02), (0.19, 0.075, 0.03), (0.05, 0.02, 0.01), 0.14, 1.5)), "top": mat("top", lambda nt: bsdf(nt, (0.10, 0.04, 0.015), 0.2)),
     "brass": mat("brass", lambda nt: bsdf(nt, (0.95, 0.65, 0.22), 0.25)), "lamp": mat("lamp", emis((1.0, 0.62, 0.28), 6)), "shade": mat("shade", lambda nt: bsdf(nt, (0.1, 0.25, 0.12), 0.4)),
     "beam": mat("beam", lambda nt: bsdf(nt, (0.07, 0.03, 0.015), 0.7)), "ceil": mat("ceil", lambda nt: bsdf(nt, (0.45, 0.33, 0.2), 0.9)),
     "beer": mat("beer", glass((0.85, 0.45, 0.06))), "foam": mat("foam", lambda nt: bsdf(nt, (0.95, 0.92, 0.85), 0.8)), "stool": mat("stool", lambda nt: bsdf(nt, (0.35, 0.06, 0.05), 0.5)),
     "barrel": mat("barrel", boards((0.32, 0.17, 0.07), (0.28, 0.14, 0.06), (0.06, 0.03, 0.01), 0.1, 3)), "iron": mat("iron", lambda nt: bsdf(nt, (0.06, 0.06, 0.07), 0.4)),
     "clockf": mat("clockf", lambda nt: bsdf(nt, (0.92, 0.88, 0.75), 0.6))}
GL = [mat(f"gl{i}", glass(c)) for i, c in enumerate(((0.1, 0.4, 0.15), (0.6, 0.25, 0.05), (0.5, 0.08, 0.06), (0.85, 0.7, 0.3), (0.2, 0.3, 0.6), (0.9, 0.9, 0.85)))]
FG = []
def box(loc, size, m, rot=(0, 0, 0), fg=False):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    (FG.append(o) if fg else None); return o
def cyl(loc, r, h, m, v=24, rot=(0, 0, 0), fg=False):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); (FG.append(o) if fg else None); return o
def sph(loc, r, m): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
# floor, walls, ceiling
box((0, 3, -0.05), (10, 12, 0.1), M["floor"]); box((0, 3, 3.55), (10, 12, 0.1), M["ceil"])
for y in (0.5, 2.2, 3.9, 5.6): box((0, y, 3.4), (10, 0.22, 0.25), M["beam"])
def wall(cx, cy, w, along_x=True):
    sz = (w, 0.2, 4.2) if along_x else (0.2, w, 4.2); box((cx, cy, 2), sz, M["wallv"])
    n = int(w / 1.0); s = -1 if (cx > 0 or cy > 5) else 1
    for k in range(n):   # panelled wainscot
        t = -w / 2 + (k + 0.5) * w / n
        if along_x: box((cx + t, cy - 0.11 * (1 if cy > 0 else -1), 0.6), (w / n - 0.12, 0.04, 0.9), M["panel"]); box((cx + t, cy - 0.12, 0.6), (w / n - 0.04, 0.02, 1.0), M["frame"])
        else: box((cx + 0.11 * (-1 if cx > 0 else 1), cy + t, 0.6), (0.04, w / n - 0.12, 0.9), M["panel"]); box((cx + 0.12 * (-1 if cx > 0 else 1), cy + t, 0.6), (0.02, w / n - 0.04, 1.0), M["frame"])
    if along_x: box((cx, cy - 0.13, 1.15), (w, 0.08, 0.08), M["brass"])
    else: box((cx + 0.13 * (-1 if cx > 0 else 1), cy, 1.15), (0.08, w, 0.08), M["brass"])
wall(0, 6.2, 10); wall(-4.2, 3, 12, False); wall(4.2, 3, 12, False)
# back bar: mirror, 3 shelves of bottles, clock, posters
box((0, 6.07, 2.3), (4.6, 0.03, 1.8), mat("mirror", emis((0.75, 0.45, 0.2), 0.35))); box((0, 6.06, 2.3), (4.8, 0.02, 2.0), M["frame"])
for z in (1.65, 2.2, 2.75):
    box((0, 5.93, z - 0.03), (4.6, 0.3, 0.05), M["frame"]); x = -2.2
    while x < 2.2:
        h = R.uniform(0.25, 0.38); m = R.choice(GL); cyl((x, 5.93, z + h * 0.4), R.uniform(0.04, 0.055), h * 0.8, m, 12); cyl((x, 5.93, z + h * 0.85), 0.018, h * 0.25, m, 8); x += R.uniform(0.12, 0.17)
cyl((2.95, 6.08, 2.7), 0.3, 0.06, M["frame"], 32, (math.pi / 2, 0, 0)); cyl((2.95, 6.05, 2.7), 0.26, 0.04, M["clockf"], 32, (math.pi / 2, 0, 0))
box((2.95, 6.02, 2.72), (0.02, 0.02, 0.2), M["iron"]); box((3.03, 6.02, 2.7), (0.16, 0.02, 0.02), M["iron"])
for x, z, pth in ((-3.0, 2.3, "poster1.png"), (-3.25, 1.85, None)):
    if pth:
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 6.055, z), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (0.62, 0.86, 1); o.data.materials.append(mat(pth, img(f"{HERE}/{pth}"))); box((x, 6.085, z), (0.7, 0.02, 0.94), M["frame"])
box((-4.07, 4.2, 2.1), (0.02, 0.6, 0.84), mat("p2", img(f"{HERE}/poster2.png")), (0, 0, math.pi / 2)) if False else None
bpy.ops.mesh.primitive_plane_add(size=1, location=(-4.08, 4.3, 2.1), rotation=(math.pi / 2, 0, math.pi / 2)); o = bpy.context.object; o.scale = (0.6, 0.84, 1); o.data.materials.append(mat("p2", img(f"{HERE}/poster2.png")))
bpy.ops.mesh.primitive_plane_add(size=1, location=(4.08, 4.0, 2.1), rotation=(math.pi / 2, 0, -math.pi / 2)); o = bpy.context.object; o.scale = (0.6, 0.84, 1); o.data.materials.append(mat("p3", img(f"{HERE}/poster3.png")))
# bar counter + rail + pumps + pints + stools
box((0, 4.65, 0.55), (6.4, 0.8, 1.1), M["barf"]); box((0, 4.6, 1.13), (6.7, 1.0, 0.08), M["top"]); cyl((0, 4.15, 0.18), 0.03, 6.4, M["brass"], 12, (0, math.pi / 2, 0))
for x in (-1.5, -0.95, 1.2):
    cyl((x, 4.45, 1.33), 0.035, 0.36, M["brass"], 12); box((x, 4.45, 1.62), (0.06, 0.06, 0.26), M["frame"]); sph((x, 4.45, 1.77), 0.04, M["brass"])
for x in (-2.4, 0.35, 2.3):
    cyl((x, 4.45, 1.27), 0.06, 0.2, M["beer"]); cyl((x, 4.45, 1.39), 0.062, 0.04, M["foam"])
for x in (-2.6, -1.7, 1.9, 2.8):
    cyl((x, 3.95, 0.78), 0.2, 0.07, M["stool"], 24); cyl((x, 3.95, 0.39), 0.035, 0.78, M["iron"], 10); cyl((x, 3.95, 0.3), 0.14, 0.02, M["iron"], 20)
# barrels + side table
for x, y, s in ((-3.6, 4.8, 1), (-3.65, 5.5, 1), (3.6, 1.6, 0.9)):
    cyl((x, y, 0.45 * s), 0.34 * s, 0.9 * s, M["barrel"], 24)
    for z in (0.15, 0.75): cyl((x, y, z * s), 0.35 * s, 0.05, M["iron"], 24)
cyl((3.0, 3.0, 0.76), 0.5, 0.06, M["top"]); cyl((3.0, 3.0, 0.38), 0.06, 0.76, M["frame"]); cyl((3.15, 3.05, 0.87), 0.05, 0.16, M["beer"])
# lamps: green shades, warm bulbs, real pools of light
for x, y in ((-1.7, 2.6), (1.7, 2.6), (0, 4.9), (-2.2, 5.3), (2.2, 5.3)):
    cyl((x, y, 3.15), 0.01, 0.5, M["iron"], 6); cyl((x, y, 2.88), 0.22, 0.12, M["shade"], 24); sph((x, y, 2.8), 0.08, M["lamp"])
    bpy.ops.object.light_add(type="SPOT", location=(x, y, 2.76)); L = bpy.context.object; L.data.energy = 260; L.data.spot_size = math.radians(95); L.data.spot_blend = 0.6; L.data.color = (1, 0.7, 0.4); L.data.shadow_soft_size = 0.2
    bpy.ops.object.light_add(type="POINT", location=(x, y, 3.0)); L = bpy.context.object; L.data.energy = 25; L.data.color = (1, 0.7, 0.4)
# foreground layer: table edge + pint + chair back, bottom-left, close to camera
cyl((-1.05, 0.75, 0.76), 0.62, 0.07, M["top"], 40, fg=True); cyl((-0.85, 0.55, 0.9), 0.075, 0.22, M["beer"], fg=True); cyl((-0.85, 0.55, 1.03), 0.077, 0.05, M["foam"], fg=True)
cyl((-1.2, 0.75, 0.85), 0.045, 0.12, M["clockf"], fg=True)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.2, 0.11, 0.06, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.35
bpy.ops.object.light_add(type="AREA", location=(0, -1.0, 2.2), rotation=(math.radians(80), 0, 0)); a = bpy.context.object; a.data.energy = 90; a.data.size = 4; a.data.color = (1, 0.82, 0.65)
bpy.ops.object.camera_add(location=(0.0, -0.35, 1.32), rotation=(math.radians(87.5), 0, 0)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 20
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 40)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5
PW, PH = 1404, 2496; r.resolution_x, r.resolution_y = PW, PH; r.resolution_percentage = int(os.environ.get("PCT", 100)); sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = -0.2
# projection map: floor point -> pixel, plus pixels per metre (height) at that spot
def proj(x, y, z):
    v = world_to_camera_view(sc, cam, __import__("mathutils").Vector((x, y, z))); return v.x * PW, (1 - v.y) * PH
spots = {}
for name, (x, y) in {"left": (-0.6, 2.2), "right": (0.75, 2.5), "keeper": (0.2, 5.1), "mid": (0.1, 2.3)}.items():
    fx, fy = proj(x, y, 0); _, hy = proj(x, y, 1.0); spots[name] = [fx, fy, fy - hy]
json.dump({"W": PW, "H": PH, "spots": spots}, open(f"{HERE}/plate.json", "w"))
for o in FG: o.hide_render = True
r.filepath = f"{HERE}/plate_bg.png"; bpy.ops.render.render(write_still=True)
if os.environ.get("FGL", "1") == "1":
    for o in bpy.data.objects:
        if o.type == "MESH": o.hide_render = o not in FG
    r.film_transparent = True; r.image_settings.color_mode = "RGBA"; r.filepath = f"{HERE}/plate_fg.png"; bpy.ops.render.render(write_still=True)
