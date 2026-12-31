"""Blender sets for the round-head style. Usage: python3 sets3d.py <set> [SAMP=32]
Renders /home/claude/sets/<set>_bg.png (+ <set>_fg.png when the set has foreground props) and <set>.json (camera for 2D placement)."""
import bpy, math, sys, os, json, random
from mathutils import Vector
OUT = "/home/claude/sets"; os.makedirs(OUT, exist_ok=True)
NAME = sys.argv[-1]
R = random.Random(3)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
FG = []


def mat(name, col, rough=0.5, emit=0.0, ecol=None, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col + (1,); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (ecol or col) + (1,); b.inputs["Emission Strength"].default_value = emit
    return m


def tiles(name, c1, c2, scale=3.0, rough=0.22):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    ch = nt.nodes.new("ShaderNodeTexChecker"); ch.inputs["Scale"].default_value = scale
    ch.inputs["Color1"].default_value = c1 + (1,); ch.inputs["Color2"].default_value = c2 + (1,)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], ch.inputs["Vector"])
    nt.links.new(ch.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough; return m


def box(loc, size, m, rot=(0, 0, 0), bevel=0.02, fg=False):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = tuple(v / 2 for v in size); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bevel:
        md = o.modifiers.new("b", "BEVEL"); md.width = min(bevel, min(size) / 2.2); md.segments = 2
    if fg: FG.append(o)
    return o


def cyl(loc, r, h, m, v=24, rot=(0, 0, 0), fg=False):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); (FG.append(o) if fg else None); return o


def sph(loc, r, m, sx=1, sy=1, sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12); o = bpy.context.object
    o.scale = (sx, sy, sz); o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o


def text(s, loc, size, m, rot=(math.pi / 2, 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size
    o.data.align_x = "CENTER"; o.data.extrude = 0.002; o.data.materials.append(m); return o


def sun(rot, energy=3.5, col=(1, 0.93, 0.8), angle=3):
    bpy.ops.object.light_add(type="SUN", rotation=tuple(math.radians(a) for a in rot)); L = bpy.context.object
    L.data.energy = energy; L.data.color = col; L.data.angle = math.radians(angle); return L


def area(loc, rot, energy, size, col=(1, 0.95, 0.88)):
    bpy.ops.object.light_add(type="AREA", location=loc, rotation=tuple(math.radians(a) for a in rot)); L = bpy.context.object
    L.data.energy = energy; L.data.size = size; L.data.color = col; return L


def world(col=(0.62, 0.78, 0.95), k=0.6):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = col + (1,); w.node_tree.nodes["Background"].inputs[1].default_value = k


def sky_plane(loc, size, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (size[0], size[1], 1)
    m = bpy.data.materials.new("sky"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); g = nt.nodes.new("ShaderNodeTexGradient")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, math.pi / 2)
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.55, 0.78, 1.0, 1); cr.color_ramp.elements[1].color = (0.08, 0.32, 0.95, 1)
    nt.links.new(tc.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], g.inputs[0]); nt.links.new(g.outputs["Fac"], cr.inputs[0])
    nt.links.new(cr.outputs["Color"], e.inputs["Color"]); e.inputs["Strength"].default_value = 1.6; nt.links.new(e.outputs[0], out.inputs[0])
    o.data.materials.append(m); return o


def tree(x, y, s, m_leaf, m_trunk):
    cyl((x, y, 1.2 * s), .18 * s, 2.4 * s, m_trunk, 10)
    for dx, dy, dz, r in ((0, 0, 3.0, 1.3), (.8, .2, 2.6, .9), (-.7, -.1, 2.7, .95), (.1, .5, 3.7, .8)):
        sph((x + dx * s, y + dy * s, dz * s), r * s, m_leaf)


def camera(loc, rot, lens, W, H):
    bpy.ops.object.camera_add(location=loc, rotation=tuple(math.radians(a) for a in rot)); cam = bpy.context.object
    sc.camera = cam; cam.data.lens = lens; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 36
    r = sc.render; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = 100
    return cam


def zpass():
    """depth pass: emission = view depth / ZMAX, Standard transform, 16-bit PNG -> <set>_z.png"""
    for o in bpy.data.objects:
        if o.type in ("MESH", "FONT"): o.hide_render = False
    m = bpy.data.materials.new("zmat"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); cd = nt.nodes.new("ShaderNodeCameraData")
    dv = nt.nodes.new("ShaderNodeMath"); dv.operation = "DIVIDE"; dv.inputs[1].default_value = ZMAX
    nt.links.new(cd.outputs["View Z Depth"], dv.inputs[0]); nt.links.new(dv.outputs[0], e.inputs["Color"]); e.inputs["Strength"].default_value = 1.0
    nt.links.new(e.outputs[0], out.inputs[0])
    sc.view_layers[0].material_override = m
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    sc.cycles.samples = 2; sc.cycles.use_denoising = False; sc.cycles.filter_width = 0.01; sc.cycles.max_bounces = 0
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0.0
    r = sc.render; r.film_transparent = False; r.image_settings.color_mode = "RGB"; r.image_settings.color_depth = "16"
    r.filepath = f"{OUT}/{NAME}_z.png"; bpy.ops.render.render(write_still=True)



def render_seq(cam, W, H, spec):
    """spec: {"name": seqname, "frames": [[x, y, z, tx, ty, tz, lens], ...], "only": [i, ...] (optional)}
    writes sets/<seqname>/bg_0000.png, z_0000.png ... and cams.json (per-frame inverse matrices)"""
    od = f"{OUT}/{spec['name']}"; os.makedirs(od, exist_ok=True)
    r = sc.render; r.use_persistent_data = True
    frames = spec["frames"]; todo = spec.get("only", list(range(len(frames)))); cams = []
    def setcam(fr):
        x, y, z, tx, ty, tz, lens = fr
        cam.location = (x, y, z); d = Vector((tx, ty, tz)) - Vector((x, y, z)); cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens; bpy.context.view_layer.update()
    for i, fr in enumerate(frames):
        setcam(fr); inv = cam.matrix_world.inverted(); cams.append({"lens": fr[6], "inv": [list(row) for row in inv]})
    json.dump({"W": W, "H": H, "sensor": 36, "zmax": ZMAX, "pct": r.resolution_percentage, "cams": cams}, open(f"{od}/cams.json", "w"))
    import time
    if not os.environ.get("ZONLY"):
        for i in todo:
            t0 = time.time(); setcam(frames[i]); r.filepath = f"{od}/bg_{i:04d}.png"; bpy.ops.render.render(write_still=True)
            print(f"SEQ bg {i} {time.time() - t0:.1f}s", flush=True)
    for o in bpy.data.objects:
        if o.type in ("MESH", "FONT"): o.hide_render = False
    m = bpy.data.materials.new("zmat"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); cd = nt.nodes.new("ShaderNodeCameraData")
    dv = nt.nodes.new("ShaderNodeMath"); dv.operation = "DIVIDE"; dv.inputs[1].default_value = ZMAX
    nt.links.new(cd.outputs["View Z Depth"], dv.inputs[0]); nt.links.new(dv.outputs[0], e.inputs["Color"]); nt.links.new(e.outputs[0], out.inputs[0])
    sc.view_layers[0].material_override = m; sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    sc.cycles.samples = 1; sc.cycles.use_denoising = False; sc.cycles.filter_width = 0.01; sc.cycles.max_bounces = 0
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0.0
    r.image_settings.color_mode = "RGB"; r.image_settings.color_depth = "16"
    for i in todo:
        t0 = time.time(); setcam(frames[i]); r.filepath = f"{od}/z_{i:04d}.png"; bpy.ops.render.render(write_still=True)
        print(f"SEQ z {i} {time.time() - t0:.1f}s", flush=True)


ZMAX = 60.0
def camera_look(loc, target, lens, W, H):
    bpy.ops.object.camera_add(location=loc); cam = bpy.context.object
    d = Vector(target) - Vector(loc); cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam; cam.data.lens = lens; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 36
    r = sc.render; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = 100
    return cam


def render(cam, W, H, extra=None):
    r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMP", 32)); sc.cycles.use_denoising = True
    r.resolution_percentage = int(os.environ.get("PCT", 100))
    if os.environ.get("PCT"): OUTN = os.environ.get("PREV", "prev")
    sc.cycles.max_bounces = 4
    try: sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception: sc.view_settings.view_transform = "Standard"
    sc.view_settings.exposure = float(os.environ.get("EXPO", 0.0))
    bpy.context.view_layer.update()                                                                 # make sure the aimed camera's matrix is current
    inv = cam.matrix_world.inverted()
    json.dump({"W": W, "H": H, "lens": cam.data.lens, "sensor": 36, "zmax": ZMAX, "inv": [list(row) for row in inv], **(extra or {})}, open(f"{OUT}/{NAME}.json", "w"))
    if os.environ.get("RAYDBG"):
        dg = bpy.context.evaluated_depsgraph_get(); sl = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
        d = sl.matrix_world.to_3x3() @ Vector((0, 0, 1))
        for pt in ((0, 3, .01), (-1, 5, .01)):
          p0 = Vector(pt)
          for step in range(6):
            hit, loc, nrm, idx, ob, mx = sc.ray_cast(dg, p0, d)
            if not hit: print("RAY clear to sky from", tuple(round(v, 2) for v in p0)); break
            print("RAY", pt, ob.name, tuple(round(v, 2) for v in loc), "shadow:", ob.visible_shadow, "objloc", tuple(round(v, 2) for v in ob.location)); p0 = loc + d * .01
        return
    if os.environ.get("JSONONLY"): return
    if os.environ.get("SEQ"):                                                     # animated camera: SEQ = json path list
        return render_seq(cam, W, H, json.load(open(os.environ["SEQ"])))
    if not os.environ.get("ZONLY"):
        for o in FG: o.hide_render = True
        r.filepath = f"{OUT}/{NAME}_bg.png"; bpy.ops.render.render(write_still=True)
        if FG:
            for o in bpy.data.objects:
                if o.type in ("MESH", "FONT"): o.hide_render = o not in FG
            r.film_transparent = True; r.image_settings.color_mode = "RGBA"; r.filepath = f"{OUT}/{NAME}_fg.png"; bpy.ops.render.render(write_still=True)
    zpass()


def car(x, y, rot, col=(.03, .03, .04)):
    body = mat(f"car{x}{y}", col, .15, metal=.6); glass_ = mat("cglass", lin(C("#1a2233")), .05); tyre = mat("ctyre", (.02, .02, .02), .8); chrome = mat("cchrome", (.85, .85, .9), .15, metal=1)
    c_, s_ = math.cos(rot), math.sin(rot)
    def P(dx, dy, z): return (x + dx * c_ - dy * s_, y + dx * s_ + dy * c_, z)
    box(P(0, 0, .62), (4.8, 1.85, .62), body, rot=(0, 0, rot), bevel=.12); box(P(-.25, 0, 1.15), (2.6, 1.7, .55), body, rot=(0, 0, rot), bevel=.15)
    box(P(-.25, 0, 1.15), (2.5, 1.74, .42), glass_, rot=(0, 0, rot), bevel=.08)
    for dx in (-1.55, 1.55):
        for dy in (-.88, .88): cyl(P(dx, dy, .36), .36, .26, tyre, 20, (math.pi / 2, 0, rot))
    box(P(2.42, 0, .7), (.05, 1.4, .18), chrome, rot=(0, 0, rot), bevel=0)


def hallway2():
    """the hero hallway, rebuilt dense: glossy floor, posters, notice board, trophy case, plants, bags, a real street outside"""
    W, H = 1620, 1290
    floor = tiles("floor2", lin(C("#f3ead8")), lin(C("#e2d3b8")), 8.0, .07)
    box((0, 15, -.05), (4.4, 34, .1), floor, bevel=0)
    wall = mat("wall2", lin(C("#f1e6cf")), .8); ceil = mat("ceil2", lin(C("#f8f2e6")), .9); trim = mat("trim2", lin(C("#a8703f")), .55)
    box((0, 15, 3.05), (4.4, 34, .1), ceil, bevel=0); box((-2.2, 15, 1.5), (.1, 34, 3.1), wall, bevel=0); box((0, 31.5, 1.5), (4.4, .1, 3.1), wall, bevel=0)
    box((-2.13, 15, .55), (.05, 34, 1.1), mat("wainscot", lin(C("#d9c4a0")), .6), bevel=0); box((-2.1, 15, 1.12), (.08, 34, .06), trim, bevel=0)
    door = mat("door2", lin(C("#b9845a")), .45); glassm = mat("gl2", lin(C("#bfe3f5")), .05, 1.0, lin(C("#dff3ff")))
    for dx in (-.55, .55): box((dx, 31.42, 1.05), (1.0, .08, 2.1), door); box((dx, 31.38, 1.45), (.45, .02, .6), glassm, bevel=0)
    cols = ["#e8b33a", "#e87ca0", "#4fb0a5", "#e8883a", "#7a8fe0", "#9a6bd1", "#5aa04a"]; LM = [mat(f"lk2{i}", lin(C(h)), .32) for i, h in enumerate(cols)]
    vent = mat("vent2", lin(C("#2b2340")), .6); metal = mat("metal2", (.8, .8, .82), .25, metal=1)
    stick = [mat(f"st{i}", lin(C(h)), .6) for i, h in enumerate(["#ffffff", "#ffd34d", "#ff7aa8", "#7fd3ff"])]
    y = 1.2; k = 0
    while y < 30.5:
        if 9.0 < y < 11.6 or 19.5 < y < 22.0: y += .55; continue                                # gaps: notice board + trophy case
        m = LM[k % len(LM)]; box((-1.84, y + .27, 1.0), (.42, .52, 1.95), m, bevel=.015)
        for v in range(4): box((-1.625, y + .27, 1.74 - v * .07), (.01, .3, .025), vent, bevel=0)
        box((-1.62, y + .44, 1.0), (.02, .03, .16), metal, bevel=0)
        if k % 3 == 1: box((-1.62, y + .2, 1.35 + (k % 2) * .2), (.01, .14, .1), stick[k % 4], bevel=0)
        y += .55; k += 1
    board = mat("cork2", lin(C("#c7a06a")), .8); frm = mat("frm2", lin(C("#7d5a3c")), .5)
    box((-2.1, 10.3, 1.55), (.06, 2.4, 1.2), frm); box((-2.06, 10.3, 1.55), (.04, 2.2, 1.0), board, bevel=0)
    for i in range(9): box((-2.03, 9.4 + (i % 5) * .42, 1.35 + (i // 5) * .45), (.01, .3, .34), stick[i % 4], bevel=0)
    case = mat("case2", lin(C("#8a5a35")), .4); gold = mat("gold", lin(C("#e8b33a")), .2, metal=1); caseglass = mat("caseglass", (.9, .95, 1), .02)
    box((-1.92, 20.75, .95), (.36, 2.3, 1.9), case)
    for i in range(5): cyl((-1.9, 19.9 + i * .42, 1.45 if i % 2 else 1.0), .07, .28, gold, 16); sph((-1.9, 19.9 + i * .42, 1.65 if i % 2 else 1.2), .1, gold)
    poster_cols = ["#e85a5a", "#3b6fd1", "#f2c230", "#5aa04a", "#9a6bd1", "#e8883a"]
    for i, yy in enumerate((3.0, 6.6, 13.5, 17.2, 24.5, 27.8)):
        box((-2.1, yy, 2.45), (.04, .7, .55), mat(f"pst{i}", lin(C(poster_cols[i])), .7), bevel=.005); box((-2.07, yy, 2.45), (.01, .5, .3), stick[0], bevel=0)
    banner = mat("banner", lin(C("#3b6fd1")), .7); box((0, 8.0, 2.78), (3.6, .04, .34), banner, bevel=0)
    pot = mat("pot2", lin(C("#c86f4a")), .5); leaf = mat("leaf3", lin(C("#4f9a5a")), .7)
    for yy in (5.0, 15.4, 26.0):
        cyl((-1.75, yy, .25), .22, .5, pot, 20)
        for j in range(6): sph((-1.75 + R.uniform(-.2, .2), yy + R.uniform(-.15, .15), .7 + R.uniform(0, .45)), .2, leaf, 1, 1, 1.5)
    bagcols = ["#3b6fd1", "#e85a5a", "#5aa04a", "#e8b33a"]
    for i, yy in enumerate((2.3, 7.4, 12.8, 18.4, 23.6)):
        bm = mat(f"bag{i}", lin(C(bagcols[i % 4])), .6); box((-1.5, yy, .22), (.32, .42, .44), bm, bevel=.08); box((-1.36, yy, .16), (.06, .3, .22), mat(f"bagp{i}", lin(C("#2b2340")), .6), bevel=.03)
    fountain = mat("fountain", (.85, .86, .9), .2, metal=.7); box((-1.95, 14.2, .85), (.3, .5, .3), fountain, bevel=.05)
    # right side: big windows onto a real street
    for yy in range(0, 33, 3): box((2.2, yy, 1.5), (.32, .45, 3.1), wall)
    box((2.22, 15, .45), (.2, 34, .9), wall, bevel=0); box((2.22, 15, 2.85), (.2, 34, .5), wall, bevel=0)
    sill = mat("sill2", (.95, .93, .9), .4); box((2.05, 15, .93), (.14, 34, .07), sill, bevel=0); box((2.08, 15, 2.58), (.06, 34, .06), sill, bevel=0)
    walk_ = mat("owalk", lin(C("#d6cfc2")), .7); road = mat("oroad", lin(C("#5c5868")), .8); grass = mat("ograss", lin(C("#8cc06a")), .9)
    box((4.0, 15, -.06), (3.4, 60, .1), grass, bevel=0); box((6.5, 15, -.05), (1.8, 60, .1), walk_, bevel=0); box((10.5, 15, -.06), (6.2, 60, .1), road, bevel=0)
    box((14.6, 15, -.04), (2.0, 60, .12), walk_, bevel=0)
    for k2 in range(-6, 12): box((10.5, k2 * 3.4, -.005), (.12, 1.6, .01), mat("odash", (.95, .95, .9), .5), bevel=0)
    for yy in (2.0, 7.8, 13.5, 19.6, 26.0): car(8.6, yy, math.pi / 2)
    car(12.4, 10.5, -math.pi / 2, lin(C("#b5452f")))
    trunk = mat("otrunk", lin(C("#6b4a2b")), .8); leafo = mat("oleaf", lin(C("#6aa84f")), .75)
    for yy in range(0, 34, 5): tree(5.4, yy + 1.5, .85, leafo, trunk)
    fac = ["#e9a77b", "#f0cf8a", "#d98a8a", "#e8d6b8", "#c9a3cf", "#f2b8a0"]; winm = mat("owin", lin(C("#bcd7ec")), .1, .3, lin(C("#dceaf5"))); trm = mat("otrim", (.97, .96, .93), .5)
    y0 = -4.0
    while y0 < 36:
        wdt = R.uniform(4.5, 6.5); hgt = R.uniform(10, 16); fm = mat(f"fac{y0}", lin(C(R.choice(fac))), .75)
        box((18.5, y0 + wdt / 2, hgt / 2), (3.0, wdt - .15, hgt), fm, bevel=.04)
        for wy in range(int(wdt // 1.4)):
            for wz in range(int(hgt // 2.4)):
                box((16.98, y0 + .8 + wy * 1.4, 1.6 + wz * 2.4), (.05, .8, 1.2), winm, bevel=0); box((16.95, y0 + .8 + wy * 1.4, .98 + wz * 2.4), (.08, 1.0, .08), trm, bevel=0)
        box((16.9, y0 + wdt / 2, 2.9), (.6, wdt - .4, .12), mat(f"awn2{y0}", lin(C(R.choice(["#e85a5a", "#4fb0a5", "#3b6fd1"]))), .6), rot=(0, math.radians(-15), 0))
        y0 += wdt
    sky_plane((40, 15, 8), (90, 30), rot=(math.pi / 2, 0, math.pi / 2))
    beam = mat("beam2", lin(C("#a8703f")), .55); lamp = mat("lamp2", (1, 1, 1), .5, 6.0, (1, .97, .88))
    for yy in range(2, 32, 4): box((0, yy, 2.93), (4.4, .22, .16), beam)
    for yy in range(1, 31, 3): box((0, yy + .5, 2.985), (.9, 1.2, .03), lamp, bevel=0)
    sun((58, 0, 118), 4.6); area((0, -1.5, 2.6), (75, 0, 0), 260, 3.5)
    world((.75, .82, .95), .5)
    cam = camera((-.15, -.4, 1.2), (90, 0, 0), 24, W, H)
    render(cam, W, H)


def grid_mat(name, c1, c2, mortar, size=.6, rough=.15, msize=.018, noise=0.0):
    """big square tiles with grout lines (brick texture, no offset)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.0; br.squash = 1.0
    br.inputs["Color1"].default_value = c1 + (1,); br.inputs["Color2"].default_value = c2 + (1,); br.inputs["Mortar"].default_value = mortar + (1,)
    br.inputs["Scale"].default_value = 1.0 / size; br.inputs["Mortar Size"].default_value = msize; br.inputs["Brick Width"].default_value = 1.0; br.inputs["Row Height"].default_value = 1.0
    br.inputs["Bias"].default_value = 0.0
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    try: b.inputs["Specular IOR Level"].default_value = .6
    except Exception: pass
    return m


def haze_plane(loc, size, rot, col=(.93, .96, 1.0), fac=.3):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (size[0], size[1], 1)
    m = bpy.data.materials.new("haze"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); mx = nt.nodes.new("ShaderNodeMixShader"); tr = nt.nodes.new("ShaderNodeBsdfTransparent"); em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = col + (1,); em.inputs["Strength"].default_value = 1.3; mx.inputs[0].default_value = fac
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    o.data.materials.append(m)
    try: o.visible_shadow = False
    except Exception: pass
    return o


def hallway3():
    """the hallway rebuilt to match the reference: low camera, a whole wall of tall sunny windows onto a hazy street, wooden
    ceiling beams with long strip lights, glossy big-tile floor with sun streaks, wooden window ledge, saturated lockers"""
    W, H = 1620, 1290
    floor = grid_mat("floor3", lin(C("#f6efde")), lin(C("#f1e8d4")), lin(C("#ddd0b4")), .62, .06, .008)
    box((0, 15, -.05), (4.6, 40, .1), floor, bevel=0)
    wall = mat("wall3", lin(C("#f2e4c6")), .85); trim = mat("trim3", lin(C("#b8763f")), .5)
    ceil = grid_mat("ceil3", lin(C("#f7f3ea")), lin(C("#f3eee4")), lin(C("#d8d0c0")), .62, .9, .03)
    box((0, 15, 3.15), (4.6, 40, .1), ceil, bevel=0)
    box((-2.25, 15, 1.6), (.1, 40, 3.3), wall, bevel=0); box((0, 34.5, 1.6), (4.6, .1, 3.3), wall, bevel=0)
    door = mat("door3", lin(C("#b9845a")), .45); glassm = mat("gl3", lin(C("#bfe3f5")), .05, 1.0, lin(C("#dff3ff")))
    for dx in (-.55, .55): box((dx, 34.42, 1.05), (1.0, .08, 2.1), door); box((dx, 34.38, 1.45), (.45, .02, .6), glassm, bevel=0)
    # lockers: saturated, two-tone vents, dark plinth
    cols = ["#d9532e", "#2f9a90", "#e07a36", "#c9443f", "#e8a83a", "#3a9a8c", "#d8663a", "#b84a3a", "#e08a3a"]
    LM = [mat(f"lk3{i}", lin(C(h)), .35) for i, h in enumerate(cols)]
    vent = mat("vent3", lin(C("#2b2340")), .6); metal = mat("metal3", (.8, .8, .82), .25, metal=1); plinth = mat("plinth3", lin(C("#5a2a35")), .6)
    stick = [mat(f"st3{i}", lin(C(h)), .6) for i, h in enumerate(["#ffffff", "#ffd34d", "#ff7aa8", "#7fd3ff"])]
    y = -1.5; k = 0
    while y < 33.5:
        if 12.0 < y < 13.4 or 23.5 < y < 25.0: y += .5; continue
        m = LM[k % len(LM)]; box((-1.98, y + .25, 1.08), (.46, .48, 1.95), m, bevel=.012)
        for v in range(3): box((-1.75, y + .25, 1.82 - v * .07), (.01, .28, .025), vent, bevel=0)
        for v in range(3): box((-1.75, y + .25, .42 - v * .07), (.01, .28, .025), vent, bevel=0)
        box((-1.745, y + .42, 1.08), (.02, .03, .16), metal, bevel=0)
        if k % 4 == 2: box((-1.745, y + .2, 1.38), (.01, .14, .1), stick[k % 4], bevel=0)
        y += .5; k += 1
    box((-1.98, 16, .05), (.5, 37, .1), plinth, bevel=0)
    box((-1.98, 16, 2.07), (.5, 37, .04), trim, bevel=0)
    poster_cols = ["#d9433a", "#f2c230", "#3b6fd1", "#5aa04a", "#e8883a", "#9a6bd1", "#d9433a"]
    for i, yy in enumerate((.6, 4.2, 8.0, 15.4, 19.0, 27.0, 31.0)):
        box((-2.18, yy, 2.55), (.04, .62, .78), mat(f"pst3{i}", lin(C(poster_cols[i])), .7), bevel=.005)
        box((-2.15, yy, 2.62), (.01, .42, .3), stick[0], bevel=0); box((-2.15, yy, 2.33), (.01, .42, .08), stick[(i + 1) % 4], bevel=0)
    pot = mat("pot3", lin(C("#c86f4a")), .5); leaf = mat("leaf4", lin(C("#5aa85a")), .7)
    leaf2 = mat("leaf5", lin(C("#3f8a48")), .7)
    for yy in (2.2, 10.5, 21.0):                                                   # leafy pot plants: lots of small drooping leaves
        cyl((-1.98, yy, 2.2), .15, .24, pot, 16)
        for j in range(26):
            ang = R.uniform(0, 2 * math.pi); rr_ = R.uniform(.05, .3); zz_ = 2.38 + R.uniform(0, .38) - rr_ * .5
            o = sph((-1.98 + math.cos(ang) * rr_ * .6, yy + math.sin(ang) * rr_, zz_), .07, leaf if j % 3 else leaf2, 1, 2.2, .45)
            o.rotation_euler = (R.uniform(-.6, .6), R.uniform(-.4, .4), ang)
    case = mat("case3", lin(C("#8a5a35")), .4); gold = mat("gold3", lin(C("#e8b33a")), .2, metal=1)
    box((-2.02, 24.25, .95), (.36, 1.4, 1.9), case)
    for i in range(3): cyl((-2.0, 23.8 + i * .45, 1.2), .07, .28, gold, 16); sph((-2.0, 23.8 + i * .45, 1.42), .1, gold)
    board = mat("cork3", lin(C("#c7a06a")), .8); frm = mat("frm3", lin(C("#7d5a3c")), .5)
    box((-2.18, 12.7, 1.5), (.06, 1.3, 1.0), frm); box((-2.14, 12.7, 1.5), (.04, 1.15, .85), board, bevel=0)
    for i in range(6): box((-2.11, 12.3 + (i % 3) * .38, 1.32 + (i // 3) * .38), (.01, .28, .3), stick[i % 4], bevel=0)
    # right side: wooden-topped ledge and a whole wall of tall windows
    ledge = mat("ledge3", lin(C("#ecc48d")), .6); ltop = mat("ltop3", lin(C("#b9763f")), .35); base = mat("lbase3", lin(C("#6e2a3a")), .5)
    stripe = mat("lstripe3", lin(C("#d9703a")), .6)
    box((2.05, 15, .48), (.4, 40, .96), ledge, bevel=0); box((1.98, 15, .99), (.56, 40, .07), ltop, bevel=.01)
    box((1.84, 15, .07), (.04, 40, .14), base, bevel=0); box((1.845, 15, .62), (.01, 40, .05), stripe, bevel=0)
    mull = mat("mull3", lin(C("#f6f3ec")), .5)
    for yy in [i * 2.3 - 1.0 for i in range(17)]: box((2.2, yy, 2.08), (.2, .2, 2.2), mull)
    box((2.22, 15, 3.0), (.24, 40, .32), mull, bevel=0); box((2.2, 15, 2.66), (.12, 40, .06), mull, bevel=0)
    # outside: sunny, hazy street
    walk_ = mat("owalk3", lin(C("#e3d8c5")), .7); road = mat("oroad3", lin(C("#6a6575")), .8); grass = mat("ograss3", lin(C("#97c86a")), .9)
    box((4.2, 15, -.06), (3.6, 70, .1), grass, bevel=0); box((6.8, 15, -.05), (1.8, 70, .1), walk_, bevel=0); box((10.8, 15, -.06), (6.2, 70, .1), road, bevel=0)
    box((14.9, 15, -.04), (2.0, 70, .12), walk_, bevel=0)
    hedge = mat("hedge3", lin(C("#6fae4c")), .8)
    for yy in range(-6, 40, 1): sph((2.9, yy + .5, .55), .55, hedge, 1, 1.1, .9)
    for k2 in range(-8, 14): box((10.8, k2 * 3.4, -.005), (.12, 1.6, .01), mat("odash3", (.95, .95, .9), .5), bevel=0)
    for yy in (-2.0, 3.6, 9.0, 14.4, 20.0, 25.4, 31.0): car(9.0, yy, math.pi / 2)
    car(12.6, 7.0, -math.pi / 2, lin(C("#c9603a"))); car(12.6, 22.0, -math.pi / 2, lin(C("#d9c3a0")))
    trunk = mat("otrunk3", lin(C("#7a5638")), .8); leafo = mat("oleaf3", lin(C("#8cc65a")), .75)
    for yy in range(-6, 40, 5): tree(7.7, yy + 1.5, .7, leafo, trunk)
    for yy in range(-3, 40, 6): tree(16.2, yy, .75, leafo, trunk)
    fac = ["#f3d9b1", "#f0c9a5", "#ecb8a8", "#f5e6c8", "#e2cde6", "#f2c49a"]; winm = mat("owin3", lin(C("#a9c6dc")), .1, .2, lin(C("#dceaf5"))); trm = mat("otrim3", (.97, .96, .93), .5)
    y0 = -8.0
    while y0 < 42:
        wdt = R.uniform(4.5, 6.5); hgt = R.uniform(11, 17); fm = mat(f"fac3{y0}", lin(C(R.choice(fac))), .75)
        box((19.0, y0 + wdt / 2, hgt / 2), (3.0, wdt - .15, hgt), fm, bevel=.04)
        for wy in range(int(wdt // 1.4)):
            for wz in range(int(hgt // 2.6)):
                box((17.48, y0 + .8 + wy * 1.4, 1.7 + wz * 2.6), (.05, .75, 1.25), winm, bevel=0); box((17.45, y0 + .8 + wy * 1.4, 1.05 + wz * 2.6), (.1, .95, .08), trm, bevel=0)
        box((17.4, y0 + wdt / 2, 3.0), (.6, wdt - .4, .12), mat(f"awn3{y0}", lin(C(R.choice(["#e85a5a", "#4fb0a5", "#3b6fd1", "#f2c230"]))), .6), rot=(0, math.radians(-15), 0))
        box((19.0, y0 + wdt / 2, hgt + .2), (3.2, wdt, .3), trm, bevel=.03)
        y0 += wdt
    sk = sky_plane((45, 15, 10), (100, 40), rot=(math.pi / 2, 0, math.pi / 2))
    skn = sk.data.materials[0].node_tree.nodes; [n for n in skn if n.type == 'EMISSION'][0].inputs['Strength'].default_value = 1.05
    haze_plane((2.45, 15, 1.9), (40, 2.4), (math.pi / 2, 0, math.pi / 2), fac=.1)
    # ceiling: wooden cross beams + long strip lights
    beam = mat("beam3", lin(C("#b8763f")), .5); tube = mat("tube3", (1, 1, 1), .5, 4.5, (1, .98, .92)); tcase = mat("tcase3", (.9, .9, .9), .5)
    for yy in range(-1, 35, 2): box((0, yy, 3.0), (4.6, .26, .2), beam)
    for yy in range(-1, 34, 2):
        for xx in (-.62, .62):
            box((xx, yy + 1.0, 3.085), (.2, 1.5, .04), tcase, bevel=0); box((xx, yy + 1.0, 3.06), (.09, 1.4, .03), tube, bevel=0)
    for o in bpy.data.objects:                                                    # the street outside never shades the school
        if o.type == "MESH" and min((o.matrix_world @ Vector(v)).x for v in o.bound_box) > 2.6:
            try: o.visible_shadow = False
            except Exception: pass
    sun((0, 56, 22), float(os.environ.get("SUNE", 6.5)), (1, .9, .74), 2)
    world((.74, .84, 1.0), .55)
    cam = camera_look((.55, -.8, .95), (-1.55, 19.2, 2.3), 19, W, H)
    render(cam, W, H)



def night(view):
    big = view == "bldg"
    W, H = (1620, 2400) if big else (1620, 1290)
    asph = mat("asph", lin(C("#3a3848")), .85); walk = mat("nwalk", lin(C("#6f6c7c")), .8); curb = mat("curb", lin(C("#b5b2bf")), .7)
    box((0, 7.5, -.06), (80, 7.0, .1), asph, bevel=0)                                               # road y 4..11
    box((0, 11.5, .0), (80, 1.0, .14), walk, bevel=0); box((0, 0.5, .0), (80, 7.0, .14), walk, bevel=0)
    box((0, 11.0, .03), (80, .12, .16), curb, bevel=0); box((0, 4.0, .03), (80, .12, .16), curb, bevel=0)
    dash = mat("dash", (.9, .9, .85), .6)
    for k in range(-12, 13): box((k * 3.0, 7.5, -.005), (1.4, .14, .01), dash, bevel=0)
    brick = mat("brick", lin(C("#9a5240")), .8); trim = mat("ntrim", lin(C("#d9cbb8")), .6)
    box((0, 17, 9), (14, 10, 18), brick, bevel=.05)                                                # the apartment block, front face y=12
    box((0, 11.95, 18.1), (14.4, .5, .4), trim); box((0, 11.78, 9.85), (14.2, .5, .1), trim)          # roof cornice + 4th-floor ledge (top z 9.9)
    dark = mat("dwin", lin(C("#22304a")), .15, .25, lin(C("#3a5a8a"))); lit = mat("lwin", lin(C("#ffd58a")), .2, 2.2, lin(C("#ffcf7a")))
    fire = mat("fwin", (1, .3, .04), .3, 2.6, (1, .28, .03)); frame = mat("wfr", lin(C("#e8e0d4")), .5)
    burning = {(3, 3), (3, 4), (4, 3), (4, 4), (5, 4)}
    for fl in range(6):
        for col in range(6):
            x = -5.5 + col * 2.2; z0 = fl * 3 + 1.0
            if fl == 0 and col in (2, 3): continue
            m = fire if (fl, col) in burning else (lit if (fl * 7 + col * 3) % 5 == 0 else dark)
            box((x, 11.97, z0 + .75), (1.3, .06, 1.6), frame, bevel=0); box((x, 11.94, z0 + .75), (1.14, .04, 1.44), m, bevel=0)
    door = mat("ndoor", lin(C("#5a3a2a")), .5); box((0, 11.96, 1.2), (2.0, .08, 2.4), door, bevel=0)
    box((0, 11.4, 2.65), (3.0, 1.2, .1), mat("awnN", lin(C("#2f6f5a")), .6))
    for (x0, w, h, col) in ((-14.5, 15, 12, "#5a5f7a"), (14.5, 15, 15, "#6a5a7a")):                  # neighbours
        box((x0, 17, h / 2), (w, 10, h), mat(f"nb{x0}", lin(C(col)), .8))
        for fl in range(int(h // 3)):
            for col_ in range(5):
                x = x0 - w / 2 + 1.6 + col_ * 2.9
                box((x, 11.95, fl * 3 + 1.75), (1.1, .05, 1.4), lit if (fl + col_) % 3 == 0 else dark, bevel=0)
    for (x0, w, h, col) in ((-12, 7, 11, "#6b5a6a"), (-5, 7, 13, "#5a6a7a"), (2, 7, 10, "#7a6a5a"), (9, 7, 12, "#5a5a72"), (16, 7, 11, "#6a6a6a")):
        box((x0, -7.5, h / 2), (w - .2, 8, h), mat(f"ns{x0}", lin(C(col)), .8))                       # near-side shops, front face y=-3.5
        box((x0, -3.45, 1.4), (w - 1.2, .06, 2.0), mat(f"nsw{x0}", lin(C("#ffe2a0")), .2, 2.5, lin(C("#ffd890"))), bevel=0)
        for fl in range(1, int(h // 3)):
            for col_ in range(3):
                box((x0 - w / 2 + 1.4 + col_ * 2.2, -3.45, fl * 3 + 1.7), (1.0, .05, 1.3), lit if (fl + col_ + int(x0)) % 3 == 0 else dark, bevel=0)
    red = mat("truck", lin(C("#d8261c")), .35); chrome = mat("chrome", (.8, .8, .82), .2, metal=1); tyre = mat("tyre", (.04, .04, .05), .7)
    white = mat("tstripe", (.95, .95, .95), .4); beacon = mat("beacon", (1, .1, .1), .3, 12.0, (1, .1, .08)); hl = mat("hl", (1, 1, .9), .2, 8.0)
    tx, ty = -7.2, 8.2
    box((tx, ty, 1.55), (7.0, 2.4, 2.3), red); box((tx + 3.9, ty, 1.35), (1.6, 2.4, 1.9), red)       # body + cab
    box((tx + 4.55, ty, 1.75), (.3, 2.1, .8), mat("twin", lin(C("#2a3a55")), .1, .4, lin(C("#4a6a9a"))), bevel=0)
    box((tx, ty - 1.21, 1.2), (7.0, .03, .2), white, bevel=0); box((tx, ty + 1.21, 1.2), (7.0, .03, .2), white, bevel=0)
    box((tx - .5, ty, 2.95), (6.2, .9, .25), chrome); box((tx + 3.9, ty, 2.36), (1.0, 1.6, .14), beacon)
    for k in range(-3, 3): box((tx - .5 + k, ty, 3.12), (.06, .9, .12), chrome, bevel=0)
    for wx in (-2.5, 1.2, 3.9):
        for wy in (-1.2, 1.2): cyl((tx + wx, ty + wy, .5), .5, .3, tyre, 20, (math.pi / 2, 0, 0))
    box((tx + 4.72, ty - .8, .9), (.04, .3, .2), hl, bevel=0); box((tx + 4.72, ty + .8, .9), (.04, .3, .2), hl, bevel=0)
    cyl((3.6, 11.35, .35), .14, .6, mat("hyd", lin(C("#d8261c")), .4), 14)
    pole = mat("npole", lin(C("#2e2b3a")), .4, metal=.5); bulb = mat("nbulb", (1, .9, .7), .3, 10.0, (1, .85, .6))
    for lx in (-8, 7):
        cyl((lx, 3.6, 2.5), .08, 5.0, pole, 12); sph((lx, 3.6, 5.05), .25, bulb)
        bpy.ops.object.light_add(type="POINT", location=(lx, 3.6, 4.8)); L = bpy.context.object; L.data.energy = 320; L.data.color = (1, .78, .5); L.data.shadow_soft_size = .4
    for (fx, fz, e) in ((1.1, 10.75, 380), (3.3, 10.75, 380), (1.1, 13.75, 320), (3.3, 13.75, 320), (3.3, 16.75, 260)):
        bpy.ops.object.light_add(type="POINT", location=(fx, 11.3, fz)); L = bpy.context.object; L.data.energy = e; L.data.color = (1, .45, .12); L.data.shadow_soft_size = .6
    bpy.ops.object.light_add(type="POINT", location=(2.0, 9.5, 10.5)); L = bpy.context.object; L.data.energy = 1900; L.data.color = (1, .5, .2); L.data.shadow_soft_size = 2.0
    bpy.ops.object.light_add(type="POINT", location=(tx + 3.9, ty, 2.9)); L = bpy.context.object; L.data.energy = 600; L.data.color = (1, .1, .08)
    sun((55, 0, 25), .22, (.5, .6, 1.0), 2)
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.03, .04, .1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    def nsky(loc, size, rot):
        bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (size[0], size[1], 1)
        m = bpy.data.materials.new("nsky"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); g = nt.nodes.new("ShaderNodeTexGradient")
        tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, math.pi / 2)
        cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.16, 0.08, 0.2, 1); cr.color_ramp.elements[1].color = (0.01, 0.02, 0.09, 1)
        nt.links.new(tc.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], g.inputs[0]); nt.links.new(g.outputs["Fac"], cr.inputs[0])
        nt.links.new(cr.outputs["Color"], e.inputs["Color"]); e.inputs["Strength"].default_value = 1.0; nt.links.new(e.outputs[0], out.inputs[0])
        o.data.materials.append(m)
    nsky((0, 60, 20), (240, 90), (math.pi / 2, 0, 0)); nsky((0, -40, 20), (240, 90), (math.pi / 2, 0, math.pi))
    sph((-9, 59, 38), 2.2, mat("moon", (1, .97, .9), .3, 4.0, (1, .97, .9)))
    sc.view_settings.exposure = .3
    if view == "bldg": cam = camera_look((.5, -1.0, 1.6), (.5, 12, 6.3), 20, W, H)
    elif view == "net": cam = camera_look((.5, 4.0, 3.1), (-.1, 11.0, 1.5), 26, W, H)
    elif view == "ledge": cam = camera_look((3.0, 6.2, 8.9), (.3, 11.8, 10.4), 30, W, H)
    elif view == "down": cam = camera_look((.05, 11.55, 11.0), (.4, 8.6, 0), 22, W, H)
    elif view == "crowd_cu": cam = camera_look((1.45, 7.7, 1.62), (1.05, 5.3, 1.15), 30, W, H)
    elif view == "ledge_cu": cam = camera_look((1.35, 9.6, 10.75), (-.15, 11.74, 10.55), 32, W, H)
    else: cam = camera_look((1.0, 9.8, 2.55), (.5, 0, 1.0), 26, W, H)
    os.environ.setdefault("EXPO", "-0.35")
    render(cam, W, H)


C = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def lin(c): return tuple(v ** 2.2 for v in c)      # sRGB-ish picks -> linear


# ------------------------------------------------------------------ sets
def hallway():
    W, H = 1620, 1290
    floor = tiles("floor", lin(C("#f2e6cf")), lin(C("#e6d6b8")), 8.0, .18)
    box((0, 15, -.05), (4.2, 32, .1), floor, bevel=0)
    wall = mat("wall", lin(C("#efe3cc")), .8); ceil = mat("ceil", lin(C("#f6efe2")), .9); trim = mat("trim", lin(C("#7d5a3c")), .6)
    box((0, 15, 3.05), (4.2, 32, .1), ceil, bevel=0)
    box((-2.1, 15, 1.5), (.1, 32, 3.1), wall, bevel=0)
    box((0, 30.5, 1.5), (4.2, .1, 3.1), wall, bevel=0)
    door = mat("door", lin(C("#b9845a")), .5); glassm = mat("gl", lin(C("#bfe3f5")), .05, 1.2, lin(C("#dff3ff")))
    for dx in (-.55, .55): box((dx, 30.42, 1.05), (1.0, .08, 2.1), door); box((dx, 30.38, 1.45), (.45, .02, .6), glassm, bevel=0)
    cols = ["#e8b33a", "#e87ca0", "#4fb0a5", "#e8883a", "#7a8fe0"]; LM = [mat(f"lk{i}", lin(C(h)), .35) for i, h in enumerate(cols)]
    vent = mat("vent", lin(C("#2b2340")), .6); metal = mat("metal", (.8, .8, .82), .3, metal=1)
    y = .2; k = 0
    while y < 29.5:
        m = LM[k % len(LM)]; box((-1.83, y + .27, 1.0), (.42, .52, 1.9), m, bevel=.015)
        for v in range(4): box((-1.615, y + .27, 1.72 - v * .07), (.01, .3, .025), vent, bevel=0)
        box((-1.61, y + .45, 1.0), (.02, .03, .14), metal, bevel=0)
        y += .55; k += 1
    box((-1.6, 15, .04), (.04, 32, .08), trim, bevel=0)
    board = mat("board", lin(C("#c7a06a")), .7)
    for yy in (6.5, 16.5): box((-2.03, yy, 2.4), (.04, 1.8, .7), board, bevel=.01)
    # right side: windows open to the sun
    for yy in range(0, 31, 3): box((2.1, yy, 1.5), (.26, .5, 3.1), wall)
    box((2.1, 15, .45), (.2, 32, .9), wall, bevel=0); box((2.1, 15, 2.85), (.2, 32, .5), wall, bevel=0)
    frame = mat("frame", (.92, .92, .92), .4)
    box((2.0, 15, .92), (.06, 32, .06), frame, bevel=0); box((2.0, 15, 2.58), (.06, 32, .06), frame, bevel=0)
    leaf = mat("leaf", lin(C("#5aa04a")), .7); trunk = mat("trunk", lin(C("#6b4a2b")), .8)
    grass = mat("grass", lin(C("#8cc06a")), .9); box((14, 15, -.06), (24, 60, .1), grass, bevel=0)
    for yy in range(2, 30, 5): tree(6.5 + R.uniform(-1, 2), yy + R.uniform(-1, 1), R.uniform(.9, 1.3), leaf, trunk)
    sky_plane((30, 15, 6), (80, 20), rot=(math.pi / 2, 0, math.pi / 2))
    beam = mat("beam", lin(C("#a8703f")), .6); lamp = mat("lamp", (1, 1, 1), .5, 6.0, (1, .97, .88))
    for yy in range(2, 30, 6): box((0, yy, 2.93), (4.2, .22, .16), beam)
    for yy in range(1, 30, 3): box((0, yy + .5, 2.985), (.9, 1.2, .03), lamp, bevel=0)
    sun((62, 0, 120), 4.2)
    area((0, -1.5, 2.6), (75, 0, 0), 260, 3.5)
    world((.75, .82, .95), .5)
    cam = camera((0, -.6, 1.25), (90, 0, 0), 22, W, H)
    render(cam, W, H)


def classroom(rev=False, view=None):
    W, H = 1620, 1290
    floor = tiles("floor", lin(C("#c99a6b")), lin(C("#b9895c")), 5, .35); box((0, 4, -.05), (9, 10, .1), floor, bevel=0)
    wall = mat("wall", lin(C("#cfe2d0")), .85); box((0, 7.5, 1.6), (9, .1, 3.3), wall, bevel=0); box((-4.5, 4, 1.6), (.1, 10, 3.3), wall, bevel=0)
    box((0, 4, 3.25), (9, 10, .1), mat("ceil", lin(C("#f4f1ea")), .9), bevel=0)
    chalk = mat("chalk", lin(C("#2f5d4a")), .8); wood = mat("wood", lin(C("#a8703f")), .55)
    box((-.6, 7.42, 1.75), (3.6, .06, 1.5), chalk); box((-.6, 7.37, .97), (3.7, .14, .06), wood)
    white = mat("white", (.95, .95, .95), .6, .6, (1, 1, 1))
    text("HOMEWORK", (-1.2, 7.38, 1.95), .34, white); text("DUE TODAY!", (-1.15, 7.38, 1.52), .34, white); text("2 + 2 = 4", (.55, 7.38, 1.2), .18, white)
    for xx in (2.0, 3.3):                                                                               # windows on the back-right
        pass
    for yy in range(0, 9, 3): box((4.5, yy, 1.6), (.26, .5, 3.3), wall)
    box((4.5, 4, .45), (.2, 10, .9), wall, bevel=0); box((4.5, 4, 3.0), (.2, 10, .5), wall, bevel=0)
    leaf = mat("leaf", lin(C("#5aa04a")), .7); trunk = mat("trunk", lin(C("#6b4a2b")), .8)
    for yy in (1, 5): tree(8, yy, 1.1, leaf, trunk)
    sky_plane((14, 4, 5), (40, 14), rot=(math.pi / 2, 0, math.pi / 2))
    deskm = mat("desk", lin(C("#c08b56")), .45); legm = mat("leg", (.25, .25, .28), .4, metal=.5)
    chairm = [mat(f"ch{i}", lin(C(h)), .4) for i, h in enumerate(["#e8883a", "#4fb0a5", "#7a8fe0", "#e87ca0"])]
    def desk(x, y, fg=False, chair=True, k=0):
        box((x, y, .74), (1.1, .6, .05), deskm, fg=fg)
        for dx in (-.48, .48):
            for dy in (-.25, .25): box((x + dx, y + dy, .37), (.04, .04, .74), legm, bevel=0, fg=fg)
        if chair:
            cm = chairm[k % 4]
            box((x, y - .55, .45), (.46, .42, .05), cm); box((x, y - .78, .72), (.46, .05, .5), cm)
            for dx in (-.2, .2):
                for dy in (-.38, -.74): box((x + dx, y + dy, .22), (.03, .03, .45), legm, bevel=0)
    k = 0
    for y in (5.3, 3.9):
        for x in (-3.0, -1.5, 2.0, 3.4):
            desk(x, y, k=k); k += 1
    for x in (-3.0, 2.2): desk(x, 2.5, k=k); k += 1
    for (x, y) in ((-1.4, 5.3), (-3.0, 3.9), (3.4, 3.9)):                                            # props on desks
        box((x - .2, y, .79), (.3, .22, .04), mat(f"bk{x}{y}", lin(C(R.choice(["#d94f4f", "#4f7fd9", "#e8b33a"]))), .6), bevel=.005)
    desk(.25, 3.3, fg=False, chair=True)                                                            # the student's desk: foreground layer
    tdesk = mat("tdesk", lin(C("#8a5a35")), .4)                                                     # teacher's desk + apple + books
    box((-2.9, 6.6, .76), (1.8, .8, .06), tdesk); box((-2.9, 6.95, .38), (1.8, .08, .74), tdesk)
    sph((-2.4, 6.5, .86), .07, mat("apple", lin(C("#d93a2a")), .35))
    for k2 in range(3): box((-3.4, 6.55, .82 + k2 * .06), (.34, .26, .05), mat(f"tb{k2}", lin(C(["#4f7fd9", "#e8b33a", "#5aa04a"][k2])), .6), bevel=.005)
    poster = mat("poster", lin(C("#e8883a")), .7); box((-4.44, 3.4, 2.0), (.03, .9, 1.2), poster, bevel=.01)
    box((-4.44, 5.2, 2.1), (.03, .8, 1.0), mat("poster2", lin(C("#7a8fe0")), .7), bevel=.01)
    for k2, h in enumerate(["#e85a5a", "#e8b33a", "#5aa04a", "#4f9fd9", "#a86fd9", "#e8883a", "#4fb0a5"]):  # alphabet strip
        box((-2.6 + k2 * .58, 7.43, 2.82), (.5, .03, .32), mat(f"ab{k2}", lin(C(h)), .6), bevel=.005)
    clockm = mat("clock", (.95, .95, .92), .5); cyl((2.1, 7.43, 2.75), .22, .05, clockm, 32, (math.pi / 2, 0, 0))
    hand = mat("hand", (.1, .08, .15), .5); box((2.1, 7.39, 2.82), (.025, .01, .15), hand, bevel=0); box((2.16, 7.39, 2.75), (.12, .01, .025), hand, bevel=0)
    shelf = mat("shelf", lin(C("#a8703f")), .55); box((3.6, 7.2, .7), (1.4, .5, 1.4), shelf)
    for k2 in range(8): box((3.05 + k2 * .15, 6.95, 1.0 + (k2 % 3) * .02), (.1, .3, .32), mat(f"sb{k2}", lin(C(R.choice(["#d94f4f", "#4f7fd9", "#e8b33a", "#5aa04a"]))), .6), bevel=.005)
    lamp = mat("lamp", (1, 1, 1), .5, 5.0, (1, .97, .9))
    for (x, y) in ((-2, 2.5), (2, 2.5), (-2, 5.5), (2, 5.5)): box((x, y, 3.19), (1.2, .6, .03), lamp, bevel=0)
    pot = mat("pot", lin(C("#c86f4a")), .5); leaf = mat("leaf2", lin(C("#4f9a5a")), .7)
    cyl((4.0, 6.3, .25), .22, .5, pot, 20)
    for k2 in range(6): sph((4.0 + R.uniform(-.25, .25), 6.3 + R.uniform(-.15, .15), .7 + R.uniform(0, .5)), .22, leaf, 1, 1, 1.5)
    box((0, -1.0, 1.6), (9, .1, 3.3), wall, bevel=0)                                              # back wall (seen in the reverse shot)
    cork = mat("cork", lin(C("#c7a06a")), .8); box((-.8, -.93, 1.8), (2.6, .04, 1.1), cork, bevel=.01)
    for k2 in range(6):
        box((-1.8 + k2 * .42, -.9, 1.85 + (k2 % 2) * .2), (.3, .02, .38), mat(f"pin{k2}", lin(C(R.choice(["#ffffff", "#ffe28a", "#ffc2d1", "#bfe3ff"]))), .7), bevel=0)
    for k2, h in enumerate(["#e85a5a", "#4fb0a5", "#e8b33a", "#7a8fe0", "#e8883a", "#e87ca0"]):      # coat cubbies
        box((1.6 + k2 * .45, -.75, .9), (.4, .4, 1.4), mat(f"cub{k2}", lin(C(h)), .5))
    box((-3.4, -.93, 2.0), (1.0, .04, 1.3), mat("map", lin(C("#7fb3d9")), .7), bevel=.01)
    sun((60, 0, 115), 3.6); area((0, 2, 3.1), (0, 0, 0), 300, 4)
    world((.8, .85, .9), .5)
    if view == "wide":
        area((0, 6.5, 2.6), (-70, 0, 180), 220, 3.5)
        cam = camera_look((.4, 6.9, 1.9), (.2, 2.4, .65), 19, W, H)
    elif view == "teacher":
        area((0, 2.5, 2.4), (70, 0, 0), 200, 3.5)
        cam = camera_look((-.6, 4.5, 1.45), (-.5, 7.5, 1.55), 26, W, H)
    elif rev:
        area((0, 6.5, 2.6), (-70, 0, 180), 220, 3.5)
        cam = camera((.3, 6.0, 1.3), (86, 0, 180), 24, W, H)
    else:
        cam = camera((.55, -.6, 1.25), (86, 0, 0), 26, W, H)
    render(cam, W, H, {"desk": [.25, 3.3]})


def street():
    W, H = 1620, 2400
    road = mat("road", lin(C("#5c5868")), .8); walk = mat("walk", lin(C("#c7c2cc")), .7)
    box((0, 10, -.06), (60, 40, .1), road, bevel=0); box((0, 5.5, .02), (60, 7, .12), walk, bevel=0)
    cols = ["#e9a77b", "#d98a8a", "#f0cf8a", "#9fb8d8", "#c9a3cf", "#a7d3b0"]
    win = mat("win", lin(C("#bfe2f7")), .05, .9, lin(C("#e7f6ff"))); trimm = mat("trim", (.95, .95, .95), .5)
    x = -16
    while x < 16:
        w = R.uniform(4, 6); h = R.uniform(9, 18); m = mat(f"b{x}", lin(C(R.choice(cols))), .7)
        box((x + w / 2, 11, h / 2), (w - .2, 4, h), m, bevel=.05)
        for wx in range(int(w // 1.3)):
            for wz in range(int(h // 2.2) - 1):
                box((x + .9 + wx * 1.3, 8.98, 2.2 + wz * 2.2), (.7, .05, 1.1), win, bevel=0); box((x + .9 + wx * 1.3, 8.96, 1.6 + wz * 2.2), (.85, .08, .06), trimm, bevel=0)
        x += w
    awn = [mat(f"awn{i}", lin(C(h)), .6) for i, h in enumerate(["#e85a5a", "#4fb0a5", "#e8b33a", "#7a8fe0"])]
    shopw = mat("shopw", lin(C("#ffe6a8")), .1, 1.6, lin(C("#ffe2a0")))
    for k, x0 in enumerate(range(-14, 14, 5)):                                                     # ground-floor shops with awnings
        box((x0 + 2.5, 8.95, 1.3), (3.6, .1, 1.9), shopw, bevel=0)
        box((x0 + 2.5, 8.4, 2.55), (4.0, 1.1, .12), awn[k % 4], rot=(math.radians(-18), 0, 0))
    leaf = mat("sleaf", lin(C("#4f9a4a")), .7); trunk = mat("strunk", lin(C("#6b4a2b")), .8)
    tree(-5.2, 6.0, .9, leaf, trunk); tree(5.6, 7.5, .8, leaf, trunk)
    lampm = mat("lampp", lin(C("#3a3550")), .4, metal=.5); glow = mat("glow", (1, .95, .8), .3, 3.0, (1, .9, .7))
    cyl((3.3, 4.2, 2.0), .07, 4.0, lampm, 12); sph((3.3, 4.2, 4.1), .22, glow)
    bench = mat("bench", lin(C("#b5713c")), .5)
    box((-2.8, 4.6, .48), (1.6, .45, .06), bench); box((-2.8, 4.82, .78), (1.6, .06, .4), bench)
    for dx in (-.7, .7): box((-2.8 + dx, 4.6, .24), (.06, .4, .48), lampm, bevel=0)
    cyl((1.6, 3.6, .45), .25, .9, mat("bin", lin(C("#4f9a5a")), .5), 20)
    pole = mat("pole", lin(C("#6d6a78")), .4, metal=.6); frame = mat("bbframe", (.95, .95, .95), .4); face = mat("face", lin(C("#ffd34d")), .6)
    for px in (-2.2, 2.2): cyl((px, 6.2, 2.4), .15, 4.8, pole, 16)
    box((0, 6.2, 6.5), (8.6, .3, 3.6), frame); box((0, 6.03, 6.5), (8.2, .04, 3.2), face, bevel=0)
    for k in range(6): box((-2.5 + k, 6.0, 4.75), (.06, .4, .06), pole, bevel=0)
    sky_plane((0, 40, 14), (120, 60))
    sun((50, 0, -30), 4.0); world((.6, .75, .95), .7)
    cam = camera((0, 1.0, 1.25), (102, 0, 0), 20, W, H)
    corners = [(-4.1, 6.0, 8.1), (4.1, 6.0, 8.1), (4.1, 6.0, 4.9), (-4.1, 6.0, 4.9)]
    render(cam, W, H, {"billboard": corners})


def office():
    W, H = 1620, 1290
    floor = tiles("floor", lin(C("#8f7a6c")), lin(C("#86715f")), 4, .5); box((0, 4, -.05), (9, 10, .1), floor, bevel=0)
    wall = mat("wall", lin(C("#d9d3e8")), .85); box((1.35, 6.5, 1.6), (6.3, .1, 3.3), wall, bevel=0)
    for (x, y) in ((-1.5, 2.6), (1.5, 2.6), (-1.5, 5.0), (1.5, 5.0)): box((x, y, 3.19), (1.2, .6, .03), mat(f"ol{x}{y}", (1, 1, 1), .5, 4.0, (1, .97, .92)), bevel=0)
    box((0, 3.2, .005), (3.6, 2.4, .01), mat("rug", lin(C("#5d5a8c")), .9), bevel=0)
    for k in range(5): box((-3.2 + R.uniform(-3, 3), 14 + k * 2, R.uniform(3, 9)), (2.5, 2, R.uniform(6, 18)), mat(f"cb{k}", lin(C(R.choice(["#9fb8d8", "#c9a3cf", "#e9a77b"]))), .7))
    box((0, 4, 3.25), (9, 10, .1), mat("ceil", lin(C("#f2f0f5")), .9), bevel=0)
    for xx in (-4.5, -3.0, -1.5): box((xx, 6.5, 1.6), (.3, .2, 3.3), wall) if False else None
    box((-3.2, 6.45, .5), (2.8, .1, 1.0), wall); box((-3.2, 6.45, 2.95), (2.8, .1, .6), wall)                  # window frame pieces
    sky_plane((-3.2, 9, 2), (8, 6)); frame = mat("pf", (.96, .94, .9), .5)
    box((-3.2, 6.43, 1.83), (2.8, .05, .05), frame, bevel=0); box((-3.2, 6.43, 1.83), (.05, .05, 1.65), frame, bevel=0)
    pic = mat("pic", lin(C("#7fb07a")), .6); box((.9, 6.43, 2.0), (1.3, .05, .95), frame); box((.9, 6.4, 2.0), (1.15, .02, .8), pic, bevel=0)
    pot = mat("pot", lin(C("#c86f4a")), .5); leaf = mat("leaf", lin(C("#4f9a5a")), .7)
    cyl((3.0, 5.8, .3), .3, .6, pot, 24)
    for k in range(7): sph((3.0 + R.uniform(-.35, .35), 5.8 + R.uniform(-.2, .2), .9 + R.uniform(0, .7)), .3, leaf, 1, 1, 1.6)
    shelf = mat("shelf", lin(C("#a8703f")), .55); box((2.6, 6.3, 1.7), (1.6, .35, .05), shelf); box((2.6, 6.3, 2.2), (1.6, .35, .05), shelf)
    for k in range(6): box((2.0 + k * .22, 6.3, 1.85 + (k % 2) * .5), (.12, .25, .28), mat(f"bk{k}", lin(C(R.choice(["#d94f4f", "#4f7fd9", "#e8b33a", "#5aa04a"]))), .6), bevel=.005)
    deskm = mat("desk", lin(C("#7b4a2b")), .35)
    box((0, 2.6, .76), (2.6, 1.0, .06), deskm, fg=True); box((0, 2.15, .38), (2.5, .06, .74), deskm, fg=True)
    mon = mat("mon", (.1, .1, .12), .3); box((.8, 2.85, 1.05), (.6, .05, .4), mon, fg=True)
    sun((55, 0, 210), 2.5); area((0, 1, 3.1), (0, 0, 0), 280, 4)
    world((.85, .85, .9), .5)
    cam = camera((.2, -1.4, 1.3), (86, 0, 0), 28, W, H)
    render(cam, W, H, {"desk": [0, 2.6]})


def kitchen():
    W, H = 1620, 1290
    floor = tiles("floor", lin(C("#e8d2b4")), lin(C("#d9bf9c")), 6, .3); box((0, 4, -.05), (10, 10, .1), floor, bevel=0)
    wall = mat("wall", lin(C("#f3dcc4")), .85)
    box((-3.075, 6.5, 1.6), (3.85, .1, 3.3), wall, bevel=0); box((2.775, 6.5, 1.6), (4.45, .1, 3.3), wall, bevel=0)
    box((-.3, 6.5, 2.625), (1.7, .1, 1.35), wall, bevel=0); box((-.3, 6.5, .475), (1.7, .1, .95), wall, bevel=0)
    tile = tiles("tile", lin(C("#ffffff")), lin(C("#cfe7e2")), 14, .2)
    box((-2.9, 6.44, 1.25), (3.3, .02, .6), tile, bevel=0); box((2.3, 6.44, 1.25), (3.5, .02, .6), tile, bevel=0)
    tablem = mat("table", lin(C("#b97a45")), .45); legm = mat("tleg", lin(C("#5a3a22")), .5)
    box((.9, 4.6, .76), (1.6, .9, .06), tablem)
    for dx in (-.7, .7):
        for dy in (-.35, .35): box((.9 + dx, 4.6 + dy, .37), (.06, .06, .74), legm, bevel=0)
    chm = mat("kch", lin(C("#e8883a")), .45)
    for dx in (-.45, .45):
        box((.9 + dx, 5.25, .46), (.42, .4, .05), chm); box((.9 + dx, 5.45, .72), (.42, .05, .5), chm)
    bowl = mat("bowl", lin(C("#3f6fd1")), .3); cyl((.9, 4.6, .83), .2, .08, bowl, 24)
    for k in range(4): sph((.82 + (k % 2) * .16, 4.55 + (k // 2) * .1, .9), .07, mat(f"fr{k}", lin(C(["#e85a3a", "#f2c230", "#5aa04a", "#e85a3a"][k])), .4))
    cord = mat("cord", (.1, .1, .1), .5); shade_m = mat("pshade", lin(C("#2f3f5a")), .4); bulb = mat("bulb", (1, .95, .8), .3, 6.0, (1, .9, .7))
    for dx in (-.4, .4):
        cyl((.9 + dx, 4.6, 2.8), .01, .9, cord, 6); cyl((.9 + dx, 4.6, 2.3), .2, .2, shade_m, 20); sph((.9 + dx, 4.6, 2.18), .07, bulb)
    for k, h in enumerate(["#e8b33a", "#7a8fe0", "#e87ca0"]):                                       # family pictures
        box((-4.2 + k * .7, 6.43, 2.4 + (k % 2) * .15), (.5, .04, .4), mat(f"pf{k}", (.95, .95, .95), .5)); box((-4.2 + k * .7, 6.4, 2.4 + (k % 2) * .15), (.42, .02, .32), mat(f"pp{k}", lin(C(h)), .6), bevel=0)
    box((.2, 3.4, .005), (3.2, 2.2, .01), mat("krug", lin(C("#d96f5a")), .9), bevel=0)
    box((0, 4, 3.25), (10, 10, .1), mat("ceil", lin(C("#f8f2ea")), .9), bevel=0)
    cab = mat("cab", lin(C("#7fb3a6")), .45); top = mat("top", lin(C("#ece6dc")), .3); knob = mat("knob", (.2, .18, .25), .4)
    for k in range(-4, 4):
        x = k * .9 + .45
        if -1.2 < x < .6: continue
        box((x, 6.2, 2.25), (.86, .5, .8), cab); box((x + .32, 5.94, 1.95), (.04, .03, .12), knob, bevel=0)
    for k in range(-4, 4):
        x = k * .9 + .45; box((x, 6.15, .45), (.86, .6, .9), cab); box((x + .3, 5.84, .78), (.12, .03, .03), knob, bevel=0)
    box((0, 6.1, .93), (7.4, .72, .06), top)
    box((-.3, 6.45, 1.9), (1.7, .12, .1), wall); box((-.3, 6.45, 1.0), (1.7, .12, .1), wall)
    sky_plane((-.3, 9, 2), (6, 5)); frame = mat("wf", (.96, .96, .96), .5); box((-.3, 6.42, 1.45), (.05, .05, .9), frame, bevel=0)
    fridge = mat("fridge", (.9, .92, .95), .25); box((3.4, 6.0, 1.05), (1.0, .8, 2.1), fridge, bevel=.06); box((2.98, 5.58, 1.3), (.04, .04, .5), knob, bevel=0)
    leaf = mat("leaf", lin(C("#4f9a5a")), .7); pot = mat("pot", lin(C("#e8b33a")), .5)
    cyl((-1.6, 6.1, 1.05), .12, .18, pot, 16); sph((-1.6, 6.1, 1.25), .16, leaf)
    fruit = mat("fruit", lin(C("#e85a3a")), .4)
    for k in range(3): sph((1.4 + k * .14, 5.95, 1.01), .06, fruit)
    sun((55, 0, 200), 3.2); area((0, 1, 3.1), (0, 0, 0), 320, 4, (1, .93, .85))
    world((.9, .85, .8), .5)
    cam = camera((0, -1.8, 1.35), (86, 0, 0), 28, W, H)
    render(cam, W, H)


{"hallway": hallway, "hallway2": hallway2, "hallway3": hallway3, "classroom": classroom, "classroom2": lambda: classroom(True), "classroom3": lambda: classroom(True, "wide"), "classteach": lambda: classroom(False, "teacher"), "night_bldg": lambda: night("bldg"), "night_net": lambda: night("net"), "night_ledge": lambda: night("ledge"), "night_down": lambda: night("down"), "night_crowd": lambda: night("crowd"), "night_ledge_cu": lambda: night("ledge_cu"), "night_crowd_cu": lambda: night("crowd_cu"), "street": street, "office": office, "kitchen": kitchen}[NAME]()
print("done", NAME)
