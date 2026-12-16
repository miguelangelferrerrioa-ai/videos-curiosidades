# Serie «Atrapado en el ascensor» (vídeos 42–44): UNA escena para las 5 partes. Cabina de acero de noche, panel de botones,
# trampilla en el techo, hueco con cables, pared de hormigón con el «39», sótano con alguien y una linterna, y bombero.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_ascensor.py -- <salida_dir> [todos | "0"] [escala]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

cam_d.clip_start = 0.01
hdri('moonless_golf', fuerza=0.3, rot=1.2, fondo='#05070c', fondo_fuerza=0.2)
M_ACERO = pbr('metal_plate', 1.2, nombre='acero', tinte='#b8bcc0', bump=0.2); M_ACERO_L = mat('acero_liso', '#9a9ea3', 0.28, 1.0)
M_SUELO = pbr('rubber_tiles', 1.0, nombre='goma', tinte='#3a3a3a')
M_HORM = pbr('concrete_wall_008', 2.0, nombre='hormigon', tinte='#9a958c', bump=0.8)
M_NEGRO = mat('negro', '#0b0b0c', 0.6); M_BOTON = mat('boton', '#c9c9c9', 0.25, 1.0)
M_ARO = mat_luz('aro', '#ffb347', 3.0); M_ALARMA = mat_luz('alarma', '#ff3b2f', 1.5); M_PANEL_L = mat_luz('panel_luz', '#fff3e0', 6.0)
M_CABLE = mat('cable', '#3b3a38', 0.35, 1.0); M_PINTURA = mat('pintura', '#e8e2d0', 0.8)
M_FIG = mat('fig_ropa', '#141416', 0.95); M_PIEL = mat('fig_piel', '#a88a76', 0.7)
M_BOMB = mat('bombero', '#2b2a24', 0.8); M_BOMB_CASCO = mat('casco_bombero', '#c9a227', 0.35)

# ================= CABINA: x -0.7…0.7, y -0.8…0.8, z 0…2.3; puertas en y = -0.8 =================
X0, X1, Y0, Y1, Z1 = -0.7, 0.7, -0.8, 0.8, 2.3
suelo(caja('cab_suelo', (0, 0, -0.03), (1.4, 1.6, 0.03), M_SUELO))
caja('cab_fondo', (0, Y1 + 0.01, 0), (1.42, 0.02, Z1), M_ACERO)
caja('cab_izq', (X0 - 0.01, 0, 0), (0.02, 1.6, Z1), M_ACERO); caja('cab_der', (X1 + 0.01, 0, 0), (0.02, 1.6, Z1), M_ACERO)
for c, s in (((-0.575, Y0, 0), (0.25, 0.03, Z1)), ((0.575, Y0, 0), (0.25, 0.03, Z1)), ((0, Y0, 2.1), (0.9, 0.03, 0.2))):
    caja('cab_frente', c, s, M_ACERO)
HOJA_I = vacio('hoja_i', (-0.225, Y0 - 0.02, 0)); caja('puerta_i', (0, 0, 0), (0.45, 0.025, 2.1), M_ACERO_L, padre=HOJA_I)
HOJA_D = vacio('hoja_d', (0.225, Y0 - 0.02, 0)); caja('puerta_d', (0, 0, 0), (0.45, 0.025, 2.1), M_ACERO_L, padre=HOJA_D)
# techo con trampilla (x -0.3…0.3, y 0…0.5) y dos paneles de luz
for c, s in (((-0.5, 0, Z1), (0.4, 1.6, 0.03)), ((0.5, 0, Z1), (0.4, 1.6, 0.03)), ((0, -0.4, Z1), (0.6, 0.8, 0.03)), ((0, 0.65, Z1), (0.6, 0.3, 0.03))):
    caja('cab_techo', c, s, M_ACERO)
PANELES = [caja('panel_luz', (x, -0.1, Z1 - 0.012), (0.22, 0.9, 0.012), M_PANEL_L) for x in (-0.5, 0.5)]
PANELES_OFF = [caja('panel_off', (x, -0.1, Z1 - 0.012), (0.22, 0.9, 0.012), mat('panel_apagado', '#3a3936', 0.3)) for x in (-0.5, 0.5)]
TRAMP = vacio('trampilla', (0, 0.5, Z1 + 0.03)); caja('tramp_hoja', (0, -0.25, 0), (0.6, 0.5, 0.025), M_ACERO, padre=TRAMP)
caja('pasamanos', (0, Y1 - 0.06, 0.95), (1.2, 0.04, 0.04), M_ACERO_L)
# panel de botones en la pared derecha, junto a la puerta
caja('botonera', (X1 - 0.012, -0.5, 0.85), (0.012, 0.22, 0.7), M_ACERO_L)
for k in range(10):
    z = 0.95 + (k // 2) * 0.1; y = -0.55 + (k % 2) * 0.1
    cilindro(f'boton{k}', (X1 - 0.03, y, z), 0.022, 0.02, M_BOTON).rotation_euler.y = math.pi / 2
    cilindro(f'aro{k}', (X1 - 0.024, y, z), 0.027, 0.008, M_ARO if k == 0 else M_NEGRO).rotation_euler.y = math.pi / 2
ALARMA = cilindro('alarma', (X1 - 0.03, -0.5, 1.47), 0.03, 0.02, M_ALARMA); ALARMA.rotation_euler.y = math.pi / 2
caja('display', (X1 - 0.02, -0.5, 1.37), (0.01, 0.12, 0.06), mat_luz('display', '#ff6a2a', 2.0))
bpy.ops.object.light_add(type='AREA', location=(0, -0.1, Z1 - 0.05)); LUZ_CAB = bpy.context.object; LUZ_CAB.data.size = 1.0; LUZ_CAB.data.energy = 60; LUZ_CAB.data.color = (1, 0.93, 0.82)
bpy.ops.object.light_add(type='POINT', location=(0.6, -0.5, 2.0)); LUZ_EMER = bpy.context.object; LUZ_EMER.data.color = (1, 0.12, 0.08); LUZ_EMER.data.energy = 0
# exterior de la cabina: viga superior y cables
caja('cab_viga', (0, 0, Z1 + 0.05), (1.5, 0.15, 0.15), M_NEGRO)
for k in range(6): cilindro(f'cable{k}', (-0.12 + 0.05 * k, 0.03, Z1 + 0.2), 0.008, 60, M_CABLE, v=8)
# ================= HUECO: hormigón de -40 a +60 m =================
for c, s in (((0, 1.25, -40), (2.6, 0.05, 100)), ((-1.25, 0, -40), (0.05, 2.6, 100)), ((1.25, 0, -40), (0.05, 2.6, 100))):
    caja('hueco', c, s, M_HORM)
for x in (-0.9, 0.9): caja('guia', (x, 0, -40), (0.08, 0.12, 100), M_ACERO_L)
for z in range(-36, 60, 3): caja('forjado', (0, -1.0, z), (2.5, 0.4, 0.3), M_HORM)
# pared de fuera de las puertas: hormigón con el «39» pintado y la rendija del piso de arriba
PARED39 = vacio('pared39', (0, 0, 0))
caja('muro39', (0, -0.9, 0), (1.4, 0.05, 1.65), M_HORM, padre=PARED39)
caja('muro39b', (0, -0.9, 1.95), (1.4, 0.05, 0.5), M_HORM, padre=PARED39)
caja('umbral', (0, -0.96, 1.62), (1.0, 0.08, 0.06), M_ACERO_L, padre=PARED39)
bpy.ops.object.text_add(location=(0.1, -0.872, 0.75), rotation=(math.pi / 2, 0, math.pi)); TXT = bpy.context.object
TXT.data.body = '39'; TXT.data.size = 0.42; TXT.data.extrude = 0.002; TXT.data.align_x = 'CENTER'; TXT.data.materials.append(M_PINTURA); TXT.parent = PARED39
# sótano: pasillo oscuro y alguien con una linterna
SOTANO = vacio('sotano', FUERA)
for c, s in (((0, -3.5, -0.02), (2.0, 5.4, 0.02)), ((0, -3.5, 2.4), (2.0, 5.4, 0.02)), ((-1.0, -3.5, 0), (0.05, 5.4, 2.4)), ((1.0, -3.5, 0), (0.05, 5.4, 2.4)), ((0, -6.2, 0), (2.0, 0.05, 2.4))):
    caja('pasillo', c, s, M_HORM, padre=SOTANO)
FIG = figura('alguien', FUERA, 0.0, m_ropa=M_FIG, m_piel=M_PIEL, gorro=None, pose=0, alto=1.78)
BOMB = figura('bombero', FUERA, 0.0, m_ropa=M_BOMB, m_piel=M_PIEL, gorro='casco', m_gorro=M_BOMB_CASCO, pose=2, alto=1.8)
bpy.ops.object.light_add(type='SPOT'); LINT = bpy.context.object; LINT.data.energy = 0; LINT.data.spot_size = math.radians(25); LINT.data.spot_blend = 0.35; LINT.data.shadow_soft_size = 0.02
bpy.ops.object.light_add(type='POINT'); LUZ2 = bpy.context.object; LUZ2.data.energy = 0; LUZ2.data.shadow_soft_size = 0.3
def apunta(o, desde, hacia): o.location = desde; o.rotation_euler = (Vector(hacia) - Vector(desde)).to_track_quat('-Z', 'Y').to_euler()

# ================= planos =================
OJO = V(-0.25, 0.45, 1.6)
PLANOS = dict(
    cabina=dict(dur=4, cam=lambda k, t: (OJO, V(0.15, -0.8, 1.15), 15), f=2.4, foco=1.4, mano=0.003, fija=True, niebla=0.02),
    parada=dict(dur=4, cam=lambda k, t: (V(-0.4, 0.6, 1.0), V(0.3, -0.7, 1.6), 13), f=2.2, foco=1.5, mano=0.003, fija=True, niebla=0.04),
    botones=dict(dur=4, cam=lambda k, t: (V(0.05, -0.05, 1.4), V(X1, -0.5, 1.22), 22), f=2.0, foco=0.8, mano=0.003, fija=True, niebla=0.02),
    techo=dict(dur=4, cam=lambda k, t: (V(-0.2, -0.4, 1.0), V(0.0, 0.35, Z1), 14), f=2.4, foco=1.5, mano=0.003, fija=True, niebla=0.04),
    pared39=dict(dur=4, cam=lambda k, t: (V(0.0, 0.4, 1.35), V(0.05, -0.9, 0.95), 16), f=2.4, foco=1.3, mano=0.003, fija=True, niebla=0.04),
    hueco=dict(dur=4, cam=lambda k, t: (V(0.25, -0.35, Z1 + 0.5), V(-0.05, 0.1, 30), 14), f=2.6, foco=8, mano=0.003, fija=True, niebla=0.08),
    sotano=dict(dur=4, cam=lambda k, t: (V(0.15, 0.5, 1.5), V(0.0, -3.5, 1.3), 18), f=2.4, foco=3.6, mano=0.003, fija=True, niebla=0.1, bloom=1.0),
    bombero=dict(dur=4, cam=lambda k, t: (V(-0.3, -0.4, 0.9), V(0.0, 0.3, Z1 + 0.6), 14), f=2.4, foco=1.8, mano=0.003, fija=True, niebla=0.08, bloom=1.0),
)
PL = PLANOS[PLANO]

def actualiza(t, k, PL_):
    HOJA_I.location.x = -0.225; HOJA_D.location.x = 0.225; TRAMP.rotation_euler.x = 0; SOTANO.location = FUERA; PARED39.location = FUERA
    FIG.location = FUERA; BOMB.location = FUERA; LINT.data.energy = 0; LUZ2.data.energy = 0; LUZ_CAB.data.energy = 60; LUZ_EMER.data.energy = 0
    for o in PANELES: o.hide_render = False
    for o in PANELES_OFF: o.hide_render = True
    if PLANO in ('parada', 'techo', 'pared39', 'bombero', 'sotano', 'hueco'):   # apagón: solo la luz roja de emergencia
        LUZ_CAB.data.energy = 0; LUZ_EMER.data.energy = 35
        for o in PANELES: o.hide_render = True
        for o in PANELES_OFF: o.hide_render = False
    if PLANO == 'techo':
        TRAMP.rotation_euler.x = math.radians(10); apunta(LINT, V(0, 0.35, Z1 + 0.9), V(0, 0.1, 0)); LINT.data.energy = 25
    elif PLANO == 'pared39':
        HOJA_I.location.x = -0.62; HOJA_D.location.x = 0.62; PARED39.location = (0, 0, 0)
        apunta(LINT, V(0.0, 0.2, 1.4), V(0.05, -0.9, 0.9)); LINT.data.energy = 12; LINT.data.color = (1, 0.95, 0.85)   # la luz del móvil
    elif PLANO == 'sotano':
        HOJA_I.location.x = -0.62; HOJA_D.location.x = 0.62; SOTANO.location = (0, 0, 0)
        FIG.location = V(0.1, -4.4, 0); FIG.rotation_euler.z = 0
        LUZ2.location = V(0.4, -5.6, 2.1); LUZ2.data.energy = 25; LUZ2.data.color = (0.6, 0.7, 1.0)
        apunta(LINT, V(0.3, -4.1, 1.2), V(0.0, 0.5, 1.4)); LINT.data.energy = 40; LINT.data.color = (1, 0.95, 0.85)
    elif PLANO == 'hueco':
        TRAMP.rotation_euler.x = math.radians(100); LUZ_EMER.data.energy = 2
        apunta(LINT, V(0.25, -0.3, Z1 + 0.6), V(-0.05, 0.1, 20)); LINT.data.energy = 60
        LUZ2.location = V(0.6, -0.6, Z1 + 3.0); LUZ2.data.energy = 30; LUZ2.data.color = (1, 0.8, 0.6)
    elif PLANO == 'bombero':
        TRAMP.rotation_euler.x = math.radians(100)
        BOMB.location = V(0.35, 0.2, Z1 + 0.08); BOMB.rotation_euler.z = math.radians(200)
        apunta(LINT, V(0.05, 0.35, Z1 + 1.0), V(-0.3, -0.4, 0.6)); LINT.data.energy = 120; LINT.data.color = (0.95, 0.97, 1.0)
        LUZ2.location = V(-0.4, 0.6, Z1 + 1.6); LUZ2.data.energy = 40

renderizar(PLANOS, actualiza)
