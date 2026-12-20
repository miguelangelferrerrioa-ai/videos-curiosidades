# Vídeo 51 «El diferencial» v3 (2026-12-20): planos de producto con piezas realistas.
# Eje trasero completo apoyado en sus ruedas: carcasa cortada (sección pintada), corona y piñón cónicos, satélites y
# planetarios cónicos dentro de su caja, palieres y ruedas con dibujo. Estudio oscuro con ciclorama (gancho, engranajes,
# hielo, bloqueo, final) o taller real (eje). «curva» y «relojero» son animaciones 2D de Remotion (aquí, un fondo barato).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *
from piezas import *

random.seed(51); rnd = random.Random(51)
TALLER = PLANO == 'eje'; HIELO = PLANO == 'hielo'
if TALLER: hdri('skylit_garage', 0.9, rot=1.2)
else: hdri('monochrome_studio_02', 0.35, rot=0.4, fondo='#07090c')

# ---------- materiales ----------
M_ACERO = metal('acero', '#b9bdc2', 0.22, coat=0.6, sucio='#3a3226')
M_ACERO_O = metal('acero_osc', '#6c7076', 0.32, sucio='#2a2620')
M_CORONA = metal('corona', '#c79a4c', 0.24, coat=0.5, sucio='#4a3416')       # acero tratado con tono dorado
M_SAT = metal('satelite', '#9fb7cc', 0.22, coat=0.5, sucio='#2a3038')
M_TORN = metal('tornillo', '#4a4c50', 0.35)
M_CARC = pintura('carcasa', '#16181b', 0.5); M_CORTE = pintura('corte', '#d9480f', 0.35)
M_GOMA = mat('goma', '#060606', 0.7); M_LLANTA = metal('llanta', '#8d9197', 0.3)
M_ESTUDIO = mat('estudio', '#0c0e11', 0.38)

# ---------- entorno ----------
if TALLER:
    suelo(caja('suelo_t', (0, 0, -0.05), (30, 30, 0.05), pbr('garage_floor', 2.5, respaldo='#5a5a58')))
    caja('pared_t', (0, 3.2, 0), (14, 0.2, 4), pbr('concrete_wall_006', 3, respaldo='#6a6a68'))
    modelo('metal_tool_chest', (-1.7, 2.6, 0), (0, 0, 0.1), 1.0); modelo('tool_cart', (1.5, 1.3, 0), (0, 0, -0.5), 1.0)
    modelo('steel_frame_shelves_01', (0.4, 2.8, 0), (0, 0, 0), 1.0); modelo('old_tyre', (2.3, 2.4, 0), (0, 0, 0.3), 1.0)
    modelo('oil_tin', (0.35, -0.55, 0), (0, 0, 0.6), 1.0); modelo('combination_wrench', (-0.25, -0.7, 0.003), (0, 0, 1.1), 1.0, asentar=False)
    modelo('ratchet_wrench', (-0.05, -0.85, 0.003), (0, 0, -0.4), 1.0, asentar=False); modelo('small_oil_can_01', (1.15, 0.55, 0), (0, 0, 2.0), 1.0)
    modelo('hanging_industrial_lamp', (0, 0.2, 2.6), (0, 0, 0), 1.0, asentar=False)
    bpy.ops.object.light_add(type='SPOT', location=(0, 0.2, 2.35)); l = bpy.context.object; l.data.energy = 220; l.data.spot_size = 1.2; l.data.color = (1, 0.88, 0.7)
else:
    suelo(caja('base_e', (0, 0, -0.05), (16, 16, 0.05), M_ESTUDIO)); ciclorama('cicl', (0, 1.2, 0), 16, 8, 6, M_ESTUDIO, 2.0)
    for (x, y, z, e, col, rx, rz, tam) in ((-1.6, -1.4, 2.2, 260, (1, 0.95, 0.9), 0.75, -0.85, 1.8),   # caja de luz principal
                                           (1.9, 0.9, 0.9, 140, (1.0, 0.62, 0.25), 1.35, 2.2, 0.8),    # contorno ámbar
                                           (-1.9, 1.0, 0.8, 110, (0.35, 0.65, 1.0), 1.35, -2.3, 0.8),  # contorno cian
                                           (0.3, -1.6, 1.2, 90, (1, 1, 1), 1.0, 0.2, 1.0)):                # relleno cenital
        bpy.ops.object.light_add(type='AREA', location=(x, y, z)); l = bpy.context.object; l.data.energy = e; l.data.color = col; l.data.size = tam; l.rotation_euler = (rx, 0, rz)
if HIELO:
    M_HIELO = mat_ruido('hielo', '#24394a', '#9cc0d6', 6, 0.06, 0.25, c3='#4d6f86')
    caja('hielo', (-0.75, 0, 0.0), (0.7, 1.6, 0.025), M_HIELO)
    pass
sc.render.use_motion_blur = True

# ---------- eje trasero ----------
Z0 = 0.33                                    # el eje a la altura del radio de rueda: las ruedas tocan el suelo
DIF = vacio('dif', (0, 0, Z0)); DIF['asentar'] = 0
CARR = vacio('caja_sat', (0, 0, 0)); CARR.parent = DIF; CARR['asentar'] = 0
CORONA = engranaje('corona', (0.08, 0, 0), 0.11, 41, 0.02, M_CORONA, cono=0.22, padre=CARR, tornillos=10, m_torn=M_TORN)
PINON = engranaje('pinon', (0.115, -0.135, 0), 0.036, 11, 0.026, M_ACERO, cono=0.34, padre=DIF)
eje_p = cilindro('cardan', (0, 0, -0.42), 0.022, 0.42, M_ACERO_O, 32, PINON); eje_p['asentar'] = 0
brida = cilindro('brida', (0, 0, -0.30), 0.04, 0.012, M_ACERO_O, 48, PINON); brida['asentar'] = 0
PLAN = [engranaje('plan_d', (0.066, 0, 0), 0.04, 16, 0.02, M_ACERO, cono=0.3, padre=DIF), engranaje('plan_i', (-0.066, 0, 0), 0.04, 16, 0.02, M_ACERO, cono=0.3, padre=DIF)]
SAT = [engranaje('sat_a', (0, 0, 0.06), 0.03, 10, 0.018, M_SAT, cono=0.3, padre=CARR), engranaje('sat_b', (0, 0, -0.06), 0.03, 10, 0.018, M_SAT, cono=0.3, padre=CARR)]
cruz = cilindro('cruceta', (0, 0, -0.072), 0.008, 0.144, M_ACERO_O, 24, CARR); cruz['asentar'] = 0
for x in (-0.09, 0.1):   # placas de la caja de satélites (giran con la corona)
    p = cilindro('placa', (0, 0, 0), 0.06, 0.008, M_ACERO_O, 48, CARR); p.rotation_euler = (0, math.pi / 2, 0); p.location = (x, 0, 0); p['asentar'] = 0
for k in range(4):
    a = k * math.pi / 2 + math.pi / 4
    b = cilindro('barra', (0, 0, 0), 0.007, 0.19, M_ACERO_O, 12, CARR); b.rotation_euler = (0, math.pi / 2, 0); b.location = (-0.09, 0.052 * math.cos(a), 0.052 * math.sin(a)); b['asentar'] = 0
CARCASA = carcasa_corte('carcasa', (0, 0, 0), 0.155, 0.34, M_CARC, M_CORTE, 0.012, DIF)
cuello = cilindro('cuello', (0, 0, 0), 0.05, 0.06, M_CARC, 40, DIF); cuello.rotation_euler = (math.pi / 2, 0, 0); cuello.location = (0.115, -0.15, 0); cuello['asentar'] = 0
TUBOS = []
for sg in (1, -1):
    t = cilindro('tubo', (0, 0, 0), 0.038, 0.48, M_CARC, 40, DIF); t.rotation_euler = (0, math.pi / 2 * sg, 0); t.location = (0.17 * sg, 0, 0); t['asentar'] = 0; TUBOS.append(t)
    f = cilindro('plato', (0, 0, 0), 0.07, 0.012, M_ACERO_O, 24, DIF); f.rotation_euler = (0, math.pi / 2, 0); f.location = (0.64 * sg, 0, 0); f['asentar'] = 0
RUE = [neumatico('rueda_d', (0.75, 0, 0), 0.33, 0.2, M_GOMA, M_LLANTA, DIF), neumatico('rueda_i', (-0.75, 0, 0), 0.33, 0.2, M_GOMA, M_LLANTA, DIF)]
COLLAR = cilindro('collar', (0, 0, 0), 0.03, 0.02, metal('collar', '#d8b25a', 0.25, coat=0.6), 32, DIF); COLLAR['asentar'] = 0
for h in DIF.children_recursive: h['asentar'] = 0

# orientación base de cada pieza (eje local Z) y giro propio con rotation_mode ZYX (primero el giro, luego la orientación)
BASE_R = {CORONA: (0, -math.pi / 2), PINON: (-math.pi / 2, 0), PLAN[0]: (0, -math.pi / 2), PLAN[1]: (0, math.pi / 2),
          SAT[0]: (math.pi, 0), SAT[1]: (0, 0), RUE[0]: (0, math.pi / 2), RUE[1]: (0, math.pi / 2), COLLAR: (0, math.pi / 2)}
BASE_L = {o: o.location.copy() for o in list(BASE_R) + [CARCASA, cuello] + TUBOS}
for o in BASE_R: o.rotation_mode = 'ZYX'
def gira(o, a): bx, by = BASE_R[o]; o.rotation_euler = (bx, by, a)
SEP = {CORONA: V(0.13, 0, 0), PINON: V(0, -0.16, 0), PLAN[0]: V(0.09, 0, 0), PLAN[1]: V(-0.09, 0, 0), SAT[0]: V(0, 0, 0.1), SAT[1]: V(0, 0, -0.1),
       RUE[0]: V(0.25, 0, 0), RUE[1]: V(-0.25, 0, 0)}
ETAPAS = [(CORONA, 0.6, 1.4), (SAT[0], 1.4, 2.2), (SAT[1], 1.4, 2.2), (PLAN[0], 2.2, 3.0), (PLAN[1], 2.2, 3.0), (PINON, 3.0, 3.7)]
def mecanismo(c, s, e=0.0, collar=0.0, t=None):
    """c = giro de la caja (lo que entrega el motor), s = diferencia entre ruedas, e = despiece 0–1, collar = bloqueo 0–1."""
    CARR.rotation_mode = 'XYZ'; CARR.rotation_euler = (c, 0, 0)
    gira(CORONA, 0); gira(PINON, -c * 41 / 11)
    gira(SAT[0], s * 16 / 10); gira(SAT[1], -s * 16 / 10)
    gira(PLAN[0], -(c + s)); gira(PLAN[1], c - s)
    gira(RUE[0], c + s); gira(RUE[1], c - s); gira(COLLAR, c + s)
    if e is None:   # despiece pieza a pieza (cada una sale por su eje) y montaje final todas a la vez
        vuelta = 1 - sm(5.0, 6.4, t)
        for o, d in SEP.items():
            et = next(((a, b) for (x, a, b) in ETAPAS if x is o), None)
            o.location = BASE_L[o] + d * ((sm(et[0], et[1], t) if et else 0) * vuelta)
        e = 1.0   # en este plano la carcasa no está (se ve todo el mecanismo)
    else:
        for o, d in SEP.items(): o.location = BASE_L[o] + d * e
    COLLAR.location = V(0.15 - 0.04 * collar, 0, 0)
    for o in (CARCASA, cuello, *TUBOS): o.hide_render = e > 0.02   # despiece: fuera la carcasa

def orbita(a0, a1, r, z, lens, tz=Z0, tx=0.0):
    return lambda k, t: (V(tx + r * math.sin(a0 + (a1 - a0) * k), -r * math.cos(a0 + (a1 - a0) * k), z), V(tx, 0, tz), lens)
PLANOS = {
    'gancho':     dict(dur=4.0, cam=lambda k, t: (V(0.05, -0.55, 0.75).lerp(V(0.03, -0.44, 0.67), sm(0, 1, k)), V(0.03, 0, Z0), 50), sol_rel=None, f=2.2),
    'curva':      dict(dur=4.0, cam=lambda k, t: (V(0, -3, 1), V(0, 0, 0.5), 50), sol_rel=None, f=0, fija=1),
    'eje':        dict(dur=5.0, cam=lambda k, t: (V(-1.3 + 0.5 * k, -1.6, 0.75), V(0.1, 0, 0.3), 30), sol_rel=None, f=3.2),
    'engranajes': dict(dur=6.0, cam=orbita(-0.45, 0.25, 1.15, 0.62, 42, tx=0.04), sol_rel=None, f=3.5),
    'relojero':   dict(dur=4.0, cam=lambda k, t: (V(0, -3, 1), V(0, 0, 0.5), 50), sol_rel=None, f=0, fija=1),
    'hielo':      dict(dur=6.0, cam=lambda k, t: (V(-1.75, -1.55, 0.75).lerp(V(-1.6, -1.4, 0.7), k), V(-0.55, 0, 0.22), 32), sol_rel=None, f=3.0),
    'bloqueo':    dict(dur=5.0, cam=lambda k, t: (V(0.22, -0.46, 0.7).lerp(V(0.19, -0.4, 0.64), k), V(0.11, 0, Z0), 60), sol_rel=None, f=2.4),
    'final':      dict(dur=4.0, cam=lambda k, t: (V(1.8, -1.55, 0.5).lerp(V(1.65, -1.4, 0.5), k), V(0.1, 0, 0.33), 30), sol_rel=None, f=3.5),
}
def actualiza(t, k, PL):
    p = PLANO
    if p == 'gancho': mecanismo(t * 0.6, 0.25 * math.sin(t * 0.9))
    elif p == 'eje': mecanismo(t * 0.5, 0)
    elif p == 'engranajes': mecanismo(t * 0.45, 0.2 * math.sin(t * 0.8), e=None, t=t)
    elif p == 'hielo': mecanismo(t * 1.3, -t * 1.3)          # la rueda del hielo gira el doble y la otra se queda quieta
    elif p == 'bloqueo':
        b = sm(0.8, 1.8, t); mecanismo(t * 0.8, (1 - b) * t * 0.8 * 0.6, collar=b)
    elif p == 'final': mecanismo(t * 0.4, 0.15 * math.sin(t))
    else: mecanismo(0, 0)
for o in [DIF] + list(DIF.children_recursive): o.color = (0, 0, 0, 1)   # sin resalte por defecto
def resalta(E, h):
    for o in E.children_recursive:
        if o.type == 'MESH': o.color = (0.9 * h, 0.5 * h, 0.08 * h, 1)
_act = actualiza
def actualiza(t, k, PL):
    _act(t, k, PL)
    if PLANO == 'engranajes':   # la pieza que sale se enciende en ámbar mientras su etiqueta está en pantalla
        for (o, a, b) in ETAPAS: resalta(o, sm(a, a + 0.25, t) * (1 - sm(b + 0.4, b + 0.8, t)) * 0.08)
def centro(E):
    P = [o.matrix_world @ Vector(c) for o in E.children_recursive if o.type == 'MESH' for c in o.bound_box]
    return sum(P, Vector()) / len(P) if P else E.matrix_world.translation
# etiquetas que siguen a cada pieza: posición en pantalla (0–1) por fotograma -> etiquetas.json (Remotion dibuja las líneas)
from bpy_extras.object_utils import world_to_camera_view
ETQ = {'CORONA': CORONA, 'PIÑÓN': PINON, 'SATÉLITES': SAT[0], 'PLANETARIOS': PLAN[1], 'RUEDA': RUE[1], 'BLOQUEO': COLLAR}
REG = {}
def _etq(scene, *a):
    r = {}
    for n, o in ETQ.items():
        c = world_to_camera_view(scene, scene.camera, centro(o) if o.children else o.matrix_world.translation); r[n] = [round(c.x, 4), round(1 - c.y, 4)]
    REG[scene.frame_current] = r
bpy.app.handlers.frame_change_post.append(_etq)
renderizar(PLANOS, actualiza)
import json
if REG: json.dump(REG, open(os.path.join(SALIDA, 'etiquetas.json'), 'w'))
