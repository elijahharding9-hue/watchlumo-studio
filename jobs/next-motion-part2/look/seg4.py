"""Fix pass shots: wide 'your address' push (fA), POV from the dark corner on 'From who?' (fT),
phone buzzing on the floor (fZ), silhouette flashback (fM2 mouth, fP2 pull-out)."""
import sys, os, math
W4 = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["wide", "thing", "buzz", "sil"]
src = open("/home/claude/p2/seg3.py").read().replace('WANT3 = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["mouth", "pull", "shake", "notif", "shelf"]', 'WANT3 = []')
exec(src)
prone(); place_phone()
bpy.context.view_layer.update(); hx, hy, hz = PY["neck"].matrix_world.translation; HEAD = (hx + 0.25, hy, 0.24)
if "wide" in W4:    # 'We already got a call from your address' - wide from the doorway floor, pushing in on the bed
    def wide(t, u):
        set_face(FS); PHL.data.energy = 14
        sc.camera.location = Vector((lerp(3.9, 3.2, u), lerp(0.5, 1.05, u), lerp(0.55, 0.3, u))); look_at(sc.camera, (1.55, BY - 0.15, 0.25)); sc.camera.data.lens = lerp(20, 26, u)
    frames("fA", 1.6, wide)
if "thing" in W4:   # 'From who?' - seen from the dark corner under the bed, looking at him
    def thing(t, u):
        set_face(FS if int(t * 8) % 2 == 0 and t < 0.6 else FT); PHL.data.energy = 14
        sc.camera.location = Vector((lerp(3.4, 3.0, u), BY - 0.2, 0.1)); look_at(sc.camera, (1.4, BY - 0.15, 0.2)); sc.camera.data.lens = lerp(34, 40, u)
    frames("fT", 1.0, thing)
if "buzz" in W4:    # 'Your phone buzzes' - phone on the floor by his face, vibrating, screen lights up
    PH.hide_render = False; PH.location = (hx + 0.42, hy - 0.08, 0.012); PH.rotation_euler = (0, 0, R(15))
    for c in PH.children:
        if c.type == "MESH" and c.data.materials and c.data.materials[0].name.startswith("phonescr"): c.data.materials[0] = SCR["notif"]
    base = PH.location.copy()
    def buzz(t, u):
        set_face(FS); on = (t % 0.5) < 0.32
        PH.location = base + Vector(((0.004 * math.sin(t * 90)) if on else 0, (0.004 * math.cos(t * 77)) if on else 0, 0)); PH.rotation_euler = (0, 0, R(15 + (3 * math.sin(t * 60) if on else 0)))
        PHL.location = (base.x, base.y, 0.1); PHL.data.energy = 10
        sc.camera.location = Vector((lerp(base.x + 0.4, base.x + 0.3, u), base.y - 0.35, 0.1)); look_at(sc.camera, (base.x - 0.05, base.y + 0.02, 0.05)); sc.camera.data.lens = 26
    frames("fZ", 1.5, buzz)
if "sil" in W4:     # flashback: a faceless dark kid (silhouette) under the bed
    PH.hide_render = False; place_phone(); PY["face"].hide_render = True
    dark = mat("silk", (0.05, 0.05, 0.06), 0.6)
    for o in YOU.children_recursive:
        if o.type == "MESH" and o != PY["face"]: o.data.materials[0] = dark
    def m2(t, u):
        PHL.data.energy = 16; PY["neck"].rotation_euler = (R(-50), 0, R(5 * math.sin(t * 3)))
        sc.camera.location = Vector((lerp(BX + 1.3, BX + 1.0, u), BY - 0.12, 0.12)); look_at(sc.camera, (HEAD[0], HEAD[1], 0.2)); sc.camera.data.lens = lerp(26, 30, u)
    frames("fM2", 1.0, m2)
    sc.view_settings.exposure = 0.8
    def p2(t, u):
        PHL.data.energy = 14
        sc.camera.location = Vector((lerp(2.3, 3.4, u), lerp(BY - 0.2, BY - 0.6, u), lerp(0.18, 0.5, u))); look_at(sc.camera, (1.4, BY - 0.15, 0.2)); sc.camera.data.lens = lerp(30, 22, u)
    frames("fP2", 2.1, p2)
