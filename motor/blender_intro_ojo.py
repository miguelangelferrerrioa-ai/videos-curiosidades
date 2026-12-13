# Intro «Ensamblaje» del canal RandomFacts.TV (vídeo 34 en adelante): el ojo del logo (canal/logo.png) en metal arañado.
# Las piezas del aro vuelan desde la oscuridad entre humo y encajan una a una con chispas; el iris llega girando desde el
# fondo, la cuerda de la espiral se enrolla, todo bloquea con un destello, onda expansiva y lluvia de chispas; barrido de
# luz por el cromo y el nombre en cromo 3D sube letra a letra mientras la cámara se aleja. Contraluz frío en la niebla.
# Uso:  [SOLO=10,40,…] [CALIDAD=borrador] blender -b -P motor/blender_intro_ojo.py -- <salida_dir> [escala]
import bpy, sys, math, os, random
from mathutils import Vector, Euler

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else 'C:/tmp/intro'
ESC = float(args[1]) if len(args) > 1 else 1.0
BORRADOR = os.environ.get('CALIDAD', 'final') == 'borrador'
FPS, DUR = 30, 6.5
TOT = int(DUR * FPS)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(SALIDA, exist_ok=True)
random.seed(7)

def cl(u): return min(1.0, max(0.0, u))
def sm(a, b, t): u = cl((t - a) / (b - a)); return u * u * (3 - 2 * u)
def eout(u, p=4): u = cl(u); return 1 - (1 - u) ** p
def back(u, k=1.7): u = cl(u) - 1; return 1 + u * u * ((k + 1) * u + k)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 0, TOT - 1
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.color_depth = '16'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0
sc.render.engine = 'CYCLES'
EEVEE = os.environ.get('MOTOR', 'eevee') == 'eevee'
if EEVEE:
    eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
    for k, v in dict(taa_render_samples=48, use_shadows=True, shadow_ray_count=2, shadow_step_count=8, use_gtao=True,
                     use_raytracing=True, ray_tracing_method='SCREEN', volumetric_tile_size='4', volumetric_samples=96,
                     volumetric_start=0.5, volumetric_end=40, use_volumetric_shadows=True, volumetric_light_clamp=0,
                     motion_blur_steps=1, clamp_surface_indirect=10, clamp_surface_direct=20).items():
        try: setattr(sc.eevee, k, v)
        except Exception as e: print('eevee', k, e)
    try:
        sc.eevee.ray_tracing_options.resolution_scale = '1'; sc.eevee.ray_tracing_options.use_denoise = True
    except Exception as e: print('rt', e)
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as e: print('sin GPU', e)
sc.cycles.samples = 16 if BORRADOR else 24; sc.render.use_persistent_data = True; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.05
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.cycles.glossy_bounces = 3; sc.cycles.diffuse_bounces = 1; sc.cycles.transmission_bounces = 1; sc.cycles.volume_bounces = 1
sc.cycles.volume_step_rate = 8 if BORRADOR else 5; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.render.use_motion_blur = os.environ.get('SINMB') is None; sc.render.motion_blur_shutter = 0.45

# ---------- mundo de estudio (lo refleja el cromo; la cámara lo ve casi negro) ----------
w = bpy.data.worlds.new('estudio'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0])
cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
e[0].position, e[0].color = 0.0, (0.002, 0.002, 0.003, 1); e[1].position, e[1].color = 1.0, (0.01, 0.01, 0.012, 1)
for p, v in [(0.22, 0.01), (0.34, 0.45), (0.40, 0.05), (0.46, 0.35), (0.52, 0.55), (0.57, 0.8), (0.62, 0.35), (0.68, 1.0), (0.74, 0.15), (0.80, 0.45), (0.88, 0.2)]:
    el = cr.color_ramp.elements.new(p); el.color = (v, v * 1.02, v * 1.08, 1)
cr.color_ramp.interpolation = 'EASE'; L.new(sx.outputs['Z'], cr.inputs[0])
# la cámara ve el fondo negro (rayos de luz aparte), los reflejos ven el estudio
lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixRGB'); mx.inputs['Color1'].default_value = (0, 0, 0, 1)
L.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac']); L.new(cr.outputs['Color'], mx.inputs['Color2'])
# Mix: Fac=1 → Color2; queremos lo contrario: cámara → negro
inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
L.new(lp.outputs['Is Camera Ray'], inv.inputs[1]); L.new(inv.outputs[0], mx.inputs['Fac'])
L.new(mx.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 2.6

# ---------- materiales ----------
def principled(nombre):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']

def metal_aranado(nombre, color, rough, var=0.12, oscuro=0.0):
    """Metal con micro-arañazos (ruido estirado → rugosidad y relieve) y manchas."""
    m, Nn, Ll, b = principled(nombre)
    b.inputs['Metallic'].default_value = 1.0
    tco = Nn.new('ShaderNodeTexCoord')
    mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.0, 45.0); mp.inputs['Rotation'].default_value = (0.3, 0.6, 0.2)
    Ll.new(tco.outputs['Object'], mp.inputs['Vector'])
    ray = Nn.new('ShaderNodeTexNoise'); ray.inputs['Scale'].default_value = 9; ray.inputs['Detail'].default_value = 12
    Ll.new(mp.outputs['Vector'], ray.inputs['Vector'])
    man = Nn.new('ShaderNodeTexNoise'); man.inputs['Scale'].default_value = 2.5; man.inputs['Detail'].default_value = 6
    Ll.new(tco.outputs['Object'], man.inputs['Vector'])
    rr = Nn.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = rough - var * 0.3; rr.inputs['To Max'].default_value = rough + var
    rr.inputs['From Min'].default_value = 0.35; rr.inputs['From Max'].default_value = 0.75
    mz = Nn.new('ShaderNodeMath'); mz.operation = 'MULTIPLY'
    Ll.new(ray.outputs['Fac'], mz.inputs[0]); Ll.new(man.outputs['Fac'], mz.inputs[1]); mz2 = Nn.new('ShaderNodeMath'); mz2.operation = 'MULTIPLY_ADD'
    Ll.new(mz.outputs[0], mz2.inputs[0]); mz2.inputs[1].default_value = 1.2; mz2.inputs[2].default_value = 0.1
    Ll.new(mz2.outputs[0], rr.inputs['Value']); Ll.new(rr.outputs['Result'], b.inputs['Roughness'])
    cc = Nn.new('ShaderNodeValToRGB'); cc.color_ramp.elements[0].color = (*[c * (0.75 - oscuro) for c in color], 1); cc.color_ramp.elements[1].color = (*color, 1)
    Ll.new(man.outputs['Fac'], cc.inputs[0]); Ll.new(cc.outputs['Color'], b.inputs['Base Color'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08; bp.inputs['Distance'].default_value = 0.01
    Ll.new(ray.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

CROMO = metal_aranado('cromo', (0.92, 0.93, 0.95), 0.09, 0.1)
CUERDA = metal_aranado('cuerda', (0.62, 0.62, 0.64), 0.22, 0.12, 0.25)
ACERO = metal_aranado('acero', (0.18, 0.18, 0.19), 0.3, 0.1)
# fondo del ojo y del iris: casi negro, satinado, con surcos concéntricos
def surcos(nombre, color, rough):
    m, Nn, Ll, b = principled(nombre); b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Metallic'].default_value = 0.9
    b.inputs['Roughness'].default_value = rough
    tco = Nn.new('ShaderNodeTexCoord'); wv = Nn.new('ShaderNodeTexWave'); wv.wave_type = 'RINGS'; wv.rings_direction = 'Y'
    wv.inputs['Scale'].default_value = 6; wv.inputs['Distortion'].default_value = 0.5; Ll.new(tco.outputs['Object'], wv.inputs['Vector'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15; Ll.new(wv.outputs['Fac'], bp.inputs['Height'])
    Ll.new(bp.outputs['Normal'], b.inputs['Normal']); return m
NEGRO = surcos('negro', (0.025, 0.025, 0.028), 0.35)

def emisor(nombre, color, fuerza):
    m, Nn, Ll, b = principled(nombre); b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    b.inputs['Emission Color'].default_value = (*color, 1); b.inputs['Emission Strength'].default_value = fuerza; return m, b
CHISPA, _ = emisor('chispa', (1.0, 0.55, 0.22), 25)
POLVO, _ = emisor('polvo', (0.8, 0.85, 1.0), 0.6)
ONDA, ONDA_B = emisor('onda', (0.75, 0.85, 1.0), 0)

# ---------- niebla con contraluz ----------
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 4, 0)); niebla = bpy.context.object; niebla.scale = (40, 30, 24); niebla.name = 'niebla'
vm = bpy.data.materials.new('niebla'); vm.use_nodes = True; Nv, Lv = vm.node_tree.nodes, vm.node_tree.links
Nv.remove(Nv['Principled BSDF']); pv = Nv.new('ShaderNodeVolumePrincipled'); Lv.new(pv.outputs[0], Nv['Material Output'].inputs['Volume'])
pv.inputs['Color'].default_value = (0.75, 0.8, 0.9, 1); pv.inputs['Anisotropy'].default_value = 0.55
tcv = Nv.new('ShaderNodeTexCoord'); nzv = Nv.new('ShaderNodeTexNoise'); nzv.noise_dimensions = '4D'; nzv.inputs['Scale'].default_value = 0.18
nzv.inputs['Detail'].default_value = 3; Lv.new(tcv.outputs['Object'], nzv.inputs['Vector'])
mrv = Nv.new('ShaderNodeMapRange'); mrv.inputs['From Min'].default_value = 0.42; mrv.inputs['From Max'].default_value = 0.72
mrv.inputs['To Min'].default_value = 0.0004; mrv.inputs['To Max'].default_value = 0.006
Lv.new(nzv.outputs['Fac'], mrv.inputs['Value']); Lv.new(mrv.outputs['Result'], pv.inputs['Density']); niebla.data.materials.append(vm)
niebla.visible_shadow = True
if os.environ.get('SINVOL'): niebla.hide_render = True

# ---------- geometría del ojo ----------
def almendra(W, H, n=96):
    pts = []
    for i in range(n):
        x = -W + 2 * W * i / (n - 1); pts.append((x, H * (1 - (x / W) ** 2) ** 0.85))
    for i in range(1, n - 1):
        x = W - 2 * W * i / (n - 1); pts.append((x, -0.86 * H * (1 - (x / W) ** 2) ** 0.85))
    return pts
WO, HO, WI, HI, PROF = 2.5, 1.51, 2.0, 1.06, 0.16
OUTER, INNER = almendra(WO, HO), almendra(WI, HI); NP = len(OUTER)

def pieza(i0, i1, nombre):
    """Trozo del aro entre los índices i0..i1 (con tapas en los cortes), con su origen en el centro."""
    idx = [(i0 + k) % NP for k in range(i1 - i0 + 1)]; n = len(idx); vs, fs = [], []
    for k in idx: x, z = OUTER[k]; vs.append((x, -PROF, z))
    for k in idx: x, z = INNER[k]; vs.append((x, -PROF * 0.65, z))
    for k in idx: x, z = OUTER[k]; vs.append((x, PROF, z))
    for k in idx: x, z = INNER[k]; vs.append((x, PROF, z))
    for k in range(n - 1):
        a, b2 = k, k + 1
        fs += [(a, n + a, n + b2, b2), (2 * n + b2, 3 * n + b2, 3 * n + a, 2 * n + a), (a, b2, 2 * n + b2, 2 * n + a), (n + b2, n + a, 3 * n + a, 3 * n + b2)]
    fs += [(0, 2 * n, 3 * n, n), (n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1)]
    c = Vector((0, 0, 0))
    for v in vs: c += Vector(v)
    c /= len(vs); vs = [tuple(Vector(v) - c) for v in vs]
    me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], fs); me.update()
    ob = bpy.data.objects.new(nombre, me); sc.collection.objects.link(ob); ob.location = c; ob.data.materials.append(CROMO)
    for p in me.polygons: p.use_smooth = True
    m = ob.modifiers.new('bisel', 'BEVEL'); m.width = 0.03; m.segments = 4; m.limit_method = 'ANGLE'; m.harden_normals = True
    ob.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
    return ob, c

# 10 piezas, cortes con una pequeña junta (el aro se ve mecanizado)
K = 10; cortes = [int(round(NP * k / K)) for k in range(K + 1)]
PIEZAS = []
for k in range(K):
    ob, c = pieza(cortes[k] + 1, cortes[k + 1] if k < K - 1 else NP, f'pieza{k}')
    ang = math.atan2(c.z, c.x)
    llega = 0.55 + 0.17 * ((k * 3) % K)                      # orden de llegada salteado
    dirr = Vector((math.cos(ang), -0.0, math.sin(ang)))
    ini = c + dirr * random.uniform(7, 11) + Vector((0, random.uniform(-9, -4), random.uniform(-2, 2)))
    rot0 = Euler((random.uniform(-2.5, 2.5), random.uniform(-2.5, 2.5), random.uniform(-2.5, 2.5)))
    PIEZAS.append(dict(ob=ob, fin=c.copy(), ini=ini, rot0=rot0, llega=llega, vuela=0.75))

# hueco oscuro detrás
vs = [(x, 0.14, z) for x, z in almendra(WI + 0.05, HI + 0.04)] + [(0, 0.14, 0)]; c0 = len(vs) - 1
me = bpy.data.meshes.new('fondo'); me.from_pydata(vs, [], [(k, (k + 1) % c0, c0) for k in range(c0)]); me.update()
fondo = bpy.data.objects.new('fondo', me); sc.collection.objects.link(fondo); fondo.data.materials.append(NEGRO); fondo.parent = None

# iris
iris = bpy.data.objects.new('iris', None); sc.collection.objects.link(iris)
bpy.ops.mesh.primitive_torus_add(major_radius=0.98, minor_radius=0.085, major_segments=160, minor_segments=28, rotation=(math.pi / 2, 0, 0))
aro = bpy.context.object; aro.data.materials.append(CROMO); aro.parent = iris; bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=0.90, minor_radius=0.025, major_segments=160, minor_segments=12, rotation=(math.pi / 2, 0, 0), location=(0, -0.02, 0))
aro2 = bpy.context.object; aro2.data.materials.append(ACERO); aro2.parent = iris; bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=0.95, depth=0.06, vertices=160, location=(0, 0.05, 0), rotation=(math.pi / 2, 0, 0))
disco = bpy.context.object; disco.data.materials.append(NEGRO); disco.parent = iris
espiral = bpy.data.objects.new('espiral', None); sc.collection.objects.link(espiral); espiral.parent = iris
def hebra(j, VUELTAS=4.6, RC=0.034, n=3000):
    cu = bpy.data.curves.new(f'hebra{j}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.027; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(n - 1)
    for k in range(n):
        u = k / (n - 1); th = u * 2 * math.pi * VUELTAS; r = 0.13 + 0.69 * u + 0.01 * math.sin(th * 9)
        ph = 2 * math.pi * j / 3 + u * VUELTAS * 26; rr = r + RC * math.cos(ph)
        sp.points[k].co = (rr * math.cos(th), -0.04 + RC * math.sin(ph), rr * math.sin(th), 1)
    ob = bpy.data.objects.new(f'hebra{j}', cu); sc.collection.objects.link(ob); ob.data.materials.append(CUERDA); ob.parent = espiral; return ob
HEBRAS = [hebra(j) for j in range(3)]
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, segments=48, ring_count=24, location=(0, -0.03, 0)); pupila = bpy.context.object
pupila.data.materials.append(CROMO); pupila.parent = espiral; bpy.ops.object.shade_smooth()
IRIS_Z = -0.06

# onda expansiva
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.006, major_segments=200, minor_segments=8, rotation=(math.pi / 2, 0, 0), location=(0, -0.3, 0))
onda = bpy.context.object; onda.data.materials.append(ONDA); onda.visible_shadow = False

# ---------- nombre en cromo 3D (letra a letra) ----------
fuente = bpy.data.fonts.load(os.path.join(RAIZ, 'canal', 'fuentes', 'Montserrat-ExtraBold.ttf'))
TXT_Z = -2.35
cu = bpy.data.curves.new('nombre', 'FONT'); cu.body = 'RandomFacts.TV'; cu.font = fuente; cu.size = 1.05; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
cu.extrude = 0.09; cu.bevel_depth = 0.018; cu.bevel_resolution = 3; cu.space_character = 1.02
tob = bpy.data.objects.new('nombre', cu); sc.collection.objects.link(tob); tob.rotation_euler = (math.pi / 2, 0, 0); tob.location = (0, 0, TXT_Z)
tob.data.materials.append(CROMO)
bpy.context.view_layer.objects.active = tob; tob.select_set(True)
bpy.ops.object.convert(target='MESH')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.0005); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
letras = [o for o in sc.objects if o.name.startswith('nombre')]
for o in letras:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS'); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
letras.sort(key=lambda o: o.location.x)
xs = [o.location.x for o in letras]; x0, x1 = min(xs), max(xs)
LETRAS = [dict(ob=o, fin=o.location.copy(), d=(o.location.x - x0) / max(1e-3, x1 - x0)) for o in letras]

# ---------- luces ----------
def luz(tipo, loc, energia, color=(1, 1, 1), **kw):
    bpy.ops.object.light_add(type=tipo, location=loc); l = bpy.context.object; l.data.energy = energia; l.data.color = color
    for k, v in kw.items(): setattr(l.data, k, v)
    return l
def apunta(o, a): o.rotation_euler = (Vector(a) - o.location).to_track_quat('-Z', 'Y').to_euler()
contra = luz('SPOT', (0, 7, 1.2), 9000, (0.72, 0.82, 1.0), spot_size=math.radians(55), spot_blend=0.6, shadow_soft_size=0.4); apunta(contra, (0, -6, 0))
clave = luz('AREA', (0, -6, 4.5), 300, (1, 0.97, 0.93), size=6); apunta(clave, (0, 0, 0))
tira = luz('AREA', (0, -7.5, 2.4), 60, (1, 0.98, 0.95), shape='RECTANGLE', size=12, size_y=2.2); tira.rotation_euler = (math.radians(90), 0, 0)
borde_i = luz('AREA', (-7, -1, 2), 250, (0.75, 0.85, 1.0), size=2); apunta(borde_i, (0, 0, 0))
borde_d = luz('AREA', (7, -1, 2), 250, (0.75, 0.85, 1.0), size=2); apunta(borde_d, (0, 0, 0))
barre = luz('AREA', (-8, -4, 0.5), 0, (1, 1, 1), shape='RECTANGLE', size=0.5, size_y=10); apunta(barre, (0, 0, 0))
flash = luz('POINT', (0, -1.2, 0), 0, (0.85, 0.9, 1.0), shadow_soft_size=0.5)
txtluz = luz('AREA', (0, -4, TXT_Z - 1.2), 0, (1, 0.98, 0.95), size=3); apunta(txtluz, (0, 0, TXT_Z))

# ---------- cámara ----------
cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.lens = 50; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.2

# ---------- chispas y polvo (malla rehecha en cada fotograma) ----------
CHISPAS = []   # (t0, p0, v0, vida)
for P in PIEZAS:
    t0 = P['llega'] + P['vuela']
    for _ in range(26):
        v = Vector((random.gauss(0, 1), random.uniform(-1.8, -0.4), random.gauss(0.3, 1))).normalized() * random.uniform(3, 9)
        CHISPAS.append((t0, P['fin'] + Vector((random.gauss(0, 0.15), -0.15, random.gauss(0, 0.15))), v, random.uniform(0.35, 0.9)))
T_LOCK = max(P['llega'] + P['vuela'] for P in PIEZAS) + 0.05
for _ in range(90):
    a = random.uniform(0, 2 * math.pi); rr = random.uniform(0.75, 1.02); p = Vector((WO * rr * math.cos(a), -0.2, HO * rr * math.sin(a)))
    v = Vector((math.cos(a) + random.gauss(0, 0.5), random.uniform(-2.5, -0.3), math.sin(a) + random.gauss(0, 0.5))).normalized() * random.uniform(2, 9)
    CHISPAS.append((T_LOCK + random.uniform(0, 0.12), p, v, random.uniform(0.3, 1.1)))
POLV = [(Vector((random.uniform(-9, 9), random.uniform(-6, 6), random.uniform(-5, 5))), Vector((random.gauss(0, 0.06), random.gauss(0, 0.04), random.uniform(0.02, 0.1))),
         random.uniform(0.003, 0.009)) for _ in range(400)]
me_ch = bpy.data.meshes.new('chispas'); chis = bpy.data.objects.new('chispas', me_ch); sc.collection.objects.link(chis); chis.data.materials.append(CHISPA)
chis.visible_shadow = False
me_po = bpy.data.meshes.new('polvo'); polv = bpy.data.objects.new('polvo', me_po); sc.collection.objects.link(polv); polv.data.materials.append(POLVO)
polv.visible_shadow = False
G = Vector((0, 0, -9.8))

def rehacer_particulas(t):
    cpos = cam.location; vs, fs = [], []
    for (t0, p0, v0, vida) in CHISPAS:
        u = t - t0
        if u < 0 or u > vida: continue
        p = p0 + v0 * u + 0.5 * G * u * u; v = v0 + G * u
        cola = p - v * 0.018                      # estela
        ancho = 0.011 * (1 - u / vida) + 0.002
        d = (p - cola); vis = (p - cpos).normalized(); lado = d.cross(vis)
        if lado.length < 1e-6: continue
        lado = lado.normalized() * ancho; b = len(vs)
        vs += [tuple(cola - lado * 0.3), tuple(cola + lado * 0.3), tuple(p + lado), tuple(p - lado)]; fs.append((b, b + 1, b + 2, b + 3))
    me_ch.clear_geometry(); me_ch.from_pydata(vs, [], fs); me_ch.update()
    vs, fs = [], []
    for (p0, v0, r) in POLV:
        p = p0 + v0 * t; b = len(vs)
        vs += [tuple(p + Vector((-r, 0, -r))), tuple(p + Vector((r, 0, -r))), tuple(p + Vector((r, 0, r))), tuple(p + Vector((-r, 0, r)))]; fs.append((b, b + 1, b + 2, b + 3))
    me_po.clear_geometry(); me_po.from_pydata(vs, [], fs); me_po.update()

# ---------- animación con fotogramas clave (para el desenfoque de movimiento) ----------
def sacudida(t):
    s = 0.0
    for P in PIEZAS:
        u = t - (P['llega'] + P['vuela'])
        if u > 0: s += 0.025 * math.exp(-u * 9)
    u = t - T_LOCK
    if u > 0: s += 0.09 * math.exp(-u * 6)
    return s

for f in range(TOT):
    t = f / FPS
    for P in PIEZAS:
        u = (t - P['llega']) / P['vuela']; e = eout(u, 5); ob = P['ob']
        ob.location = P['ini'].lerp(P['fin'], e)
        r0 = P['rot0']; ob.rotation_euler = Euler((r0.x * (1 - e), r0.y * (1 - e), r0.z * (1 - e)))
        ob.hide_render = u < 0
        ob.keyframe_insert('location', frame=f); ob.keyframe_insert('rotation_euler', frame=f); ob.keyframe_insert('hide_render', frame=f)
    fondo.location = (0, 10 * (1 - eout((t - 0.8) / 1.2, 4)), 0); fondo.hide_render = t < 0.8
    fondo.keyframe_insert('location', frame=f); fondo.keyframe_insert('hide_render', frame=f)
    # iris: llega desde el fondo girando
    u = (t - 1.0) / 1.3; e = eout(u, 4)
    iris.location = (0, 14 * (1 - e), IRIS_Z); iris.rotation_euler = (0, -6.0 * (1 - e), 0); s = 0.6 + 0.4 * e
    iris.scale = (s, s, s); iris.hide_render = u < 0
    for k in ('location', 'rotation_euler', 'scale', 'hide_render'): iris.keyframe_insert(k, frame=f)
    for o in iris.children_recursive: o.hide_render = u < 0; o.keyframe_insert('hide_render', frame=f)
    espiral.rotation_euler = (0, -0.35 * t - 2.0 * (1 - sm(1.6, 3.2, t)), 0); espiral.keyframe_insert('rotation_euler', frame=f)
    for h in HEBRAS: h.data.bevel_factor_end = sm(1.7, 3.2, t) * 0.999 + 0.001; h.data.keyframe_insert('bevel_factor_end', frame=f)
    pupila.scale = (back((t - 2.9) / 0.4),) * 3; pupila.keyframe_insert('scale', frame=f)
    # bloqueo: destello + onda
    u = t - T_LOCK
    flash.data.energy = 0 if u < 0 else 1500 * math.exp(-u * 8); flash.data.keyframe_insert('energy', frame=f)
    ow = cl(u / 0.9); onda.scale = (0.5 + 7 * eout(ow, 3),) * 3; onda.hide_render = u < 0 or ow >= 1
    ONDA_B.inputs['Emission Strength'].default_value = 0 if u < 0 else 4 * (1 - ow) ** 3
    onda.keyframe_insert('scale', frame=f); onda.keyframe_insert('hide_render', frame=f); ONDA_B.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    # barrido de luz por el cromo y luces
    ub = sm(T_LOCK + 0.5, T_LOCK + 1.6, t); barre.location = (-8 + 16 * ub, -4, 0.5); barre.data.energy = 1400 * math.sin(math.pi * ub)
    barre.keyframe_insert('location', frame=f); barre.data.keyframe_insert('energy', frame=f)
    contra.data.energy = 1500 + 4000 * sm(0, 1.2, t) + 3000 * (math.exp(-u * 3) if u > 0 else 0); contra.data.keyframe_insert('energy', frame=f)
    clave.data.energy = 40 + 90 * sm(0.3, 2.0, t); clave.data.keyframe_insert('energy', frame=f)
    # nombre: letras que suben y giran en cascada
    t_txt = T_LOCK + 0.9
    for Lt in LETRAS:
        u = (t - t_txt - 0.5 * Lt['d']) / 0.55; e = back(u, 1.3); ob = Lt['ob']
        ob.location = Lt['fin'] + Vector((0, 0.6 * (1 - cl(u)), -0.9 * (1 - e))); ob.rotation_euler = (math.pi / 2 + 1.3 * (1 - e), 0, 0)
        ob.scale = (max(0.001, cl(u * 1.6)),) * 3
        for k in ('location', 'rotation_euler', 'scale'): ob.keyframe_insert(k, frame=f)
    txtluz.data.energy = 30 * sm(t_txt, t_txt + 0.8, t); txtluz.data.keyframe_insert('energy', frame=f)
    # niebla que se mueve
    nzv.inputs['W'].default_value = t * 0.12; nzv.inputs['W'].keyframe_insert('default_value', frame=f)
    # cámara: cerca y ladeada → se aleja y baja para mostrar el nombre
    a1 = eout(t / (T_LOCK + 0.2), 2); a2 = sm(T_LOCK + 0.6, DUR, t)
    dist = 8.2 + 1.6 * a1 + 4.4 * a2
    mira = Vector((0, 0, 0.1 - 1.0 * a2))
    orb = 0.32 * (1 - a1) + 0.04 * math.sin(t * 0.7)
    cam.location = mira + Vector((dist * math.sin(orb), -dist * math.cos(orb), 0.9 * (1 - a1) + 0.25))
    sk = sacudida(t); cam.location += Vector((sk * math.sin(t * 91), 0, sk * math.cos(t * 77)))
    cam.rotation_euler = (mira - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.rotation_euler.y += (0.05 * (1 - a1)) + sk * 0.3 * math.sin(t * 63)
    cd.dof.focus_distance = (cam.location - Vector((0, 0, mira.z))).length
    cd.dof.aperture_fstop = 2.4 + 9.0 * a2
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    cd.dof.keyframe_insert('focus_distance', frame=f); cd.dof.keyframe_insert('aperture_fstop', frame=f)

def al_cambiar(scene, depsgraph=None):
    rehacer_particulas(scene.frame_current / FPS + scene.frame_subframe / FPS)
bpy.app.handlers.frame_change_pre.append(al_cambiar)

print('T_LOCK', round(T_LOCK, 2), 'letras', len(LETRAS), flush=True)
SOLO = [int(x) for x in os.environ['SOLO'].split(',')] if os.environ.get('SOLO') else range(TOT)
for f in SOLO:
    if os.environ.get('SALTAR') and os.path.exists(os.path.join(SALIDA, f'{f:04d}.png')): continue
    import time; t0 = time.time(); sc.frame_set(f); rehacer_particulas(f / FPS); t1 = time.time(); print('prep', round(t1 - t0, 2), flush=True); sc.render.filepath = os.path.join(SALIDA, f'{f:04d}.png')
    bpy.ops.render.render(write_still=True)
    print(f'fotograma {f + 1}/{TOT}', 'render', round(time.time() - t1, 2), flush=True)
