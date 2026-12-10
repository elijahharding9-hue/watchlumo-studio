"""Genetics lab, rendered once as a plate (+ foreground layer + projection map incl. the big screen's corners for 2D DNA overlays)."""
import bpy, math, random, os, json, mathutils
from bpy_extras.object_utils import world_to_camera_view
HERE = "/home/claude/v3d"; R = random.Random(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, fn):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(fn(nt).outputs[0], o.inputs[0]); return m
def bsdf(nt, col, rough=0.5, metal=0.0):
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal; return b
def emis(col, k):
    def f(nt): e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = col + (1,); e.inputs["Strength"].default_value = k; return e
    return f
def tiles(nt):
    tc = nt.nodes.new("ShaderNodeTexCoord"); b = nt.nodes.new("ShaderNodeTexBrick"); b.offset = 0; b.inputs["Scale"].default_value = 1.2; b.inputs["Brick Width"].default_value = 1; b.inputs["Row Height"].default_value = 1
    b.inputs["Mortar Size"].default_value = 0.01; b.inputs["Color1"].default_value = (0.55, 0.6, 0.64, 1); b.inputs["Color2"].default_value = (0.5, 0.55, 0.6, 1); b.inputs["Mortar"].default_value = (0.3, 0.33, 0.36, 1)
    nt.links.new(tc.outputs["Object"], b.inputs["Vector"]); s = bsdf(nt, (1, 1, 1), 0.18); nt.links.new(b.outputs["Color"], s.inputs["Base Color"]); return s
def glass(nt):
    g = nt.nodes.new("ShaderNodeBsdfGlass"); g.inputs["Color"].default_value = (0.85, 1.0, 0.97, 1); g.inputs["Roughness"].default_value = 0.02
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.25; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(g.outputs[0], mx.inputs[2]); return mx
M = {"floor": mat("floor", tiles), "wall": mat("wall", lambda nt: bsdf(nt, (0.55, 0.62, 0.68), 0.6)), "wall2": mat("wall2", lambda nt: bsdf(nt, (0.12, 0.42, 0.45), 0.5)),
     "panel": mat("panel", emis((0.85, 0.95, 1.0), 1.6)), "screen": mat("screen", emis((0.02, 0.08, 0.16), 1.0)), "frame": mat("frame", lambda nt: bsdf(nt, (0.1, 0.11, 0.13), 0.4)),
     "bench": mat("bench", lambda nt: bsdf(nt, (0.9, 0.92, 0.94), 0.35)), "top": mat("top", lambda nt: bsdf(nt, (0.15, 0.17, 0.2), 0.25)), "steel": mat("steel", lambda nt: bsdf(nt, (0.6, 0.62, 0.65), 0.25, 1.0)),
     "glass": mat("glass", glass), "mint": mat("mint", emis((0.3, 1.0, 0.7), 4)), "pink": mat("pink", emis((1.0, 0.35, 0.6), 4)), "amber": mat("amber", emis((1.0, 0.65, 0.2), 4)),
     "stripe": mat("stripe", emis((0.2, 0.9, 0.85), 3)), "hay": mat("hay", lambda nt: bsdf(nt, (0.75, 0.6, 0.3), 0.9))}
FG = []
def add(o, m, fg=False): o.data.materials.append(m); (FG.append(o) if fg else None); return o
def box(loc, size, m, fg=False, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(scale=True); return add(o, m, fg)
def cyl(loc, r, h, m, fg=False, v=16): bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc); o = bpy.context.object; bpy.ops.object.shade_smooth(); return add(o, m, fg)
# room
box((0, 3, -0.05), (10, 12, 0.1), M["floor"]); box((0, 3, 3.3), (10, 12, 0.1), M["wall"])
box((0, 6.2, 1.6), (10, 0.2, 3.4), M["wall"]); box((-4.2, 3, 1.6), (0.2, 12, 3.4), M["wall2"]); box((4.2, 3, 1.6), (0.2, 12, 3.4), M["wall"])
box((0, 6.09, 0.55), (10, 0.03, 1.1), M["wall2"]); box((0, 6.07, 1.12), (10, 0.04, 0.05), M["stripe"])
for x in (-2.4, 0, 2.4):
    for y in (1.5, 4.0): box((x, y, 3.23), (1.4, 0.5, 0.04), M["panel"])
# big wall screen (DNA goes here in 2D) + side screens
box((-1.0, 6.08, 1.9), (2.9, 0.05, 1.7), M["frame"]); box((-1.0, 6.05, 1.9), (2.75, 0.03, 1.55), M["screen"])
for x, z in ((2.4, 2.4), (0.95, 2.4)): box((x, 6.06, z), (1.1, 0.04, 0.62), M["frame"]); box((x, 6.035, z), (1.0, 0.02, 0.52), M["screen"])
# glass enclosure on the right (pup room): floor hay, glass walls
box((2.4, 4.4, 0.02), (1.8, 2.6, 0.04), M["hay"])
for (x, y, sx, sy) in ((1.5, 4.4, 0.03, 2.6), (2.4, 3.1, 1.8, 0.03)): box((x, y, 1.2), (sx, sy, 2.4), M["glass"]); box((x, y, 2.42), (max(sx, 0.06), max(sy, 0.06), 0.05), M["frame"])
# benches with glowing test tubes, a microscope
def bench(x, y, w, fg=False):
    box((x, y, 0.45), (w, 0.7, 0.9), M["bench"], fg); box((x, y, 0.92), (w + 0.06, 0.76, 0.05), M["top"], fg)
    for k in range(int(w / 0.18)):
        cyl((x - w / 2 + 0.15 + k * 0.18, y - 0.1, 1.04), 0.03, 0.2, R.choice((M["mint"], M["pink"], M["amber"])), fg, 10)
    box((x - w / 2 + 0.25 + 0.4, y + 0.12, 1.0), (0.9, 0.12, 0.06), M["steel"], fg)
bench(-2.6, 4.6, 2.2); bench(-0.6, 4.3, 1.6)
bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.12, depth=0.35, location=(0.0, 4.35, 1.12)); add(bpy.context.object, M["steel"])
bench(-1.9, 0.9, 1.5, fg=True)   # foreground bench edge, bottom-left
# DNA-helix sculpture strip and posters? keep it clean: cables + cabinet
box((3.9, 5.6, 1.0), (0.5, 0.7, 2.0), M["steel"]); box((3.64, 5.6, 1.6), (0.02, 0.5, 0.06), M["mint"]); box((3.64, 5.6, 1.3), (0.02, 0.5, 0.06), M["amber"])
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.6, 0.7, 0.8, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.12
for x, y in ((-2.4, 1.5), (0, 1.5), (2.4, 1.5), (-2.4, 4.0), (0, 4.0), (2.4, 4.0)):
    bpy.ops.object.light_add(type="AREA", location=(x, y, 3.15)); L = bpy.context.object; L.data.energy = 22; L.data.size = 1.2; L.data.color = (0.9, 0.97, 1.0)
bpy.ops.object.light_add(type="POINT", location=(-1.0, 5.4, 1.9)); L = bpy.context.object; L.data.energy = 60; L.data.color = (0.3, 0.8, 1.0)
bpy.ops.object.camera_add(location=(0.15, -0.45, 1.3), rotation=(math.radians(88.5), 0, 0)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 17
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 40)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5
PW, PH = 1404, 2496; r.resolution_x, r.resolution_y = PW, PH; r.resolution_percentage = int(os.environ.get("PCT", 100)); sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = float(os.environ.get("EXP", -0.2))
def proj(x, y, z): v = world_to_camera_view(sc, cam, mathutils.Vector((x, y, z))); return v.x * PW, (1 - v.y) * PH
spots = {}
for name, (x, y) in {"sci_l": (-1.2, 2.6), "sci_r": (0.9, 2.4), "pen": (2.4, 4.3), "mid": (0.3, 2.4)}.items():
    fx, fy = proj(x, y, 0); _, hy = proj(x, y, 1.0); spots[name] = [fx, fy, fy - hy]
scr = [proj(-1.0 - 1.375, 6.03, 1.9 + 0.775), proj(-1.0 + 1.375, 6.03, 1.9 - 0.775)]
json.dump({"W": PW, "H": PH, "spots": spots, "screen": [scr[0][0], scr[0][1], scr[1][0], scr[1][1]]}, open(f"{HERE}/lab.json", "w"))
for o in FG: o.hide_render = True
r.filepath = f"{HERE}/lab_bg.png"; bpy.ops.render.render(write_still=True)
for o in bpy.data.objects:
    if o.type == "MESH": o.hide_render = o not in FG
r.film_transparent = True; r.image_settings.color_mode = "RGBA"; r.filepath = f"{HERE}/lab_fg.png"; bpy.ops.render.render(write_still=True)
