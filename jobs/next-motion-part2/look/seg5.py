"""Part 2 ending (24.4-45s): the live feed under the bed (A: dark, B: second phone lit with the thing behind him),
POV of his phone showing the feed, and his face lit from behind for 'What do you do?'."""
import sys, os, math
W5 = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["feed", "pov", "face"]
src = open("/home/claude/p2/seg4.py").read().replace('W4 = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["wide", "thing", "buzz", "sil"]', 'W4 = []')
exec(src)
PH.hide_render = False
for c in PH.children_recursive: c.hide_render = False
place_phone(); set_face(FS); PHL.data.energy = 14
# the thing behind him: dark head lying on its side near the second phone, pale hand on the phone
P2 = bpy.data.objects["phone2"]; P2.location = (1.1, BY + 0.42, 0.012); P2.rotation_euler = (0, 0, R(35))
hand = [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0].name == "palehand"][0]; hand.location = (1.12, BY + 0.55, 0.05)
for o in bpy.data.objects:
    if o.type == "MESH" and o.data.materials and o.data.materials[0].name == "black" and abs(o.location.x - 0.3) < 0.01 and o.dimensions.x > 0.25: o.location.x = 0.4
eyeM2 = mat("eyes2", (0.9, 0.92, 1.0), 0.4, 0.0)
THING = box((0.85, BY + 0.42, 0.16), (0.3, 0.3, 0.3), M["black"])
EYES = []
for dy in (-0.07, 0.07):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(1.002, BY + 0.42 + dy, 0.19)); e = bpy.context.object; e.scale = (0.4, 1, 1.25); e.data.materials.append(eyeM2); EYES.append(e)
scr2 = [c for c in P2.children if c.type == "MESH" and c.data.dimensions.z < 0.001][0] if False else [c for c in P2.children if c.type == "MESH" and len(c.data.vertices) == 4][0]
L2 = light("POINT", (1.12, BY + 0.4, 0.1), 0.0, (0.6, 0.72, 1.0), 0.04)
def thing_on(on):
    scr2.data.materials[0] = M["phone"] if on else M["black"]; L2.data.energy = 14.0 if on else 0.0
    eyeM2.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.0 if on else 0.0
    eyeM2.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (0.9, 0.92, 1.0, 1)
sc.view_settings.exposure = 1.25
if "feed" in W5:
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.cycles.samples = int(os.environ.get("SAMP", 28))
    for k, on in (("feedA", False), ("feedB", True)):
        thing_on(on); sc.camera.location = Vector((BX + 1.9, BY + 0.05, 0.14)); look_at(sc.camera, (0.9, BY + 0.22, 0.17)); sc.camera.data.lens = 22
        sc.render.filepath = f"{D}/s5_{k}.png"; bpy.ops.render.render(write_still=True)
if "face" in W5:       # his face, the second phone's glow lighting him from behind
    thing_on(True); sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.cycles.samples = int(os.environ.get("SAMP", 28))
    PH.hide_render = True
    for c in PH.children_recursive: c.hide_render = True
    L2.data.energy = 14; PHL.data.energy = 8
    sc.camera.location = Vector((BX + 1.15, BY - 0.12, 0.12)); look_at(sc.camera, (HEAD[0], HEAD[1], 0.2)); sc.camera.data.lens = 28
    sc.render.filepath = f"{D}/s5_face.png"; bpy.ops.render.render(write_still=True)
if "pov" in W5:        # his phone showing the live feed of himself
    for k in ("feed",):
        m = mat("scr_" + k, (1, 1, 1), 0.3, img=f"{D}/scr_{k}.png"); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tex = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
        nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.9; SCR[k] = m
    PH.hide_render = False
    for c in PH.children_recursive: c.hide_render = False
    thing_on(False); pov(["feed"], "s5")
