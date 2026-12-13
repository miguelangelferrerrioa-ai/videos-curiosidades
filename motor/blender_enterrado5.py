# Vídeo 32 «Enterrado vivo · Parte 5» (FINAL; ganó la B). Copia de blender_enterrado4.py (el ataúd con la tapa rajada, el farol y la
# cuerda) + un cementerio de noche lejos (x = 200): la tumba de al lado abierta con el ataúd vacío y un móvil encendido, lápidas,
# verja, árboles secos, la luna, el ladrón de espaldas con su farol, y tu propia fosa por la que subes.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_enterrado5.py -- <salida_dir> [todos | "0,2.5"] [escala]
import bpy, bmesh, sys, math, json, os, random
from mathutils import Vector, Matrix

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else os.path.join(RAIZ, 'videos/32-enterrado-5/blender')
QUE = args[1] if len(args) > 1 else 'todos'
ESC = float(args[2]) if len(args) > 2 else 0.5
FPS = 12 if os.environ.get('CALIDAD', 'borrador') != 'final' else 30
PLANO = os.environ.get('PLANO', 'gancho')
FR = []; TOTAL = 10.0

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
for k, v in dict(taa_render_samples=12, use_shadows=True, use_volumetric_shadows=True, volumetric_tile_size='4', volumetric_samples=48,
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
    g_.hide_render = True; g_.display_type = 'WIRE'; GRIETA.append((g_, Vector(c))); g_.location.z = c[2]   # en la Parte 5 la tapa ya está rajada
    for o in TABLAS + [x for x in bpy.data.objects if x.name.startswith('trav') or x.name == 'tierra_arriba']:
        bm_ = o.modifiers.new(f'grieta{k}', 'BOOLEAN'); bm_.operation = 'DIFFERENCE'; bm_.object = g_
# astillas en el borde del hueco
ASTI = []
random.seed(33)
for k in range(14):
    ang = random.uniform(0, 2 * math.pi)
    o = caja(f'astilla{k}', (-0.01 + 0.085 * math.cos(ang), 0.07 + 0.06 * math.sin(ang), ZT - 0.004), (random.uniform(0.002, 0.004), random.uniform(0.02, 0.045), 0.002), MT)
    o.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), ang + math.pi / 2 + random.uniform(-0.4, 0.4)); ASTI.append(o)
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


bpy.ops.object.light_add(type='POINT', location=(0.02, -0.05, ZT + 0.015)); haz = bpy.context.object   # hilo de luz por el tubo
haz.data.color = (1.0, 0.97, 0.9); haz.data.use_shadow = False; haz.data.shadow_soft_size = 0.01; haz.data.energy = 0.0

# ================= el cementerio (lejos, en x = 200) =================
CX = Vector((200, 0, 0))
def ruido_mat(nombre, c1, c2, escala=2.0, rough=0.95, bump=0.4):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; Nn = nt.nodes; Ll = nt.links; bs = Nn['Principled BSDF']
    bs.inputs['Roughness'].default_value = rough
    tc = Nn.new('ShaderNodeTexCoord'); n_ = Nn.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value = escala; n_.inputs['Detail'].default_value = 10
    Ll.new(tc.outputs['Object'], n_.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hx(c1), 1); cr.color_ramp.elements[1].color = (*hx(c2), 1)
    Ll.new(n_.outputs['Fac'], cr.inputs['Fac']); Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; Ll.new(n_.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m
M_HIERBA = ruido_mat('hierba_noche', '#2c3524', '#4a5a3a', 1.5)
M_PIEDRA = ruido_mat('piedra', '#6e6c66', '#9a978e', 4.0, 0.85, 0.6)
M_PIEDRA2 = ruido_mat('piedra2', '#55534e', '#7a776f', 3.0, 0.85, 0.6)
M_TIERRA = ruido_mat('tierra_fosa', '#2a1d12', '#4a3420', 3.0, 1.0, 0.8)
M_HIERRO = plano('hierro', '#151515', 0.5)
M_ROPA = plano('ropa', '#141414', 0.9)
M_MADERA_V = madera('ataud_vecino', 31, '#7a5a36', '#35230f')
def obj(nombre, me, loc, rz=0.0, s=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; o.scale = s; return o
# suelo con dos fosas recortadas (la tuya y la de tu izquierda)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=120, size=120, location=CX); suelo = bpy.context.object
random.seed(7)
for v in suelo.data.vertices:
    v.co.z = 0.25 * math.sin(v.co.x * 0.15) * math.sin(v.co.y * 0.11) + random.uniform(-0.02, 0.02)
suelo.data.materials.append(M_HIERBA)
FOSA_TU = CX + Vector((0, 0, 0)); FOSA_IZ = CX + Vector((1.6, 0, 0))
for nombre_, p in (('hueco_tu', FOSA_TU), ('hueco_iz', FOSA_IZ)):
    bpy.ops.mesh.primitive_cube_add(location=p + Vector((0, -0.8, -0.9))); h_ = bpy.context.object; h_.scale = (0.45, 1.15, 1.0); h_.hide_render = True; h_.display_type = 'WIRE'; h_.name = nombre_
    bo = suelo.modifiers.new(nombre_, 'BOOLEAN'); bo.operation = 'DIFFERENCE'; bo.object = h_
    for s_ in (-1, 1):   # paredes de tierra
        c_ = caja('pared_fosa', p + Vector((s_ * 0.45, -0.8, -0.95)), (0.02, 2.3, 1.9), M_TIERRA)
    for s_ in (-1, 1):
        caja('pared_fosa', p + Vector((0, -0.8 + s_ * 1.15, -0.95)), (0.9, 0.02, 1.9), M_TIERRA)
# montones de tierra junto a las fosas
for p in (FOSA_TU + Vector((-1.0, -0.6, 0)), FOSA_IZ + Vector((1.0, -1.0, 0))):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=p); mt_ = bpy.context.object; mt_.scale = (0.6, 1.1, 0.4); mt_.data.materials.append(M_TIERRA)
# el ataúd de la izquierda, abierto y vacío, al fondo de su fosa; la tapa rota apoyada
ZF = -1.75
for nombre_, c_, s_ in (('v_fondo', (0, -0.8, ZF), (0.55, 1.95, 0.03)), ('v_l1', (-0.29, -0.8, ZF + 0.15), (0.025, 1.95, 0.32)), ('v_l2', (0.29, -0.8, ZF + 0.15), (0.025, 1.95, 0.32)),
                        ('v_c', (0, 0.17, ZF + 0.15), (0.6, 0.025, 0.32)), ('v_p', (0, -1.77, ZF + 0.15), (0.6, 0.025, 0.32))):
    caja(nombre_, FOSA_IZ + Vector(c_), s_, M_MADERA_V, 0.003)
for k in range(3):
    t_ = caja('tapa_rota', FOSA_IZ + Vector((0.36, -0.3 - 0.45 * k, ZF + 0.35 + 0.05 * k)), (0.13, 0.8 - 0.15 * k, 0.02), M_MADERA_V, 0.002)
    t_.rotation_euler = (0.2, -1.1, 0.1 * k)   # apoyadas en la pared de la fosa
# el móvil encendido dentro (la pantalla con el chat la pone Remotion en el primer plano)
MOVIL = caja('movil', FOSA_IZ + Vector((0.05, -0.55, ZF + 0.02)), (0.075, 0.155, 0.009), plano('movil', '#0c0c0e', 0.3), 0.003); MOVIL.rotation_euler.z = 0.35
PANT = caja('pantalla', FOSA_IZ + Vector((0.05, -0.55, ZF + 0.027)), (0.068, 0.145, 0.001), plano('pantalla', '#e8f0ff', 0.2, 6.0)); PANT.rotation_euler.z = 0.35
bpy.ops.object.light_add(type='AREA', location=FOSA_IZ + Vector((0.05, -0.55, ZF + 0.1)), rotation=(math.pi, 0, 0)); LUZ_MOVIL = bpy.context.object
LUZ_MOVIL.data.size = 0.15; LUZ_MOVIL.data.energy = 6; LUZ_MOVIL.data.color = (0.75, 0.85, 1.0)
# lápidas, cruces, verja y árboles secos
for k in range(240):
    p = CX + Vector((random.uniform(-18, 18), random.uniform(-26, 20), 0))
    if abs(p.x - CX.x - 0.8) < 2.6 and abs(p.y + 0.8) < 3.5: continue
    tipo = random.random(); rz = random.uniform(-0.12, 0.12)
    if tipo < 0.55:
        l_ = caja('lapida', p, (random.uniform(0.5, 0.8), 0.12, random.uniform(0.7, 1.2)), random.choice([M_PIEDRA, M_PIEDRA2]), 0.02); l_.rotation_euler = (random.uniform(-0.1, 0.1), random.uniform(-0.08, 0.08), rz)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=l_.dimensions.x / 2, depth=0.12, location=p + Vector((0, 0, l_.dimensions.z)), rotation=(math.pi / 2, 0, rz))
        bpy.context.object.data.materials.append(l_.data.materials[0])
    elif tipo < 0.85:
        h = random.uniform(1.0, 1.5); caja('cruz', p, (0.12, 0.12, h), M_PIEDRA2, 0.01).rotation_euler.z = rz
        caja('cruz_b', p + Vector((0, 0, h * 0.68)), (0.55, 0.11, 0.11), M_PIEDRA2, 0.01).rotation_euler.z = rz
    else:
        caja('panteon', p, (1.6, 2.2, 0.6), M_PIEDRA, 0.03).rotation_euler.z = rz
# la tuya y la de tu izquierda llevan lápida (detrás de la cabecera)
for p in (FOSA_TU, FOSA_IZ):
    caja('lapida_n', p + Vector((0, 0.55, 0)), (0.6, 0.12, 0.95), M_PIEDRA, 0.02)
for k in range(60):   # verja al fondo
    x = CX.x - 30 + k
    caja('barrote', (x, CX.y + 22, 0), (0.04, 0.04, 2.0), M_HIERRO); bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.05, depth=0.15, location=(x, CX.y + 22, 2.07)); bpy.context.object.data.materials.append(M_HIERRO)
caja('verja_h', (CX.x, CX.y + 22, 1.7), (60, 0.04, 0.05), M_HIERRO); caja('verja_h', (CX.x, CX.y + 22, 0.3), (60, 0.04, 0.05), M_HIERRO)
def rama_seca(bm, p, d, largo, r, nivel, rnd):
    q = p + d * largo
    seg = bmesh.ops.create_cone(bm, cap_ends=False, segments=6, radius1=r, radius2=r * 0.7, depth=largo)['verts']
    rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    for v in seg: v.co = (rot @ (v.co + Vector((0, 0, largo / 2)))) + p
    if nivel >= 4: return
    for k in range(2):
        a = rnd.uniform(0, 6.28); inc = rnd.uniform(0.4, 0.9)
        nd = (d * math.cos(inc) + Vector((math.cos(a), math.sin(a), 0)) * math.sin(inc)).normalized()
        rama_seca(bm, q, nd, largo * 0.72, r * 0.62, nivel + 1, rnd)
M_CORT = plano('corteza_noche', '#141210', 0.9)
for k, p in enumerate(((-6, 6), (7, 9), (-12, -4), (12, -8), (-3, 16))):
    bm = bmesh.new(); rama_seca(bm, Vector((0, 0, 0)), Vector((0.05, 0, 1)).normalized(), 2.8, 0.22, 0, random.Random(k))
    me = bpy.data.meshes.new('seco'); bm.to_mesh(me); me.materials.append(M_CORT); obj('seco', me, CX + Vector((p[0], p[1], 0)), random.uniform(0, 6))
# el ladrón, de espaldas, inclinado sobre la fosa de la izquierda, con pala y farol
LADRON = bpy.data.objects.new('ladron', None); sc.collection.objects.link(LADRON); LADRON.location = FOSA_IZ + Vector((0.75, -0.3, 0)); LADRON.rotation_euler.z = math.radians(-70)
def parte(o): o.parent = LADRON; return o
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=0.8, location=(0, 0, 1.15), rotation=(0.45, 0, 0)); parte(bpy.context.object).data.materials.append(M_ROPA)   # torso inclinado
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(0, 0.33, 1.55)); parte(bpy.context.object).data.materials.append(plano('piel', '#3a2a20', 0.8))
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.17, depth=0.03, location=(0, 0.33, 1.66)); parte(bpy.context.object).data.materials.append(M_ROPA)   # ala del sombrero
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.11, depth=0.15, location=(0, 0.33, 1.74)); parte(bpy.context.object).data.materials.append(M_ROPA)
for s_ in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.08, depth=0.85, location=(s_ * 0.12, -0.05, 0.42)); parte(bpy.context.object).data.materials.append(M_ROPA)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.055, depth=0.6, location=(s_ * 0.24, 0.3, 1.15), rotation=(1.0, 0, 0)); parte(bpy.context.object).data.materials.append(M_ROPA)
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.02, depth=1.3, location=(0.05, 0.75, 0.75), rotation=(0.9, 0, 0)); parte(bpy.context.object).data.materials.append(plano('mango', '#4a3520', 0.8))
caja('pala', (0, 0, 0), (0.22, 0.02, 0.3), M_HIERRO).parent = LADRON; bpy.data.objects['pala'].location = (0.05, 1.25, 0.25); bpy.data.objects['pala'].rotation_euler = (0.9, 0, 0)
FAROL_SUELO = CX + Vector((1.1, 0.4, 0.0))
caja('farol_c', FAROL_SUELO, (0.16, 0.16, 0.28), plano('farol_cristal', '#ffb060', 0.3, 8.0))
bpy.ops.object.light_add(type='POINT', location=FAROL_SUELO + Vector((0, 0, 0.3))); LUZ_FAROL = bpy.context.object
LUZ_FAROL.data.energy = 120; LUZ_FAROL.data.color = (1.0, 0.62, 0.3); LUZ_FAROL.data.shadow_soft_size = 0.08
# la luna (sol azulado y débil) y un poco de cielo
bpy.ops.object.light_add(type='SUN'); LUNA = bpy.context.object; LUNA.rotation_euler = (0.9, 0.2, 2.6); LUNA.data.energy = 0.0; LUNA.data.color = (0.6, 0.72, 1.0)
CIELO_N = w.node_tree.nodes['Background']
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.6, location=CX + Vector((-30, 60, 22))); bpy.context.object.data.materials.append(plano('luna', '#e8ecf5', 0.5, 4.0))
# niebla baja: planos semitransparentes
M_NIEBLA = bpy.data.materials.new('niebla'); M_NIEBLA.use_nodes = True; bn = M_NIEBLA.node_tree.nodes['Principled BSDF']
bn.inputs['Base Color'].default_value = (*hx('#8a96aa'), 1); bn.inputs['Alpha'].default_value = 0.08; bn.inputs['Roughness'].default_value = 1
try: M_NIEBLA.surface_render_method = 'BLENDED'
except Exception: M_NIEBLA.blend_method = 'BLEND'
for k in range(6):
    bpy.ops.mesh.primitive_plane_add(size=70, location=CX + Vector((0, 0, 0.25 + 0.3 * k))); bpy.context.object.data.materials.append(M_NIEBLA)

# ================= planos =================
FUERA_ = Vector((0, 0, 50))
V = lambda *a: Vector(a)
PLANOS = {
    'gancho':   dict(dur=5.5),                     # en el ataúd: la cuerda cuelga ante tu cara, el farol arriba
    'sube':     dict(dur=10.0),                     # la cuerda sube, la tierra cae, el farol se aleja a la izquierda y se apaga
    'tumba':    dict(dur=9.0),                     # la fosa de la izquierda desde arriba: ataúd vacío y el móvil encendido
    'cuerda':   dict(dur=8.5),                     # en el ataúd otra vez: la cuerda vuelve a colgar, luz lejana de lado
    'salir':    dict(dur=6.5),                     # subes por tu fosa; lo ves de espaldas junto a la otra fosa; corres
    'fin':      dict(dur=1.0),                     # el cementerio de lejos, la luna
}
PL = PLANOS[PLANO]
sc.frame_start = 0; sc.frame_end = int(round(PL['dur'] * FPS)) - 1
EN_ATAUD = PLANO in ('gancho', 'sube', 'cuerda')
if not EN_ATAUD:
    LUNA.data.energy = 1.1
    CIELO_N.inputs['Color'].default_value = (*hx('#16223a'), 1); CIELO_N.inputs['Strength'].default_value = 1.6
    cam_d.dof.use_dof = False; cam_d.clip_start = 0.02; cam_d.clip_end = 400
    vol.hide_render = True

def actualiza(frame):
    t = frame / FPS; d_ = PL['dur']; k = sm(0, d_, t)
    tiembla = 1 + 0.08 * math.sin(t * 5.1) + 0.06 * math.sin(t * 13.7)
    for o, p, s_ in MOTAS:
        o.location = (p.x + 0.01 * math.sin(t * 0.3 + s_), p.y + 0.01 * math.cos(t * 0.27 + s_), p.z + 0.008 * math.sin(t * 0.2 + s_ * 2))
    for o, *_ in GRANOS: o.hide_render = True
    if EN_ATAUD:
        # mirada hacia el hueco sobre tu frente
        dx = 0.04 * math.sin(t * 0.7) + (0.5 * sm(2.2, 4.0, t) * (1 - sm(5.0, 6.5, t)) if PLANO == 'sube' else 0)
        dy = -0.5 + 0.03 * math.sin(t * 0.5)
        m = 0.9
        tx = ruido(t, 7, 1) * 0.012 * m + ruido(t, 23, 2) * 0.004 * m; ty = ruido(t, 6, 4) * 0.012 * m
        dv = Vector((math.sin(dx) + tx, -math.sin(dy) + ty, math.cos(dx) * math.cos(dy)))
        mira(Vector((0.0, 0.0, -0.01 + 0.004 * math.sin(t * 2.5))), dv, roll=ruido(t, 3, 6) * 0.03)
        cam_d.lens = 15; cam_d.dof.focus_distance = 0.14
        haz.data.energy = 0.2 * tiembla
        MB.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 10.0 * tiembla
        lint.data.energy = 0.1; VOL.inputs['Density'].default_value = 0.6
        # el farol: arriba (gancho), se aleja a la izquierda y baja (sube), lejano y de lado (cuerda)
        if PLANO == 'gancho': fe, fx = 0.9, 0.06
        elif PLANO == 'sube': fe, fx = 0.9 * (1 - 0.85 * sm(1.5, 4.5, t)), 0.06 + 0.5 * sm(1.0, 4.0, t)
        else: fe, fx = 0.25, 0.5
        farol.data.energy = fe * tiembla; farol.location = (fx + 0.02 * math.sin(t * 0.9), 0.12, ZT + 0.3)
        # la cuerda: cuelga (gancho, cuerda) o sube (sube)
        sube = sm(0.2, 1.8, t) if PLANO == 'sube' else 0.0
        zf = ZT + 0.03 + 0.5 * sube; sx = 0.012 * math.sin(t * 1.7) * (1 - sube); sy = 0.01 * math.cos(t * 1.3)
        cuerda.location = (-0.01 + sx, 0.07 + sy, zf + 0.3); lazo.location = (-0.01 + sx, 0.07 + sy, zf - 0.03)
        lazo.rotation_euler = (1.2 + 0.2 * math.sin(t * 1.1), 0.2 * math.sin(t * 0.8), t * 0.3)
        # tierra que cae por el hueco al subir la cuerda
        if PLANO == 'sube':
            for o, x, y, fase_g, vel in GRANOS:
                kk = t - 0.4 - fase_g * 2.5
                if 0 <= kk < 0.9 and fase_g < 0.6:
                    z = ZT + 0.05 - 0.5 * 9.8 * vel * kk * kk * 0.6
                    if z > -0.05: o.location = (-0.01 + x * 0.5, 0.07 + y * 0.25, z); o.hide_render = False
        return
    # fuera: cementerio
    LUZ_FAROL.data.energy = 120 * tiembla; LUZ_MOVIL.data.energy = 25 * (0.9 + 0.1 * math.sin(t * 3))
    if PLANO == 'tumba':
        pos = FOSA_IZ + V(-0.35, -1.9, 1.5).lerp(V(-0.1, -1.0, 0.9), k); objv = FOSA_IZ + V(0.05, -0.6, ZF)
        mira(pos + V(ruido(t, 1.1, 1), ruido(t, 0.9, 2), 0) * 0.01, objv - pos); cam_d.lens = 30
    elif PLANO == 'salir':
        sube_ = sm(0.0, 2.4, t); corre = sm(3.6, d_, t)
        pos = FOSA_TU + V(0, -0.5, -1.3 + 2.95 * sube_) + V(-2.5 * corre, -9 * corre, 0) + V(0, 0, 0.06 * abs(math.sin(t * 9)) * corre)
        objv = (FOSA_IZ + V(0.75, -0.3, 1.0)) if t < 3.6 else pos + V(-0.3, -1.0, -0.05)
        if t < 1.2: objv = pos + V(0, 0.6, 1)
        dv = (objv - pos).normalized(); dv += V(ruido(t, 7, 1), ruido(t, 6, 2), ruido(t, 5, 3)) * (0.02 + 0.05 * corre)
        mira(pos, dv); cam_d.lens = 18
    else:   # fin
        pos = CX + V(-9, -16, 3.2); mira(pos, (CX + V(0.8, 0, 0.5)) - pos); cam_d.lens = 24

def mira(pos, dirv, roll=0.0):
    d = Vector(dirv).normalized(); zc = -d
    arriba = Vector((0, 0, 1)) if not EN_ATAUD else (Vector((0, 1, 0)) if abs(d.y) < 0.9 else Vector((0, 0, 1)))
    xc = arriba.cross(zc).normalized(); yc = zc.cross(xc)
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ Matrix((xc, yc, zc)).transposed().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')
def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)

os.makedirs(SALIDA, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos':
    sc.render.filepath = os.path.join(SALIDA, ''); bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        f = int(round(s * FPS)); sc.frame_set(f); actualiza(f)
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
