"""Jake 3D: a real 3D WatchLumo kid (round white head, drawn face decals, orange coat,
red striped scarf, bendable arms and legs). build_jake() returns a rig dict of pivots."""
import bpy, bmesh, math, os
from mathutils import Vector, Euler

TEX = os.environ.get('WL_TEX', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'))

def lin(h):  # sRGB hex -> linear rgb
    h = h.lstrip('#'); out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return tuple(out)

_MATS = {}
def mat(name, hexcol, rough=0.6, sheen=0.0):
    if name in _MATS: return _MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(hexcol), 1); b.inputs['Roughness'].default_value = rough
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    _MATS[name] = m; return m

def stripe_mat(name, base, stripe, scale=9.0):
    if name in _MATS: return _MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.8
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = scale
    fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'
    gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.78
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs[6].default_value = (*lin(base), 1); mix.inputs[7].default_value = (*lin(stripe), 1)
    nt.links.new(tc.outputs['Object'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], mul.inputs[0])
    nt.links.new(mul.outputs[0], fr.inputs[0]); nt.links.new(fr.outputs[0], gt.inputs[0])
    nt.links.new(gt.outputs[0], mix.inputs[0]); nt.links.new(mix.outputs[2], b.inputs['Base Color'])
    _MATS[name] = m; return m

def hair_mat():
    if 'j_hairmask' in _MATS: return _MATS['j_hairmask']
    m = bpy.data.materials.new('j_hairmask'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new
    b = N['Principled BSDF']; b.inputs['Roughness'].default_value = 0.5
    tc = N.new('ShaderNodeTexCoord'); nv = N.new('ShaderNodeVectorMath'); nv.operation = 'NORMALIZE'
    L(tc.outputs['Object'], nv.inputs[0]); sp = N.new('ShaderNodeSeparateXYZ'); L(nv.outputs[0], sp.inputs[0])
    def M(op, a, b=None, c=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    x, y, z = sp.outputs['X'], sp.outputs['Y'], sp.outputs['Z']
    ax = M('ABSOLUTE', x)
    front = M('SUBTRACT', M('SUBTRACT', 0.40, M('MULTIPLY', M('MULTIPLY', x, x), 0.32)),
              M('MULTIPLY', M('MAXIMUM', M('SUBTRACT', 1.0, M('DIVIDE', ax, 0.14)), 0.0), 0.10))
    w = M('MULTIPLY', M('ADD', y, 1.0), 0.5)
    w2 = M('MULTIPLY', M('MULTIPLY', w, w), M('SUBTRACT', 3.0, M('MULTIPLY', w, 2.0)))
    line = M('MULTIPLY_ADD', w2, M('SUBTRACT', -0.92, front), front)
    d = M('SUBTRACT', z, line)
    alpha = M('MINIMUM', M('MAXIMUM', M('ADD', M('DIVIDE', d, 0.008), 0.5), 0.0), 1.0)
    edge = M('MINIMUM', M('MAXIMUM', M('DIVIDE', M('SUBTRACT', d, 0.022), 0.006), 0.0), 1.0)
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; L(edge, mix.inputs[0])
    mix.inputs[6].default_value = (*lin('#16161C'), 1); mix.inputs[7].default_value = (*lin('#2E211C'), 1)
    m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; L(alpha, m2.inputs[0])
    m2.inputs[6].default_value = (*lin('#E9E9EF'), 1); L(mix.outputs[2], m2.inputs[7])
    L(m2.outputs[2], b.inputs['Base Color'])
    _MATS['j_hairmask'] = m; return m

def face_mat(kind):
    name = 'face_' + kind
    if name in _MATS: return _MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.5
    im = nt.nodes.new('ShaderNodeTexImage')
    im.image = bpy.data.images.load(os.path.join(TEX, name + '.png'), check_existing=True)
    im.extension = 'CLIP'
    nt.links.new(im.outputs['Color'], b.inputs['Base Color']); nt.links.new(im.outputs['Alpha'], b.inputs['Alpha'])
    try: m.surface_render_method = 'DITHERED'
    except Exception: pass
    _MATS[name] = m; return m

def new_obj(name, bm, material, parent, loc=(0, 0, 0), smooth=True, coll=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    ob = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(ob)
    if material: me.materials.append(material)
    if parent: ob.parent = parent; ob.matrix_parent_inverse.identity()
    ob.location = loc; return ob

def empty(name, parent, loc=(0, 0, 0), coll=None):
    e = bpy.data.objects.new(name, None); e.empty_display_size = 0.1
    (coll or bpy.context.scene.collection).objects.link(e)
    if parent: e.parent = parent; e.matrix_parent_inverse.identity()
    e.location = loc; return e

def sphere(r, seg=48, rings=32):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r); return bm

def cyl(r1, r2, depth, seg=28):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=depth); return bm

def lathe(profile, seg=56, ydepth=0.82):
    bm = bmesh.new(); rings = []
    for r, z in profile:
        ring = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a) * ydepth, z)))
        rings.append(ring)
    for k in range(len(rings) - 1):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

COAT = [(0.36, 0.86), (0.37, 0.89), (0.345, 1.05), (0.31, 1.25), (0.30, 1.45), (0.305, 1.58),
        (0.29, 1.66), (0.24, 1.73), (0.15, 1.775), (0.04, 1.79)]

def coat_r(z):
    for (r0, z0), (r1, z1) in zip(COAT, COAT[1:]):
        if z0 <= z <= z1: return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return COAT[-1][0]

def build_jake(name='jake', loc=(0, 0, 0), rot=0.0, coat='#E67A2E', hat=None, coll=None, faces=('neutral', 'shock', 'smile', 'blink')):
    C = coll
    root = empty(name, None, loc, C); root.rotation_euler = (0, 0, rot)
    head_m = mat('j_head', '#E9E9EF', 0.5); ink = mat('j_ink', '#16161C', 0.5)
    coat_m = mat(name + '_coat', coat, 0.75, sheen=0.4); leg_m = mat('j_leg', '#1E2638', 0.7)
    shoe_m = mat('j_shoe', '#3E2A22', 0.5); hand_m = mat('j_hand', '#F4F4F6', 0.6)
    hair_m = mat('j_hair', '#2E211C', 0.55); scarf_m = stripe_mat('j_scarf', '#D33A2E', '#F2E6E0')
    # coat
    body = new_obj(name + '_coat', lathe(COAT, ydepth=0.72), coat_m, root, coll=C)
    for z in (1.52, 1.32, 1.12):
        r = coat_r(z) * 0.72
        new_obj(name + '_btn', sphere(0.028, 16, 10), ink, root, (0.0, -r - 0.004, z), coll=C)
    # scarf
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=40, radius1=0.22, radius2=0.17, depth=0.10)
    bmesh.ops.solidify(bm, geom=bm.faces, thickness=0.06)
    sc = new_obj(name + '_scarf', bm, scarf_m, root, (0, 0, 1.775), coll=C); sc.scale = (1, 0.85, 1)
    tail = bmesh.new(); bmesh.ops.create_cube(tail, size=1.0)
    t = new_obj(name + '_scarftail', tail, scarf_m, root, (0.10, -0.205, 1.60), smooth=False, coll=C)
    t.scale = (0.09, 0.02, 0.24); t.rotation_euler = (0.18, 0, 0.12)
    # head
    neck = empty(name + '_neck', root, (0, 0, 1.80), C)
    HR = 0.45; hc = (0, 0, 0.47)
    # head + hair in one material (smooth shader hairline with an ink band)
    head = new_obj(name + '_head', sphere(HR, 64, 40), hair_mat(), neck, hc, coll=C)
    # face decals (front hemisphere shells), one per expression
    fr = HR * 1.006; face_objs = {}
    for k in faces:
        bm = sphere(fr, 64, 40)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > -0.35 * fr], context='VERTS')
        uv = bm.loops.layers.uv.new('UVMap')
        for f in bm.faces:
            for l in f.loops:
                co = l.vert.co; l[uv].uv = (0.5 + co.x / (2 * fr), 0.5 + co.z / (2 * fr))
        ob = new_obj(name + '_face_' + k, bm, face_mat(k), neck, hc, coll=C)
        ob['noline'] = 1; face_objs[k] = ob
    # arms
    arms = []
    for s in (1, -1):
        sh = empty(name + '_sh%d' % s, root, (s * 0.29, 0, 1.64), C)
        up = new_obj(name + '_up', cyl(0.065, 0.06, 0.40), coat_m, sh, (0, 0, -0.19), coll=C)
        new_obj(name + '_shcap', sphere(0.067, 24, 16), coat_m, sh, (0, 0, 0), coll=C)
        el = empty(name + '_el%d' % s, sh, (0, 0, -0.38), C)
        new_obj(name + '_elcap', sphere(0.061, 24, 16), coat_m, el, (0, 0, 0), coll=C)
        new_obj(name + '_fore', cyl(0.06, 0.056, 0.32), coat_m, el, (0, 0, -0.15), coll=C)
        cuff = new_obj(name + '_cuff', cyl(0.066, 0.066, 0.045), mat('j_cuff', '#C95F1E', 0.8), el, (0, 0, -0.31), coll=C)
        hd = empty(name + '_hand%d' % s, el, (0, 0, -0.36), C)
        hb = new_obj(name + '_hand', sphere(0.065, 24, 16), hand_m, hd, (0, 0, -0.02), coll=C); hb.scale = (0.9, 0.75, 1.1)
        th = new_obj(name + '_thumb', sphere(0.026, 16, 10), hand_m, hd, (0, -0.05, 0.01), coll=C)
        sh.rotation_euler = (0, -s * 0.12, 0)
        arms.append(dict(sh=sh, el=el, hand=hd))
    # legs
    legs = []
    for s in (1, -1):
        hip = empty(name + '_hip%d' % s, root, (s * 0.12, 0, 0.92), C)
        new_obj(name + '_leg', cyl(0.055, 0.05, 0.86), leg_m, hip, (0, 0, -0.43), coll=C)
        ft = empty(name + '_foot%d' % s, hip, (0, 0, -0.87), C)
        sh_ = new_obj(name + '_shoe', sphere(0.075, 24, 16), shoe_m, ft, (0, -0.035, 0.02), coll=C); sh_.scale = (0.95, 1.5, 0.6)
        legs.append(dict(hip=hip, foot=ft))
    rig = dict(root=root, neck=neck, head=head, faces=face_objs, armL=arms[0], armR=arms[1], legL=legs[0], legR=legs[1], body=body)
    set_face(rig, 'neutral')
    return rig

def set_face(rig, kind, frame=None):
    for k, ob in rig['faces'].items():
        hide = (k != kind); ob.hide_render = hide; ob.hide_viewport = hide
        if frame is not None:
            ob.keyframe_insert('hide_render', frame=frame); ob.keyframe_insert('hide_viewport', frame=frame)

def pose(rig, frame=None, **kw):
    """kw: armL/armR=(shoulder_xyz, elbow_x), legL/legR=hip_x, neck=(x,y,z), root=z-rotation, lean=x"""
    def put(ob, rot):
        ob.rotation_euler = Euler(rot)
        if frame is not None: ob.keyframe_insert('rotation_euler', frame=frame)
    for a in ('armL', 'armR'):
        if a in kw:
            shr, elx = kw[a]; put(rig[a]['sh'], shr); put(rig[a]['el'], (elx, 0, 0))
    for l in ('legL', 'legR'):
        if l in kw:
            put(rig[l]['hip'], (kw[l], 0, 0)); put(rig[l]['foot'], (-kw[l] * 0.6, 0, 0))
    if 'neck' in kw: put(rig['neck'], kw['neck'])


def toonify_all(shadow=0.74, edge=0.42):
    """Flat 2-tone cel look like the samurai video: lit colour + one soft shadow tone. EEVEE only."""
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('toon'): continue
        nt = m.node_tree; N = nt.nodes; L = nt.links.new
        b = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None); out = next((n for n in N if n.type == 'OUTPUT_MATERIAL'), None)
        if not b or not out: continue
        d = N.new('ShaderNodeBsdfDiffuse'); s2r = N.new('ShaderNodeShaderToRGB'); L(d.outputs[0], s2r.inputs[0])
        bw = N.new('ShaderNodeRGBToBW'); L(s2r.outputs[0], bw.inputs[0])
        cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'EASE'
        e0, e1 = cr.color_ramp.elements; e0.position = edge - 0.05; e0.color = (shadow, shadow, shadow * 1.04, 1)
        e1.position = edge + 0.05; e1.color = (1, 1, 1, 1); L(bw.outputs[0], cr.inputs[0])
        mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = 1.0
        bc = b.inputs['Base Color']
        if bc.is_linked: L(bc.links[0].from_socket, mul.inputs[6])
        else: mul.inputs[6].default_value = bc.default_value
        L(cr.outputs[0], mul.inputs[7])
        em = N.new('ShaderNodeEmission'); L(mul.outputs[2], em.inputs[0])
        al = b.inputs['Alpha']
        if al.is_linked:
            tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
            L(al.links[0].from_socket, mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
        else: L(em.outputs[0], out.inputs[0])
        m['toon'] = 1
