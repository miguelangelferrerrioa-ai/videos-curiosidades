# Vídeo 28 «Enterrado vivo · Parte 4» (copia de blender_enterrado3.py: palas sobre tu cabeza, la tapa se raja y baja una cuerda). Antes: vídeo 27 «Parte 3» (copia de blender_enterrado2.py: el haz de linterna baja por el tubo). Antes: vídeo 26 «Parte 2» (copia adaptada de blender_enterrado.py). Antes: vídeo 25 «Parte 1» en Blender: grabación encontrada del móvil, en primera persona dentro de un ataúd de pino.
# La cámara son tus ojos (tumbado boca arriba, la tapa a 10 cm), la única luz es la linterna del móvil. En la frase de los
# ataúdes de seguridad del siglo XIX la cámara salta a una tumba con campana (otro decorado, lejos). Encima, en Remotion
# (EnterradoTres.tsx): ruido de cámara, REC, batería, subtítulos y la pantalla del móvil.
# Uso:  blender -b -P motor/blender_enterrado.py -- <salida_dir> [fotogramas: "todos" | "1.5,12,40"] [escala 0.6667]
import bpy, bmesh, sys, math, json, os, random
from mathutils import Vector, Matrix

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else os.path.join(RAIZ, 'videos/28-enterrado-4/blender')
QUE = args[1] if len(args) > 1 else 'todos'
ESC = float(args[2]) if len(args) > 2 else 0.6667
FPS = 30
D = json.load(open(os.path.join(RAIZ, 'anim/src/enterrado4.json'), encoding='utf-8'))
FR = D['frases']; TOTAL = D['total']

def nz(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
def T(i): return FR[i]['words'][0]['a'] if i < len(FR) else TOTAL
def kw(i, w, n=0):
    hits = [p['a'] for p in FR[i]['words'] if nz(w) in nz(p['w'])]
    return hits[min(n, len(hits) - 1)] if hits else T(i)
def fase(t):
    k = 0
    for i in range(len(FR)):
        if t >= T(i) - 0.05: k = i
    return k
def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)

# ---------- escena ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = math.ceil(TOTAL * FPS)
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
for k, v in dict(taa_render_samples=24, use_shadows=True, use_volumetric_shadows=True, volumetric_tile_size='4', volumetric_samples=48,
                 use_gtao=True, gtao_distance=0.05, use_bloom=True).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0, 0, 0, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0

def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

def madera(nombre, semilla, claro='#9a7449', oscuro='#4a321c'):
    """pino viejo: vetas a lo largo de Y + manchas + relieve"""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = N['Principled BSDF']; bs.inputs['Roughness'].default_value = 0.82
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping')
    mp.inputs['Location'].default_value = (semilla * 3.1, semilla * 7.3, 0); mp.inputs['Scale'].default_value = (1, 0.06, 1)
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'X'
    wv.inputs['Scale'].default_value = 26; wv.inputs['Distortion'].default_value = 4; wv.inputs['Detail'].default_value = 6
    wv.inputs['Detail Scale'].default_value = 1.6
    L.new(mp.outputs['Vector'], wv.inputs['Vector'])
    nz_ = N.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = 38; nz_.inputs['Detail'].default_value = 8
    L.new(tc.outputs['Object'], nz_.inputs['Vector'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'FLOAT'; mix.inputs['Factor'].default_value = 0.5
    L.new(wv.outputs['Fac'], mix.inputs['A']); L.new(nz_.outputs['Fac'], mix.inputs['B'])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.15; cr.color_ramp.elements[1].position = 0.95
    cr.color_ramp.elements[0].color = (*hx(oscuro), 1); cr.color_ramp.elements[1].color = (*hx(claro), 1)
    L.new(mix.outputs['Result'], cr.inputs['Fac']); L.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.inputs['Distance'].default_value = 0.002
    L.new(mix.outputs['Result'], bp.inputs['Height']); L.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

def plano(nombre, color, rough=0.9, emis=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough
    if emis:
        bs.inputs['Emission Color'].default_value = (*hx(color), 1); bs.inputs['Emission Strength'].default_value = emis
    return m

def caja(nombre, c, s, mat, bisel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=c); o = bpy.context.object; o.name = nombre
    o.scale = (s[0] / 2, s[1] / 2, s[2] / 2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bisel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 2
    o.data.materials.append(mat); return o

# ---------- el ataúd (unidades en metros; ojos en el origen, mirando +Z, la cabeza hacia +Y) ----------
ANCHO, Z0, ZT, YH, YF = 0.56, -0.24, 0.10, 0.22, -1.78
TABLAS = []
for k in range(4):  # tapa: 4 tablas a lo largo con rendijas de 3 mm
    x0 = -ANCHO / 2 + k * ANCHO / 4
    o = caja(f'tapa{k}', (x0 + ANCHO / 8, (YH + YF) / 2, ZT + 0.012), (ANCHO / 4 - 0.003, YH - YF, 0.024), madera(f'mt{k}', k + 1), 0.002)
    TABLAS.append(o)
for s in (-1, 1):  # laterales
    caja(f'lado{s}', (s * (ANCHO / 2 + 0.011), (YH + YF) / 2, (Z0 + ZT) / 2), (0.022, YH - YF, ZT - Z0 + 0.05), madera(f'ml{s}', 5 + s, '#86643c', '#3d2916'), 0.002)
caja('cabecero', (0, YH + 0.011, (Z0 + ZT) / 2), (ANCHO + 0.044, 0.022, ZT - Z0 + 0.05), madera('mc', 9, '#86643c', '#3d2916'), 0.002)
caja('pies', (0, YF - 0.011, (Z0 + ZT) / 2), (ANCHO + 0.044, 0.022, ZT - Z0 + 0.05), madera('mp', 11, '#86643c', '#3d2916'), 0.002)
caja('fondo', (0, (YH + YF) / 2, Z0 - 0.011), (ANCHO, YH - YF, 0.022), madera('mf', 13, '#6e5232', '#33220f'))
# travesaños de la tapa (por dentro) y clavos
MT = madera('mtr', 17, '#7e5c36', '#3a2715')
for y in (-0.55, -1.3):
    caja(f'trav{y}', (0, y, ZT - 0.009), (ANCHO - 0.01, 0.07, 0.018), MT, 0.002)
CLAVO = plano('clavo', '#3b3530', 0.45)
random.seed(4)
for y in (0.12, -0.55, -1.3):
    for k in range(4):
        x = -ANCHO / 2 + (k + 0.5) * ANCHO / 4 + random.uniform(-0.01, 0.01)
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.0045, depth=0.003, location=(x, y + random.uniform(-0.015, 0.015), ZT - 0.0185))
        bpy.context.object.data.materials.append(CLAVO)
# tierra al otro lado de las rendijas (oscura, para que no se vea vacío)
caja('tierra_arriba', (0, (YH + YF) / 2, ZT + 0.06), (ANCHO + 0.2, YH - YF + 0.2, 0.05), plano('tierra', '#1a120b', 1.0))
# ropa/cuerpo hacia los pies: una forma oscura (camisa) que se pierde en la oscuridad
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=(0, -0.75, Z0 + 0.02)); cu = bpy.context.object
cu.scale = (0.22, 0.75, 0.12); cu.data.materials.append(plano('camisa', '#2a2c30', 0.95))
for s in (-1, 1):  # punteras de los zapatos, al fondo
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=(s * 0.09, YF + 0.12, Z0 + 0.09)); z = bpy.context.object
    z.scale = (0.05, 0.09, 0.05); z.data.materials.append(plano('zapato', '#121212', 0.4))

# arañazos de uñas en la tapa (aparecen tras «Golpeas la tapa»)
ARAN = []
MA = plano('aranazo', '#b89366', 0.9)
random.seed(11)
for k in range(5):
    cx, cy = random.uniform(-0.08, 0.1), random.uniform(-0.04, 0.1)
    bm = bmesh.new(); ang = random.uniform(-0.35, 0.35); ln = random.uniform(0.025, 0.05)
    for j in range(random.choice((3, 4))):
        ox = (j - 1.5) * 0.007 + random.uniform(-0.001, 0.001)
        p = [Vector((cx + ox, cy, 0)), Vector((cx + ox + math.sin(ang) * ln, cy - math.cos(ang) * ln, 0))]
        a = bm.verts.new(p[0] + Vector((-0.0005, 0, 0))); b = bm.verts.new(p[0] + Vector((0.0005, 0, 0)))
        c = bm.verts.new(p[1] + Vector((0.0001, 0, 0))); d = bm.verts.new(p[1] + Vector((-0.0001, 0, 0))); bm.faces.new((a, b, c, d))
    me = bpy.data.meshes.new(f'ar{k}'); bm.to_mesh(me); o = bpy.data.objects.new(f'ar{k}', me); sc.collection.objects.link(o)
    o.location.z = ZT - 0.0003; o.data.materials.append(MA); ARAN.append(o)

# aire con polvo (volumen) dentro del ataúd
vol = caja('aire', (0, (YH + YF) / 2, (Z0 + ZT) / 2), (ANCHO - 0.004, YH - YF - 0.004, ZT - Z0 - 0.004), bpy.data.materials.new('vol'))
vm = vol.data.materials[0]; vm.use_nodes = True; vm.node_tree.nodes.remove(vm.node_tree.nodes['Principled BSDF'])
pv = vm.node_tree.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.25
pv.inputs['Color'].default_value = (*hx('#c9b28a'), 1)
vm.node_tree.links.new(pv.outputs[0], vm.node_tree.nodes['Material Output'].inputs['Volume'])
VOL = pv

# motas de polvo flotando + granos de tierra que caen por las rendijas
MG = plano('grano', '#4b3622', 1.0); MM = plano('mota', '#e9dcc0', 0.9, 0.0)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); base_g = bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
base_g.materials.append(MG)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); base_m = bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
base_m.materials.append(MM)
MOTAS = []
random.seed(21)
for k in range(90):
    o = bpy.data.objects.new(f'mota{k}', base_m); sc.collection.objects.link(o); s = random.uniform(0.0004, 0.0009); o.scale = (s, s, s)
    MOTAS.append((o, Vector((random.uniform(-0.22, 0.22), random.uniform(-0.4, 0.2), random.uniform(0.04, 0.095))), random.uniform(0, 100)))
# chorros de tierra: (tiempo, intensidad)
CHORROS = []
GRANOS = []
for k in range(260):
    o = bpy.data.objects.new(f'g{k}', base_g); sc.collection.objects.link(o); s = random.uniform(0.0008, 0.0022); o.scale = (s, s * 1.3, s)
    GRANOS.append((o, random.choice([-0.14, 0.0, 0.14]) + random.uniform(-0.0012, 0.0012), random.uniform(-0.22, 0.16), random.uniform(0, 1), random.uniform(0.85, 1.15)))

# ---------- el tubo de aire (Parte 2): sale de la tapa hacia los pies; por él entra un hilo de luz fría ----------
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.03, depth=0.4, end_fill_type='NOTHING', location=(0.02, -0.05, ZT + 0.17)); tubo = bpy.context.object
tubo.data.materials.append(plano('pvc', '#2a2927', 0.8))
bpy.ops.mesh.primitive_torus_add(major_radius=0.032, minor_radius=0.005, location=(0.02, -0.05, ZT - 0.03)); bpy.context.object.data.materials.append(plano('borde', '#3a3835', 0.7))
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.03, depth=0.002, location=(0.02, -0.05, ZT + 0.36)); boca = bpy.context.object
MB = plano('boca', '#bcd0ff', 1.0, 0.0); boca.data.materials.append(MB)
# agujero en la tapa para el tubo
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.03, depth=0.2, location=(0.02, -0.05, ZT)); corte = bpy.context.object; corte.hide_render = True; corte.display_type = 'WIRE'
for o in TABLAS + [x for x in bpy.data.objects if x.name.startswith('trav') or x.name == 'tierra_arriba']:
    bm_ = o.modifiers.new('agujero', 'BOOLEAN'); bm_.operation = 'DIFFERENCE'; bm_.object = corte
# la grieta: un hueco irregular en la tapa sobre tu frente, escondido (lejos) hasta «Crac»
GRIETA = []
for k, (c, sz, rz) in enumerate([((-0.01, 0.07, ZT), (0.15, 0.11, 0.2), 0.25), ((0.04, 0.11, ZT), (0.09, 0.08, 0.2), -0.5), ((-0.06, 0.03, ZT), (0.06, 0.07, 0.2), 0.7)]):
    bpy.ops.mesh.primitive_cube_add(location=(c[0], c[1], 50)); g_ = bpy.context.object; g_.scale = (sz[0] / 2, sz[1] / 2, sz[2] / 2); g_.rotation_euler.z = rz
    g_.hide_render = True; g_.display_type = 'WIRE'; GRIETA.append((g_, Vector(c)))
    for o in TABLAS + [x for x in bpy.data.objects if x.name.startswith('trav') or x.name == 'tierra_arriba']:
        bm_ = o.modifiers.new(f'grieta{k}', 'BOOLEAN'); bm_.operation = 'DIFFERENCE'; bm_.object = g_
# astillas en el borde del hueco
ASTI = []
random.seed(33)
for k in range(14):
    ang = random.uniform(0, 2 * math.pi)
    o = caja(f'astilla{k}', (-0.01 + 0.085 * math.cos(ang), 0.07 + 0.06 * math.sin(ang), ZT - 0.004), (random.uniform(0.002, 0.004), random.uniform(0.02, 0.045), 0.002), MT)
    o.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), ang + math.pi / 2 + random.uniform(-0.4, 0.4)); o.hide_render = True; ASTI.append(o)
# arriba, por el hueco: noche y el farol del ladrón
caja('cielo', (0, 0.07, ZT + 0.9), (1.5, 1.5, 0.01), plano('noche', '#0f1522', 1.0, 0.35))
for s_ in (-1, 1):   # paredes de la fosa recién cavada
    caja(f'fosa{s_}', (s_ * 0.2, 0.07, ZT + 0.45), (0.02, 0.6, 0.8), plano('tierrafosa', '#3b2a1a', 1.0))
bpy.ops.object.light_add(type='POINT', location=(0.06, 0.12, ZT + 0.3)); farol = bpy.context.object
farol.data.color = (1.0, 0.72, 0.4); farol.data.use_shadow = False; farol.data.energy = 0.0
# la cuerda (con lazo) que baja por el hueco
MC = plano('cuerda', '#9a7a4c', 0.95)
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.004, depth=0.6, location=(0, 0.07, 50)); cuerda = bpy.context.object; cuerda.data.materials.append(MC)
bpy.ops.mesh.primitive_torus_add(major_radius=0.022, minor_radius=0.004, location=(0, 0.07, 50)); lazo = bpy.context.object; lazo.data.materials.append(MC)
G = Vector((60, 0, 0))
# ---------- luces del ataúd ----------
bpy.ops.object.light_add(type='POINT', location=(0.05, -0.03, -0.03)); lint = bpy.context.object   # (un foco SPOT a esta escala sale negro)
lint.data.shadow_soft_size = 0.005
lint.data.color = (1.0, 0.96, 0.9); lint.data.energy = 0.0
lint.data.use_shadow = False  # a esta escala (cm) las sombras de EEVEE se autosombrean
bpy.ops.object.light_add(type='AREA', location=(0.0, -0.1, -0.02), rotation=(math.pi - 0.3, 0, 0)); pant = bpy.context.object   # brillo de la pantalla
pant.data.size = 0.07; pant.data.use_shadow = False; pant.data.color = (0.75, 0.85, 1.0); pant.data.energy = 0.0

# ---------- cámara: los ojos ----------
cam_d = bpy.data.cameras.new('ojos'); cam = bpy.data.objects.new('ojos', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.lens = 16; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36; cam_d.clip_start = 0.005; cam_d.clip_end = 100
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 2.2

def mira(pos, dirv, roll=0.0):
    d = Vector(dirv).normalized(); zc = -d
    arriba = Vector((0, 1, 0)) if abs(d.y) < 0.9 else Vector((0, 0, 1))   # lo de arriba de la pantalla = hacia la cabeza
    xc = arriba.cross(zc).normalized(); yc = zc.cross(xc)
    rot = Matrix((xc, yc, zc)).transposed().to_4x4()
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ rot @ Matrix.Rotation(roll, 4, 'Z')

def ruido(t, f, s):
    return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6

# paladas sobre tu cabeza: desde «cavar» hasta «Crac», cada vez más fuertes y seguidas
CRAC = kw(7, 'crac'); CUERDA = kw(7, 'cuerda', 1) if sum(1 for p in FR[7]['words'] if 'cuerda' in nz(p['w'])) else kw(7, 'cuerda')
def golpes():
    out = []; g = kw(1, 'cavar') + 0.3
    while g < CRAC - 0.4:
        u = (g - T(1)) / (CRAC - T(1))
        out.append((g, 0.35 + 0.45 * u)); g += 1.25 - 0.55 * u
    out.append((CRAC, 1.4))
    return out
GOLPES = golpes()
json.dump(GOLPES, open(os.path.join(RAIZ, 'videos/28-enterrado-4/golpes.json'), 'w'))
def impulso(t):
    a = 0.0
    for g, f in GOLPES:
        k = t - g
        if 0 <= k < 0.5: a += f * (1 - k / 0.5) ** 2
    return a
bpy.ops.object.light_add(type='POINT', location=(0.02, -0.05, ZT + 0.015)); haz = bpy.context.object
haz.data.color = (1.0, 0.97, 0.9); haz.data.use_shadow = False; haz.data.shadow_soft_size = 0.01; haz.data.energy = 0.0

def miedo(t):
    v = 0.6 + 0.3 * sm(T(3), T(4), t) + 0.5 * sm(CRAC, CRAC + 0.3, t) - 0.3 * sm(T(4), T(5), t) * (1 - sm(T(6), T(7), t))
    return max(0.05, min(1.3, v))

def plan_camara(t):
    """(dx, dy): dx > 0 = a tu izquierda (+X), dy > 0 = hacia los pies"""
    u = sm(kw(3, 'cabeza') - 1.2, kw(3, 'cabeza'), t)      # de mirar el tubo a mirar sobre tu frente
    w = sm(kw(9, 'izquierda') - 0.2, kw(9, 'izquierda') + 0.4, t) * (1 - sm(T(10), T(10) + 0.6, t))   # opción B: miras a la izquierda
    return (0.17 * (1 - u) + 0.04 * math.sin(t * 0.7) + 0.7 * w, 0.42 * (1 - u) - 0.5 * u + 0.03 * math.sin(t * 0.5))

def actualiza(frame):
    t = frame / FPS; i = fase(t); m = miedo(t); imp = impulso(t)
    abre = sm(CRAC, CRAC + 0.25, t)
    cam_d.lens = 16 + 3 * sm(0, 1.5, t) - 3 * abre + 4 * sm(T(8), T(8) + 2.5, t) * (1 - sm(T(9), T(9) + 0.4, t))
    dx, dy = plan_camara(t)
    resp = math.sin(t * 2 * math.pi * (0.25 + 0.35 * m))
    tx = ruido(t, 7, 1) * 0.012 * m + ruido(t, 23, 2) * 0.004 * m + imp * 0.03 * ruido(t, 61, 3)
    ty = ruido(t, 6, 4) * 0.012 * m + imp * 0.03 * ruido(t, 57, 5)
    d = Vector((math.sin(dx) + tx, -math.sin(dy) + ty, math.cos(dx) * math.cos(dy)))
    pos = Vector((0.04 * sm(0.6, 1.0, abs(dx)), 0.0, -0.01 + 0.004 * resp - 0.004 * imp))
    mira(pos, d, roll=ruido(t, 3, 6) * 0.03 * m + imp * 0.02)
    cam_d.dof.focus_distance = 0.25 if abs(dx) > 0.6 else 0.14; cam_d.dof.aperture_fstop = 2.8
    # la luz por el tubo se queda tenue; el farol entra por el hueco al abrirse
    tiembla = 1 + 0.08 * math.sin(t * 5.1) + 0.06 * math.sin(t * 13.7)
    haz.data.energy = 0.45 * tiembla * (1 - 0.6 * abre)
    MB.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*hx('#fff4dc'), 1)
    MB.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 25.0 * tiembla
    farol.data.energy = 0.9 * abre * tiembla
    farol.location = (0.06 + 0.02 * math.sin(t * 0.9), 0.12 + 0.015 * math.sin(t * 0.7), ZT + 0.3)
    lint.data.energy = 0.12 + 0.1 * min(1, imp); pant.data.energy = 0.0
    VOL.inputs['Density'].default_value = 0.55 + 0.9 * min(1, imp) + 0.6 * abre * (1 - sm(CRAC + 0.3, CRAC + 2.5, t))
    for k, o in enumerate(TABLAS): o.location.z = ZT + 0.012 - 0.0025 * imp * (k % 2)
    for g_, c in GRIETA:
        g_.location = (c.x, c.y, c.z if t >= CRAC else 50); e = 0.3 + 0.7 * abre; g_.scale = (g_.scale.x, g_.scale.y, 0.1)
        g_.scale = tuple(v for v in g_.scale)
    for o in ASTI: o.hide_render = t < CRAC
    for o in ARAN: o.hide_render = False
    # la cuerda baja con el lazo y se balancea delante de tu cara
    b = sm(CUERDA - 0.3, CUERDA + 1.2, t)
    if t >= CUERDA - 0.3:
        zf = ZT + 0.35 - 0.32 * b; sx = 0.012 * math.sin(t * 1.7); sy = 0.01 * math.cos(t * 1.3)
        cuerda.location = (-0.01 + sx, 0.07 + sy, zf + 0.3); lazo.location = (-0.01 + sx, 0.07 + sy, zf - 0.03)
        lazo.rotation_euler = (1.2 + 0.2 * math.sin(t * 1.1), 0.2 * math.sin(t * 0.8), t * 0.3)
    else:
        cuerda.location.z = 50; lazo.location.z = 50
    for o, p, s_ in MOTAS:
        o.location = (p.x + 0.01 * math.sin(t * 0.3 + s_), p.y + 0.01 * math.cos(t * 0.27 + s_), p.z + 0.008 * math.sin(t * 0.2 + s_ * 2))
    # tierra: cae por las rendijas sobre tu frente con cada palada, y a chorro por el hueco tras «Crac»
    for o, x, y, fase_g, vel in GRANOS:
        o.hide_render = True
        if t >= CRAC and fase_g < 0.5:
            k = (t - CRAC) * (0.6 + vel) + fase_g * 4
            k = k % 0.8 if t - CRAC > 0.8 else (t - CRAC) - fase_g * 0.5
            if k >= 0:
                o.location = (-0.01 + x * 0.5, 0.07 + y * 0.25, ZT - 0.5 * 9.8 * vel * k * k * 0.6)
                o.hide_render = o.location.z < -0.05 or (t - CRAC > 3 and fase_g > 0.15)
            continue
        for g, f in GOLPES:
            kk = t - g - fase_g * 0.6 * f
            if 0 <= kk < 0.9 and fase_g < 0.25 + 0.5 * f:
                z = ZT - 0.5 * 9.8 * vel * kk * kk * 0.6
                if z > -0.05: o.location = (x, 0.02 + (y + 0.22) * 0.35, z); o.hide_render = False
                break

def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)

os.makedirs(SALIDA, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos' or QUE.startswith('desde'):  # «desde:919» sigue un render cortado
    if QUE.startswith('desde'): sc.frame_start = int(QUE.split(':')[1])
    sc.render.filepath = os.path.join(SALIDA, '')
    bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        sc.frame_set(int(round(s * FPS))); actualiza(int(round(s * FPS)))
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
