import bpy, sys, os, math, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jake2 as J
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
w = bpy.data.worlds.new('w'); sc.world = w
w.node_tree.nodes['Background'].inputs[0].default_value = (*J.lin('#AFC4DE'), 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.7
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=20)
J.mesh_obj('floor', bm, J.pmat('floor', '#8C96A6', 0.9), None, smooth=False)
OUT = ['hoodie', 'bomber', 'varsity', 'puffer']; X = [-2.25, -0.75, 0.75, 2.25]
for i, o in enumerate(OUT):
    r = J.build('jake%d' % i, (X[i], 0, 0), -0.35, outfit=o); J.play(r, 'idle-a', start=1)
sc.frame_set(1)
def area(name, loc, rot, energy, size, col='#FFFFFF'):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.size = size; l.color = J.lin(col)
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
area('key', (-3, -5, 5), (math.radians(50), 0, math.radians(-30)), 900, 4, '#FFF0DC')
area('fill', (4, -4, 2.5), (math.radians(70), 0, math.radians(50)), 300, 5, '#DCE8FF')
area('rim', (0, 4, 4), (math.radians(-60), 0, 0), 600, 5)
cam = bpy.data.cameras.new('cam'); cam.lens = 50; co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co)
co.location = (0, -7.6, 0.75); co.rotation_euler = (math.radians(88.5), 0, 0); sc.camera = co
r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
r.resolution_x, r.resolution_y = 1600, 900; sc.view_settings.view_transform = 'Standard'
r.filepath = '/tmp/outfits.png'; bpy.ops.render.render(write_still=True); print('rendered')
