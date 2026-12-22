# Retratos de un personaje del reparto en estudio neutro.  blender -b -P motor/ficha_persona.py -- <personaje> <carpeta> <plano: cara|busto|cuerpo> <"giro,giro"> <escala>
import sys, os, math; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
QUIEN, SAL, PLANO, GIROS, ESC = sys.argv[sys.argv.index('--') + 1:][:5]
import bpy, time
from mathutils import Vector
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc = bpy.context.scene; import reparto
V = lambda *a: Vector(a); HECHO = os.environ.get('HECHO') == '1'; P = reparto.trae(QUIEN) if HECHO else reparto.Personaje(QUIEN, ropa=os.environ.get('ROPA', '1') == '1')
if os.environ.get('SOLO_MAPAS'): print('MAPAS LISTOS', QUIEN, flush=True); os._exit(0)
if os.environ.get('GUARDA'): reparto.guarda(P)
OJ = V(*P.L['ojo']); K = P.K; alto = P.L['ojo'][2] + .12
def estudio(C, E):
    def luz(loc, e, color, tam): d = bpy.data.lights.new('luz', 'AREA'); d.energy = e * E * E * float(os.environ.get('LUZ', 1.35)); d.color = color; d.size = tam * E; o = bpy.data.objects.new('luz', d); sc.collection.objects.link(o); o.location = C + V(*loc) * E; o.rotation_euler = (C - o.location).to_track_quat('-Z', 'Y').to_euler()
    luz((-1.0, -1.1, .80), 17, (1, .91, .82), .8); luz((1.3, -1.0, .1), 3.6, (.75, .85, 1), 1.0); luz((1.0, 1.3, .6), 13, (.62, .76, 1), .5); luz((-1.2, 1.1, .4), 6, (.62, .76, 1), .5)
    sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.0033, .006, .0144, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 1
C = dict(cara=V(0, -.06, OJ.z - .02 * K), busto=V(0, -.05, OJ.z - .13 * K), cuerpo=V(0, -.03, alto / 2))[PLANO]; W = dict(cara=.36 * K, busto=.62 * K, cuerpo=alto * 1.10)[PLANO]; estudio(C, 1.0 if PLANO != 'cuerpo' else 1.9)
cd = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cd); sc.collection.objects.link(CAM); sc.camera = CAM; cd.lens = 85; cd.clip_start = .02; CAM.location = (0, C.y - W * 85 / 36, C.z + .02); CAM.rotation_euler = (C - CAM.location).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; p_ = bpy.context.preferences.addons['cycles'].preferences; p_.compute_device_type = 'OPTIX'; p_.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p_.devices]; cy = sc.cycles; cy.device = 'GPU'; cy.samples = int(os.environ.get('SPP', 40)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = .035; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'ACCURATE'; cy.denoising_use_gpu = True; cy.max_bounces = 4; cy.transparent_max_bounces = 12; cy.sample_clamp_indirect = 4
sc.render.resolution_x, sc.render.resolution_y = (1080, 1350) if PLANO != 'cuerpo' else (760, 1350); sc.render.resolution_percentage = round(float(ESC) * 100); sc.render.use_compositing = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.file_format = 'PNG'; sc.render.use_persistent_data = True
if getattr(P, 'ojo', None): P.mirar(0, float(os.environ.get('MIRA', -7))); os.makedirs(SAL, exist_ok=True)
for g in GIROS.split(','):
    a = math.radians(float(g)); P.rig.rotation_euler = (0, 0, a); P.rig.location = (C.x - (C.x * math.cos(a) - C.y * math.sin(a)), C.y - (C.x * math.sin(a) + C.y * math.cos(a)), 0); bpy.context.view_layer.update(); sc.render.filepath = os.path.join(SAL, f'{QUIEN}_{PLANO}_{g}.png'); t1 = time.time(); bpy.ops.render.render(write_still=True); print('REN', QUIEN, g, round(time.time() - t1, 1), flush=True)
