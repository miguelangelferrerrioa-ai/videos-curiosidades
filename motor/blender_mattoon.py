# Vídeo 47 «Mattoon: el pueblo donde Burger King no puede abrir» — Blender cine, cámara documental.
# Calle de un pueblo del Medio Oeste: el pequeño restaurante familiar con su rótulo, casas, depósito de agua con «MATTOON».
# Juzgado (x=300), despacho con papeles y fajos de billetes (x=340), maqueta-mapa con el radio de 32 km (x=600).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *

random.seed(47); rnd = random.Random(47)
INT = PLANO in ('juicio', 'registro', 'oferta')
NOCHE = PLANO in ('gancho', 'final')
if INT: hdri('old_hall', 0.4, rot=1.0); niebla(0.02, '#3a3026', ancho=40)
elif PLANO == 'mapa': hdri('aircraft_workshop_01', 0.6); niebla(0.004, '#30343a')
elif NOCHE: hdri('kloppenheim_04', 1.2, rot=2.0, sol=(6, 250, 1.2, (1.0, 0.62, 0.38))); niebla(0.006, '#5a4a48')
else: hdri('autumn_hill_view', 1.0, rot=1.2, sol=(30, 140, 3.4, (1.0, 0.92, 0.8))); niebla(0.004, '#c8c4b8')

M_HIERBA = pbr('sparse_grass', 4, respaldo='#7a8050'); M_ASF = pbr('asphalt_02', 4, respaldo='#3a3a3a'); M_ACERA = pbr('concrete', 2, respaldo='#9a9890')
M_LAD = pbr('brick_4', 2, respaldo='#8a4a3a'); M_TABLA = pbr('black_painted_planks', 1.5, tinte='#d8d4c8', respaldo='#c8c4b8')
M_VID = mat('vid', '#14181e', 0.08); M_MARCO = mat('marco', '#e8e4dc', 0.6); M_LUZV = mat_luz('vent', '#ffd49a', 2.6)
M_ROJO = mat('rojo', '#b8141a', 0.5); M_BLANCO = mat('blanco', '#f4f2ee', 0.5); M_LUZ_R = mat_luz('neon', '#ffeedd', 5.0)
M_METAL = mat('metal', '#9a9ca0', 0.35, 0.9); M_MADERA = pbr('fine_grained_wood', 1.5, tinte='#7a4a2a', respaldo='#5a3a22')
M_PAPEL = mat_ruido('papel', '#e8e0cc', '#f2ecdc', 4, 0.9, 0.02); M_TINTA = mat('tinta', '#1a1a1a', 0.7); M_BILLETE = mat_ruido('billete', '#5a7a52', '#7a9a6a', 30, 0.8, 0.05)
M_MAPA = mat_ruido('mapa', '#7a8a5a', '#9aa070', 0.08, 0.95, 0.1); M_CARRET = mat('carret', '#d8d0b8', 0.8); M_ANILLO = mat_luz('anillo', '#ff3030', 6.0)

# ---------- calle del pueblo ----------
suelo(terreno('suelo', 900, 60, lambda x, y: 0, M_HIERBA))
caja('calle', (0, 0, 0.01), (14, 400, 0.08), M_ASF); caja('acera', (-9, 0, 0.01), (4, 400, 0.18), M_ACERA); caja('acera2', (9, 0, 0.01), (4, 400, 0.18), M_ACERA)
REST = vacio('rest', (-17, 6, 0)); REST['asentar'] = 1
caja('cuerpo_r', (0, 0, 0), (12, 9, 3.6), M_LAD, padre=REST); caja('techo_r', (0, 0, 3.6), (12.8, 9.8, 0.35), M_BLANCO, padre=REST)
for x in (-3.5, 0, 3.5): caja('escap', (x + 6.05, 0, 1.0), (0.1, 2.6, 1.8), M_LUZV, rz=0, padre=REST)
caja('puerta_r', (6.05, 3.2, 0), (0.12, 1.1, 2.2), M_VID, padre=REST)
POSTE = vacio('poste_r', (-9.5, 12, 0)); POSTE['asentar'] = 1
cilindro('mastil', (0, 0, 0), 0.15, 6.5, M_METAL, 12, POSTE)
caja('rotulo', (0, 0, 6.5), (0.4, 4.6, 1.6), M_ROJO, padre=POSTE)
for s in (1, -1): texto('BURGER KING', (0.21 * s, 0, 7.3), 0.55, M_LUZ_R, rz=math.pi / 2 * s, padre=POSTE, extr=0.02)
for h in POSTE.children_recursive: h['asentar'] = 0
bpy.ops.object.light_add(type='POINT', location=(-8.8, 12, 7.3)); LR = bpy.context.object; LR.data.energy = 500; LR.data.color = (1, 0.5, 0.4)
for k, (x, y) in enumerate(((-18, 30), (-18, 52), (18, 10), (18, 34), (18, 58), (-18, -20), (18, -24))):
    E = edificio(f'casa{k}', (x, y, 0), 10, 9, rnd.choice((1, 2)), rnd.choice((M_TABLA, M_LAD)), M_VID, M_MARCO, alto_planta=3.0, m_luz=M_LUZV, p_luz=0.3 if NOCHE else 0.0, rnd=rnd)
    tejado_dos_aguas('tej', (x, y, 3.0 * (2 if k % 2 else 1) + 0.6), 11, 10, 2.4, pbr('green_metal_rust', 3, tinte='#5a4a42', respaldo='#4a3a34'))
TORRE = vacio('deposito', (30, 80, 0)); TORRE['asentar'] = 1
for a in range(4): cilindro('pata', (3 * math.cos(a * math.pi / 2), 3 * math.sin(a * math.pi / 2), 0), 0.25, 20, M_METAL, 8, TORRE)
cilindro('tanque', (0, 0, 20), 5, 6, M_BLANCO, 48, TORRE); esfera('cupula', (30, 80, 26), 5, M_BLANCO, s=(1, 1, 0.35))
texto('MATTOON', (0, -5.05, 23), 1.5, M_ROJO, padre=TORRE, extr=0.05)
for k in range(6): modelo('street_lamp_02', (rnd.choice((-8, 8)), -30 + k * 18, 0), (0, 0, 0), 1.0)
modelo('fire_hydrant', (-7.6, 2, 0.18), (0, 0, 0), 1.0); modelo('covered_car', (-5, 20, 0), (0, 0, 0.0), 1.0); modelo('covered_car', (4, -6, 0), (0, 0, math.pi), 1.0)
bosque(('tree_small_02', 'jacaranda_tree'), ((-80, 80), (-60, 120)), 26, lambda x, y: 0, rnd, (0.8, 1.2), evita=lambda x, y: abs(x) < 26)
GENTE = [persona((rnd.choice((-9, 9)) + rnd.uniform(-1, 1), rnd.uniform(-10, 40), 0.18), rnd.uniform(0, 6.3), rnd.choice(('#3a4a5a', '#5a3a2a', '#2a2a2a')), None, 1) for _ in range(8)]

# ---------- juzgado (x = 300) ----------
JX = 300
sala(JX, 14, 16, 5.0, pbr('wood_floor_worn', 2, respaldo='#5a3a22'), pbr('beige_wall_001', 2, tinte='#d8ccb8', respaldo='#c8bca8'), luz=(4000, (1.0, 0.9, 0.75)))
ESTRADO = vacio('estrado', (JX, 6, 0)); ESTRADO['asentar'] = 1
caja('estr', (0, 0, 0), (6, 2.0, 1.4), M_MADERA, padre=ESTRADO); caja('estr_top', (0, 0, 1.4), (6.3, 2.2, 0.08), M_MADERA, padre=ESTRADO)
JUEZ = persona((JX, 7.4, 0.5), math.pi, '#141414', None, 0)
MAZO = vacio('mazo', (JX + 1.0, 5.4, 1.5)); MAZO['asentar'] = 0
cilindro('mango', (0, 0, 0), 0.025, 0.32, M_MADERA, 12, MAZO); MAZO.rotation_euler = (math.pi / 2, 0, 0.4)
CAB = vacio('cabeza', (JX + 1.0, 5.4, 1.5)); CAB['asentar'] = 0; cilindro('cab', (0, 0, -0.1), 0.07, 0.2, M_MADERA, 16, CAB); CAB.rotation_euler = (0, math.pi / 2, 0.4)
for f in range(4):
    for s in (-1, 1): caja('banco', (JX + s * 3.4, -1.5 - f * 1.6, 0), (4.6, 0.5, 0.9), M_MADERA)
PUB = [persona((JX + s * (2 + k * 1.1), -1.0 - f * 1.6, 0), 0, rnd.choice(('#2a3a4a', '#3a2a2a', '#4a4a3a')), None, 0) for f in range(3) for s in (-1, 1) for k in range(2)]
for x in (-2.2, 2.2): caja('mesa_j', (JX + x, 2.6, 0), (2.6, 1.0, 0.78), M_MADERA)
modelo('vintage_grandfather_clock_01', (JX + 6.4, 7.4, 0), (0, 0, math.pi), 1.0)

# ---------- despacho (x = 340) ----------
DX = 340
sala(DX, 8, 8, 3.2, pbr('old_wood_floor', 2, respaldo='#4a3424'), pbr('decrepit_wallpaper', 2, respaldo='#8a7a5a'), luz=(140, (1.0, 0.85, 0.65)))
MESA = modelo('metal_office_desk', (DX, 0, 0), (0, 0, 0), 1.0)
MESA_Z = tope(MESA)
DOC = vacio('doc', (DX - 0.35, -0.1, MESA_Z + 0.002)); DOC['asentar'] = 0
caja('hoja', (0, 0, 0), (0.3, 0.42, 0.003), M_PAPEL, padre=DOC)
texto('TRADEMARK', (0, 0.15, 0.004), 0.035, M_TINTA, padre=DOC, extr=0.0005, rx=0, rz=0)
texto('BURGER KING', (0, 0.09, 0.004), 0.03, M_TINTA, padre=DOC, extr=0.0005, rx=0, rz=0)
texto('STATE OF ILLINOIS', (0, 0.04, 0.004), 0.018, M_TINTA, padre=DOC, extr=0.0005, rx=0, rz=0)
for k in range(7): caja('lin', (0, -0.02 - k * 0.025, 0.004), (0.22, 0.006, 0.0005), M_TINTA, padre=DOC)
cilindro('sello', (0.08, -0.16, 0.004), 0.035, 0.001, M_ROJO, 24, DOC)
for h in DOC.children_recursive: h['asentar'] = 0
BILLETES = vacio('billetes', (DX + 0.3, 0.05, MESA_Z)); BILLETES['asentar'] = 0
for k in range(10): caja('fajo', ((k % 5) * 0.17 - 0.34, (k // 5) * 0.08, 0), (0.156, 0.066, 0.03), M_BILLETE, rz=rnd.uniform(-0.05, 0.05), padre=BILLETES)
for k in range(4): caja('fajo2', ((k % 2) * 0.17 - 0.1, 0.04, 0.03), (0.156, 0.066, 0.03), M_BILLETE, rz=rnd.uniform(-0.1, 0.1), padre=BILLETES)
for h in BILLETES.children_recursive: h['asentar'] = 0
modelo('vintage_stapler', (DX - 0.7, 0.2, MESA_Z), (0, 0, 0.4), 1.0, asentar=False); modelo('desk_lamp_arm_01', (DX + 0.8, 0.35, MESA_Z), (0, 0, 2.6), 1.0, asentar=False)
modelo('ClassicNightstand_01', (DX - 3, 3, 0), (0, 0, math.pi), 1.0)

# ---------- maqueta-mapa (x = 600) ----------
MX = 600
suelo(caja('mapa', (MX, 0, -0.05), (300, 300, 0.05), M_MAPA))
for k in range(9):
    caja('carr', (MX + rnd.uniform(-120, 120), 0, 0.01), (0.9, 300, 0.02), M_CARRET, rz=rnd.uniform(-0.4, 0.4))
    caja('carr2', (MX, rnd.uniform(-120, 120), 0.01), (300, 0.9, 0.02), M_CARRET, rz=rnd.uniform(-0.3, 0.3))
for k in range(60): caja('casita', (MX + rnd.gauss(0, 4), rnd.gauss(0, 4), 0), (1.2, 1.2, rnd.uniform(0.6, 2.0)), M_BLANCO)
PIN = vacio('pin', (MX, 0, 0)); PIN['asentar'] = 0; cilindro('pin_p', (0, 0, 0), 0.25, 6, M_ROJO, 12, PIN); esfera('pin_b', (MX, 0, 6.4), 1.0, M_ROJO)
ANILLO = vacio('anillo', (MX, 0, 0.2)); ANILLO['asentar'] = 0
for k in range(120):
    a = k * 2 * math.pi / 120; caja('seg', (32 * math.cos(a), 32 * math.sin(a), 0), (1.8, 0.6, 0.3), M_ANILLO, rz=a + math.pi / 2, padre=ANILLO)
TORRE_BK = vacio('otra', (MX + 40, 6, 0)); TORRE_BK['asentar'] = 0; cilindro('otra_p', (0, 0, 0), 0.25, 6, M_METAL, 12, TORRE_BK)

PLANOS = {
    'gancho':   dict(dur=4.0, cam=lambda k, t: (V(-4, 30, 1.6).lerp(V(-5, 26, 1.7), k), V(-9.5, 12, 6.6), 30), sol_rel=150, f=2.4),
    'mattoon':  dict(dur=4.0, cam=lambda k, t: (V(5, -40, 1.7).lerp(V(4, -34, 1.7), k), V(12, 60, 14), 26), sol_rel=60, f=2.8),
    'registro': dict(dur=4.0, cam=lambda k, t: (V(DX - 0.55, -0.55, 1.25), V(DX - 0.35, -0.08, MESA_Z), 40), sol_rel=None, f=1.8, fija=1),
    'llegada':  dict(dur=4.0, cam=lambda k, t: (V(6, -10, 1.5), V(-9.5, 12, 4.5), 26), sol_rel=70, f=2.8, fija=1),
    'juicio':   dict(dur=4.0, cam=lambda k, t: (V(JX - 1.6, -6.5, 1.6).lerp(V(JX - 0.8, -4.0, 1.6), k), V(JX, 6.5, 2.0), 26), sol_rel=None, f=2.4, mano=0.01),
    'mapa':     dict(dur=4.0, cam=lambda k, t: (V(MX - 30, -70, 45).lerp(V(MX - 20, -85, 70), k), V(MX, 0, 0), 30), sol_rel=None, f=0),
    'oferta':   dict(dur=4.0, cam=lambda k, t: (V(DX + 0.9, -0.7, 1.25), V(DX + 0.2, 0.08, MESA_Z), 34), sol_rel=None, f=2.0, fija=1),
    'hoy':      dict(dur=4.0, cam=lambda k, t: (V(3, 26, 1.6), V(-13, 6, 2.5), 28), sol_rel=50, f=2.8, fija=1),
    'final':    dict(dur=4.0, cam=lambda k, t: (V(-6.5, 16, 1.4), V(-9.5, 12, 6.8), 30), sol_rel=None, f=2.4, fija=1),
}
def actualiza(t, k, PL):
    p = PLANO
    for o in GENTE: o.location.z = 0.18 if p in ('mattoon', 'hoy', 'llegada') else -9999
    LR.data.energy = 500 if NOCHE else 0
    ANILLO.scale = (1, 1, 1) if p != 'mapa' else (sm(0.2, 2.5, t) * 0.999 + 0.001,) * 2 + (1,)
    MAZO.location.z = CAB.location.z = 1.5 + 0.25 * abs(math.sin(min(t, 2.6) * 2.4)) if p == 'juicio' else 1.5
if PLANO in ('gancho', 'final', 'hoy'): delante(PLANOS[PLANO], 'fire_hydrant', dist=1.6, lado=0.5)
if PLANO == 'mattoon': delante(PLANOS[PLANO], 'street_lamp_02', dist=3.0, lado=-0.4)
renderizar(PLANOS, actualiza)
