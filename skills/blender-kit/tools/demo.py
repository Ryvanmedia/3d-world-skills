"""demo.py - one small scene with everything in the kit, to check it works on your machine and as an example to copy from.
    blender -b --python demo.py -- out.png        or, with the bpy module:   python3 demo.py out.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nodekit import *
import plants, palms, furniture as F, fire_pit as FP, materials as M
out = sys.argv[-1] if sys.argv[-1].endswith('.png') else 'kit_demo.png'; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
def add(me, at=(0, 0, 0), mats=(), rot=0.):
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(me.name, me); o.location = at; o.rotation_euler[2] = rot; col.objects.link(o); return o
def slab(name, x0, y0, x1, y1, z, m, flip=False): me = bpy.data.meshes.new(name); v = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]; me.from_pydata(v, [], [(3, 2, 1, 0) if flip else (0, 1, 2, 3)]); return add(me, mats=[m])
def wall(name, a, b, z0, z1, m): me = bpy.data.meshes.new(name); me.from_pydata([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], [], [(0, 1, 2, 3)]); return add(me, mats=[m])
# ground: lawn, paving with a pool cut into it
lawn, stone = M.lawn('lawn'), M.limestone('stone'); slab('lawn', -60, 8, 60, 90, 0, lawn); [slab('stone_%d' % i, *q, 0, stone) for i, q in enumerate(((-60, -30, -7, 8), (3, -30, 60, 8), (-7, -30, 3, -6), (-7, 1, 3, 8)))]
mos = M.pool_mosaic('mosaic', waterline=-.17); slab('pool_floor', -7, -6, 3, 1, -1.4, mos); [wall('pool_wall_%d' % i, a, b, -1.4, 0, mos) for i, (a, b) in enumerate((((-7, -6), (3, -6)), ((3, -6), (3, 1)), ((3, 1), (-7, 1)), ((-7, 1), (-7, -6))))]; slab('pool_water', -7, -6, 3, 1, -.09, M.pool_water('water')); [M.pool_light('pl_%d' % i, (x, .98, -.7), (0, -1, 0), col, 60.) for i, x in enumerate((-5, -2, 1))]
# plants: every one from its own seed
plants.tree('trumpet_tree', 5, col, (-9.5, 11, 0)); plants.tree('live_oak', 2, col, (7, 24, 0)); plants.tree('mahogany', 2, col, (-14, 27, 0)); plants.tree('small_street', 11, col, (15, 13, 0)); p = palms.palm('palm', 'coco', 7.5, 3); add(p, (11, 9.5, 0), palms.materials('coco'))
rs = np.random.default_rng(1); n = 34; pts = np.c_[np.linspace(-20, 22, n), np.full(n, 9.0) + rs.normal(0, .05, n), np.zeros(n)]; instancer('hedge', [plants.low('hedge', i) for i in range(4)], pts, np.zeros((n, 3)), np.ones((n, 3)) * rs.uniform(.85, 1.05, (n, 1)), np.ones((n, 3)), rs.integers(0, 4, n), col, 'hedge_protos')
k = 46; pts = np.c_[rs.uniform(-20, 22, k), rs.uniform(8.1, 8.55, k), np.zeros(k)]; instancer('border', [plants.low(q, 9) for q in ('cover', 'grass', 'strap')], pts, np.c_[np.zeros((k, 2)), rs.uniform(0, 6.28, k)], np.ones((k, 3)), np.ones((k, 3)), rs.choice(3, k, p=(.6, .25, .15)), col, 'border_protos')
# furniture and fire
white, navy = F.mat_fabric('white', F.srgb(236, 232, 222)), F.mat_fabric('navy', F.srgb(38, 52, 84)); frame = F.mat_paint('frame', F.srgb(232, 232, 228)); add(F.umbrella('umbrella', 1.5, 2.9), (-4.2, 3.6, 0), [white, navy, frame, frame])
for i, x in enumerate((-5.6, -2.8)): add(F.lounger_frame('l%d' % i), (x, 3.2, 0), [frame, frame]); add(F.lounger_cushion('c%d' % i), (x, 3.2, 0), [navy]); add(F.lounger_pillow('p%d' % i), (x, 3.2, 0), [white])
add(FP.ring('fire_ring'), (7.5, 1.5, 0), [FP.mat_concrete('cast'), F.mat_paint('liner', (.02, .02, .02), .6)]); add(FP.rocks('rocks'), (7.5, 1.5, 0), [F.mat_paint('lava', (.012, .012, .013), .8)]); add(FP.logs('logs'), (7.5, 1.5, 0), [FP.mat_logs('charred')]); fl = add(FP.flame_box('flame'), (7.5, 1.5, .3), [FP.mat_flame('fire')]); fl.visible_shadow = False
# light: afternoon sun and a plain sky
s = bpy.data.lights.new('sun', 'SUN'); s.energy = 4.2; s.angle = .0095; s.color = (1., .93, .82); so = add(bpy.data.meshes.new('x')); bpy.data.objects.remove(so); so = bpy.data.objects.new('sun', s); so.rotation_euler = (.85, 0, -.75); col.objects.link(so); w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True; g = NT(w.node_tree); bg = [q for q in w.node_tree.nodes if q.type == 'BACKGROUND'][0]; z = g.xyz(g.t.nodes.new('ShaderNodeTexCoord').outputs['Generated'])[2]; g._set(bg.inputs[0], g.ramp(z, [(0, (.72, .80, .88)), (.12, (.42, .60, .82)), (.6, (.14, .30, .62))])); bg.inputs[1].default_value = .75
c = bpy.data.cameras.new('cam'); c.lens = 30; co = bpy.data.objects.new('cam', c); co.location = (1.5, -17, 5.2); co.rotation_euler = (Vector((-.5, 6, 1.9)) - co.location).to_track_quat('-Z', 'Y').to_euler(); col.objects.link(co); sc.camera = co
r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', 64)); sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 12; r.resolution_x, r.resolution_y = 1600, 900; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .35; r.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True); print('kit demo written', out)
