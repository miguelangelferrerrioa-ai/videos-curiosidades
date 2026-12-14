# Vídeo 39 «Wojtek, el oso que fue cabo del ejército polaco» — Blender cine, cámara documental.
# Zonas: campamento militar polaco en Italia (origen) con camiones, tiendas, cajas de munición y el monte de Montecassino con
# el monasterio en ruinas al fondo; un camino polvoriento de Irán (x=600) con el osezno; el puerto con el barco (x=-600);
# el recinto del zoo de Edimburgo (x=1200). El oso se modela con metabolas (forma orgánica) convertidas a malla.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

random.seed(1944); rnd = random.Random(22)
H = {'gancho': ('dry_cracked_lake', 0.5, (12, 250, 4.5, (1.0, 0.78, 0.5))), 'iran': ('dry_cracked_lake', 0.6, (25, 200, 4.5, (1.0, 0.88, 0.7))),
     'osezno': ('dry_cracked_lake', 0.6, (25, 200, 4.5, (1.0, 0.88, 0.7))), 'campamento': ('aarfontein_pan', 0.6, (30, 160, 4.0, (1.0, 0.9, 0.78))),
     'barco': ('petit_port', 0.6, (20, 140, 4.0, (1.0, 0.9, 0.78))), 'cassino': ('dry_cracked_lake', 0.35, (8, 260, 4.0, (1.0, 0.66, 0.4))),
     'camion': ('aarfontein_pan', 0.6, (30, 160, 4.0, (1.0, 0.9, 0.78))), 'zoo': ('misty_pines', 0.7, (20, 150, 2.5, (1.0, 0.92, 0.85))),
     'final': ('dikhololo_sunset', 0.5, (4, 270, 3.5, (1.0, 0.6, 0.35)))}[{'portada': 'gancho'}.get(PLANO, PLANO)]
hdri(H[0], H[1], rot=1.0, sol=H[2])
niebla(0.0025 if PLANO != 'cassino' else 0.006, '#c9b9a0' if PLANO != 'zoo' else '#b0b8b8')

M_TIERRA = pbr('dry_ground_rocks', 4, respaldo='#8a7a60')
M_POLVO = pbr('dirt_floor', 3, tinte='#c8b090', respaldo='#a89070')
M_PIEL = mat_ruido('piel_oso', '#3a2616', '#6a4a2c', 40, 0.9, 1.2, c3='#4e331e')
M_HOCICO = mat_ruido('hocico', '#6a4e34', '#8a6a4a', 20, 0.8, 0.5); M_NARIZ = mat('nariz', '#111111', 0.3); M_OJO = mat('ojo', '#050505', 0.1)
M_LONA = mat_ruido('lona', '#5a5a3a', '#6e6c48', 6, 0.95, 0.4)
M_OLIVA = mat_ruido('oliva', '#3e4428', '#4f5634', 3, 0.7, 0.3)
M_UNIF = mat_ruido('uniforme', '#6a6040', '#7a7050', 10, 0.95, 0.3); M_CARA = mat('cara', '#c49a78', 0.7); M_CASCO = mat('casco', '#3d4234', 0.5, 0.2)
M_MADERA = pbr('brown_planks_05', 1.0, tinte='#8a6a46', respaldo='#6a4a2a')
M_PIEDRA = pbr('castle_brick_07', 4, tinte='#d8cfbf', respaldo='#bcb3a3')
M_NEGRO = mat('negro', '#0b0b0b', 0.6); M_METAL = mat('metal', '#5a5a58', 0.4, 0.8)
M_CASCO_B = mat_ruido('casco_barco', '#3c4650', '#4c5660', 2, 0.6, 0.2); M_AGUA = mat_liquido('agua', '#2c4a52', 0.05, 0.06, 0.3, 0.3, c2='#3a5c64')
M_HIERBA = pbr('leafy_grass', 3, respaldo='#5a7a3a'); M_ROCA = pbr('rock_wall_08', 3, respaldo='#7a7a72')

# ---------- el oso (metabolas → malla) ----------
def oso(nombre, de_pie=True, escala=1.0, caja_brazos=False):
    mb = bpy.data.metaballs.new(nombre); mb.resolution = 0.06; mb.render_resolution = 0.04; mb.threshold = 0.35; o = bpy.data.objects.new(nombre, mb); sc.collection.objects.link(o)
    def e(p, r, s=(1, 1, 1)):
        el = mb.elements.new(); el.type = 'ELLIPSOID'; el.co = p; el.radius = r; el.size_x, el.size_y, el.size_z = s
    if de_pie:
        e((0, 0, 1.1), 0.62, (0.85, 0.75, 1.25)); e((0, -0.05, 0.55), 0.58, (0.95, 0.8, 0.8))          # tronco y vientre
        e((0, -0.12, 1.9), 0.38, (1, 1, 0.95)); e((0, -0.45, 1.85), 0.2, (0.8, 1.3, 0.75))             # cabeza y hocico
        for s in (-1, 1):
            e((s * 0.22, 0.0, 2.12), 0.17, (1, 0.6, 1)); e((s * 0.28, 0, 0.12), 0.24, (0.9, 1.3, 0.7)); e((s * 0.27, 0, 0.35), 0.24, (1, 1, 1.4))   # orejas y patas
            if caja_brazos: e((s * 0.42, -0.38, 1.25), 0.2, (0.8, 1.6, 0.8))
            else: e((s * 0.5, -0.05, 1.05), 0.2, (0.8, 0.8, 1.7))
    else:
        e((0, 0, 0.55), 0.55, (0.8, 1.45, 0.75)); e((0, -0.78, 0.7), 0.34); e((0, -1.05, 0.62), 0.17, (0.8, 1.3, 0.75))
        for s in (-1, 1):
            e((s * 0.18, -0.74, 0.95), 0.14, (1, 0.6, 1))
            for yy in (-0.42, 0.42): e((s * 0.26, yy, 0.3), 0.24, (0.9, 0.9, 1.5))
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    for x in bpy.context.selected_objects:
        if x is not o: x.select_set(False)
    bpy.ops.object.convert(target='MESH'); o = bpy.context.object; o.name = nombre
    for v in o.data.vertices: v.co += v.normal * 0.025 * noise.noise(v.co * 9)   # pelo irregular
    suave(o); o.data.materials.append(M_PIEL)
    # ojos y nariz
    zc, yc = (1.95, -0.42) if de_pie else (0.78, -0.98)
    esfera('nariz', (0, yc - 0.27 if de_pie else -1.2, (1.86 if de_pie else 0.64)), 0.07, M_NARIZ, 2).parent = o
    for s in (-1, 1): esfera('ojo', (s * 0.14, yc + 0.05, zc + 0.12), 0.04, M_OJO, 2).parent = o
    o.scale = (escala,) * 3; return o
def soldado(c, rz=0.0, m=None):
    r = vacio('soldado', c, rz); m = m or M_UNIF
    cilindro('piernas', (0, 0, 0), 0.17, 0.9, m, 10, r, r2=0.15); cilindro('torso', (0, 0, 0.9), 0.2, 0.62, m, 12, r, r2=0.23)
    esfera('cabeza', (0, 0, 1.68), 0.12, M_CARA, 2).parent = r; esfera('casco', (0, 0, 1.74), 0.15, M_CASCO, 2, (1, 1, 0.6)).parent = r
    for s in (-1, 1): b = cilindro('brazo', (s * 0.27, 0, 0.95), 0.06, 0.6, m, 8, r); b.rotation_euler.y = s * 0.15
    return r
def caja_municion(c, rz=0.0, padre=None):
    r = vacio('caja_mun', c, rz)
    caja('madera', (0, 0, 0), (0.8, 0.45, 0.4), M_MADERA, padre=r); caja('fleje', (0.3, 0, 0.0), (0.05, 0.47, 0.41), M_METAL, padre=r); caja('fleje', (-0.3, 0, 0), (0.05, 0.47, 0.41), M_METAL, padre=r)
    if padre: r.parent = padre
    return r
def camion(c, rz=0.0):
    r = vacio('camion', c, rz)
    caja('chasis', (0, 0, 0.7), (7, 2.4, 0.4), M_OLIVA, padre=r); caja('cabina', (2.4, 0, 1.1), (2.0, 2.3, 1.9), M_OLIVA, padre=r)
    caja('capo', (3.9, 0, 1.1), (1.3, 1.8, 1.2), M_OLIVA, padre=r); caja('parabrisas', (3.3, 0, 2.15), (0.06, 2.0, 0.7), M_NEGRO, padre=r)
    lona = caja('lona', (-1.2, 0, 1.1), (4.4, 2.4, 2.2), M_LONA, padre=r)
    for xx in (3.4, -0.4, -2.4):
        for yy in (-1.15, 1.15): cilindro('rueda', (xx, yy, 0.5), 0.5, 0.35, M_NEGRO, 16, r).rotation_euler.x = math.pi / 2
    return r
def tienda(c, rz=0.0, s=1.0):
    r = vacio('tienda', c, rz); bm = bmesh.new(); a, b, h = 2.2 * s, 1.8 * s, 2.0 * s
    P = [bm.verts.new(p) for p in [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a * 0.8, 0, h), (a * 0.8, 0, h)]]
    for f in [(P[0], P[1], P[5], P[4]), (P[2], P[3], P[4], P[5]), (P[1], P[2], P[5]), (P[3], P[0], P[4])]: bm.faces.new(f)
    me = bpy.data.meshes.new('lona_t'); bm.to_mesh(me); me.materials.append(M_LONA); o = obj('lona_t', me); o.parent = r; return r

# ---------- campamento en Italia y Montecassino (origen) ----------
def alt(x, y):
    n = noise.noise(Vector((x * 0.004, y * 0.004, 0)))
    z = 1.5 * noise.noise(Vector((x * 0.02, y * 0.02, 3)))
    z += (420 + 120 * n) * math.exp(-((x - 150) ** 2 + (y - 900) ** 2) / (2 * 260 ** 2))   # Monte Cassino al fondo
    z += (300 + 100 * n) * sm(900, 1600, y)
    return z
terreno('terreno', 4000, 280, alt, M_TIERRA)
caja('camino', (0, 40, 0.05), (8, 400, 0.12), M_POLVO)
MON = vacio('monasterio', (150, 900, alt(150, 900) - 6))
M_VACIO = mat('hueco', '#0c0a08', 0.9)
for k, (dx, dy, an, fo, pl) in enumerate(((0, 0, 60, 40, 4), (-45, 10, 26, 24, 3), (40, -12, 30, 20, 2), (10, 30, 20, 18, 5))):
    edificio(f'monasterio{k}', (dx, dy, 0), an, fo, pl, M_PIEDRA, M_VACIO, M_PIEDRA, M_PIEDRA, 4.0, 4.0, rnd=rnd, padre=MON)
CAMIONES = [camion((-9 + (k % 3) * 1, -10 + k * 12, alt(-9, -10 + k * 12)), math.pi / 2 + rnd.uniform(-0.1, 0.1)) for k in range(5)]
TIENDAS = [tienda((16 + (k % 3) * 7, -8 + (k // 3) * 8, alt(16, -8 + (k // 3) * 8)), rnd.uniform(-0.2, 0.2)) for k in range(6)]
PILA = vacio('pila', (-3, 2, alt(-3, 2)))
for k in range(18): caja_municion((((k % 3) - 1) * 0.85, ((k // 3) % 2) * 0.5, (k // 6) * 0.41), 0, PILA)
SOLDADOS = [soldado((rnd.uniform(-14, 22), rnd.uniform(-14, 30), 0), rnd.uniform(0, 6.3)) for _ in range(22)]
for s_ in SOLDADOS: s_.location.z = alt(s_.location.x, s_.location.y)
for k in range(30):
    x, y = rnd.uniform(-80, 80), rnd.uniform(-60, 120)
    modelo(rnd.choice(('shrub_01', 'shrub_02', 'rock_07', 'rock_09', 'boulder_01')), (x, y, alt(x, y) - 0.2), (0, 0, rnd.uniform(0, 6)), rnd.uniform(0.6, 1.6))
for k in range(6): modelo('ammo_box', (rnd.uniform(-6, 0), rnd.uniform(-3, 3), alt(0, 0)), (0, 0, rnd.uniform(0, 6)), 1.0)
for k in range(5): modelo('Barrel_01', (-12 + rnd.uniform(-2, 2), 30 + k * 1.2, alt(-12, 30)), (0, 0, rnd.uniform(0, 6)), 1.0)
OSO = oso('wojtek', True, 1.0, caja_brazos=True)
CAJA_OSO = caja_municion((0, -0.62, 1.25), 0); CAJA_OSO.parent = OSO
OSO_LIBRE = oso('wojtek_libre', True, 1.0, caja_brazos=False)
LUCHADOR = soldado((0, 0, 0))

# ---------- Irán (x=600): camino polvoriento, el niño y el osezno ----------
IX = 600
caja('camino_i', (IX, 0, 0.04), (6, 300, 0.1), M_POLVO)
for k in range(18): modelo(rnd.choice(('rock_07', 'rock_09', 'boulder_01')), (IX + rnd.uniform(-60, 60), rnd.uniform(-40, 120), alt(IX, 0) - 0.3), (0, 0, rnd.uniform(0, 6)), rnd.uniform(1, 4))
CRIA = oso('osezno', False, 0.45)
NINO = soldado((IX - 0.9, 0.4, alt(IX, 0)), -0.4, mat('ropa_nino', '#8a6a4a', 0.9)); NINO.scale = (0.7, 0.7, 0.7)
for k in range(3): soldado((IX + 1.4 + k * 0.7, 1.2 + k * 0.4, alt(IX, 0)), 2.6)
camion((IX + 7, 10, alt(IX + 7, 10)), math.pi / 2)

# ---------- puerto (x=-600): el barco ----------
PX = -600
bpy.ops.mesh.primitive_plane_add(size=600, location=(PX, 120, 0.6)); bpy.context.object.data.materials.append(M_AGUA)
caja('muelle', (PX, 20, 0), (120, 30, 1.6), M_PIEDRA)
BARCO = vacio('barco', (PX, 58, 0.6))
caja('casco', (0, 0, -2), (90, 14, 9), M_CASCO_B, padre=BARCO); caja('cubierta', (0, 0, 7), (88, 13.6, 0.3), M_MADERA, padre=BARCO)
caja('puente', (10, 0, 7.3), (14, 10, 8), mat('blanco_b', '#d8d4c8', 0.6), padre=BARCO); cilindro('chimenea', (12, 0, 15), 2.2, 9, mat('chim', '#2a2a2a', 0.6), 16, BARCO)
for k in range(2): cilindro('mastil', (-25 + k * 50, 0, 7.3), 0.3, 20, M_METAL, 8, BARCO)
for k in range(40): soldado((PX + rnd.uniform(-40, 40), rnd.uniform(10, 32), 1.6), rnd.uniform(0, 6.3))

# ---------- zoo de Edimburgo (x=1200) ----------
ZX = 1200
caja('foso', (ZX, 0, -0.1), (40, 40, 0.2), M_HIERBA)
for k in range(12): modelo(rnd.choice(('rock_face_01', 'boulder_01', 'rock_07')), (ZX + rnd.uniform(-15, 15), rnd.uniform(5, 18), 0), (0, 0, rnd.uniform(0, 6)), rnd.uniform(1.5, 3))
for k in range(16): caja('valla', (ZX - 15 + k * 2, -10, 0), (0.08, 0.08, 1.6), M_METAL);
caja('valla_h', (ZX, -10, 1.5), (32, 0.06, 0.06), M_METAL); caja('valla_h2', (ZX, -10, 0.8), (32, 0.06, 0.06), M_METAL)
for k in range(8): modelo('pine_tree_01', (ZX + rnd.uniform(-30, 30), rnd.uniform(22, 40), 0), (0, 0, rnd.uniform(0, 6)), rnd.uniform(0.8, 1.2))
modelo('painted_wooden_bench', (ZX - 4, -13, 0), (0, 0, 0), 1.0)

# ---------- planos ----------
OZ = lambda x, y: alt(x, y)
PLANOS = {
    # portada (skill portada-youtube-3d): cerca, contraluz con contorno, fondo desenfocado, oso a un tercio
    'portada':  dict(dur=1.0, cam=lambda k, t: (V(1.6, -4.6, 2.3), V(0, -0.3, 2.15), 40), sol_rel=150, f=1.2, contorno=6.0,
                     shift=(-0.18, 0.0) if os.environ.get('FORMATO') == 'h' else (0.0, 0.14), mano=0.0),
    'gancho':   dict(dur=6.5, cam=lambda k, t: (V(3.2, -6.5, 0.9).lerp(V(2.4, -5.0, 1.0), k), V(0, 0, 1.5), 32), sol_rel=130, f=2.8),
    'iran':     dict(dur=6.0, cam=lambda k, t: (V(IX + 4, -9, 1.6).lerp(V(IX + 3, -7, 1.5), k), V(IX, 0.5, 0.6), 35), sol_rel=60, f=2.8),
    'osezno':   dict(dur=1.0, cam=lambda k, t: (V(IX + 0.6, -1.9, 0.55), V(IX, -0.3, 0.4), 55), sol_rel=50, f=2.0),
    'campamento': dict(dur=6.5, cam=lambda k, t: (V(14, -12, 1.7).lerp(V(12, -10, 1.7), k), V(6, 2, 1.2), 30), sol_rel=70, f=2.8),
    'barco':    dict(dur=6.5, cam=lambda k, t: (V(PX - 50, -10, 3).lerp(V(PX - 40, -6, 3), k), V(PX, 50, 8), 30), sol_rel=60),
    'cassino':  dict(dur=7.0, cam=lambda k, t: (V(4.5, -7, 0.8).lerp(V(3, -5.5, 0.9), k), V(0, 2 + 2 * k, 1.6), 28), sol_rel=150, f=2.8),
    'camion':   dict(dur=1.0, cam=lambda k, t: (V(-4.5, -3, 1.6), V(-9, -10, 1.6), 30), sol_rel=60, f=4.0),
    'zoo':      dict(dur=6.0, cam=lambda k, t: (V(ZX - 2, -16, 1.6).lerp(V(ZX - 1, -14, 1.6), k), V(ZX + 1, 6, 0.8), 40), sol_rel=60, f=2.8),
    'final':    dict(dur=1.0, cam=lambda k, t: (V(-3, -9, 0.6), V(0, 20, 6), 30), sol_rel=170, f=0),
}
def actualiza(t, k, PL):
    p = PLANO
    oz = alt(0, 0)
    OSO.location = FUERA; OSO_LIBRE.location = FUERA; LUCHADOR.location = FUERA; CRIA.location = FUERA
    if p in ('gancho', 'portada', 'cassino', 'final'):
        OSO.location = (0, 2 * t / 7 if p == 'cassino' else 0, oz); OSO.rotation_euler = (0.08 * math.sin(t * 3), 0, math.pi if p == 'final' else 0.25)
    elif p == 'campamento':   # lucha en broma con un soldado
        OSO_LIBRE.location = (6, 2, alt(6, 2)); OSO_LIBRE.rotation_euler = (0.15 * math.sin(t * 2.2), 0, math.pi / 2)
        LUCHADOR.location = (5.0, 2, alt(5, 2)); LUCHADOR.rotation_euler = (0, -0.15 * math.sin(t * 2.2 + 1), -math.pi / 2)
    elif p in ('iran', 'osezno'): CRIA.location = (IX, 0, alt(IX, 0)); CRIA.rotation_euler.z = 0.5 + 0.2 * math.sin(t)
    elif p == 'barco': OSO_LIBRE.location = (PX + 4, 58, 7.75); OSO_LIBRE.scale = (1, 1, 1); OSO_LIBRE.rotation_euler = (0, 0, math.pi)
    elif p == 'zoo': OSO_LIBRE.location = (ZX + 1, 8, 0); OSO_LIBRE.rotation_euler = (0, 0, math.pi + 0.3 * math.sin(t * 0.5))
# primer plano desenfocado (regla de escena)
if PLANO in ('gancho', 'cassino'): delante(PLANOS[PLANO], 'shrub_01', dist=2.0, lado=-0.6, escala=1.0)
if PLANO == 'campamento': delante(PLANOS[PLANO], 'Barrel_01', dist=2.4, lado=0.55)
if PLANO == 'iran': delante(PLANOS[PLANO], 'rock_07', dist=2.5, lado=-0.5, escala=0.6)
if PLANO == 'zoo': delante(PLANOS[PLANO], 'shrub_02', dist=2.0, lado=0.6)
renderizar(PLANOS, actualiza)
