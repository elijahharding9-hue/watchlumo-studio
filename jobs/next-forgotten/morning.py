"""Morning bedroom plate (no character) from the Part 2 room, lit as cold early daylight."""
import sys
sys.argv = ["x", "--", "none"]
exec(open("/home/claude/p2/look.py").read())
for o in list(bpy.data.objects):
    if o.name.startswith("you") or o.name.startswith("phone") or (o.parent and (o.parent.name.startswith("you") or o.parent.name.startswith("phone"))): o.hide_render = True
for o in bpy.data.objects:
    if o.parent and o.parent.parent and o.parent.parent.name.startswith("you"): o.hide_render = True
    if o.type == "MESH" and o.data.materials and o.data.materials[0].name in ("palehand",): o.hide_render = True
    if o.type == "LIGHT" and o.location.z < 0.5: o.hide_render = True
b = M["moon"].node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = (0.85, 0.92, 1.0, 1); b.inputs["Emission Strength"].default_value = 6
for o in bpy.data.objects:
    if o.type == "LIGHT":
        if o.data.type == "AREA" and o.location.x < 0.5: o.data.energy = 900; o.data.color = (0.85, 0.9, 1.0)
        elif o.data.type == "AREA": o.data.energy = 220; o.data.color = (0.8, 0.85, 1.0)
        else: o.data.energy = 0
w.node_tree.nodes["Background"].inputs[0].default_value = (0.25, 0.3, 0.4, 1)
sc.view_settings.exposure = 0.4; sc.cycles.samples = 28
bpy.ops.object.camera_add(location=(3.95, 0.25, 1.55), rotation=(math.radians(78), 0, math.radians(50))); c = bpy.context.object; c.data.lens = 16; sc.camera = c
r.resolution_x, r.resolution_y = 1080, 1920; r.filepath = "/home/claude/fg/bed_morning.png"; bpy.ops.render.render(write_still=True)
