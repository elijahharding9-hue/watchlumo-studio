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
b = M["moon"].node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = (0.85, 0.92, 1.0, 1); b.inputs["Emission Strength"].default_value = 2.2
for o in bpy.data.objects:
    if o.type == "LIGHT":
        if o.data.type == "AREA" and o.location.x < 0.5: o.data.energy = 700; o.data.color = (1.0, 0.88, 0.72)
        elif o.data.type == "AREA": o.data.energy = 220; o.data.color = (0.8, 0.85, 1.0)
        else: o.data.energy = 0
for o in bpy.data.objects:
    if o.type == "MESH" and o.data.materials and o.data.materials[0].name in ("shoe", "clothes") and o.location.z < 0.2: o.hide_render = True
cur = mat("curtain", srgb(214, 170, 70), 0.8)
for yy in (2.45, 3.95): box((0.08, yy, 1.5), (0.06, 0.38, 1.7), cur)
box((0.1, 3.2, 2.38), (0.04, 2.0, 0.04), M["frame"])
for k, (x, y, c) in enumerate(((1.15, 3.85, "poster2"), (1.05, 3.72, "box2"))): box((x, y, 0.66 + 0.03 * k), (0.12, 0.08, 0.06), M[c])
w.node_tree.nodes["Background"].inputs[0].default_value = (0.25, 0.3, 0.4, 1)
sc.view_settings.exposure = 0.55; sc.cycles.samples = 28
bpy.ops.object.camera_add(location=(3.35, 0.8, 1.3)); c = bpy.context.object; c.data.lens = 22; sc.camera = c
from mathutils import Vector
c.rotation_euler = (Vector((1.1, 2.9, 0.65)) - c.location).to_track_quat("-Z", "Y").to_euler()
r.resolution_x, r.resolution_y = 1080, 1920; r.filepath = "/home/claude/fg/bed_morning.png"; bpy.ops.render.render(write_still=True)
