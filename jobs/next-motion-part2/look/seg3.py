"""Part 2, 16-24.5s: 'Whispering' (flashback mouth close-up), 'hiding under their bed' (flashback pull-out),
'You didn't call anyone' (head shake, low angle), phone buzz + 'Motion detected' + 'Bedroom' (POV stills), shelf camera red light."""
import sys, os, math
WANT3 = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["mouth", "pull", "shake", "notif", "shelf"]
src = open("/home/claude/p2/seg2.py").read().replace('WANT = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["call", "side", "log", "who", "creep"]', 'WANT = []')
exec(src)
for k in ("notif", "notif2"):
    m = mat("scr_" + k, (1, 1, 1), 0.3, img=f"{D}/scr_{k}.png"); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tex = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
    nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.9; SCR[k] = m
if "notif" in WANT3: pov(["notif", "notif2"], "s3")
prone(); place_phone()
if "mouth" in WANT3:   # flashback: extreme close on a whispering mouth lit by a phone (face above frame)
    def mouth(t, u):
        set_face(FS if int(t * 9) % 2 == 0 else FT); PHL.data.energy = 16; PY["neck"].rotation_euler = (R(-50), 0, 0)
        hx, hy, hz = PY["neck"].matrix_world.translation
        sc.camera.location = Vector((hx + lerp(0.75, 0.62, u), hy + 0.1, 0.1)); look_at(sc.camera, (hx + 0.35, hy, 0.17)); sc.camera.data.lens = 40
    frames("fM", 1.0, mouth)
if "pull" in WANT3:    # flashback: pull back from the floor to reveal a kid under the bed
    def pull(t, u):
        set_face(FT); PHL.data.energy = 14; PY["neck"].rotation_euler = (R(-50), 0, 0)
        sc.camera.location = Vector((lerp(2.3, 3.4, u), lerp(BY - 0.2, BY - 0.6, u), lerp(0.18, 0.55, u))); look_at(sc.camera, (1.4, BY - 0.15, 0.2)); sc.camera.data.lens = lerp(30, 22, u)
    frames("fP", 2.1, pull)
if "shake" in WANT3:   # 'You didn't call anyone' - low angle, he shakes his head
    bpy.context.view_layer.update(); hx, hy, hz = PY["neck"].matrix_world.translation; PH.location = (hx + 0.4, hy - 0.2, 0.01); PH.rotation_euler = (0, 0, R(-30)); PH.hide_render = True
    for c in PH.children_recursive: c.hide_render = True
    def shake(t, u):
        set_face(FS); PHL.data.energy = 24 * (0.9 + 0.1 * math.sin(t * 23)); PY["neck"].rotation_euler = (R(-50), 0, R(18 * math.sin(t * 11) * max(0, 1 - t / 1.4)))
        sc.camera.location = Vector((lerp(2.3, 2.1, u), lerp(BY + 0.45, BY + 0.3, u), 0.12)); look_at(sc.camera, (1.6, BY - 0.12, 0.24)); sc.camera.data.lens = lerp(26, 32, u)
    frames("fK", 1.7, shake)
if "shelf" in WANT3:   # the bedroom camera on the shelf, red light on
    sc.cycles.samples = 24; sc.render.resolution_x, sc.render.resolution_y = 720, 1280
    bpy.context.view_layer.update(); cw = CAM.matrix_world.translation.copy(); fwd = CAM.matrix_world.to_3x3() @ Vector((0, -1, 0)); fwd.z = 0; fwd.normalize()
    print("FWD", fwd, [ (c.name, tuple(round(v,3) for v in c.matrix_world.translation)) for c in CAM.children])
    sc.camera.location = cw + fwd * 0.7 + Vector((0, 0, -0.1)); look_at(sc.camera, cw); sc.camera.data.lens = 50
    sc.render.filepath = f"{D}/s3_shelf.png"; bpy.ops.render.render(write_still=True)
