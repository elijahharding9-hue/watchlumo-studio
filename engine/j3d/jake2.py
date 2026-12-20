"""Jake v3: cute 3D kid built on the CC0 Mesh2Motion/Quaternius-rig mannequin (66 bones),
so every Mesh2Motion animation (walk, wave, cheer, sit...) plays on him.
Clothes are made from the body itself (displaced copies keep the skin weights)."""
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get('WL_ASSETS', os.path.join(HERE, 'assets'))
MODEL = os.path.join(ASSETS, 'model.glb')
ANIM = os.path.join(ASSETS, 'anim')

def lin(h):
    h = h.lstrip('#'); o = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255; o.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return tuple(o)

_M = {}
def pmat(name, col, rough=0.5, sss=0.0, sheen=0.0, emit=0.0, spec=0.5):
    if name in _M: return _M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(col), 1); b.inputs['Roughness'].default_value = rough
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1.0, 0.35, 0.2)
        b.inputs['Subsurface Scale'].default_value = 0.03
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    if emit: b.inputs['Emission Color'].default_value = (*lin(col), 1); b.inputs['Emission Strength'].default_value = emit
    b.inputs['Specular IOR Level'].default_value = spec
    _M[name] = m; return m

def _nodes(m):
    nt = m.node_tree; return nt, nt.nodes, nt.links.new

def jacket_mat():
    if 'jk' in _M: return _M['jk']
    m = pmat('jk', '#F26A10', 0.38, sheen=0.25); nt, N, L = _nodes(m); b = N['Principled BSDF']
    uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'band'; sep = N.new('ShaderNodeSeparateXYZ'); L(uv.outputs[0], sep.inputs[0])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 10.0; L(sep.outputs['Y'], mu.inputs[0])
    pp = N.new('ShaderNodeMath'); pp.operation = 'PINGPONG'; pp.inputs[1].default_value = 0.5; L(mu.outputs[0], pp.inputs[0])
    pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 0.3; L(pp.outputs[0], pw.inputs[0])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.9; bump.inputs['Distance'].default_value = 0.02
    inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; L(sep.outputs['X'], inv.inputs[1])
    mx = N.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; L(pw.outputs[0], mx.inputs[0]); L(inv.outputs[0], mx.inputs[1])
    pw = mx.outputs[0]
    L(pw, bump.inputs['Height']); L(bump.outputs[0], b.inputs['Normal'])
    cr = N.new('ShaderNodeValToRGB'); e0, e1 = cr.color_ramp.elements
    e0.position = 0.0; e0.color = (*lin('#B5480A'), 1); e1.position = 0.35; e1.color = (*lin('#F26A10'), 1)
    L(pw, cr.inputs[0]); L(cr.outputs[0], b.inputs['Base Color'])
    return m

def legs_mat(col):
    key = 'legs' + col
    if key in _M: return _M[key]
    m = pmat(key, col, 0.85); nt, N, L = _nodes(m); b = N['Principled BSDF']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 240
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.15
    L(nz.outputs['Fac'], bump.inputs['Height']); L(bump.outputs[0], b.inputs['Normal'])
    return m

def shoe_mat():
    if 'sh' in _M: return _M['sh']
    m = pmat('sh', '#F4F4F4', 0.5); nt, N, L = _nodes(m); b = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], sep.inputs[0])
    lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 0.22; L(sep.outputs['Z'], lt.inputs[0])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; L(lt.outputs[0], mix.inputs[0])
    mix.inputs[6].default_value = (*lin('#F4F4F4'), 1); mix.inputs[7].default_value = (*lin('#3A3A40'), 1)
    L(mix.outputs[2], b.inputs['Base Color']); return m

def scarf_mat():
    if 'sc' in _M: return _M['sc']
    m = pmat('sc', '#D63A2F', 0.9, sheen=0.6); nt, N, L = _nodes(m); b = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], sep.inputs[0])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 4.0; L(sep.outputs['Z'], mu.inputs[0])
    fr = N.new('ShaderNodeMath'); fr.operation = 'FRACT'; L(mu.outputs[0], fr.inputs[0])
    gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.7; L(fr.outputs[0], gt.inputs[0])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; L(gt.outputs[0], mix.inputs[0])
    mix.inputs[6].default_value = (*lin('#D63A2F'), 1); mix.inputs[7].default_value = (*lin('#F3E9E2'), 1)
    L(mix.outputs[2], b.inputs['Base Color']); return m

def link(ob, coll):
    (coll or bpy.context.scene.collection).objects.link(ob); return ob

def mesh_obj(name, bm, mat, coll, smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    ob = bpy.data.objects.new(name, me)
    if mat: me.materials.append(mat)
    return link(ob, coll)

def cyl_bm(r1, r2, depth, seg=24):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=depth); return bm

def usphere(r, u=48, v=32):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r); return bm

def to_bone(ob, arm, bone):
    """Parent ob to a bone keeping its current world transform (rest pose)."""
    mw = ob.matrix_world.copy(); b = arm.data.bones[bone]
    ob.parent = arm; ob.parent_type = 'BONE'; ob.parent_bone = bone
    tail = arm.matrix_world @ b.matrix_local @ Matrix.Translation((0, b.length, 0))
    ob.matrix_parent_inverse = tail.inverted()

def dom_group(ob, v):
    if not v.groups: return ''
    g = max(v.groups, key=lambda g: g.weight); return ob.vertex_groups[g.group].name

def region_copy(body, name, keep, mat, push, coll, extra=None):
    """Copy of the body keeping only verts whose main bone is in keep; pushed out along normals."""
    me = body.data.copy(); ob = bpy.data.objects.new(name, me); link(ob, coll)
    ob.parent = body.parent; ob.matrix_world = body.matrix_world.copy()
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    bm = bmesh.new(); bm.from_mesh(me); dl = bm.verts.layers.deform.active
    names = [vg.name for vg in body.vertex_groups]; kill = []
    for v in bm.verts:
        d = v[dl]; g = names[max(d.items(), key=lambda kv: kv[1])[0]] if d else ''
        ok = g in keep if not extra else (g in keep or extra(g, v.co))
        if not ok: kill.append(v)
    bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(me); bm.free()
    me.materials.clear(); me.materials.append(mat)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    sm = ob.modifiers.new('smooth', 'SMOOTH'); sm.factor = 1.0; sm.iterations = 12
    d = ob.modifiers.new('push', 'DISPLACE'); d.direction = 'NORMAL'; d.strength = push; d.mid_level = 0
    am = ob.modifiers.new('arm', 'ARMATURE'); am.object = body.parent
    s = ob.modifiers.new('sub', 'SUBSURF'); s.levels = 1; s.render_levels = 2
    so = ob.modifiers.new('sol', 'SOLIDIFY'); so.thickness = 0.008; so.offset = -1
    return ob

ARMS = {'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'lowerarm_l', 'lowerarm_r'}
TORSO = {'spine_01', 'spine_02', 'spine_03'}
LEGS = {'pelvis', 'thigh_l', 'thigh_r', 'calf_l', 'calf_r'}
FEET = {'foot_l', 'foot_r', 'ball_l', 'ball_r'}

def torus(R1=1.0, r2=0.1, u=64, v=12):
    bm = bmesh.new(); rings = []
    for i in range(u):
        a = 2 * math.pi * i / u; ring = []
        for j in range(v):
            b = 2 * math.pi * j / v; rr = R1 + r2 * math.cos(b)
            ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), r2 * math.sin(b))))
        rings.append(ring)
    for i in range(u):
        for j in range(v):
            bm.faces.new((rings[i][j], rings[(i + 1) % u][j], rings[(i + 1) % u][(j + 1) % v], rings[i][(j + 1) % v]))
    return bm

def ring(name, mat, coll, arm, bone, loc, rx, ry, minor, rot=(0, 0, 0)):
    ob = mesh_obj(name, torus(1.0, minor / max(rx, ry), 64, 10), mat, coll)
    ob.location = loc; ob.scale = (rx, ry, max(rx, ry)); ob.rotation_euler = rot; to_bone(ob, arm, bone); return ob

def seg_dist(p, a, b):
    ab = b - a; t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-9))); return (a + ab * t - p).length

def skin_garment(name, joints, edges, mat, arm, coll, bones, sub=2):
    """Continuous tube mesh from a joint graph (skin modifier), then auto-weighted to the nearest bones."""
    idx = {k: i for i, (k, _, _) in enumerate(joints)}
    me = bpy.data.meshes.new(name + '_sk'); me.from_pydata([c for _, c, _ in joints], [(idx[a], idx[b]) for a, b in edges], [])
    tmp = bpy.data.objects.new(name + '_sk', me); bpy.context.scene.collection.objects.link(tmp)
    mod = tmp.modifiers.new('skin', 'SKIN'); sv = me.skin_vertices[0].data
    for i, (_, _, (rx, ry)) in enumerate(joints): sv[i].radius = (rx, ry)
    sv[0].use_root = True
    ss = tmp.modifiers.new('sub', 'SUBSURF'); ss.levels = sub
    dg = bpy.context.evaluated_depsgraph_get(); ev = tmp.evaluated_get(dg)
    out = bpy.data.meshes.new_from_object(ev); bpy.data.objects.remove(tmp); bpy.data.meshes.remove(me)
    uv = out.uv_layers.new(name='band')
    for lp in out.loops:
        c = out.vertices[lp.vertex_index].co; ax_ = abs(c.x)
        mk = 1.0 if (ax_ < 0.14 or ax_ > 0.30) else (max(0.0, 1 - (ax_ - 0.14) / 0.04) if ax_ < 0.2 else min(1.0, (ax_ - 0.26) / 0.04) if ax_ > 0.26 else 0.0)
        uv.data[lp.index].uv = (mk, c.z if ax_ < 0.2 else 2.0 + ax_)
    ob = bpy.data.objects.new(name, out); link(ob, coll); out.materials.append(mat)
    out.polygons.foreach_set('use_smooth', [True] * len(out.polygons))
    segs = []
    for bn in bones:
        b = arm.data.bones[bn]; segs.append((bn, arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local))
    groups = {bn: ob.vertex_groups.new(name=bn) for bn in bones}
    for v in out.vertices:
        ds = sorted(((seg_dist(v.co, a, b_), bn) for bn, a, b_ in segs))[:3]
        ws = [(1.0 / max(d, 0.004) ** 4, bn) for d, bn in ds]; tot = sum(w for w, _ in ws)
        for w, bn in ws: groups[bn].add([v.index], w / tot, 'REPLACE')
    ob.parent = arm; am = ob.modifiers.new('arm', 'ARMATURE'); am.object = arm
    s2 = ob.modifiers.new('sub', 'SUBSURF'); s2.levels = 0; s2.render_levels = 1
    return ob

OUTFITS = {
    # name: body colour, sleeve colour, roughness, band colour, legs colour, extras
    'puffer':  dict(body='#F26A10', sleeve=None, rough=0.38, band='#D85A0C', legs='#3D5E92', kind='puffer', scarf=True),
    'hoodie':  dict(body='#F07020', sleeve=None, rough=0.85, band='#D45E14', legs='#5E636E', kind='hoodie', scarf=False),
    'bomber':  dict(body='#5E6B3A', sleeve=None, rough=0.55, band='#22252B', legs='#25282F', kind='bomber', scarf=False),
    'varsity': dict(body='#C8332B', sleeve='#F1E8D8', rough=0.7, band='#2B2F45', legs='#34496E', kind='varsity', scarf=False),
}

def fabric_mat(key, body, sleeve, rough, puffer=False):
    if key in _M: return _M[key]
    if puffer: return jacket_mat()
    m = pmat(key, body, rough, sheen=0.3); nt, N, L = _nodes(m); b = N['Principled BSDF']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 300
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.12
    L(nz.outputs['Fac'], bump.inputs['Height']); L(bump.outputs[0], b.inputs['Normal'])
    if sleeve:
        uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'band'; sep = N.new('ShaderNodeSeparateXYZ'); L(uv.outputs[0], sep.inputs[0])
        gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 2.26; L(sep.outputs['Y'], gt.inputs[0])
        mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; L(gt.outputs[0], mix.inputs[0])
        mix.inputs[6].default_value = (*lin(body), 1); mix.inputs[7].default_value = (*lin(sleeve), 1)
        L(mix.outputs[2], b.inputs['Base Color'])
    return m

def build(name='jake', loc=(0, 0, 0), rot=0.0, scale=0.74, coll=None, outfit='hoodie'):
    O = OUTFITS[outfit]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=MODEL)
    new = set(bpy.data.objects) - before
    arm = next(o for o in new if o.type == 'ARMATURE'); body = next(o for o in new if o.type == 'MESH' and o.vertex_groups)
    for o in new:
        if o not in (arm, body): bpy.data.objects.remove(o)
    if coll:
        for o in (arm, body):
            for c in o.users_collection: c.objects.unlink(o)
            coll.objects.link(o)
    arm.name = name; body.name = name + '_skin'
    skin = pmat('skin', '#F2C4A0', 0.5, sss=0.2)
    # clothes: smooth continuous garments (skin modifier), weighted to nearby bones
    J_ = [('p', (0, 0.01, 0.90), (0.165, 0.125)), ('s1', (0, 0.01, 1.05), (0.158, 0.118)), ('s2', (0, 0.01, 1.20), (0.165, 0.12)),
          ('s3', (0, 0.015, 1.34), (0.17, 0.12)), ('nk', (0, 0.02, 1.46), (0.085, 0.08))]
    for s_, sd in ((1, 'l'), (-1, 'r')):
        J_ += [('sh' + sd, (s_ * 0.19, 0.03, 1.425), (0.085, 0.085)), ('el' + sd, (s_ * 0.47, 0.07, 1.44), (0.068, 0.068)),
               ('wr' + sd, (s_ * 0.72, 0.068, 1.439), (0.064, 0.064))]
    E_ = [('p', 's1'), ('s1', 's2'), ('s2', 's3'), ('s3', 'nk'), ('s3', 'shl'), ('shl', 'ell'), ('ell', 'wrl'),
          ('s3', 'shr'), ('shr', 'elr'), ('elr', 'wrr')]
    jk = skin_garment(name + '_jacket', J_, E_, fabric_mat('top_' + outfit, O['body'], O['sleeve'], O['rough'], O['kind'] == 'puffer'), arm, coll,
                      ['pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'lowerarm_l', 'lowerarm_r', 'hand_l', 'hand_r'])
    L_ = [('w', (0, 0.01, 0.95), (0.13, 0.095))]
    for s_, sd in ((1, 'l'), (-1, 'r')):
        L_ += [('h' + sd, (s_ * 0.092, 0.0, 0.86), (0.088, 0.088)), ('k' + sd, (s_ * 0.089, -0.019, 0.526), (0.07, 0.07)),
               ('a' + sd, (s_ * 0.089, 0.045, 0.13), (0.062, 0.062))]
    LE_ = [('w', 'hl'), ('hl', 'kl'), ('kl', 'al'), ('w', 'hr'), ('hr', 'kr'), ('kr', 'ar')]
    lg = skin_garment(name + '_jeans', L_, LE_, legs_mat(O['legs']), arm, coll, ['pelvis', 'thigh_l', 'thigh_r', 'calf_l', 'calf_r'])
    # puffer details: quilt lines come from a 'band' UV (torso: height, sleeves: distance out); hem, cuffs, zip
    vs = [v.co for v in jk.data.vertices]
    def meas_z(z):
        sl = [c for c in vs if abs(c.z - z) < 0.012 and abs(c.x) < 0.24]
        return max(abs(c.x) for c in sl), max(abs(c.y - 0.012) for c in sl)
    def meas_x(x):
        sl = [c for c in vs if abs(abs(c.x) - x) < 0.01]
        return max(((c.y - 0.068) ** 2 + (c.z - 1.44) ** 2) ** 0.5 for c in sl)
    band = pmat('band_' + outfit, O['band'], 0.75)
    rx, ry = meas_z(0.93); ring(name + '_hem', band, coll, arm, 'pelvis', (0, 0.012, 0.93), rx + 0.004, ry + 0.004, 0.02)
    for s_, sd in ((1, 'l'), (-1, 'r')):
        rr = meas_x(0.70); ring(name + '_cuff', band, coll, arm, 'lowerarm_' + sd, (s_ * 0.70, 0.068, 1.44), rr + 0.003, rr + 0.003, 0.016, (0, math.pi / 2, 0))
    def front_y(z):
        return min(c.y for c in vs if abs(c.x) < 0.012 and abs(c.z - z) < 0.02)
    if O['kind'] == 'puffer':
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        zp = mesh_obj(name + '_zip', bm, pmat('zip', '#2A2A30', 0.35), coll, smooth=False)
        zp.location = (0, front_y(1.13) - 0.001, 1.13); zp.scale = (0.012, 0.008, 0.40); to_bone(zp, arm, 'spine_02')
    else:
        # neck + crew collar
        nk = mesh_obj(name + '_neck', cyl_bm(0.052, 0.05, 0.2), skin, coll); nk.location = (0, 0.02, 1.52); to_bone(nk, arm, 'neck_01')
        ring(name + '_collar', band if O['kind'] != 'hoodie' else fabric_mat('top_' + outfit, O['body'], None, O['rough']), coll, arm, 'spine_03', (0, 0.02, 1.455), 0.085, 0.08, 0.016)
        if O['kind'] == 'bomber':
            ring(name + '_tee', pmat('tee', '#F2F2F2', 0.8), coll, arm, 'spine_03', (0, 0.017, 1.44), 0.075, 0.07, 0.012)
            bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
            zp = mesh_obj(name + '_zip', bm, pmat('zip', '#2A2A30', 0.35), coll, smooth=False)
            zp.location = (0, front_y(1.13) - 0.001, 1.13); zp.scale = (0.01, 0.006, 0.40); to_bone(zp, arm, 'spine_02')
        if O['kind'] == 'hoodie':
            top = fabric_mat('top_' + outfit, O['body'], None, O['rough'])
            bm = usphere(0.16, 48, 32); kill = [v for v in bm.verts if v.co.y < -0.01 or v.co.z > 0.07]
            bmesh.ops.delete(bm, geom=kill, context='VERTS')
            hd = mesh_obj(name + '_hood', bm, top, coll); hd.location = (0, 0.075, 1.47); hd.scale = (1.05, 0.75, 0.8)
            so = hd.modifiers.new('sol', 'SOLIDIFY'); so.thickness = 0.02; to_bone(hd, arm, 'spine_03')
            bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
            pk = mesh_obj(name + '_pocket', bm, top, coll); pk.location = (0, front_y(1.0) + 0.004, 1.0); pk.scale = (0.2, 0.02, 0.1)
            sv = pk.modifiers.new('sub', 'SUBSURF'); sv.levels = 2; sv.render_levels = 2; to_bone(pk, arm, 'spine_01')
            for s_ in (1, -1):
                st = mesh_obj(name + '_string', cyl_bm(0.005, 0.005, 0.11), pmat('string', '#F4F0EA', 0.7), coll)
                st.location = (s_ * 0.035, front_y(1.33) - 0.006, 1.33); to_bone(st, arm, 'spine_03')
        if O['kind'] == 'varsity':
            for z in (0.95, ):
                pass
        # ankle cuffs on joggers
        lvs = [v.co for v in lg.data.vertices]
        if O['kind'] == 'hoodie':
            for s_, sd in ((1, 'l'), (-1, 'r')):
                sl = [c for c in lvs if abs(c.z - 0.16) < 0.012 and (c.x * s_) > 0]
                ra = max(((c.x - s_ * 0.089) ** 2 + (c.y - 0.04) ** 2) ** 0.5 for c in sl)
                ring(name + '_acuff', pmat('legcuff', '#4A4E57', 0.9), coll, arm, 'calf_' + sd, (s_ * 0.089, 0.04, 0.16), ra + 0.003, ra + 0.003, 0.018)
    for s_, sd in ((1, 'l'), (-1, 'r')):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        shoe = mesh_obj(name + '_shoe', bm, shoe_mat(), coll, smooth=True)
        shoe.location = (s_ * 0.092, -0.07, 0.065); shoe.scale = (0.15, 0.32, 0.15)
        sv = shoe.modifiers.new('sub', 'SUBSURF'); sv.levels = 2; sv.render_levels = 3
        to_bone(shoe, arm, 'foot_' + sd)
    # skin keeps only hands + neck
    bm = bmesh.new(); bm.from_mesh(body.data); dl = bm.verts.layers.deform.active
    names = [vg.name for vg in body.vertex_groups]
    keep_skin = lambda g: g.startswith(('hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))
    kill = [v for v in bm.verts if not (v[dl] and keep_skin(names[max(v[dl].items(), key=lambda kv: kv[1])[0]]))]
    bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(body.data); bm.free()
    body.data.materials.clear(); body.data.materials.append(skin)
    body.data.polygons.foreach_set('use_smooth', [True] * len(body.data.polygons))
    s = body.modifiers.new('sub', 'SUBSURF'); s.levels = 1; s.render_levels = 2
    # ---- cute head (rest-pose world coords, then parented to the head bone)
    R = 0.185; HC = Vector((0, -0.02, 1.575 + R * 0.70))
    head = mesh_obj(name + '_head', usphere(R, 64, 48), skin, coll); head.location = HC; head.scale = (1.0, 0.96, 0.97)
    parts = [head]
    ink = pmat('ink', '#1C1416', 0.4); white = pmat('eyew', '#FFFFFF', 0.08)
    iris = pmat('iris', '#5A3A22', 0.2); pupil = pmat('pupil', '#0A0808', 0.1); shine = pmat('shine', '#FFFFFF', 0.1, emit=3.0)
    for s_ in (1, -1):
        eR = 0.052; ec = HC + Vector((s_ * 0.072, -R * 0.80, 0.005))
        e = mesh_obj(name + '_eye', usphere(eR, 32, 24), white, coll); e.location = ec; e.scale = (1, 0.7, 1.12); parts.append(e)
        i = mesh_obj(name + '_iris', usphere(eR * 0.62, 32, 24), iris, coll); i.location = ec + Vector((0, -eR * 0.58, -0.004)); i.scale = (1, 0.35, 1.12); parts.append(i)
        p = mesh_obj(name + '_pupil', usphere(eR * 0.34, 24, 16), pupil, coll); p.location = ec + Vector((0, -eR * 0.72, -0.004)); p.scale = (1, 0.3, 1.1); parts.append(p)
        h = mesh_obj(name + '_shine', usphere(eR * 0.13, 12, 8), shine, coll); h.location = ec + Vector((s_ * -0.012 + 0.014, -eR * 0.80, 0.016)); parts.append(h)
        # brow (curved bevelled curve)
        cu = bpy.data.curves.new(name + '_brow', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0075; cu.bevel_resolution = 3
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
        for k, (dx, dz) in enumerate(((-0.028, -0.004), (0.0, 0.006), (0.028, -0.002))):
            pt = sp.bezier_points[k]; pt.co = (s_ * dx, 0, dz); pt.handle_left_type = pt.handle_right_type = 'AUTO'
        bo = link(bpy.data.objects.new(name + '_brow', cu), coll); bo.data.materials.append(pmat('hair', '#3B2A22', 0.45))
        bo.location = HC + Vector((s_ * 0.074, -R * 0.95, 0.066)); bo.rotation_euler = (math.radians(-12), 0, 0); parts.append(bo)
        ear = mesh_obj(name + '_ear', usphere(0.04, 24, 16), skin, coll); ear.location = HC + Vector((s_ * R * 0.97, 0.0, -0.01)); ear.scale = (0.45, 0.8, 1.0); parts.append(ear)
        ck = mesh_obj(name + '_cheek', usphere(0.026, 16, 12), pmat('blush', '#F09A8A', 0.6), coll); ck.location = HC + Vector((s_ * 0.105, -R * 0.83, -0.05)); ck.scale = (1, 0.3, 0.6); parts.append(ck)
    nose = mesh_obj(name + '_nose', usphere(0.019, 24, 16), pmat('nose', '#EBB08A', 0.5, sss=0.2), coll); nose.location = HC + Vector((0, -R * 0.99, -0.03)); nose.scale = (1.1, 0.8, 0.9); parts.append(nose)
    # mouth: smile curve
    cu = bpy.data.curves.new(name + '_mouth', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.006; cu.bevel_resolution = 3
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for k, (dx, dz, dy) in enumerate(((-0.035, 0.008, 0.01), (0.0, -0.01, 0.0), (0.035, 0.008, 0.01))):
        pt = sp.bezier_points[k]; pt.co = (dx, dy, dz); pt.handle_left_type = pt.handle_right_type = 'AUTO'
    mo = link(bpy.data.objects.new(name + '_mouth', cu), coll); mo.data.materials.append(pmat('mouth', '#6B2424', 0.5))
    mo.location = HC + Vector((0, -R * 0.94, -0.085)); parts.append(mo)
    # hair: cap with a clean hairline + chunky swept locks
    hair = pmat('hair', '#3B2A22', 0.45)
    bm = usphere(R * 1.006, 160, 96); kill = []
    for v in bm.verts:
        n = v.co.normalized(); back = (1 + n.y) / 2; back = back * back * (3 - 2 * back)
        front = 0.40 - 0.35 * n.x * n.x
        line = front * (1 - back) + (-0.58) * back
        if n.z < line: kill.append(v)
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    cap = mesh_obj(name + '_hair', bm, hair, coll); cap.location = HC; cap.scale = head.scale
    so = cap.modifiers.new('sol', 'SOLIDIFY'); so.thickness = 0.004; so.offset = 1; parts.append(cap)
    # chunky cartoon locks covering the scalp, flowing away from the crown (fringe swept to one side)
    crown = Vector((0.05, 0.35, 0.94)).normalized(); NL = 90; ga = math.pi * (3 - math.sqrt(5)); rng = __import__('random').Random(7)
    lockbm = bmesh.new()
    for k in range(NL):
        zz = 1 - 2 * (k + 0.5) / NL; rr = math.sqrt(1 - zz * zz); th = ga * k
        n = Vector((rr * math.cos(th), rr * math.sin(th), zz))
        back = (1 + n.y) / 2; back = back * back * (3 - 2 * back)
        line = (0.30 - 0.35 * n.x * n.x) * (1 - back) + (-0.62) * back
        if n.z < line + 0.16: continue
        t = n * n.dot(crown) - crown
        if t.length < 1e-3: t = Vector((0, -1, 0))
        t.normalize()
        front = max(0.0, -n.y) * max(0.0, 1 - n.z)
        side = Vector((1, 0, 0)) - n * n.x
        t = (t + side.normalized() * 0.55 * front).normalized()
        L_ = (0.15 - 0.06 * front) * rng.uniform(0.9, 1.1); W_ = 0.075 * rng.uniform(0.9, 1.15); T_ = 0.02
        zax = (t * 0.96 + n * 0.12).normalized(); xax = n.cross(zax).normalized(); yax = zax.cross(xax)
        base = n * R * 1.0
        if n.y < -0.15 and zax.z < -0.05:
            lim = 0.40 * R if abs(n.x) < 0.55 else 0.05 * R
            L_ = max(0.02, min(L_, (base.z - lim) / -zax.z))
        tmp = usphere(1.0, 14, 10)
        for v in tmp.verts:
            u = (v.co.z + 1) / 2; taper = (math.sin(math.pi * min(1.0, u * 0.85 + 0.15)) ** 0.7) * (1 - u) ** 0.25
            lx = v.co.x * W_ * taper; ly = v.co.y * T_ * taper - 0.45 * (u * L_) ** 2 / R
            lz = u * L_
            v.co = base + xax * lx + yax * ly + zax * lz
        tmp_me = bpy.data.meshes.new('t'); tmp.to_mesh(tmp_me); tmp.free(); lockbm.from_mesh(tmp_me); bpy.data.meshes.remove(tmp_me)
    lk = mesh_obj(name + '_locks', lockbm, hair, coll); lk.location = HC; lk.scale = head.scale; parts.append(lk)
    # scarf ring on the neck
    if O['scarf']:
        build_scarf(name, arm, coll)
    for p in parts: to_bone(p, arm, 'head')
    mover = bpy.data.objects.new(name + '_mover', None); link(mover, coll)
    arm.parent = mover; mover.scale = (scale, scale, scale); mover.location = loc; mover.rotation_euler = (0, 0, rot)
    return dict(arm=arm, name=name, mover=mover)

def build_scarf(name, arm, coll):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=48, radius1=0.098, radius2=0.085, depth=0.10)
    bmesh.ops.solidify(bm, geom=bm.faces, thickness=0.03)
    scf = mesh_obj(name + '_scarf', bm, scarf_mat(), coll); scf.location = (0, 0.01, 1.49); scf.scale = (1.15, 1.05, 1)
    to_bone(scf, arm, 'neck_01')
    tail = bmesh.new(); bmesh.ops.create_cube(tail, size=1.0)
    tl = mesh_obj(name + '_scarftail', tail, scarf_mat(), coll); tl.location = (0.04, -0.125, 1.38); tl.scale = (0.05, 0.016, 0.15)
    bv = tl.modifiers.new('bv', 'BEVEL'); bv.width = 0.004; bv.segments = 2
    to_bone(tl, arm, 'spine_03')

_ACTS = {}
def action(name):
    if name in _ACTS: return _ACTS[name]
    before = set(bpy.data.objects); acts = set(bpy.data.actions)
    bpy.ops.import_scene.gltf(filepath=os.path.join(ANIM, name + '.glb'))
    for o in set(bpy.data.objects) - before: bpy.data.objects.remove(o)
    a = next(iter(set(bpy.data.actions) - acts)); a.use_fake_user = True; _ACTS[name] = a; return a

def play(rig, anim, start=1, speed=1.0):
    """Put an animation on the rig as an NLA strip starting at frame `start`."""
    arm = rig['arm']; ad = arm.animation_data or arm.animation_data_create()
    act = action(anim); tr = ad.nla_tracks.new(); st = tr.strips.new(anim, int(start), act)
    st.scale = 1.0 / speed; st.extrapolation = 'HOLD'
    try: st.action_slot = act.slots[0]
    except Exception: pass
    return st
