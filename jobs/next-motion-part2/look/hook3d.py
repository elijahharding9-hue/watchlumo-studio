"""Hook v3 3D shots: cold-open CCTV feed (still), 3D dial over-the-shoulder (5 screen stills), whisper close-up with a real camera move (frames)."""
import sys, math, os
SH_ = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["cold", "dial", "wh"]
exec(open("/home/claude/p2/anim.py").read().replace('SHOTS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["B", "D"]', 'SHOTS = []'))
from mathutils import Vector, Matrix
FT = mat("face_talk", (1, 1, 1), 0.6, img=f"{D}/face_talk.png")
SCR = {k: mat("scr_" + k, (1, 1, 1), 0.3, img=f"{D}/scr_{k}.png") for k in ("s0", "s1", "s2", "s3", "s4")}
for k, m in SCR.items():   # make screens glow
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tex = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]; nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.9
scr_plane = [c for c in PH.children if c.type == "MESH" and c.data.materials[0].name.startswith("phonescr")][0]
def prone():
    pose_B(3.0); YOU.location = (BX - 0.45, BY - 0.15, 0.14); YOU.rotation_euler = (R(90), 0, R(90)); PY["neck"].rotation_euler = (R(-50), 0, 0)
    for nm in ("L", "R"): PY["arm" + nm].rotation_euler = (R(-150), 0, 0)
    bpy.context.view_layer.update()
def look_at(cam, tgt):
    d = Vector(tgt) - cam.location; cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
def hold_phone():
    """Phone held out in front of the face, screen toward the eyes (POV)."""
    hx, hy, hz = PY["neck"].matrix_world.translation; eye = Vector((hx + 0.46, hy, hz + 0.2)); p = Vector((hx + 0.8, hy, hz + 0.06))
    n = (eye - p).normalized(); up = Vector((0, 0, 1)).cross(n).cross(n) * -1; up.normalize(); rt = up.cross(n)
    m = Matrix((rt, up, n)).transposed().to_4x4(); m.translation = p; PH.matrix_world = m; PH.scale = (1.6, 1.6, 1.6); PHL.location = p + n * 0.1; PHL.data.energy = 5
    if "hands_done" not in PH:
        PH["hands_done"] = 1
        for sx in (-1, 1):
            box((sx * 0.026, -0.025, -0.022), (0.05, 0.1, 0.022), M["skin"], parent=PH)                      # palm behind the phone
            for j in range(3): box((sx * 0.044, -0.045 + j * 0.03, -0.004), (0.012, 0.024, 0.026), M["skin"], parent=PH)   # fingers wrapping the edge
            box((sx * 0.035, -0.095, -0.035), (0.07, 0.05, 0.05), M["hood"], parent=PH)                       # sleeve cuff
        th = box((0.02, -0.045, 0.011), (0.014, 0.036, 0.01), M["skin"], parent=PH); th.rotation_euler = (0, 0, 0.45)   # thumb on the screen
    return eye, p
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
if "cold" in SH_:
    prone(); place_phone(); set_face(FS)
    cam_set((BX + 1.75, BY - 0.33, 0.12), (89, 0, 82), 30); sc.cycles.samples = 24
    sc.view_settings.exposure = 1.6; sc.render.filepath = f"{D}/h_cold.png"; bpy.ops.render.render(write_still=True)
    sc.view_settings.exposure = 1.1
if "dial" in SH_:
    prone(); YOU.location = (BX - 0.85, BY - 0.15, 0.14); bpy.context.view_layer.update(); eye, p = hold_phone(); set_face(FS); sc.cycles.samples = 20
    for nm, sy in (("L", 1), ("R", -1)): PY["arm" + nm].rotation_euler = (R(-160), R(sy * 12), 0)
    for k in ("s0", "s1", "s2", "s3", "s4"):
        scr_plane.data.materials[0] = SCR[k]
        PHL.location = eye + Vector((0, 0.15, 0.05)); PHL.data.energy = 1.2
        sc.camera.location = eye; look_at(sc.camera, p + Vector((0, 0, 0.02))); sc.camera.data.lens = 26; sc.render.filepath = f"{D}/h_dial_{k}.png"; bpy.ops.render.render(write_still=True)
if "wh" in SH_:
    prone(); place_phone(); sc.cycles.samples = 12; sc.render.resolution_x, sc.render.resolution_y = 540, 960
    PH.hide_render = True
    for c in PH.children_recursive: c.hide_render = True
    os.makedirs(f"{D}/fW", exist_ok=True); N = int(3.2 * 24)
    for f in range(N):
        if os.path.exists(f"{D}/fW/{f:04d}.png"): continue
        t = f / 24; u = ease(t / 3.2)
        talk = 1.1 < t < 2.8 and int(t * 8) % 2 == 0; set_face(FS if talk else FT)
        look = ease((t - 2.4) / 0.6) if t > 2.4 else 0.0   # glance toward the door at the end
        PY["neck"].rotation_euler = (R(-50), R(0), R(-28 * look)); PHL.data.energy = 24 * (0.9 + 0.1 * math.sin(t * 23))
        a = lerp(-38, 8, u); rr = lerp(1.25, 0.8, u); fx, fy = BX + 0.2, BY - 0.15   # orbit around the face, pushing in
        cam_set((fx + rr * math.cos(R(a)), fy + rr * math.sin(R(a)), lerp(0.2, 0.12, u)), (lerp(84, 89, u), 0, 90 + a), lerp(22, 28, u))
        sc.render.filepath = f"{D}/fW/{f:04d}.png"; bpy.ops.render.render(write_still=True)
