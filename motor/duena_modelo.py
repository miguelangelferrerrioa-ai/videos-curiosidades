# La dueña sola, en estudio neutro (fondo del canal), para enseñar el modelo. Uso:
#   blender -b -P motor/duena_modelo.py -- <carpeta> fotos|giro <escala>     GUARDA=ruta.blend guarda el modelo con sus texturas dentro
import sys, os, time, math; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
SAL, QUE, ESCALA = sys.argv[sys.argv.index('--') + 1:][:3]; ESCALA = float(ESCALA); T0 = time.time()
from blender_base import *
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
from duena import Duena
V = lambda *a: Vector(a); D = Duena(chal=os.environ.get('CHAL', '0') == '1'); RIG = D.rig; OJ = V(*D.L['ojo']); print('CREADA', round(time.time() - T0, 1), flush=True)
C = V(0, -.06, OJ.z - .075)   # centro del giro: el medio de la cabeza
def luz(loc, e, color, tam):
    d = bpy.data.lights.new('luz', 'AREA'); d.energy = e; d.color = color; d.size = tam; o = bpy.data.objects.new('luz', d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (C - V(*loc)).to_track_quat('-Z', 'Y').to_euler()
luz((-.9, -1.3, 2.0), 17, (1, .90, .80), .6); luz((1.3, -1.0, 1.4), 4, (.75, .85, 1), .9); luz((1.0, 1.3, 1.9), 26, (.60, .74, 1), .5); luz((-1.2, 1.1, 1.7), 14, (.60, .74, 1), .5)
sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.0033, .006, .0144, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 1
cd = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cd); sc.collection.objects.link(CAM); sc.camera = CAM; cd.lens = 95; cd.clip_start = .02; CAM.location = (0, C.y - 1.42, C.z + .03); CAM.rotation_euler = (C - CAM.location).to_track_quat('-Z', 'Y').to_euler()
D.pose('jaw', 1.2); D.mirar(0, float(os.environ.get('MIRA', -7)))
def gira(g):
    a = math.radians(g); RIG.rotation_euler = (0, 0, a); RIG.location = (C.x - (C.x * math.cos(a) - C.y * math.sin(a)), C.y - (C.x * math.sin(a) + C.y * math.cos(a)), 0)
sc.render.engine = 'CYCLES'; p_ = bpy.context.preferences.addons['cycles'].preferences; p_.compute_device_type = 'OPTIX'; p_.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p_.devices]; cy = sc.cycles; cy.device = 'GPU'; cy.samples = int(os.environ.get('SPP', 16 if QUE == 'giro' else 64)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = .035; cy.use_denoising = True; cy.denoiser = 'OPTIX'; cy.max_bounces = 4; cy.transparent_max_bounces = 12; cy.sample_clamp_indirect = 4
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = round(ESCALA * 100); sc.render.fps = 24; sc.render.use_motion_blur = False; sc.render.use_compositing = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.file_format = 'PNG'; sc.render.use_persistent_data = True
os.makedirs(SAL, exist_ok=True); N = 96
for n, g in ([(f'giro_{f:04d}', 360 * f / N) for f in range(N)] if QUE == 'giro' else [('foto_1', 0), ('foto_2', 38), ('foto_3', 90), ('foto_4', 180)]):
    r = os.path.join(SAL, n + '.png')
    if QUE == 'giro' and os.path.exists(r): continue
    gira(g); bpy.context.view_layer.update(); sc.render.filepath = r; t1 = time.time(); bpy.ops.render.render(write_still=True); print('REN', n, round(time.time() - t1, 1), flush=True)
if os.environ.get('GUARDA'):
    gira(0); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.environ['GUARDA']), compress=True, copy=True); print('GUARDADO', flush=True)
