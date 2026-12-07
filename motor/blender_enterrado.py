# Vídeo 25 «Enterrado vivo · Parte 1» en Blender: grabación encontrada del móvil, en primera persona dentro de un ataúd de pino.
# La cámara son tus ojos (tumbado boca arriba, la tapa a 10 cm), la única luz es la linterna del móvil. En la frase de los
# ataúdes de seguridad del siglo XIX la cámara salta a una tumba con campana (otro decorado, lejos). Encima, en Remotion
# (EnterradoTres.tsx): ruido de cámara, REC, batería, subtítulos y la pantalla del móvil.
# Uso:  blender -b -P motor/blender_enterrado.py -- <salida_dir> [fotogramas: "todos" | "1.5,12,40"] [escala 0.6667]
import bpy, bmesh, sys, math, json, os, random
from mathutils import Vector, Matrix

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else os.path.join(RAIZ, 'videos/25-enterrado-1/blender')
QUE = args[1] if len(args) > 1 else 'todos'
ESC = float(args[2]) if len(args) > 2 else 0.6667
FPS = 30
D = json.load(open(os.path.join(RAIZ, 'anim/src/enterrado1.json'), encoding='utf-8'))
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
for y in (0.12, -0.55, -1.3):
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

# ---------- la tumba con campana (siglo XIX), en otro sitio ----------
G = Vector((60, 0, 0))
caja('suelo', G + Vector((0, 0, -0.05)), (50, 50, 0.1), plano('hierba', '#2b3326', 1.0))
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=G + Vector((0, 2.2, 0))); mo = bpy.context.object
mo.scale = (0.7, 1.2, 0.22); mo.data.materials.append(plano('montón', '#3a2c1f', 1.0))
lap = caja('lapida', G + Vector((0, 4.0, 0.55)), (0.8, 0.14, 1.1), plano('piedra', '#8d8a82', 0.95), 0.04)
for k, x in enumerate((-2.6, 2.4, -1.4, 3.8, -4.2, 0.9)):  # otras lápidas al fondo
    caja(f'lap{k}', G + Vector((x, 6 + k * 1.3, 0.4)), (0.6, 0.12, 0.8 + 0.2 * k), plano(f'piedra{k}', '#6f6c66', 0.95), 0.03).rotation_euler.y = random.uniform(-0.08, 0.08)
HIERRO = plano('hierro', '#1c1a18', 0.6); BRONCE = plano('bronce', '#a5782f', 0.35)
caja('poste', G + Vector((0.7, 2.0, 0.75)), (0.06, 0.06, 1.5), HIERRO)
caja('brazo', G + Vector((0.55, 2.0, 1.47)), (0.36, 0.04, 0.04), HIERRO)
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.12, radius2=0.05, depth=0.16, location=G + Vector((0.4, 2.0, 1.36))); bpy.context.object.data.materials.append(BRONCE)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=G + Vector((0.4, 2.0, 1.44))); bpy.context.object.data.materials.append(BRONCE)
cv = bpy.data.curves.new('cuerda', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = 0.006
sp = cv.splines.new('POLY'); pts = [G + Vector((0.4, 2.0, 1.28)), G + Vector((0.4, 2.0, 0.6)), G + Vector((0.33, 2.0, 0.25)), G + Vector((0.25, 2.0, 0.12))]
sp.points.add(len(pts) - 1)
for p, q in zip(sp.points, pts): p.co = (*q, 1)
cuerda = bpy.data.objects.new('cuerda', cv); sc.collection.objects.link(cuerda); cv.materials.append(plano('soga', '#8a7458', 0.9))
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55), 0, math.radians(200))); luna = bpy.context.object
luna.data.energy = 0.0; luna.data.color = (0.75, 0.82, 1.0); luna.data.angle = math.radians(2)
bpy.ops.object.light_add(type='POINT', location=G + Vector((-1.2, 0.5, 1.8))); farol = bpy.context.object
farol.data.energy = 0.0; farol.data.color = (1.0, 0.7, 0.4); farol.data.shadow_soft_size = 0.05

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

# golpes (sacuden la cámara y sueltan tierra): tiempos ligados a las palabras
def golpes():
    g = [(kw(2, 'tierra'), 1.0), (kw(2, 'tierra') + 0.6, 0.6), (kw(2, 'cayendo') + 0.3, 0.8),
         (kw(3, 'enterrado'), 1.2),
         (kw(4, 'golpeas'), 0.7), (kw(4, 'golpeas') + 0.25, 0.7), (kw(4, 'tapa'), 0.8),
         (kw(8, 'tierra'), 0.5), (kw(8, 'toneladas'), 1.3), (kw(8, 'empujar') + 0.1, 0.9), (kw(8, 'sirve'), 0.5)]
    o = FR[14]['words'][-1]['b'] + 0.5  # «Te estoy oyendo.» … tres golpes desde arriba
    g += [(o, 1.0), (o + 0.45, 1.0), (o + 0.9, 1.2)]
    return g
GOLPES = golpes()
def impulso(t):
    a = 0.0
    for g, f in GOLPES:
        k = t - g
        if 0 <= k < 0.5: a += f * (1 - k / 0.5) ** 2
    return a

def miedo(t):
    """0 = calma, 1 = pánico: guía el temblor, la respiración y la velocidad del haz"""
    v = 0.35 + 0.4 * sm(T(2), T(3), t) + 0.25 * sm(T(4), kw(4, 'nadie'), t)
    v -= 0.55 * sm(T(7), T(7) + 1.2, t)                  # respira despacio
    v += 0.35 * sm(T(8), kw(8, 'toneladas'), t)
    v += 0.25 * sm(T(13), T(14), t) + 0.3 * sm(T(14), T(15), t)
    return max(0.05, min(1.2, v))

def plan_camara(t):
    """dirección de la mirada (dx hacia la derecha, dy hacia los pies) y posición de los ojos según la frase"""
    i = fase(t); base = (0.0, 0.0)
    if i == 0: base = (0.15 * (1 - sm(T(0), T(1), t)), 0.0)
    elif i == 1:                                           # brazos: miras a un lado (pared) y vuelves
        u = (t - T(1)) / (T(2) - T(1)); base = (0.9 * math.sin(min(1, u * 1.4) * math.pi), 0.0)
    elif i == 2: base = (0.05, -0.1)
    elif i == 3: base = (0.0, 1.0 * sm(T(3), T(3) + 1.0, t))   # miras hacia los pies: el ataúd entero
    elif i == 4: base = (0.1, 0.15 * (1 - sm(T(4), T(4) + 0.6, t)))
    elif i == 5: base = (-0.5 * sm(T(5), T(6), t), 0.0)
    elif i == 6: base = (-0.3 + 0.5 * sm(T(6), T(7), t), 0.2)
    elif i in (7, 8): base = (0.0, 0.0)
    elif i == 9: base = (0.0, 0.0)
    elif i == 12: base = (0.0, 0.0)
    else: base = (0.0, 0.25)                               # móvil en la mano, sobre el pecho
    return base

def actualiza(frame):
    t = frame / FPS; i = fase(t); m = miedo(t); imp = impulso(t)
    tumba = (i == 12)
    # --- cámara ---
    if tumba:
        u = (t - T(12)) / max(0.1, T(13) - T(12))
        p = G + Vector((2.0 - 0.4 * u, -1.6 + 1.0 * u, 1.35 - 0.1 * u))
        mira(p, (G + Vector((0.3, 2.6, 0.75))) - p)
        cam_d.lens = 30; cam_d.dof.focus_distance = (G + Vector((0.4, 2.0, 1.0)) - p).length; cam_d.dof.aperture_fstop = 2.8
    else:
        cam_d.lens = 16
        dx, dy = plan_camara(t)
        resp = math.sin(t * 2 * math.pi * (0.25 + 0.35 * m))  # respiración
        if T(7) <= t < T(8): resp *= 0.2                        # la contienes: casi quieta
        tx = ruido(t, 7, 1) * 0.012 * m + ruido(t, 23, 2) * 0.004 * m + imp * 0.03 * ruido(t, 61, 3)
        ty = ruido(t, 6, 4) * 0.012 * m + imp * 0.03 * ruido(t, 57, 5)
        d = Vector((math.sin(dx) + tx, -math.sin(dy) + ty, math.cos(dx) * math.cos(dy)))
        pos = Vector((0.0, 0.0, -0.01 + 0.004 * resp - 0.004 * imp))
        mira(pos, d, roll=ruido(t, 3, 6) * 0.03 * m + imp * 0.02)
        # enfoque: busca al principio, y cuando miras a los pies
        foco = 0.105 if dy < 0.4 else 0.6 + 1.0 * dy
        foco *= 1 + 0.35 * math.exp(-t * 1.5) * math.sin(t * 9)
        cam_d.dof.focus_distance = foco; cam_d.dof.aperture_fstop = 2.2
    # --- luces ---
    movil = i >= 10 and not tumba
    lint.data.energy = 0.0 if (tumba or movil) else 0.25
    # parpadeo de la linterna en los golpes fuertes
    if not tumba and not movil and imp > 0.9 and (frame % 3 == 0): lint.data.energy = 0.015
    if not tumba:  # la linterna (el móvil en tu mano) apunta adonde miras, desde el pecho
        dv = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))   # el móvil sigue un poco tu mirada
        lint.location = cam.matrix_world.translation + Vector((0.05, -0.03, -0.03)) + dv * 0.03
    pant.data.energy = 0.0 if tumba else (0.12 if movil else 0.0)
    if i == 13 or i == 14: pant.data.energy = 0.2 + 0.08 * math.sin(t * 40) * (t - T(13) < 1.5)
    luna.data.energy = 2.2 if tumba else 0.0; farol.data.energy = 25.0 if tumba else 0.0
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.03, 0.04, 0.07, 1) if tumba else (0, 0, 0, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0 if tumba else 0.0
    VOL.inputs['Density'].default_value = 0.0 if tumba else 0.25 + 0.9 * min(1, imp)
    # --- tapa: cede un poco con el peso (frase de las toneladas) ---
    hund = 0.004 * sm(kw(8, 'toneladas'), kw(8, 'toneladas') + 0.3, t) * (1 + 0.3 * math.sin(t * 30) * (imp > 0.3))
    for k, o in enumerate(TABLAS):
        o.location.z = ZT + 0.012 - hund * (1.0 if k in (1, 2) else 0.4) - 0.0015 * imp * (k % 2)
    # --- arañazos ---
    ver_ar = t >= kw(4, 'nadie') and not tumba
    for k, o in enumerate(ARAN):
        o.hide_render = not (ver_ar and t >= kw(4, 'nadie') + k * 0.12)
    # --- motas ---
    for o, p, s in MOTAS:
        o.location = (p.x + 0.01 * math.sin(t * 0.3 + s), p.y + 0.01 * math.cos(t * 0.27 + s), p.z + 0.008 * math.sin(t * 0.2 + s * 2))
        o.hide_render = tumba
    # --- tierra que cae: cada grano cae en el chorro más reciente ---
    for o, x, y, fase_g, vel in GRANOS:
        o.hide_render = True
        if tumba: continue
        for g, f in GOLPES:
            k = t - g - fase_g * 0.6 * f
            if 0 <= k < 0.9 and fase_g < 0.35 + 0.5 * f:
                z = ZT - 0.5 * 9.8 * vel * k * k * 0.6
                if z > -0.05:
                    o.location = (x + 0.004 * math.sin(fase_g * 50), y, z); o.hide_render = False
                break
        else:
            # goteo continuo muy suave de la rendija central
            k = (t * 0.7 + fase_g * 7) % 7
            if fase_g < 0.08 and k < 0.6:
                o.location = (x, y, ZT - 0.5 * 9.8 * k * k * 0.6); o.hide_render = o.location.z < -0.05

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
