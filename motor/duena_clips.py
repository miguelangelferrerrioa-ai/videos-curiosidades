# Clips de presentación de la dueña (Cycles) en su puerta, con el papel y la madera de la casa. Uso:
#   CLIP=mira|asoma|cruje blender -b -P motor/duena_clips.py -- <carpeta> <"0.5,2"|todo> <escala>      (reanudable: no repite fotogramas hechos)
import sys, os, time; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
SAL, QUE = sys.argv[sys.argv.index('--') + 1:][:2]; ESCALA = float(sys.argv[-1]); T0 = time.time()
from blender_base import *
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
import duena; from duena import Duena; from manos_pov import base as base_mano, POSES
from mathutils import noise as nz_
CLIP = os.environ.get('CLIP', 'mira'); DUR = dict(mira=4.0, asoma=4.0, cruje=4.0)[CLIP]; V = lambda *a: Vector(a)
src = open(os.path.join(AQUI, 'blender_traductor2.py'), encoding='utf-8').read(); ini = src.index("M_PAPEL = pbr('decrepit"); exec(src[ini:src.index("M_ZOCALO = pbr", ini)])
M_MAD = pbr('fine_grained_wood', .9, nombre='marco', tinte='#c9976a', bump=.7); M_PUE = pbr('fine_grained_wood', .7, nombre='puerta', tinte='#7a5236', bump=.45); M_YESO = pbr('damaged_plaster', 2.4, nombre='yeso', tinte='#8f8a80', bump=.8); M_SUE = pbr('wood_floor_worn', 1.6, nombre='suelo_m', tinte='#b89a80')
A, H, G = .40, 2.02, .16
def cj(n, x0, x1, y0, y1, z0, z1, m, b=0): o = caja(n, ((x0 + x1) / 2, (y0 + y1) / 2, z0), (x1 - x0, y1 - y0, z1 - z0), m); (bisel(o, b) if b else None); return o
cj('mi', -2, -A, 0, G, 0, 2.8, M_PAPEL); cj('md', A, 2, 0, G, 0, 2.8, M_PAPEL); cj('ma', -A, A, 0, G, H, 2.8, M_PAPEL)
for x0, x1 in ((-A - .11, -A + .012), (A - .012, A + .11)): cj('tapa', x0, x1, -.022, .0, 0, H + .1, M_MAD, .006); cj('canto', x0 + .02, x1 - .02, -.032, -.02, 0, H + .09, M_MAD, .005)
cj('dintel', -A - .13, A + .13, -.024, .0, H - .012, H + .12, M_MAD, .006)
for sg in (-1, 1): cj('jamba', sg * A - .012, sg * A + .012, 0, G, 0, H, M_MAD, .003)
cj('suelo', -2, 2, -3, 4, -.05, 0, M_SUE); cj('fondo', -2.2, 2.2, 2.6, 2.7, 0, 2.8, M_YESO); cj('lat', 1.6, 1.7, .2, 2.7, 0, 2.8, M_YESO); cj('lat2', -1.7, -1.6, .2, 2.7, 0, 2.8, M_YESO)
bi = vacio('bisagra', (A - .015, G - .02, 0)); pu = caja('hoja', (-(2 * A - .03) / 2, 0, .008), (2 * A - .03, .038, H - .02), M_PUE, padre=bi); bisel(pu, .004); bi.rotation_euler.z = math.radians(-82)
D = Duena(); RIG = D.rig; OJ = V(*D.L['ojo']); print('CREADA', round(time.time() - T0, 1), flush=True)
def luz(tipo, loc, e, color, hacia=None, **k):
    d = bpy.data.lights.new('luz', tipo); d.energy = e; d.color = color; o = bpy.data.objects.new('luz', d); sc.collection.objects.link(o); o.location = loc
    for a, b in k.items(): setattr(d, a, b)
    if hacia is not None: o.rotation_euler = (Vector(hacia) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
LUNA = luz('AREA', (-1.2, 2.2, 2.1), 26, (.48, .64, 1), (0, .2, 1.4), size=.7); LUNA2 = luz('AREA', (1.3, 1.6, 1.9), 9, (.55, .68, 1), (0, .2, 1.4), size=.5)
LAMP = luz('AREA', (1.3, -1.2, 2.0), 3.0, (1, .62, .32), (0, 0, 1.4), size=.35); LINT = luz('SPOT', (0, -1, 1.5), 40, (1, .86, .68), (0, 0, 1.4), spot_size=math.radians(34), spot_blend=.75, shadow_soft_size=.02)
sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.004, .006, .011, 1)
cd = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cd); sc.collection.objects.link(CAM); sc.camera = CAM; cd.clip_start = .02; cd.dof.use_dof = True
MANO = {}
for l in 'LR':
    e = vacio(f'mano_{l}'); e.rotation_mode = 'QUATERNION'; MANO[l] = e; ik = RIG.pose.bones[f'lowerarm02.{l}'].constraints.new('IK'); ik.target = e; ik.chain_count = 4; ik.iterations = 120; cr = RIG.pose.bones[f'wrist.{l}'].constraints.new('COPY_ROTATION'); cr.target = e; ik.influence = cr.influence = 0
def R(b, x=0, y=0, z=0): RIG.pose.bones[b].rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
def parpado(k, abre=0.0):   # k 0..1 cerrado; abre: grados de más
    for l in 'LR': R(f'orbicularis03.{l}', PAR[0] * k - abre); R(f'orbicularis04.{l}', PAR[1] * k + abre * .5)
PAR = [float(q) for q in os.environ.get('PAR', '30,-12').split(',')]
def tramo(t, *p):   # p: (t, valor) con suavizado
    for (a, x), (b, y) in zip(p, p[1:]):
        if t <= b: return x + (y - x) * sm(a, b, t)
    return p[-1][1]
def pest(t, *cu): return max([0] + [max(0, 1 - abs(t - c) / (.075 if t < c else .14)) ** .7 for c in cu])
def nn(t, f, s): return nz_.noise(V(t * f, s * 7.3, .5))
def cara(boca=0, tuerce=0):   # boca en grados de mandíbula
    R('jaw', boca, tuerce, 0)
def camara(p, a, lente, foco, f=4.0, t=0, m=1.0):
    p = V(*p) + V(nn(t, .7, 1), nn(t, .6, 2), nn(t, .8, 3)) * .012 * m; a = V(*a) + V(nn(t, .8, 4), 0, nn(t, .9, 5)) * .010 * m; CAM.location = p; CAM.rotation_euler = (a - p).to_track_quat('-Z', 'Y').to_euler(); cd.lens = lente; cd.dof.focus_distance = (Vector(foco) - p).length; cd.dof.aperture_fstop = f; return p
def linterna(p, a, e, t): q = V(*p); LINT.location = q; LINT.rotation_euler = ((V(*a) + V(nn(t, 1.1, 8), 0, nn(t, 1.0, 9)) * .03) - q).to_track_quat('-Z', 'Y').to_euler(); LINT.data.energy = e
def cuerpo(y=.30, x=0, gira=0, incl=0): RIG.location = (x, y, 0); RIG.rotation_euler = (math.radians(incl), 0, math.radians(gira))
def resp(t): k = math.sin(t * 2 * math.pi / 2.6); R('spine02', -.7 * k); R('neck01', .5 * k); return k
def cab(x, y, z): R('neck02', x * .35, y * .35, z * .35); R('head', x * .65, y * .65, z * .65)
def mira(t):       # de la penumbra a la luz: los ojos te encuentran antes que la cara
    resp(t); cuerpo(.26); L = sm(.5, 1.5, t); giro = tramo(t, (0, 22), (1.6, 22), (2.5, 0), (4, 0)); cab(tramo(t, (0, 8), (1.6, 7), (2.6, -2)) + .5 * nn(t, 3, 3), giro, tramo(t, (0, 0), (1.8, 0), (3.4, 7)))
    D.mirar(tramo(t, (0, 20), (1.05, 20), (1.13, -17), (1.6, -17), (2.5, 0), (4, 0)) + .8 * nn(t, 5, 4), tramo(t, (0, -10), (1.05, -8), (1.13, 0), (4, 1))); parpado(pest(t, .55, 1.09, 3.0), 3 * sm(3.1, 3.3, t)); cara(1.2 + .8 * math.sin(t * 2.4))
    c = V(0, .12, OJ.z - .03); camara((.10 - .04 * t / 4, -.80 + .13 * t / 4, c.z + .02), c, 56, V(0, .13, OJ.z), 3.2, t); linterna((.62, -.50, 1.16), c + V(0, 0, -.35 * (1 - L)), 20 * L + 1.0, t); LAMP.data.energy = 2.2
def asoma(t):      # los dedos rodean el marco y luego asoma la cara
    resp(t); s = sm(1.35, 3.1, t); cuerpo(.40, lerp(-.74, -.56, s)); RIG.rotation_euler = (0, math.radians(lerp(0, 13, s)), 0); cab(4, lerp(-4, 14, s), lerp(0, 9, s) + .7 * nn(t, 2.2, 3)); D.mirar(lerp(22, 3, sm(2.2, 2.6, t)), 1); parpado(pest(t, 2.45), 3 * s); cara(1.5)
    MANO['L'].location = V(-A + .040, lerp(.26, .062, sm(.05, .45, t)), 1.20); MANO['L'].rotation_quaternion = base_mano('L', (-.10, -1, .16), (-1, 0, 0)).to_quaternion()
    for q in RIG.pose.bones['lowerarm02.L'].constraints: q.influence = 1
    RIG.pose.bones['wrist.L'].constraints[0].influence = 1
    for d in range(1, 5):   # los dedos se cierran uno a uno sobre la madera y luego tamborilean
        k = sm(.45 + .17 * (4 - d), .75 + .17 * (4 - d), t); tb = 9 * max(0, math.sin((t - 3.2 - .1 * (4 - d)) * 9)) * (3.2 < t < 3.9)
        for f, a in enumerate((lerp(6, 66, k) - tb, lerp(10, 30, k), lerp(6, 12, k))): R(f'finger{d + 1}-{f + 1}.L', a)
    for f, a in enumerate((18, 14, 10)): R(f'finger1-{f + 1}.L', a)
    s2 = sm(1.6, 4.0, t); c = V(lerp(-.42, -.24, s), 0, lerp(1.24, 1.375, s)); camara((lerp(.12, .02, s2), lerp(-.98, -.74, s2), lerp(1.34, 1.38, s2)), c, lerp(46, 58, s2), V(lerp(-.42, -.26, s), lerp(0, .16, s), 1.35), 5, t, 1.2); linterna((.40, -.85, 1.10), V(lerp(-.40, -.26, s), 0, lerp(1.20, 1.36, s)), 30, t); LAMP.data.energy = 6
def cruje(t):      # la boca se abre de más, a tirones, como una puerta vieja
    resp(t); cuerpo(.24); golpes = [(.5, 5), (.95, 12), (1.3, 17), (1.75, 25), (2.05, 30), (2.6, 37)]; b = 1; tir = 0
    for g, v in golpes: b = lerp(b, v, sm(g, g + .13, t)); tir += math.exp(-max(0, t - g) * 13) * (t > g)
    cara(b + .5 * nn(t, 9, 1) * (t > .5), 2.5 * sm(1.2, 2.6, t)); cab(lerp(0, -9, sm(.5, 2.8, t)) + 1.5 * tir * nn(t, 20, 2), 2 * tir * nn(t, 23, 3), lerp(2, 13, sm(.9, 2.7, t)) + 2.2 * tir * nn(t, 19, 5)); D.mirar(.5 * nn(t, 4, 2), lerp(0, 5, sm(1, 3, t))); parpado(0, 5 * sm(1.2, 2.4, t))
    c = V(0, .10, OJ.z - .055); camara((.02, -.72 + .16 * sm(0, 4, t), c.z - .03), c, 68, V(0, .1, OJ.z - .03), 4, t); linterna((-.55, -.50, 1.12), c, 19 + 10 * (nn(t, 11, 7) > .28), t); LAMP.data.energy = 2.2
def lerp(a, b, k): return a + (b - a) * k
sc.render.engine = 'CYCLES'; p_ = bpy.context.preferences.addons['cycles'].preferences; p_.compute_device_type = 'OPTIX'; p_.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p_.devices]; cy = sc.cycles; cy.device = 'GPU'; cy.samples = int(os.environ.get('SPP', 72)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = .035; cy.use_denoising = True; cy.denoiser = 'OPTIX'; cy.max_bounces = 4; cy.transparent_max_bounces = 12; cy.sample_clamp_indirect = 4
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = round(ESCALA * 100); sc.render.fps = 24; sc.render.use_motion_blur = False; sc.render.use_compositing = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.file_format = 'PNG'; sc.render.use_persistent_data = True
SUB = next(m for m in D.base.modifiers if m.type == 'SUBSURF'); SUB.render_levels = 3 if CLIP == 'asoma' else 4
os.makedirs(SAL, exist_ok=True); FR = range(round(DUR * 24)) if QUE == 'todo' else [round(float(q) * 24) for q in QUE.split(',')]
for f in FR:
    r = os.path.join(SAL, f'{CLIP}_{f:04d}.png')
    if QUE == 'todo' and os.path.exists(r): continue
    globals()[CLIP](f / 24); cy.seed = f; bpy.context.view_layer.update(); sc.render.filepath = r; t1 = time.time(); bpy.ops.render.render(write_still=True); print('REN', f, round(time.time() - t1, 1), flush=True)
