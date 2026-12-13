"""Part 2, seconds 8-16. Shots: call screen POV stills, side-profile dolly, call-log stills, 'from who' push-in, creeping floor dolly into the dark."""
import sys, os, math
WANT = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["call", "side", "log", "who", "creep"]
src = open("/home/claude/p2/hook3d.py").read().replace('SH_ = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["cold", "dial", "wh"]', 'SH_ = []')
exec(src)
for k in [f"call{s}" for s in (6, 7, 8, 9, 10)] + ["recents"]:
    m = mat("scr_" + k, (1, 1, 1), 0.3, img=f"{D}/scr_{k}.png"); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tex = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
    nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.9; SCR[k] = m
# second phone stays OFF in this part (it lights up later)
for o in bpy.data.objects:
    if o.type == "LIGHT" and o.location.x < 0.7 and o.location.z < 0.2: o.data.energy = 0
for c in bpy.data.objects["phone2"].children:
    if c.type == "MESH" and c.data.materials[0].name.startswith("phonescr"): c.data.materials[0] = M["black"]
def pov(keys, prefix):
    prone(); YOU.location = (BX - 0.85, BY - 0.15, 0.14); bpy.context.view_layer.update(); eye, p = hold_phone(); set_face(FS); sc.cycles.samples = 20
    for nm, sy in (("L", 1), ("R", -1)): PY["arm" + nm].rotation_euler = (R(-160), R(sy * 12), 0)
    sc.render.resolution_x, sc.render.resolution_y = 720, 1280
    for k in keys:
        PHL.location = eye + Vector((0, 0.15, 0.05)); PHL.data.energy = 1.2
        scr_plane.data.materials[0] = SCR[k]; sc.camera.location = eye; look_at(sc.camera, p + Vector((0, 0, 0.02))); sc.camera.data.lens = 30
        sc.render.filepath = f"{D}/{prefix}_{k}.png"; bpy.ops.render.render(write_still=True)
    PH.scale = (1, 1, 1)
def frames(name, dur, fn, face=None):
    os.makedirs(f"{D}/{name}", exist_ok=True); N = int(dur * 24); sc.cycles.samples = 12; sc.render.resolution_x, sc.render.resolution_y = 540, 960
    for f in range(N):
        if os.path.exists(f"{D}/{name}/{f:04d}.png"): continue
        t = f / 24; fn(t, ease(t / dur)); sc.render.filepath = f"{D}/{name}/{f:04d}.png"; bpy.ops.render.render(write_still=True)
if "call" in WANT: pov(["call6", "call7", "call8"], "s2")
if "log" in WANT: pov(["call9", "recents"], "s2")
if "c10" in WANT: pov(["call10"], "s2")
if "side" in WANT or "who" in WANT or "creep" in WANT:
    prone(); place_phone()
if "side" in WANT:
    bpy.context.view_layer.update(); hx, hy, hz = PY["neck"].matrix_world.translation
    PH.location = (hx + 0.42, hy + 0.12, 0.02); PH.rotation_euler = (0, 0, R(20)); PHL.location = (hx + 0.4, hy, 0.12)
    light("POINT", (2.0, BY - 0.7, 0.2), 1.5, (0.7, 0.75, 1.0), 0.1)     # 'Then she says...' side profile, slow dolly toward the face
    def side(t, u):
        set_face(FT); PHL.data.energy = 14 * (0.9 + 0.1 * math.sin(t * 23)); PY["neck"].rotation_euler = (R(-50), 0, R(4 * math.sin(t * 2)))
        sc.camera.location = Vector((lerp(2.15, 1.95, u), lerp(BY - 0.85, BY - 0.6, u), 0.13)); look_at(sc.camera, (1.55, BY - 0.15, 0.24)); sc.camera.data.lens = lerp(26, 32, u)
    frames("fS", 1.25, side)
if "who" in WANT:      # 'From who?' quick push-in, mouth moving
    def who(t, u):
        set_face(FS if int(t * 8) % 2 == 0 and t < 0.7 else FT); PHL.data.energy = 14 * (0.9 + 0.1 * math.sin(t * 23)); PY["neck"].rotation_euler = (R(-50), 0, 0)
        cam_set((lerp(BX + 1.35, BX + 0.95, u), BY - 0.12, 0.12), (88, 0, 90), lerp(26, 32, u))
    frames("fH", 1.0, who)
if "creep" in WANT:    # 'A kid...' the camera creeps along the floor beside him into the dark at the back
    eyeM = mat("eyeglow", (0.9, 0.92, 1.0), 0.4, 3.0)
    box((0.3, BY + 0.45, 0.16), (0.3, 0.32, 0.3), M["black"])
    for dy in (-0.07, 0.07):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(0.452, BY + 0.45 + dy, 0.18)); bpy.context.object.scale = (0.4, 1, 1.25); bpy.context.object.data.materials.append(eyeM)
    light("AREA", (1.0, BY + 0.3, 0.38), 3, (0.45, 0.55, 0.9), 1.0, (math.pi, 0, 0)); sc.view_settings.exposure = 1.35
    def creep(t, u):
        set_face(FS); PY["neck"].rotation_euler = (R(-50), 0, 0)
        cam_set((lerp(1.55, 0.95, u), BY + 0.3, 0.13), (88, 0, lerp(85, 95, u)), 22)
    frames("fC", 1.1, creep)
