"""Part 3 night plates from Part 2's bedroom, no character: under the bed (copy's phone glowing) + bedroom wide."""
import sys, math
sys.argv = ["x", "--", "none"]
exec(open("/home/claude/p2/look.py").read())
from mathutils import Vector
for o in list(bpy.data.objects):
    nm = o.name; par = o.parent
    chain = [nm] + ([par.name] if par else []) + ([par.parent.name] if par and par.parent else [])
    if any(c.startswith("you") or c == "phone" for c in chain): o.hide_render = True
for o in bpy.data.objects:
    if o.type == "MESH" and o.data.materials and o.data.materials[0].name == "palehand": o.hide_render = True
    if o.type == "LIGHT" and o.location.z < 0.5 and o.location.x > 0.9: o.data.energy = 0     # the hidden kid's phone light
P2 = bpy.data.objects["phone2"]; P2.location = (1.35, BY - 0.05, 0.012); P2.rotation_euler = (0, 0, 0.4)
bpy.ops.object.light_add(type="POINT", location=(1.35, BY - 0.05, 0.12)); L = bpy.context.object; L.data.energy = 9; L.data.color = (0.6, 0.72, 1.0); L.data.shadow_soft_size = 0.05
sc.cycles.samples = 24; sc.view_settings.exposure = 1.2
def cam(name, loc, look, lens, res=(1080, 1920)):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lens; sc.camera = c
    c.rotation_euler = (Vector(look) - c.location).to_track_quat("-Z", "Y").to_euler()
    r.resolution_x, r.resolution_y = res; r.filepath = f"/home/claude/p3/{name}.png"; bpy.ops.render.render(write_still=True)
cam("under", (BX + 1.75, BY - 0.05, 0.13), (1.0, BY - 0.05, 0.14), 24)
L.data.energy = 0; P2.hide_render = True
for c in P2.children: c.hide_render = True
cam("room", (3.95, 0.25, 1.6), (1.2, 2.6, 0.5), 16)
