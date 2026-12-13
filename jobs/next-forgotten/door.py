import sys, math
sys.argv = ["x", "--", "none"]
exec(open("/home/claude/v3d/sun.py").read())
from mathutils import Vector
X = 0; FY = -11 + 3.02
def ctr(o): return sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
door = [o for o in bpy.data.objects if o.type == "MESH" and (ctr(o) - Vector((X, FY, 1.1))).length < 0.06]
print("DOOR", [o.name for o in door])
# warm hallway behind the door + porch light + a doormat and plant pots
HALL = box((X, FY + 0.01, 1.1), (0.98, 0.02, 2.18), mat("hall", (0.85, 0.5, 0.22), 0.6, 0.55)); box((X, FY + 0.35, 0.02), (1.2, 0.6, 0.03), mat("mat", (0.35, 0.2, 0.12)))
for sx in (-1, 1): cyl((X + sx * 0.9, FY + 0.35, 0.25), 0.22, 0.5, M["pot"]); blob((X + sx * 0.9, FY + 0.35, 0.65), 0.3, M["plant"])
bpy.ops.object.light_add(type="POINT", location=(X + 0.75, FY + 0.25, 2.3)); pl = bpy.context.object; pl.data.energy = 25; pl.data.color = (1, 0.75, 0.45)
box((X + 0.75, FY + 0.06, 2.3), (0.12, 0.1, 0.18), mat("lamp", (1, 0.8, 0.5), 0.4, 3))
def render(name, open_):
    for o in door: o.hide_render = open_
    HALL.hide_render = not open_
    light_mode("golden"); SUNDISC.hide_render = True
    bpy.ops.object.camera_add(location=(X + 0.5, FY + 1.9, 1.15)); c = bpy.context.object; c.data.lens = 15; sc.camera = c
    c.rotation_euler = (Vector((X, FY, 1.15)) - c.location).to_track_quat("-Z", "Y").to_euler()
    r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = 100; sc.cycles.samples = 20; r.filepath = f"/home/claude/fg/{name}.png"; bpy.ops.render.render(write_still=True)
render("door_closed", False); render("door_open", True)
