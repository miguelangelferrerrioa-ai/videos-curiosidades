# Vídeo 31 «El árbol que es dueño de sí mismo» (Athens, Georgia) — escena de Blender, cámara documental.
# La esquina de Dearing St. y Finley St.: el roble blanco enorme en su isla de césped con postes de granito y cadena,
# casas sureñas de dos plantas con porche y columnas, aceras, vallas blancas, farolas y otros árboles.
# Estados: el roble viejo (siglo XIX y 1890), el círculo de 8 pies, la tormenta de 1942 que lo tumba, el plantón que crece
# de una bellota y el hijo ya grande hoy.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_arbol.py -- <salida_dir> [todos | "0,2.5"] [escala]
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix, noise

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else 'C:/tmp/arbol'
QUE = args[1] if len(args) > 1 else '0'
ESC = float(args[2]) if len(args) > 2 else 0.5
BORRADOR = os.environ.get('CALIDAD', 'borrador') != 'final'
FPS = 12 if BORRADOR else 30
PLANO = os.environ.get('PLANO', 'gancho')

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)
def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = int(round(100 * ESC)); sc.render.fps = FPS
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = -0.1
for k, v in dict(taa_render_samples=64 if BORRADOR else 16, use_shadows=True, shadow_ray_count=1, shadow_step_count=8,
                 use_gtao=True, gtao_distance=2, use_raytracing=True, use_bloom=False).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass
random.seed(1890)
NOCHE = PLANO == 'tormenta'
TARDE = PLANO in ('gancho', 'final', 'hoy')

# ---------- cielo y sol ----------
ELEV = math.radians({'gancho': 14, 'final': 6, 'hoy': 18}.get(PLANO, 32)); AZ = math.radians(240 if TARDE else 160)
SUNDIR = Vector((math.sin(AZ) * math.cos(ELEV), math.cos(AZ) * math.cos(ELEV), math.sin(ELEV)))
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
bg = N['Background']
if NOCHE:
    bg.inputs['Color'].default_value = (*hx('#141c2a'), 1); bg.inputs['Strength'].default_value = 0.6
else:
    sky = N.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'; sky.sun_elevation = ELEV
    sky.sun_rotation = math.atan2(SUNDIR.x, SUNDIR.y) * -1 + math.pi / 2; sky.altitude = 200; sky.air_density = 1.3
    try: sky.sun_disc = False
    except Exception: pass
    L.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.07
bpy.ops.object.light_add(type='SUN'); sol = bpy.context.object
sol.rotation_euler = (-SUNDIR).to_track_quat('-Z', 'Y').to_euler(); sol.data.angle = math.radians(1.0)
sol.data.energy = 0.25 if NOCHE else 4.2; sol.data.color = (0.6, 0.7, 1.0) if NOCHE else ((1.0, 0.8, 0.58) if TARDE else (1.0, 0.93, 0.82))
RAYO = None
if NOCHE:
    bpy.ops.object.light_add(type='SUN'); RAYO = bpy.context.object; RAYO.rotation_euler = (0.5, 0.3, 2.0); RAYO.data.color = (0.8, 0.85, 1.0); RAYO.data.energy = 0
    bpy.ops.object.light_add(type='POINT', location=(-9, -14, 5)); fl = bpy.context.object; fl.data.energy = 2500; fl.data.color = (1, 0.72, 0.4); fl.data.shadow_soft_size = 0.3   # farola

# ---------- materiales ----------
def nodo_mm(Nn, Ll):
    def mm(op, a, b=None):
        n = Nn.new('ShaderNodeMath'); n.operation = op
        if isinstance(a, float): n.inputs[0].default_value = a
        else: Ll.new(a, n.inputs[0])
        if b is not None:
            if isinstance(b, float): n.inputs[1].default_value = b
            else: Ll.new(b, n.inputs[1])
        return n.outputs[0]
    return mm
def mat_base(nombre, color, rough=0.9):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough
    return m, m.node_tree, bs
def mat_ruido(nombre, c1, c2, escala=0.5, rough=0.95, bump=0.3, aleatorio=False, estirar=None, c3=None):
    m, nt, bs = mat_base(nombre, c1, rough); Nn, Ll = nt.nodes, nt.links; mm = nodo_mm(Nn, Ll)
    tc = Nn.new('ShaderNodeTexCoord'); src = tc.outputs['Object']
    if estirar:
        mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = estirar; Ll.new(src, mp.inputs['Vector']); src = mp.outputs['Vector']
    nz_ = Nn.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = escala; nz_.inputs['Detail'].default_value = 10; Ll.new(src, nz_.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (*hx(c1), 1); e[1].color = (*hx(c2), 1)
    if c3: e3 = e.new(0.5); e3.color = (*hx(c3), 1)
    if aleatorio:
        oi = Nn.new('ShaderNodeObjectInfo'); Ll.new(mm('ADD', mm('MULTIPLY', nz_.outputs['Fac'], 0.6), mm('MULTIPLY', oi.outputs['Random'], 0.5)), cr.inputs['Fac'])
    else: Ll.new(nz_.outputs['Fac'], cr.inputs['Fac'])
    Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    if bump:
        bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; Ll.new(nz_.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m
M_CORTEZA = mat_ruido('corteza', '#2b241f', '#5a5048', 3.0, 0.95, 0.8, estirar=(1, 1, 0.15), c3='#3d352e')
M_HOJA = mat_ruido('hoja', '#2c4a1c', '#6f8a35', 1.2, 0.75, 0.4, aleatorio=True, c3='#4a6a26')
M_HOJA2 = mat_ruido('hoja_hijo', '#33561f', '#7f9c3c', 1.2, 0.75, 0.4, aleatorio=True, c3='#55782c')
M_CESPED = mat_ruido('cesped', '#3d5a22', '#6a7f36', 0.8, 0.95, 0.4, c3='#4f6a2a')
M_ASFALTO = mat_ruido('asfalto', '#33312e', '#4a4743', 2.0, 0.9, 0.15)
M_ACERA = mat_ruido('acera', '#a9a398', '#c2bcb0', 1.0, 0.9, 0.1)
M_GRANITO = mat_ruido('granito', '#8f8b85', '#b5b0a8', 6.0, 0.7, 0.2)
M_CADENA = mat_base('cadena', '#2a2a2a', 0.4)[0]
M_BLANCO = mat_ruido('madera_blanca', '#e9e6de', '#f6f4ee', 2.0, 0.8, 0.05)
M_PAREDES = [mat_ruido(f'pared{k}', c, c2, 1.0, 0.85, 0.1) for k, (c, c2) in enumerate([('#e8e2d4', '#f2eee4'), ('#c9b48e', '#d8c6a2'), ('#9fb0a4', '#b0bfb3'), ('#a8553f', '#b9654c'), ('#e2d7b8', '#ece3c8')])]
M_TEJADO = mat_ruido('tejado', '#2e2f33', '#45464b', 2.0, 0.8, 0.2)
M_VENTANA = mat_base('ventana', '#20262c', 0.15)[0]
M_LUZVENT = mat_base('ventana_luz', '#ffcf8a', 0.4); M_LUZVENT[2].inputs['Emission Color'].default_value = (*hx('#ffbf70'), 1); M_LUZVENT[2].inputs['Emission Strength'].default_value = 3 if NOCHE else 0
M_LUZVENT = M_LUZVENT[0]
M_ANILLO = mat_base('anillo', '#ffd23f', 0.5); M_ANILLO[2].inputs['Emission Color'].default_value = (*hx('#ffd23f'), 1); M_ANILLO[2].inputs['Emission Strength'].default_value = 6; M_ANILLO = M_ANILLO[0]
M_TIERRA = mat_ruido('tierra', '#3a2a1e', '#5a4330', 3, 0.95, 0.5)

def obj(nombre, me, loc=(0, 0, 0), rz=0.0, s=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; o.scale = s; return o
def caja(nombre, c, s, mat, rz=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2] + s[2] / 2))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(mat); return obj(nombre, me, c, rz)
def cilindro(nombre, c, r, h, mat, v=12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=(c[0], c[1], c[2] + h / 2)); o = bpy.context.object; o.name = nombre; o.data.materials.append(mat); return o

# ---------- suelo, calles y aceras (el roble en la esquina, en el origen) ----------
bpy.ops.mesh.primitive_plane_add(size=600); suelo = bpy.context.object; suelo.data.materials.append(M_CESPED)
caja('dearing', (0, -13, -0.05), (400, 10, 0.1), M_ASFALTO); caja('finley', (13, 0, -0.04), (10, 400, 0.1), M_ASFALTO)
for y in (-7.2, -18.8): caja('acera', (0, y, 0), (400, 2.2, 0.14), M_ACERA)
for x in (7.2, 18.8): caja('acera', (x, 0, 0), (2.2, 400, 0.13), M_ACERA)
# la isla del roble: bordillo y postes de granito con cadena (y la placa)
POSTES = []
for k in range(8):
    a = k / 8 * 2 * math.pi + math.pi / 8; p = Vector((math.cos(a) * 3.4, math.sin(a) * 3.4, 0))
    POSTES.append(caja('poste', p, (0.32, 0.32, 0.85), M_GRANITO, a))
for k in range(8):
    a0 = k / 8 * 2 * math.pi + math.pi / 8; a1 = a0 + 2 * math.pi / 8
    p0, p1 = Vector((math.cos(a0) * 3.4, math.sin(a0) * 3.4, 0.7)), Vector((math.cos(a1) * 3.4, math.sin(a1) * 3.4, 0.7))
    for j in range(9):   # cadena que cuelga (catenaria simple)
        u = j / 8; p = p0.lerp(p1, u); p.z -= 0.25 * math.sin(math.pi * u)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.06, minor_radius=0.015, major_segments=8, minor_segments=4, location=p, rotation=(math.pi / 2 * (j % 2), 0, a0 + math.pi / 2))
        bpy.context.object.data.materials.append(M_CADENA)
PLACA = caja('placa', (-2.6, -2.4, 0), (1.0, 0.35, 0.6), M_GRANITO, math.radians(-40)); PLACA.rotation_euler.x = math.radians(-8)

# ---------- árboles procedimentales (ramas recursivas + copas de hojas) ----------
def arbol(nombre, semilla, altura, copa, hoja_mat, viejo=True):
    rnd = random.Random(semilla); bm = bmesh.new(); hojas = []
    def rama(p, d, largo, r, nivel):
        q = p + d * largo
        seg = bmesh.ops.create_cone(bm, cap_ends=False, segments=8 if nivel < 2 else 5, radius1=r, radius2=r * 0.68, depth=largo)['verts']
        rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        for v in seg:
            v.co = (rot @ (v.co + Vector((0, 0, largo / 2)))) + p
            if viejo and nivel < 2: v.co += Vector((noise.noise(v.co * 0.8), noise.noise(v.co * 0.8 + Vector((3, 0, 0))), 0)) * r * 0.35
        if nivel < 3:   # nudo en la horquilla (tapa el hueco entre ramas)
            nu = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * 0.72)['verts']
            for v in nu: v.co += q
        if nivel >= 5 or r < 0.04:
            hojas.append(q); return
        hijos = 3 if nivel == 0 else rnd.choice([2, 2, 3])
        for k in range(hijos):
            ang = rnd.uniform(0, 2 * math.pi) + k * 2 * math.pi / hijos
            inc = (0.8 if nivel == 0 else 0.6) + rnd.uniform(-0.2, 0.3)
            lado = Vector((math.cos(ang), math.sin(ang), 0))
            nd = (d * math.cos(inc) + lado * math.sin(inc)); nd.z = max(nd.z, -0.15 if nivel > 1 else 0.15); nd.normalize()
            rama(q, nd, largo * rnd.uniform(0.7, 0.85), r * rnd.uniform(0.55, 0.68), nivel + 1)
        if nivel >= 3: hojas.append(q)
    rama(Vector((0, 0, -0.3)), Vector((rnd.uniform(-0.05, 0.05), 0, 1)).normalized(), altura * 0.26, altura * 0.05, 0)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(M_CORTEZA)
    raiz = obj(nombre, me); raiz.data.polygons.foreach_set('use_smooth', [True] * len(raiz.data.polygons))
    # base ensanchada del tronco (raíces bajo tierra)
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=altura * 0.09, radius2=altura * 0.05, depth=altura * 0.08, location=(0, 0, altura * 0.04 - 0.3))
    o = bpy.context.object; o.data.materials.append(M_CORTEZA); o.parent = raiz
    # copas: grumos de hojas en las puntas
    bmh = bmesh.new(); bmesh.ops.create_icosphere(bmh, subdivisions=3, radius=1.0)
    for v in bmh.verts: v.co *= 1 + 0.35 * noise.noise(v.co * 2.3)
    meh = bpy.data.meshes.new(nombre + '_hoja'); bmh.to_mesh(meh); meh.materials.append(hoja_mat); meh.polygons.foreach_set('use_smooth', [True] * len(meh.polygons))
    for q in hojas:
        s = copa * rnd.uniform(0.7, 1.25); o = obj(nombre + '_copa', meh, q + Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0.4)), rnd.uniform(0, 6), (s, s, s * 0.7))
        o.parent = raiz
    return raiz
VIEJO = arbol('roble_viejo', 7, 22, 1.7, M_HOJA, True)
HIJO = arbol('roble_hijo', 46, 19, 1.6, M_HOJA2, False)
# bellota y plantón (el hijo en pequeño)
TOCON = cilindro('tocon', (0, 0, 0), 0.9, 0.5, M_CORTEZA, 16)
TIERRA_NUEVA = cilindro('tierra_nueva', (0, 0, 0), 1.6, 0.06, M_TIERRA, 24)
# el círculo de 8 pies (2,44 m) que se dibuja
bpy.ops.mesh.primitive_torus_add(major_radius=2.44, minor_radius=0.06, major_segments=96, minor_segments=8, location=(0, 0, 0.08)); ANILLO = bpy.context.object; ANILLO.data.materials.append(M_ANILLO)
bpy.ops.mesh.primitive_circle_add(vertices=96, radius=2.44, fill_type='TRIFAN', location=(0, 0, 0.05)); DISCO = bpy.context.object
M_DISCO = mat_base('disco', '#ffd23f', 0.5); M_DISCO[2].inputs['Alpha'].default_value = 0.22; M_DISCO[2].inputs['Emission Color'].default_value = (*hx('#ffd23f'), 1); M_DISCO[2].inputs['Emission Strength'].default_value = 0.6
try: M_DISCO[0].surface_render_method = 'BLENDED'
except Exception: M_DISCO[0].blend_method = 'BLEND'
DISCO.data.materials.append(M_DISCO[0])

# ---------- casas sureñas con porche ----------
def casa(c, rz, ancho, fondo, plantas, mat):
    raiz = bpy.data.objects.new('casa', None); sc.collection.objects.link(raiz); raiz.location = c; raiz.rotation_euler.z = rz
    h = 3.3 * plantas
    def hijo(o): o.parent = raiz; return o
    hijo(caja('muro', (0, 0, 0.6), (ancho, fondo, h), mat)); hijo(caja('zocalo', (0, 0, 0), (ancho + 0.2, fondo + 0.2, 0.6), M_GRANITO))
    bm = bmesh.new(); hw, hd, hr = ancho / 2 + 0.6, fondo / 2 + 0.6, 2.6
    P = [bm.verts.new(p) for p in [(-hw, -hd, 0), (hw, -hd, 0), (hw, hd, 0), (-hw, hd, 0), (-hw * 0.35, 0, hr), (hw * 0.35, 0, hr)]]
    for f in [(P[0], P[1], P[5], P[4]), (P[2], P[3], P[4], P[5]), (P[1], P[2], P[5]), (P[3], P[0], P[4])]: bm.faces.new(f)
    me = bpy.data.meshes.new('tejado'); bm.to_mesh(me); me.materials.append(M_TEJADO); hijo(obj('tejado', me, (0, 0, h + 0.6)))
    # porche delantero con columnas blancas y barandilla
    hijo(caja('porche', (0, -fondo / 2 - 1.6, 0.4), (ancho * 0.9, 3.2, 0.25), M_BLANCO)); hijo(caja('tejadillo', (0, -fondo / 2 - 1.6, 3.6), (ancho * 0.95, 3.5, 0.25), M_TEJADO))
    for k in range(5):
        x = -ancho * 0.42 + k * ancho * 0.84 / 4; hijo(cilindro('columna', (x, -fondo / 2 - 3.0, 0.6), 0.14, 3.0, M_BLANCO))
    hijo(caja('baranda', (0, -fondo / 2 - 3.0, 1.2), (ancho * 0.88, 0.08, 0.08), M_BLANCO))
    # ventanas (marcos blancos) y puerta
    for p_ in range(plantas):
        for k in range(4):
            x = -ancho * 0.36 + k * ancho * 0.72 / 3
            if p_ == 0 and k == 1: hijo(caja('puerta', (x, -fondo / 2 - 0.02, 0.6), (1.1, 0.06, 2.3), M_VENTANA)); continue
            hijo(caja('marco', (x, -fondo / 2 - 0.03, 1.5 + p_ * 3.3), (1.2, 0.05, 1.8), M_BLANCO))
            hijo(caja('ventana', (x, -fondo / 2 - 0.06, 1.62 + p_ * 3.3), (0.95, 0.05, 1.55), M_LUZVENT if (NOCHE and random.random() < 0.5) else M_VENTANA))
    hijo(caja('chimenea', (ancho * 0.3, fondo * 0.2, h + 0.6), (0.8, 0.8, 3.4), M_PAREDES[3]))
    return raiz
# fachadas mirando a las calles (Dearing al sur, Finley al este)
for k, x in enumerate((-46, -28, -10)):
    casa((x, 9 + 14, 0), 0, 11, 9, 2 if k % 2 == 0 else 1, M_PAREDES[k % 5])   # detrás del roble, de cara a Dearing
for k, x in enumerate((-40, -20, 2, 26, 46)):
    casa((x, -32, 0), math.pi, 11, 10, 2 if k % 2 else 1, M_PAREDES[(k + 2) % 5])   # al otro lado de Dearing
for k, y in enumerate((14, 34, -40)):
    casa((32, y, 0), math.pi / 2, 10, 9, 2, M_PAREDES[(k + 1) % 5])   # al otro lado de Finley
# vallas blancas, farolas y otros árboles
for x0 in (-55, -35, -17):
    for j in range(12): caja('valla', (x0 + j * 0.9, -6.0, 0), (0.08, 0.08, 1.0), M_BLANCO)
    caja('valla_h', (x0 + 5, -6.0, 0.75), (11, 0.05, 0.08), M_BLANCO)
for p in ((9, -8), (-30, -19), (24, -19)):
    cilindro('farola', (p[0], p[1], 0), 0.08, 4.5, M_CADENA, 8); caja('farol', (p[0], p[1], 4.5), (0.35, 0.35, 0.5), M_LUZVENT)
OTROS = []
for k, p in enumerate(((-38, 6), (-20, 40), (40, 30), (-60, -45), (55, -50), (38, -6), (-70, 10), (20, 60))):
    t_ = arbol(f'arbol{k}', 100 + k, random.uniform(11, 16), 1.8, M_HOJA if k % 2 else M_HOJA2, False); t_.location = (p[0], p[1], 0); t_.rotation_euler.z = random.uniform(0, 6)
    OTROS.append(t_)
FUERA = Vector((0, 0, -9999))

# ---------- cámara y planos ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 0.1; cam_d.clip_end = 2000
def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def mira(pos, objv):
    d = (Vector(objv) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ Matrix((xc, yc, zc)).transposed().to_4x4()
V = lambda *a: Vector(a)
PLANOS = {   # arbol: 'viejo' | 'hijo' | 'planton' | 'cae'
    'gancho':   dict(dur=6.0, arbol='viejo', cam=lambda k: (V(-13, -21, 1.4).lerp(V(-9.5, -15.5, 1.7), k), V(0, 0, 8 + 1.5 * k), 24)),
    'calle':    dict(dur=7.5, arbol='viejo', cam=lambda k: (V(34, -12, 4.5).lerp(V(26, -14, 3.5), k), V(-4, 0, 6), 28)),
    'circulo':  dict(dur=6.5, arbol='viejo', anillo=(1.0, 3.5), cam=lambda k: (V(0.5, -10, 6).lerp(V(0.3, -8, 4.5), k), V(0, 0, 0), 20)),
    'tronco':   dict(dur=5.5, arbol='viejo', cam=lambda k: (V(math.cos(-2.2 + 0.7 * k) * 7, math.sin(-2.2 + 0.7 * k) * 7, 1.2 + 1.5 * k), V(0, 0, 3.5 + 1.5 * k), 24)),
    'tormenta': dict(dur=6.5, arbol='cae', cae=(2.6, 4.4), cam=lambda k: (V(-21, -19, 2.4), V(0, 0, 6 - 2.5 * sm(0.4, 0.7, k)), 26)),
    'planton':  dict(dur=6.5, arbol='planton', crece=(0.0, 6.0), cam=lambda k: (V(-1.9, -2.4, 0.5).lerp(V(-2.2, -2.8, 0.9), k), V(0, 0, 0.4 + 0.9 * k), 26)),
    'hoy':      dict(dur=7.0, arbol='hijo', cam=lambda k: (V(-15, -20, 1.8).lerp(V(-21, -11, 2.6), k), V(0, 0, 6.5), 24)),
    'final':    dict(dur=1.0, arbol='hijo', cam=lambda k: (V(-34, -13, 4.5), V(0, 0, 7), 28)),
    'fija_calle': dict(dur=1.0, arbol='viejo', cam=lambda k: (V(28, -13, 4), V(-4, 0, 6), 28)),
}
PL = PLANOS[PLANO]
sc.frame_start = 0; sc.frame_end = int(round(PL['dur'] * FPS)) - 1

def actualiza(frame):
    tc = frame / FPS; k = sm(0, PL['dur'], tc)
    pos, objv, lente = PL['cam'](k)
    pos = pos + V(ruido(tc, 1.1, 1), ruido(tc, 0.9, 2), ruido(tc, 0.7, 3)) * 0.05
    mira(pos, objv); cam_d.lens = lente
    a = PL['arbol']
    VIEJO.location = (0, 0, 0) if a in ('viejo', 'cae') else FUERA
    HIJO.location = (0, 0, 0) if a in ('hijo', 'planton') else FUERA
    TOCON.location = FUERA; TIERRA_NUEVA.location = (0, 0, 0) if a == 'planton' else FUERA
    VIEJO.rotation_euler = (0, 0, 0)
    if a == 'cae':   # el viento lo mece y cae hacia la derecha de la cámara
        c0, c1 = PL['cae']; u = sm(c0, c1, tc) ** 2
        VIEJO.rotation_euler = (0.03 * math.sin(tc * 2.3) * (1 - u), math.radians(82) * u + 0.02 * math.sin(tc * 1.7), 0)
        if RAYO: RAYO.data.energy = 18 * max(0.0, 1 - abs(tc - 1.0) / 0.12) + 22 * max(0.0, 1 - abs(tc - c0 + 0.1) / 0.15) + 10 * max(0.0, 1 - abs(tc - 5.3) / 0.1)
    if a == 'planton':
        c0, c1 = PL['crece']; u = sm(c0, c1, tc); s = 0.015 + 0.11 * u ** 1.3
        HIJO.scale = (s, s, s)
    else: HIJO.scale = (1, 1, 1)
    if 'anillo' in PL:
        u = sm(*PL['anillo'], tc); ANILLO.scale = (u + 1e-3, u + 1e-3, 1); DISCO.scale = (u + 1e-3, u + 1e-3, 1)
    else: ANILLO.location = DISCO.location = FUERA
def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)
print('OBJETOS', len(bpy.data.objects))

os.makedirs(SALIDA, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos':
    sc.render.filepath = os.path.join(SALIDA, ''); bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        f = int(round(s * FPS)); sc.frame_set(f); actualiza(f)
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
