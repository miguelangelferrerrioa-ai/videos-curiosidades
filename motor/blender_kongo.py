# Vídeo 46 «Kongō Gumi: la empresa que duró 1.428 años» — Blender cine, cámara documental.
# Bosque de pinos con niebla y un templo de madera (salón con tejado de dos aguas y pagoda de 5 tejados). Taller de carpinteros
# (x=300) con vigas, herramientas y, en la guerra, ataúdes. Ciudad de rascacielos de los 80 de noche (x=600) para la burbuja.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *

random.seed(46); rnd = random.Random(46)
TALLER = PLANO in ('familia', 'ataudes', 'cierre')
CIUDAD = PLANO == 'burbuja'
if TALLER: hdri('abandoned_workshop', 0.35, rot=1.0); niebla(0.03, '#3a3026', ancho=40)
elif CIUDAD: hdri('night_bridge', 1.6, rot=0.4); niebla(0.004, '#2a3040')
elif PLANO in ('final',): hdri('qwantani_night', 2.0, rot=1.0); niebla(0.01, '#26303a')
else: hdri('misty_pines', 1.0, rot=2.2, sol=(22, 120, 2.4, (1.0, 0.86, 0.68))); niebla(0.012, '#b8bcb4')

M_TIERRA = pbr('forest_ground_04', 4, respaldo='#4a4030'); M_GRAVA = pbr('gravel_road', 3, respaldo='#8a8478')
M_MAD = pbr('fine_grained_wood', 1.2, tinte='#8a5a3a', respaldo='#6a4028'); M_MAD_R = mat('laca_roja', '#7a1e16', 0.55)
M_TEJA = pbr('green_metal_rust', 2, tinte='#3a3c40', respaldo='#2a2c30'); M_PIEDRA = pbr('castle_brick_07', 2, respaldo='#7a7468')
M_YESO = pbr('clay_plaster', 2, tinte='#e8e0d0', respaldo='#ddd5c4'); M_SUELO_T = pbr('old_wood_floor', 2, respaldo='#4a3424')
M_VIGA = pbr('brown_planks_05', 1.0, respaldo='#6a4a2c'); M_PAPEL = mat_luz('farol', '#ffcf8a', 3.0)
M_VID = mat('vid', '#10141a', 0.1); M_MARCO = mat('marco', '#5a5e64', 0.5, 0.5); M_LUZV = mat_luz('vent', '#ffe0a8', 2.5)
M_CONC = pbr('concrete_tile_facade', 3, respaldo='#8a8a88')

# ---------- bosque y templo ----------
def alt(x, y): return 0.6 * noise.noise(Vector((x * 0.01, y * 0.01, 0))) if (abs(x) > 30 or abs(y) > 30) else 0.0
suelo(terreno('suelo', 900, 120, alt, M_TIERRA))
caja('patio', (0, 0, 0.01), (34, 40, 0.06), M_GRAVA)
bosque(('pine_tree_01', 'fir_tree_01'), ((-120, 120), (-60, 140)), 70, alt, rnd, (0.9, 1.4), evita=lambda x, y: abs(x) < 26 and abs(y) < 30)

def salon(c, an, fo, alto):
    E = vacio('salon', c); E['asentar'] = 1
    caja('podio', (0, 0, 0), (an + 2, fo + 2, 0.9), M_PIEDRA, padre=E)
    for i in range(7):
        for j in range(4):
            if 0 < i < 6 and 0 < j < 3: continue
            cilindro('columna', (-an / 2 + i * an / 6, -fo / 2 + j * fo / 3, 0.9), 0.22, alto, M_MAD_R, 16, E)
    caja('muro', (0, 0.4, 0.9), (an - 0.6, fo - 1.6, alto - 0.4), M_YESO, padre=E)
    caja('viga', (0, 0, 0.9 + alto), (an + 0.6, fo + 0.6, 0.45), M_MAD, padre=E)
    tejado_dos_aguas('tejado', (0, 0, 1.35 + alto), an + 4.5, fo + 4, 3.6, M_TEJA, vuelo=0.9, padre=E)
    return E
SALON = salon((0, 8, 0), 18, 11, 4.2)
def pagoda(c, pisos=5, base=6.0):
    E = vacio('pagoda', c); E['asentar'] = 1
    caja('pod', (0, 0, 0), (base + 1.5, base + 1.5, 0.8), M_PIEDRA, padre=E); z = 0.8
    for p in range(pisos):
        w = base * (1 - 0.1 * p); h = 2.6 - 0.15 * p
        caja('cuerpo', (0, 0, z), (w * 0.8, w * 0.8, h), M_MAD_R, padre=E)
        caja('alero', (0, 0, z + h), (w + 2.4, w + 2.4, 0.35), M_TEJA, padre=E)
        caja('alero2', (0, 0, z + h + 0.35), (w + 1.2, w + 1.2, 0.3), M_TEJA, padre=E)
        z += h + 0.65
    cilindro('sorin', (0, 0, z), 0.12, 6.0, M_MARCO, 12, E)
    for k in range(7): cilindro('anillo', (0, 0, z + 1.5 + k * 0.55), 0.38, 0.08, M_MARCO, 24, E)
    return E
pagoda((-16, 16, 0))
for x in (-6, 6):
    F = vacio('farol', (x, -9, 0)); F['asentar'] = 1
    cilindro('pie_f', (0, 0, 0), 0.3, 1.2, M_PIEDRA, 12, F); caja('caja_f', (0, 0, 1.2), (0.7, 0.7, 0.6), M_PAPEL, padre=F); tejado_dos_aguas('t_f', (0, 0, 1.8), 1.1, 1.1, 0.4, M_TEJA, padre=F)
    bpy.ops.object.light_add(type='POINT', location=(x, -9, 1.5)); l = bpy.context.object; l.data.energy = 120; l.data.color = (1, 0.75, 0.45)
TORII = vacio('torii', (0, -16, 0)); TORII['asentar'] = 1
for x in (-3, 3): cilindro('pilar_t', (x, 0, 0), 0.3, 5.5, M_MAD_R, 20, TORII)
caja('kasagi', (0, 0, 5.3), (9, 0.6, 0.5), M_MAD_R, padre=TORII); caja('nuki', (0, 0, 4.4), (7.4, 0.35, 0.35), M_MAD_R, padre=TORII)
CARP = [persona((rnd.uniform(-7, 7), rnd.uniform(-3, 1), 0), rnd.uniform(0, 6.3), rnd.choice(('#3a3428', '#2c2a26', '#4a4234')), None, rnd.choice((0, 1, 2))) for _ in range(6)]
VIGA = vacio('viga_mov', (0, -1, 0)); VIGA['asentar'] = 0
caja('viga_c', (0, 0, 0), (7, 0.3, 0.3), M_VIGA, padre=VIGA)
CARP += [persona((x, -1.4, 0), 0, '#3a3428', None, 2) for x in (-2.8, 2.8)]
ANDAMIO = [cilindro('andamio', (-9 + k * 3, 1.0, 0.9), 0.07, 6.0, M_VIGA, 8) for k in range(7)]
GRUA = vacio('grua', (14, -4, 0)); GRUA['asentar'] = 1
caja('torre_g', (0, 0, 0), (1.2, 1.2, 22), mat('amar_g', '#d8a010', 0.5, 0.4), padre=GRUA); caja('pluma', (-6, 0, 22), (20, 0.9, 0.9), mat('amar_g', '#d8a010', 0.5, 0.4), padre=GRUA)

# ---------- taller (x = 300) ----------
TX = 300
sala(TX, 14, 10, 4.2, M_SUELO_T, M_VIGA, luz=(180, (1.0, 0.8, 0.55)))
for k in range(5): caja('pila_vigas', (TX - 5 + k * 0.4, 3.6, 0.25 * k), (0.3, 4.5, 0.25), M_VIGA, rz=math.pi / 2)
for x, i in ((TX - 2, 'wooden_table_02'), (TX + 2.5, 'WoodenTable_01')): modelo(i, (x, 0, 0), (0, 0, 0), 1.0)
for x, i in ((TX - 2.3, 'hatchet'), (TX - 1.7, 'wooden_axe'), (TX + 2.2, 'wooden_bucket_01')): modelo(i, (x, 0, 0.8), (0, math.pi / 2 * 0, rnd.uniform(0, 3)), 1.0, asentar=False)
modelo('wooden_lantern_01', (TX - 0.5, -0.2, 0.8), (0, 0, 0), 1.0, asentar=False); modelo('Lantern_01', (TX + 4, -3, 0), (0, 0, 0), 1.0)
ATAUDES = []
for k in range(6):
    A = vacio('ataud', (TX - 3.5 + (k % 3) * 2.4, -2.2 - (k // 3) * 1.1, 0)); A['asentar'] = 1
    caja('caja_a', (0, 0, 0), (0.7, 2.0, 0.5), M_MAD, rz=math.pi / 2, padre=A); caja('tapa_a', (0, 0, 0.5), (0.74, 2.04, 0.06), M_VIGA, rz=math.pi / 2, padre=A)
    ATAUDES.append(A)
FAM = [persona((TX - 1.2 + k * 1.0, 1.2, 0), math.pi + rnd.uniform(-0.3, 0.3), '#2e2a24', None, 0) for k in range(4)]
bpy.ops.object.light_add(type='SPOT', location=(TX + 5, -4.5, 3.6)); l = bpy.context.object; l.data.energy = 900; l.data.spot_size = 0.7; l.data.color = (1, 0.82, 0.6)
l.rotation_euler = (math.radians(60), 0, math.radians(50))

# ---------- ciudad de la burbuja (x = 600) ----------
CX = 600
suelo(caja('asfalto', (CX, 0, -0.05), (400, 400, 0.05), pbr('asphalt_02', 6, respaldo='#2a2a2a')))
for i in range(-3, 4):
    for j in range(1, 7):
        if i == 0: continue
        pl = rnd.randint(8, 30)
        edificio(f'tor{i}{j}', (CX + i * 26, j * 30, 0), rnd.choice((16, 18, 20)), 18, pl, M_CONC, M_VID, M_MARCO, alto_planta=3.4, m_luz=M_LUZV, p_luz=0.45, rnd=rnd)
for k in range(10): modelo('street_lamp_02', (CX + rnd.choice((-8, 8)), 10 + k * 18, 0), (0, 0, 0), 1.0)

PLANOS = {
    'gancho':  dict(dur=4.0, cam=lambda k, t: (V(4, -24, 1.6).lerp(V(2.5, -20, 1.7), k), V(0, 8, 6), 30), sol_rel=150, f=2.8, contorno=2.0),
    'japon':   dict(dur=4.0, cam=lambda k, t: (V(-30, -30, 2.0).lerp(V(-26, -28, 2.2), k), V(-8, 10, 8), 26), sol_rel=100, f=2.8),
    'templo':  dict(dur=5.0, cam=lambda k, t: (V(-5, -8, 1.4).lerp(V(-2, -7, 1.6), k), V(0, 1, 2.6), 28), sol_rel=70, f=2.4),
    'familia': dict(dur=4.0, cam=lambda k, t: (V(TX + 0.3, -3.5, 1.5), V(TX + 0.3, 1.2, 1.4), 30), sol_rel=None, f=2.4, fija=1),
    'ataudes': dict(dur=5.0, cam=lambda k, t: (V(TX + 2.0, -4.6, 1.7), V(TX - 2.5, -2.4, 0.4), 30), sol_rel=None, f=2.4, fija=1),
    'burbuja': dict(dur=5.0, cam=lambda k, t: (V(CX, -6, 1.7 + 30 * sm(0, 1, k)), V(CX, 60, 10 + 50 * sm(0, 1, k)), 26), sol_rel=None, f=0),
    'cierre':  dict(dur=4.0, cam=lambda k, t: (V(TX - 5.5, -4.2, 1.6), V(TX, 2, 1.2), 26), sol_rel=None, f=2.4, fija=1),
    'hoy':     dict(dur=4.0, cam=lambda k, t: (V(22, -22, 1.6), V(8, 6, 8), 28), sol_rel=60, f=2.8, fija=1),
    'final':   dict(dur=4.0, cam=lambda k, t: (V(1.5, -18, 1.4), V(0, 8, 5), 30), sol_rel=None, f=2.8, fija=1),
}
def actualiza(t, k, PL):
    p = PLANO
    for o in CARP: o.location.z = 0 if p in ('templo', 'japon') else -9999
    VIGA.location.z = 1.2 + 3.0 * sm(0.3, 4.5, t) if p == 'templo' else -9999
    for o in ANDAMIO: o.location.z = 0.9 if p == 'templo' else -9999
    GRUA.location.z = 0 if p == 'hoy' else -9999
    for o in ATAUDES: o.location.z = 0 if p == 'ataudes' else -9999
    for o in FAM: o.location.z = 0 if p == 'familia' else -9999
if PLANO in ('gancho', 'final'): delante(PLANOS[PLANO], 'shrub_01', dist=2.4, lado=-0.5)
if PLANO == 'japon': delante(PLANOS[PLANO], 'fir_sapling', dist=2.6, lado=0.45)
renderizar(PLANOS, actualiza)
