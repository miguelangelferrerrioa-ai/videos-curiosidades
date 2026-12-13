# Intro del canal RandomFacts.TV: el ojo metálico del logo (canal/logo.png) recreado en 3D, sobre fondo transparente.
# 0–0,6 s ojo cerrado (línea de luz) · 0,6–1,7 s se abre · 1,2–2,6 s nace el iris en espiral · destello que recorre el
# cromo · la espiral gira siempre · la cámara se acerca despacio. El nombre del canal lo pone Remotion encima.
# Uso:  [CALIDAD=final] blender -b -P motor/blender_logo_ojo.py -- <salida_dir> [escala] [segundos]
import bpy, sys, math, os
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else 'C:/tmp/ojo'
ESC = float(args[1]) if len(args) > 1 else 0.5
DUR = float(args[2]) if len(args) > 2 else 5.0
BORRADOR = os.environ.get('CALIDAD', 'borrador') != 'final'
FPS = 12 if BORRADOR else 30
os.makedirs(SALIDA, exist_ok=True)

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def ease_out_back(u, k=1.4):
    u = min(1, max(0, u)); u -= 1; return 1 + u * u * ((k + 1) * u + k)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS; sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
sc.render.engine = 'CYCLES'
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as e: print('sin GPU', e)
sc.cycles.samples = 48 if BORRADOR else 128; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8; sc.cycles.glossy_bounces = 6

# ---------- mundo de estudio: franjas de luz que el cromo refleja (no se ve: fondo transparente) ----------
w = bpy.data.worlds.new('estudio'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0])
cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
e[0].position, e[0].color = 0.0, (0.004, 0.004, 0.005, 1); e[1].position, e[1].color = 1.0, (0.02, 0.02, 0.025, 1)
for p, v in [(0.22, 0.02), (0.34, 0.7), (0.40, 0.04), (0.46, 0.25), (0.52, 0.6), (0.58, 0.05), (0.68, 1.6), (0.74, 0.03), (0.86, 0.5)]:
    el = cr.color_ramp.elements.new(p); el.color = (v, v, v * 1.05, 1)
cr.color_ramp.interpolation = 'EASE'
L.new(sx.outputs['Z'], cr.inputs[0]); L.new(cr.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.6

# ---------- materiales ----------
def metal(nombre, color, rough, aniso=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Metallic'].default_value = 1.0; b.inputs['Roughness'].default_value = rough
    try: b.inputs['Anisotropic'].default_value = aniso
    except Exception: pass
    return m
CROMO = metal('cromo', (0.90, 0.91, 0.93), 0.07, 0.2)
ACERO = metal('acero_oscuro', (0.16, 0.16, 0.17), 0.32)
NEGRO = metal('negro', (0.02, 0.02, 0.022), 0.55)
# cuerda de la espiral: acero con relieve trenzado (ondas en diagonal)
CUERDA = metal('cuerda', (0.55, 0.55, 0.57), 0.3)
nt = CUERDA.node_tree; Nn, Ll = nt.nodes, nt.links; b = Nn['Principled BSDF']
tcc = Nn.new('ShaderNodeTexCoord'); wv = Nn.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'DIAGONAL'
wv.inputs['Scale'].default_value = 60; wv.inputs['Distortion'].default_value = 2
Ll.new(tcc.outputs['UV'], wv.inputs['Vector']); bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.8
Ll.new(wv.outputs['Fac'], bp.inputs['Height']); 
crc = Nn.new('ShaderNodeValToRGB'); crc.color_ramp.elements[0].color = (0.10, 0.10, 0.11, 1); crc.color_ramp.elements[1].color = (0.62, 0.62, 0.65, 1)
Ll.new(wv.outputs['Fac'], crc.inputs[0]); 

# ---------- geometría ----------
def almendra(W, H, n=72):
    """Puntos (x, z) de un ojo almendrado: arco de arriba de izquierda a derecha y de abajo de vuelta."""
    pts = []
    for i in range(n):
        x = -W + 2 * W * i / (n - 1); pts.append((x, H * (1 - (x / W) ** 2) ** 0.85))
    for i in range(1, n - 1):
        x = W - 2 * W * i / (n - 1); pts.append((x, -0.86 * H * (1 - (x / W) ** 2) ** 0.85))
    return pts

def malla_banda(nombre, mat):
    me = bpy.data.meshes.new(nombre); ob = bpy.data.objects.new(nombre, me); sc.collection.objects.link(ob); ob.data.materials.append(mat)
    m = ob.modifiers.new('bisel', 'BEVEL'); m.width = 0.035; m.segments = 4; m.limit_method = 'ANGLE'
    ob.modifiers.new('suave', 'WEIGHTED_NORMAL'); return ob

def poner_banda(ob, Wo, Ho, Wi, Hi, prof, y0=0.0):
    o, i = almendra(Wo, Ho), almendra(Wi, Hi); n = len(o); vs, fs = [], []
    for (x, z) in o: vs.append((x, y0 - prof, z))          # frente exterior
    for (x, z) in i: vs.append((x, y0 - prof * 0.7, z))    # frente interior (algo hundido: bisel hacia dentro)
    for (x, z) in o: vs.append((x, y0 + prof, z))          # detrás
    for (x, z) in i: vs.append((x, y0 + prof, z))
    for k in range(n):
        a, b2 = k, (k + 1) % n
        fs += [(a, b2, n + b2, n + a), (2 * n + b2, 2 * n + a, 3 * n + a, 3 * n + b2), (a, 2 * n + a, 2 * n + b2, b2), (n + b2, 3 * n + b2, 3 * n + a, n + a)]
    me = ob.data; me.clear_geometry(); me.from_pydata(vs, [], fs); me.update()
    for p in me.polygons: p.use_smooth = True

banda = malla_banda('banda', CROMO)            # el aro grueso de cromo
fondo_ojo = malla_banda('fondo_ojo', NEGRO)    # el hueco oscuro detrás (relleno almendrado)

def poner_fondo(ob, W, H):
    pts = almendra(W, H); vs = [(x, 0.12, z) for x, z in pts] + [(0, 0.12, 0)]; c = len(pts)
    fs = [(k, (k + 1) % len(pts), c) for k in range(len(pts))]
    me = ob.data; me.clear_geometry(); me.from_pydata(vs, [], fs); me.update()
fondo_ojo.modifiers.clear()

# iris: anillo de cromo + disco oscuro + espiral de cuerda
iris = bpy.data.objects.new('iris', None); sc.collection.objects.link(iris)
bpy.ops.mesh.primitive_torus_add(major_radius=0.98, minor_radius=0.085, major_segments=128, minor_segments=24, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
aro = bpy.context.object; aro.data.materials.append(CROMO); aro.parent = iris; bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=0.95, depth=0.06, vertices=128, location=(0, 0.05, 0), rotation=(math.pi / 2, 0, 0))
disco = bpy.context.object; disco.data.materials.append(NEGRO); disco.parent = iris

espiral = bpy.data.objects.new('espiral', None); sc.collection.objects.link(espiral); espiral.parent = iris
def hebra(j, nombre, VUELTAS=4.6, RC=0.034, n=2600):
    """Una de las 3 hebras de la cuerda enrollada en espiral (como el iris del logo)."""
    cu = bpy.data.curves.new(nombre, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.026; cu.bevel_resolution = 3; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(n - 1)
    for k in range(n):
        u = k / (n - 1); th = u * 2 * math.pi * VUELTAS; r = 0.13 + 0.69 * u + 0.01 * math.sin(th * 9)
        ph = 2 * math.pi * j / 3 + u * VUELTAS * 26          # la torsión de la cuerda
        rad = (math.cos(th), math.sin(th))
        x = (r + RC * math.cos(ph)) * rad[0]; z = (r + RC * math.cos(ph)) * rad[1]; y = -0.04 + RC * math.sin(ph)
        sp.points[k].co = (x, y, z, 1)
    ob = bpy.data.objects.new(nombre, cu); sc.collection.objects.link(ob); ob.data.materials.append(CUERDA); ob.parent = espiral
    return ob
brazos = [hebra(j, f'hebra{j}') for j in range(3)]
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(0, -0.02, 0)); pupila = bpy.context.object; pupila.data.materials.append(ACERO)
pupila.parent = espiral; bpy.ops.object.shade_smooth()

# luz que recorre el cromo (destello) + luces suaves de relleno
bpy.ops.object.light_add(type='AREA', location=(0, -6, 3)); key = bpy.context.object; key.data.energy = 400; key.data.size = 7
key.rotation_euler = (math.radians(62), 0, 0)
bpy.ops.object.light_add(type='AREA', location=(-6, -3, 0)); barre = bpy.context.object; barre.data.energy = 0; barre.data.size = 0.6
barre.data.shape = 'RECTANGLE'; barre.data.size_y = 8

# cámara
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.lens = 50

TOT = int(round(DUR * FPS))
SOLO = [int(x) for x in os.environ['SOLO'].split(',')] if os.environ.get('SOLO') else None
for f in range(TOT):
    if SOLO and f not in SOLO: continue
    t = f / FPS
    ab = ease_out_back((t - 0.6) / 1.1, 1.1) if t > 0.6 else 0.0     # apertura del ojo 0..1
    Hs = max(0.012, ab)
    poner_banda(banda, 2.5, 1.45 * Hs + 0.06, 2.0, 1.06 * Hs, 0.15)
    poner_fondo(fondo_ojo, 2.05, 1.10 * Hs)
    s = ease_out_back((t - 1.15) / 1.3, 1.6) if t > 1.15 else 0.0
    iris.scale = (max(1e-3, s) * 1.02,) * 3; iris.location = (0, 0, -0.06)
    iris.hide_render = s <= 0.001
    espiral.rotation_euler = (0, -(0.25 + 0.75 * sm(1.15, 2.6, t)) * t * 0.9, 0)   # gira siempre (más rápido al nacer)
    for bz in brazos: bz.data.bevel_factor_end = sm(1.15, 2.7, t)                    # la espiral se desenrolla
    # destello: una barra de luz cruza de izquierda a derecha
    u = sm(2.2, 3.4, t); barre.location = (-6 + 12 * u, -3, 0); barre.data.energy = 900 * math.sin(math.pi * u)
    key.data.energy = 30 + 150 * sm(0.0, 1.0, t)
    # cámara: se acerca despacio y sube un pelo
    d = 9.6 - 1.1 * sm(0, DUR, t); cam.location = (0.15 * math.sin(t * 0.5), -d, 0.25 - 0.2 * sm(0, DUR, t))
    cam.rotation_euler = (Vector((0, 0, 0.05)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.frame_set(f); sc.render.filepath = os.path.join(SALIDA, f'{f:04d}.png')
    bpy.ops.render.render(write_still=True)
    print(f'fotograma {f + 1}/{TOT}', flush=True)
