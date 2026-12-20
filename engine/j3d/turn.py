import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jake as J
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
# world + floor
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*J.lin('#9FB8D8'), 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.8
import bmesh
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)
fm = J.mat('floor', '#C9D3E0', 0.9); fm['toon'] = 1
J.new_obj('floor', bm, fm, None, smooth=False)['noline'] = 1
rigs = []
X = [-3.6, -1.2, 1.2, 3.6]; R = [0, -0.6, -math.pi / 2, math.pi]
for i in range(4):
    r = J.build_jake('jake%d' % i, (X[i], 0, 0), R[i]); rigs.append(r)
J.set_face(rigs[1], 'shock'); J.set_face(rigs[2], 'smile')
J.pose(rigs[1], armL=((-0.5, -2.0, 0.3), -0.25), neck=(0.15, 0, 0.25))   # pointing forward-up
J.pose(rigs[2], armL=((0, -2.5, 0), -0.6), legL=0.25, legR=-0.2)  # wave + step
# lights
def area(name, loc, rot, energy, size, col='#FFFFFF'):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.size = size; l.color = J.lin(col)
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
area('key', (-4, -6, 7), (math.radians(50), 0, math.radians(-30)), 1500, 5, '#FFF2E0')
area('fill', (6, -5, 3), (math.radians(70), 0, math.radians(50)), 500, 6, '#DCE8FF')
area('rim', (0, 6, 5), (math.radians(-60), 0, 0), 900, 6, '#FFFFFF')
cam = bpy.data.cameras.new('cam'); cam.lens = 42; co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co)
co.location = (0, -12, 1.5); co.rotation_euler = (math.radians(88), 0, 0); sc.camera = co
# freestyle (skip face decals + floor)
sc.render.use_freestyle = True; sc.render.line_thickness_mode = 'ABSOLUTE'; sc.render.line_thickness = 2.4
vl = sc.view_layers[0]; fs = vl.freestyle_settings
nol = bpy.data.collections.new('noline'); sc.collection.children.link(nol)
for o in list(sc.collection.objects):
    if o.get('noline'): sc.collection.objects.unlink(o); nol.objects.link(o)
ls = fs.linesets[0] if fs.linesets else fs.linesets.new('ls')
ls.select_by_collection = True; ls.collection = nol; ls.collection_negation = 'EXCLUSIVE'
ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
ls.linestyle = ls.linestyle or bpy.data.linestyles.new('ink'); ls.linestyle.color = J.lin('#16161C'); ls.linestyle.thickness = 2.4
r = sc.render
J.toonify_all()
for nm in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: r.engine = nm; break
    except Exception: pass
sc.eevee.taa_render_samples = 32
r.resolution_x, r.resolution_y = 1600, 760; r.resolution_percentage = int(os.environ.get('PCT', 100))
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
r.filepath = '/tmp/jake_turn.png'; bpy.ops.render.render(write_still=True); print('rendered')
