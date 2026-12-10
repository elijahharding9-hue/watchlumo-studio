"""Snowy pine forest at night, rendered once as a plate (+ foreground layer + projection map). VAR=secret adds a fence, floodlight and a TOP SECRET sign."""
import bpy, math, random, os, json, mathutils
from bpy_extras.object_utils import world_to_camera_view
HERE = "/home/claude/v3d"; VAR = os.environ.get("VAR", "plain"); R = random.Random(11)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, fn):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(fn(nt).outputs[0], o.inputs[0]); return m
def bsdf(nt, col, rough=0.6):
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough; return b
def emis(col, k):
    def f(nt): e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = col + (1,); e.inputs["Strength"].default_value = k; return e
    return f
def snow(nt):
    tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3; nz.inputs["Detail"].default_value = 6
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.62, 0.7, 0.85, 1); cr.color_ramp.elements[1].color = (0.9, 0.94, 1.0, 1); nt.links.new(nz.outputs["Fac"], cr.inputs[0])
    s = bsdf(nt, (1, 1, 1), 0.7); nt.links.new(cr.outputs[0], s.inputs["Base Color"]); bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = 0.35
    nt.links.new(nz.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs[0], s.inputs["Normal"]); return s
M = {"snow": mat("snow", snow), "pine": mat("pine", lambda nt: bsdf(nt, (0.03, 0.12, 0.08), 0.8)), "pine2": mat("pine2", lambda nt: bsdf(nt, (0.05, 0.16, 0.1), 0.8)),
     "cap": mat("cap", lambda nt: bsdf(nt, (0.85, 0.9, 1.0), 0.7)), "bark": mat("bark", lambda nt: bsdf(nt, (0.12, 0.07, 0.04), 0.9)), "rock": mat("rock", lambda nt: bsdf(nt, (0.2, 0.21, 0.26), 0.8)),
     "moon": mat("moon", emis((0.85, 0.92, 1.0), 6)), "metal": mat("metal", lambda nt: bsdf(nt, (0.35, 0.37, 0.4), 0.4)), "lamp": mat("lamp", emis((1.0, 0.85, 0.6), 20)),
     "sign": mat("sign", lambda nt: bsdf(nt, (0.85, 0.15, 0.1), 0.5))}
FG = []
def add(o, m, fg=False): o.data.materials.append(m); (FG.append(o) if fg else None); return o
def cone(loc, r, h, m, fg=False): bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=r, depth=h, location=loc); o = bpy.context.object; bpy.ops.object.shade_smooth(); return add(o, m, fg)
def cyl(loc, r, h, m, fg=False): bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=h, location=loc); return add(bpy.context.object, m, fg)
def box(loc, size, m, fg=False):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(scale=True); return add(o, m, fg)
def pine(x, y, s, fg=False):
    cyl((x, y, 0.6 * s), 0.18 * s, 1.2 * s, M["bark"], fg); g = R.choice((M["pine"], M["pine2"]))
    for k, (r, z) in enumerate(((1.5, 1.6), (1.2, 2.6), (0.9, 3.5), (0.6, 4.3))):
        cone((x, y, z * s), r * s, 1.5 * s, g, fg); cone((x + 0.05 * s, y - 0.05 * s, (z + 0.42) * s), r * 0.62 * s, 0.7 * s, M["cap"], fg)
# ground with soft drifts
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 25, 0)); g = bpy.context.object
bpy.ops.object.modifier_add(type="SUBSURF"); g.modifiers[0].levels = 5; g.modifiers[0].subdivision_type = "SIMPLE"
tex = bpy.data.textures.new("drift", "CLOUDS"); tex.noise_scale = 4.0; bpy.ops.object.modifier_add(type="DISPLACE"); g.modifiers[1].texture = tex; g.modifiers[1].strength = 0.5
bpy.ops.object.shade_smooth(); add(g, M["snow"])
# forest: clearing around (0, 5); trees fill the rest, deep into the distance
for k in range(190):
    x = R.uniform(-22, 22); y = R.uniform(3, 45)
    if abs(x) < 2.6 + y * 0.08 and y < 14: continue
    pine(x, y, R.uniform(0.9, 1.7))
for x, y, s in ((-2.3, 1.7, 1.3), (2.6, 1.5, 1.35)): pine(x, y, s, fg=True)   # foreground framing trees
for x, y, s in ((-1.6, 3.2, 0.5), (2.1, 6.5, 0.7), (-2.8, 8.0, 0.6)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=s, location=(x, y, s * 0.3)); o = bpy.context.object; o.scale = (1.3, 1, 0.7); bpy.ops.object.shade_smooth(); add(o, M["rock"]); cone((x, y, s * 0.75), s * 1.0, s * 0.35, M["cap"])
if VAR == "secret":
    for k in range(9):
        x = -6 + k * 1.5; cyl((x, 7.5, 1.2), 0.05, 2.4, M["metal"])
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x + 0.75, 7.5, 1.2), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (1.5, 2.2, 1)
        wm = bpy.data.materials.new("mesh"); wm.use_nodes = True; nt = wm.node_tree; nt.nodes.clear(); out = nt.nodes.new("ShaderNodeOutputMaterial")
        bk = nt.nodes.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = 30; bk.inputs["Mortar Size"].default_value = 0.08; bk.inputs["Brick Width"].default_value = 0.5; bk.inputs["Row Height"].default_value = 0.5
        tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mtl = nt.nodes.new("ShaderNodeBsdfPrincipled"); mtl.inputs["Base Color"].default_value = (0.5, 0.52, 0.55, 1); mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(bk.outputs["Fac"], mx.inputs[0]); nt.links.new(mtl.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); o.data.materials.append(wm)
    box((1.6, 7.42, 1.5), (1.3, 0.05, 0.8), M["sign"])
    bpy.ops.object.text_add(location=(1.6, 7.38, 1.5), rotation=(math.pi / 2, 0, 0)); t = bpy.context.object; t.data.body = "TOP SECRET"; t.data.align_x = "CENTER"; t.data.align_y = "CENTER"; t.data.size = 0.24
    t.data.materials.append(mat("white", emis((1, 1, 1), 1.5)))
    cyl((-4.5, 7.6, 2.0), 0.06, 4.0, M["metal"]); box((-4.5, 7.4, 4.0), (0.5, 0.3, 0.35), M["lamp"])
    bpy.ops.object.light_add(type="SPOT", location=(-4.5, 7.2, 3.9), rotation=(math.radians(35), 0, math.radians(200))); L = bpy.context.object; L.data.energy = 1500; L.data.color = (1, 0.85, 0.6); L.data.spot_size = math.radians(70)
# moon + light
bpy.ops.mesh.primitive_uv_sphere_add(radius=4, location=(9, 90, 32)); add(bpy.context.object, M["moon"])
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(62), 0, math.radians(165))); s = bpy.context.object; s.data.energy = 2.2; s.data.color = (0.65, 0.78, 1.0)
bpy.ops.object.light_add(type="AREA", location=(0, -2, 4), rotation=(math.radians(70), 0, 0)); a = bpy.context.object; a.data.energy = 250; a.data.size = 6; a.data.color = (0.7, 0.8, 1.0)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]
gr = nt.nodes.new("ShaderNodeTexGradient"); tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, math.pi / 2, 0)
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.12, 0.2, 0.42, 1); cr.color_ramp.elements[1].position = 0.55; cr.color_ramp.elements[1].color = (0.01, 0.02, 0.07, 1)
nt.links.new(tc.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0]); nt.links.new(gr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.0
bpy.ops.mesh.primitive_cube_add(location=(0, 30, 6)); fogb = bpy.context.object; fogb.scale = (40, 24, 8)
fm = bpy.data.materials.new("fog"); fm.use_nodes = True; fnt = fm.node_tree; fnt.nodes.clear(); fo = fnt.nodes.new("ShaderNodeOutputMaterial"); vs = fnt.nodes.new("ShaderNodeVolumeScatter")
vs.inputs["Density"].default_value = float(os.environ.get("FOG", 0.03)); vs.inputs["Color"].default_value = (0.6, 0.72, 1.0, 1); fnt.links.new(vs.outputs[0], fo.inputs["Volume"]); fogb.data.materials.append(fm)
bpy.ops.object.camera_add(location=(0.0, -0.6, 1.05), rotation=(math.radians(88.5), 0, 0)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 22
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 40)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
sc.cycles.volume_bounces = 0; sc.cycles.volume_step_rate = 4
PW, PH = 1404, 2496; r.resolution_x, r.resolution_y = PW, PH; r.resolution_percentage = int(os.environ.get("PCT", 100)); sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = float(os.environ.get("EXP", 0.0))
def proj(x, y, z): v = world_to_camera_view(sc, cam, mathutils.Vector((x, y, z))); return v.x * PW, (1 - v.y) * PH
spots = {}
for name, (x, y) in {"wolf": (0.2, 4.0), "near": (0.0, 2.2), "far": (0.6, 9.0), "pack": (0.0, 9.5), "left": (-1.0, 4.2), "right": (1.2, 4.6)}.items():
    fx, fy = proj(x, y, 0); _, hy = proj(x, y, 1.0); spots[name] = [fx, fy, fy - hy]
json.dump({"W": PW, "H": PH, "spots": spots}, open(f"{HERE}/forest_{VAR}.json", "w"))
for o in FG: o.hide_render = True
r.filepath = f"{HERE}/forest_{VAR}_bg.png"; bpy.ops.render.render(write_still=True)
for o in bpy.data.objects:
    if o.type in ("MESH", "FONT"): o.hide_render = o not in FG
r.film_transparent = True; r.image_settings.color_mode = "RGBA"; r.filepath = f"{HERE}/forest_{VAR}_fg.png"; bpy.ops.render.render(write_still=True)
