# Vídeo 45 «El reactor nuclear secreto de Kodak» — Blender cine, cámara documental.
# Exterior: Kodak Park (Rochester) de noche y niebla, nave de ladrillo «BUILDING 82», valla y focos. Interior (x=300): búnker de
# hormigón con el multiplicador de neutrones (cilindro con camisa de polietileno y núcleo), carteles de radiación y puerta blindada.
# Laboratorio (x=340): mesas con microscopios y química. Periódico (x=380) sobre una mesa.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *

random.seed(45); rnd = random.Random(45)
INT = PLANO in ('uranio', 'bunker', 'desmontaje', 'puerta')
LAB = PLANO in ('laboratorio', 'periodico')
if INT or LAB: hdri('industrial_workshop_foundry', 0.15); niebla(0.03, '#2a2c30', ancho=40)
elif PLANO == 'fabrica': hdri('pylons', 0.7, rot=1.2, sol=(18, 200, 2.6, (1.0, 0.85, 0.7))); niebla(0.006, '#9aa0a8')
else: hdri('rogland_clear_night', 3.5, rot=0.5); niebla(0.008, '#2a3448')

M_SUELO = pbr('asphalt_02', 4, respaldo='#3a3a3a'); M_LAD = pbr('brick_wall_02', 2, respaldo='#7a3a2a'); M_VID = mat('vid', '#12161c', 0.1)
M_MARCO = mat('marco', '#4a4c50', 0.5, 0.6); M_LUZV = mat_luz('vent_luz', '#ffd9a0', 2.5); M_HORM = pbr('concrete_wall_008', 2, respaldo='#7a7a78')
M_SUELO_I = pbr('concrete_floor_worn_001', 2, respaldo='#5a5a58'); M_AMAR = mat('amarillo', '#e8b400', 0.5); M_NEGRO = mat('negro', '#111111', 0.6)
M_ACERO = mat('acero', '#a8acb0', 0.3, 1.0); M_POLI = mat('polietileno', '#8a867c', 0.55); M_BLANCO = mat('blanco', '#f0f0f0', 0.5)
M_ROJO = mat('rojo', '#a8141c', 0.5); M_PAPEL = mat_ruido('papel', '#e4dccb', '#efe8d8', 4, 0.9, 0.02); M_TINTA = mat('tinta', '#151515', 0.7)
M_AZUL_L = mat_luz('nucleo', '#5a9cff', 1.5)

# ---------- exterior: Kodak Park ----------
suelo(terreno('suelo', 800, 60, lambda x, y: 0, M_SUELO))
B82 = edificio('b82', (0, 20, 0), 42, 22, 4, M_LAD, M_VID, M_MARCO, alto_planta=3.6, m_luz=M_LUZV, p_luz=0.25, rnd=rnd)
cartel('rot82', (0, 8.85, 6.2), 7.5, 1.4, M_NEGRO, [('BUILDING 82', 0.75, -0.7)], M_BLANCO)
for k, (x, y, an, pl) in enumerate(((-55, 30, 30, 5), (52, 26, 26, 3), (-30, 70, 40, 6), (40, 75, 30, 4))):
    edificio(f'nave{k}', (x, y, 0), an, 20, pl, M_LAD, M_VID, M_MARCO, alto_planta=3.6, m_luz=M_LUZV, p_luz=0.15, rnd=rnd)
for k in range(9): modelo('modular_chainlink_fence', (-24 + k * 6, -6, 0), (0, 0, 0), 1.0)
for x in (-18, 18): modelo('flood_lights', (x, 6, 0), (0, 0, math.pi), 1.0)
for x in (-25, 0, 25): modelo('street_lamp_01', (x, -10, 0), (0, 0, 0), 1.0)
for x in (-12, 12):
    bpy.ops.object.light_add(type='SPOT', location=(x, 2, 9)); l = bpy.context.object; l.data.energy = 60000; l.data.spot_size = 1.4
    l.data.color = (1, 0.82, 0.6); l.rotation_euler = (math.radians(35), 0, 0)
modelo('covered_car', (-8, -2, 0), (0, 0, 0.3), 1.0); modelo('utility_box_01', (14, 8, 0), (0, 0, math.pi), 1.0)
OBREROS = [persona((rnd.uniform(-20, 20), rnd.uniform(-4, 6), 0), rnd.uniform(0, 6.3), '#2e3440', 'gorra', 1) for _ in range(10)]

# ---------- búnker (x = 300) ----------
IX = 300
sala(IX, 9, 9, 3.6, M_SUELO_I, M_HORM, luz=(260, (0.85, 0.92, 1.0)))
CFX = vacio('cfx', (IX, 0.5, 0))
cilindro('base', (0, 0, 0), 1.1, 0.25, M_ACERO, 48, CFX)
cilindro('camisa', (0, 0, 0.25), 0.95, 1.6, M_POLI, 48, CFX)
cilindro('tapa', (0, 0, 1.85), 1.0, 0.12, M_ACERO, 48, CFX)
for a in range(8):
    an = a * math.pi / 4; cilindro('perno', (0.88 * math.cos(an), 0.88 * math.sin(an), 1.97), 0.04, 0.06, M_ACERO, 12, CFX)
NUCLEO = vacio('nucleo', (IX, 0.5, 0))
for k in range(6): cilindro('barra', (0.16 * math.cos(k), 0.16 * math.sin(k), 0.6), 0.05, 1.0, M_ACERO, 12, NUCLEO)
cilindro('brillo', (0, 0, 0.7), 0.12, 0.8, M_AZUL_L, 24, NUCLEO)
bpy.ops.object.light_add(type='POINT', location=(IX, 0.5, 1.2)); LUZ_N = bpy.context.object; LUZ_N.data.energy = 60; LUZ_N.data.color = (0.4, 0.65, 1.0)
for x, y, rz in ((IX - 3.0, 4.38, 0), (IX + 3.0, 4.38, 0), (IX + 4.38, 1.0, math.pi / 2)):
    E = cartel('aviso', (x, y, 2.4), 1.2, 0.9, M_AMAR, [('\u2622', 0.5, -0.38), ('CAUTION', 0.14, -0.72)], M_NEGRO, rz=math.pi + rz)
PUERTA = vacio('puerta', (IX, -4.45, 0))
caja('hoja', (0, 0, 0), (1.6, 0.35, 2.3), M_ACERO, padre=PUERTA); caja('marco_p', (0, 0.05, 0), (2.0, 0.3, 2.6), M_HORM, padre=PUERTA)
cilindro('volante', (0, -0.22, 1.2), 0.32, 0.05, M_ROJO, 32, PUERTA)
bpy.ops.object.light_add(type='SPOT', location=(IX + 1.2, -2.6, 3.3)); l = bpy.context.object; l.data.energy = 400; l.data.spot_size = 0.9; l.data.color = (1, 0.8, 0.55); l.rotation_euler = (-0.7, 0.35, 0)
cartel('aviso_p', (IX + 1.6, -4.3, 2.0), 1.0, 0.75, M_AMAR, [('\u2622', 0.42, -0.32), ('RADIATION AREA', 0.09, -0.62)], M_NEGRO)
modelo('steel_frame_shelves_01', (IX - 3.6, -2.5, 0), (0, 0, math.pi / 2), 1.0); modelo('retro_multimeter', (IX - 3.4, -2.5, 1.0), (0, 0, 1.2), 1.0, asentar=False)
modelo('caged_hanging_light', (IX - 2, 0, 3.4), (0, 0, 0), 1.0, asentar=False)
CAJAS = [modelo('cardboard_box_01', (IX + 2.2 + (k % 2) * 0.6, -2.4 + (k // 2) * 0.5, 0), (0, 0, rnd.uniform(-0.2, 0.2)), 1.0) for k in range(4)]
CARRO = modelo('hand_truck', (IX + 1.5, -1.6, 0), (0, 0, 0.6), 1.0)
TEC = [persona((IX + 1.6, -0.8, 0), 2.6, '#e0e2e4', None, 2), persona((IX - 1.7, -1.2, 0), -2.4, '#e0e2e4', None, 0)]

# ---------- laboratorio (x = 340) y periódico ----------
LX = 340
sala(LX, 12, 9, 3.4, M_SUELO_I, pbr('beige_wall_001', 2, respaldo='#b8b0a0'), luz=(420, (1.0, 0.95, 0.85)))
MESAS = [modelo('metal_office_desk', (LX - 3 + k * 3, 1.5, 0), (0, 0, 0), 1.0) for k in range(3)]
TZ = tope(MESAS[0])
for x, i in ((LX - 3.2, 'industrial_microscope'), (LX - 0.2, 'chemistry_set'), (LX + 2.6, 'vintage_microscope'), (LX + 3.3, 'bunsen_burner')):
    modelo(i, (x, 1.5, TZ), (0, 0, rnd.uniform(-0.4, 0.4)), 1.0, asentar=False)
modelo('desk_lamp_arm_01', (LX - 2.4, 1.8, TZ), (0, 0, 2.5), 1.0, asentar=False)
MD = modelo('metal_office_desk', (LX + 4, -2.5, 0), (0, 0, math.pi / 2), 1.0); TZ2 = tope(MD)
DIARIO = vacio('diario', (LX + 4, -2.5, TZ2 + 0.002)); DIARIO['asentar'] = 0
caja('hoja_d', (0, 0, 0), (0.42, 0.58, 0.004), M_PAPEL, padre=DIARIO)
texto('KODAK HAD A', (0, 0.2, 0.006), 0.05, M_TINTA, padre=DIARIO, extr=0.0005, rx=0, rz=0)
texto('NUCLEAR REACTOR', (0, 0.13, 0.006), 0.05, M_TINTA, padre=DIARIO, extr=0.0005, rx=0, rz=0)
for k in range(9): caja('linea', (-0.08 + (k % 2) * 0.17, 0.03 - (k // 2) * 0.05, 0.005), (0.15, 0.012, 0.001), M_TINTA, padre=DIARIO)
for h in DIARIO.children_recursive: h['asentar'] = 0
modelo('vintage_stapler', (LX + 3.7, -2.1, TZ2), (0, 0, 0.7), 1.0, asentar=False); modelo('office_notepads', (LX + 4.25, -2.0, TZ2), (0, 0, 0.3), 1.0, asentar=False)
TEC_L = [persona((LX - 1.0, 0.6, 0), 0.1, '#e8e8e8', None, 2)]

PLANOS = {
    'gancho':     dict(dur=4.0, cam=lambda k, t: (V(4, -16, 1.6).lerp(V(2.5, -11, 1.8), k), V(0, 9, 6), 28), sol_rel=None, f=2.4),
    'rochester':  dict(dur=4.0, cam=lambda k, t: (V(-22, -20, 1.7).lerp(V(-18, -18, 1.7), k), V(0, 9, 5), 26), sol_rel=None, f=2.8),
    'uranio':     dict(dur=5.0, cam=lambda k, t: (V(IX + 3.2, -2.6, 2.4).lerp(V(IX + 2.5, -2.0, 2.3), k), V(IX, 0.5, 1.2), 32), sol_rel=None, f=2.0, mano=0.01),
    'bunker':     dict(dur=4.0, cam=lambda k, t: (V(IX - 2.8, -3.6, 1.6).lerp(V(IX - 1.8, -3.0, 1.6), k), V(IX, 0.5, 1.1), 24), sol_rel=None, f=2.8, mano=0.01),
    'laboratorio': dict(dur=5.0, cam=lambda k, t: (V(LX - 2.2, 0.1, TZ + 0.55), V(LX - 0.2, 1.5, TZ + 0.15), 32), sol_rel=None, f=2.4, fija=1),
    'fabrica':    dict(dur=4.0, cam=lambda k, t: (V(10, -14, 1.6).lerp(V(8, -12, 1.6), k), V(-2, 9, 4), 26), sol_rel=60, f=2.8, fija=1),
    'desmontaje': dict(dur=3.0, cam=lambda k, t: (V(IX + 3.4, -3.4, 1.5), V(IX + 1.2, -0.4, 0.9), 26), sol_rel=None, f=2.4, fija=1),
    'periodico':  dict(dur=4.0, cam=lambda k, t: (V(LX + 3.55, -3.05, TZ2 + 0.5), V(LX + 4, -2.45, TZ2), 38), sol_rel=None, f=1.8, fija=1),
    'puerta':     dict(dur=4.0, cam=lambda k, t: (V(IX - 0.6, -1.8, 1.5), V(IX + 0.3, -4.4, 1.5), 30), sol_rel=None, f=2.4, fija=1),
    'final':      dict(dur=4.0, cam=lambda k, t: (V(-3, -20, 1.5), V(0, 9, 7), 30), sol_rel=None, f=2.8, fija=1),
}
def actualiza(t, k, PL):
    p = PLANO
    for o in CAJAS + [CARRO]: o.location.z = 0 if p == 'desmontaje' else -9999
    NUCLEO.location.z = 0.6 * sm(0.0, 3.0, t) + 0.25 if p == 'desmontaje' else 0.25
    LUZ_N.data.energy = 0 if p == 'desmontaje' else (8 + 4 * math.sin(t * 3) if p == 'uranio' else 6)
    for o in TEC: o.location.z = 0 if p in ('desmontaje', 'bunker') else -9999
    for o in OBREROS: o.location.z = 0 if p == 'fabrica' else -9999
    if p == 'uranio':   # la tapa no está: se ve el núcleo
        for h in CFX.children:
            if h.name.startswith(('tapa', 'perno')): h.hide_render = True
if PLANO in ('gancho', 'rochester', 'final'): delante(PLANOS[PLANO], 'modular_chainlink_fence', dist=2.0, lado=0.0)
if PLANO == 'fabrica': delante(PLANOS[PLANO], 'utility_box_01', dist=2.2, lado=0.5)
renderizar(PLANOS, actualiza)
