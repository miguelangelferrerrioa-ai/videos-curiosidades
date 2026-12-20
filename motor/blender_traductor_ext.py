# Vídeo 52 «El traductor de casas · Parte 1» — planos nuevos: la casa de noche desde la calle (aviso inicial)
# y el cuaderno del traductor visto desde arriba (las reglas, que Remotion escribe a mano encima).
# Uso:  PLANO=fachada|cuaderno blender -b -P motor/blender_traductor_ext.py -- <salida_dir> [todos | "0,1.5"] [escala]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *
import random
rnd = random.Random(52)

hdri('rogland_clear_night', fuerza=0.7, fondo='#141c2b', fondo_fuerza=0.8, sol=(28, 210, 1.1, (0.62, 0.72, 1.0)))

# ---------- calle, acera y jardín ----------
M_CESPED = pbr('leafy_grass', 3.0, nombre='cesped', tinte='#56664a')
M_ASF = pbr('asphalt_02', 4.0, nombre='asfalto'); M_ACERA = pbr('concrete', 2.0, nombre='acera', tinte='#8a8a86')
terreno('jardin', 60, 4, lambda x, y: 0.0, M_CESPED)
caja('calle', (0, 14.5, -0.02), (60, 7, 0.04), M_ASF); caja('acera', (0, 10.2, 0), (60, 2.0, 0.12), M_ACERA)
caja('camino', (0, 6.3, 0), (1.3, 6.0, 0.04), M_ACERA)

# ---------- la casa: dos plantas, tejado a dos aguas, porche ----------
M_MURO = pbr('clay_plaster', 2.0, nombre='muro', tinte='#9a958a'); M_ZOC = pbr('brick_4', 1.5, nombre='zocalo', tinte='#6a4a3a')
M_TEJ = pbr('black_painted_planks', 1.2, nombre='tejado', tinte='#3a3532'); M_BL = mat('marco', '#d8d2c4', 0.5)
M_VID = mat('vidrio', '#0a0d12', 0.08); M_LUZ = mat_luz('ventana_luz', '#ffb86a', 3.0); M_LUZ2 = mat_luz('ventana_tenue', '#c98a4a', 0.8)
M_PUERTA = pbr('fine_grained_wood', 1.0, nombre='puerta', tinte='#3a2418')
AN, FO, AL = 9.0, 7.0, 5.8
caja('casa', (0, 0, 0), (AN, FO, AL), M_MURO); caja('zocalo', (0, 0, 0), (AN + 0.06, FO + 0.06, 0.6), M_ZOC)
tejado_dos_aguas('tejado', (0, 0, AL), AN, FO, 2.6, M_TEJ, vuelo=0.45)
for x in (-AN / 2 - 0.45, AN / 2 + 0.45): caja('alero', (x, 0, AL - 0.05), (0.12, FO + 0.9, 0.18), M_BL)
caja('chimenea', (2.6, 0.8, AL + 0.6), (0.7, 0.7, 2.6), M_ZOC)
cara = FO / 2 + 0.01
def ventana(x, z, w, h, m):
    caja('vmarco', (x, cara, z - 0.08), (w + 0.16, 0.08, h + 0.16), M_BL); caja('vvid', (x, cara + 0.03, z), (w, 0.06, h), m)
    caja('vcruz', (x, cara + 0.07, z), (0.05, 0.02, h), M_BL); caja('vcruz', (x, cara + 0.07, z + h / 2 - 0.025), (w, 0.02, 0.05), M_BL)
    caja('alfeizar', (x, cara + 0.1, z - 0.12), (w + 0.3, 0.2, 0.06), M_BL)
ventana(-2.7, 1.2, 1.3, 1.5, M_VID); ventana(2.7, 1.2, 1.3, 1.5, M_LUZ2)
ventana(-2.7, 3.8, 1.2, 1.3, M_LUZ); ventana(0, 3.8, 0.9, 1.3, M_VID); ventana(2.7, 3.8, 1.2, 1.3, M_VID)
caja('puerta', (0, cara + 0.02, 0.6), (1.1, 0.08, 2.2), M_PUERTA); caja('pmarco', (0, cara, 0.55), (1.35, 0.06, 2.4), M_BL)
caja('porche', (0, cara + 1.0, 0), (3.0, 2.0, 0.6), M_ACERA)
for x in (-1.35, 1.35): caja('columna', (x, cara + 1.8, 0.6), (0.16, 0.16, 2.5), M_BL)
caja('porche_techo', (0, cara + 1.0, 3.1), (3.2, 2.2, 0.15), M_BL)
esfera('farolillo', (0.95, cara + 0.08, 2.45), 0.09, mat_luz('farolillo', '#ffcf8a', 6.0))
bpy.ops.object.light_add(type='POINT', location=(0.95, cara + 0.4, 2.4)); L_P = bpy.context.object; L_P.data.energy = 60; L_P.data.color = (1, 0.72, 0.42)
for x, z, e in ((-2.7, 4.4, 140), (2.7, 1.9, 40)):   # la luz de las ventanas encendidas sale al jardín
    bpy.ops.object.light_add(type='AREA', location=(x, cara + 0.3, z)); l_ = bpy.context.object; l_.data.energy = e; l_.data.size = 1.2
    l_.data.color = (1, 0.7, 0.4); l_.rotation_euler = (-math.pi / 2, 0, 0)
bpy.ops.object.light_add(type='AREA', location=(2, 14, 7)); L_LUNA = bpy.context.object; L_LUNA.data.energy = 900; L_LUNA.data.size = 6; L_LUNA.data.color = (0.6, 0.7, 1.0)
L_LUNA.rotation_euler = (V(0, 0, 2.5) - L_LUNA.location).to_track_quat('-Z', 'Y').to_euler()
# valla de madera
M_VALLA = mat('valla', '#cfc8b8', 0.7)
for k in range(-24, 25):
    if abs(k) > 2: caja('estaca', (k * 0.3, 9.1, 0), (0.08, 0.05, 1.0), M_VALLA)
for z in (0.3, 0.75): caja('travesano', (-4.3, 9.13, z), (6.6, 0.04, 0.08), M_VALLA); caja('travesano', (4.3, 9.13, z), (6.6, 0.04, 0.08), M_VALLA)
# árboles y farola
M_TRONCO = pbr('bark_brown_01', 1.0, nombre='tronco'); M_COPA = mat_ruido('copa', '#1f2a1c', '#2e3b26', 0.8)
for c, a in (((-7.5, 3.0, 0), 8.5), ((7.8, 5.5, 0), 7.0), ((-11, -2, 0), 9.0), ((11.5, -1, 0), 8.0)): arbol_simple('arbol', c, a, M_TRONCO, M_COPA, rnd)
cilindro('farola', (-5.5, 11.0, 0), 0.07, 5.0, mat('hierro', '#1a1a1a', 0.4, 0.8)); caja('farola_brazo', (-5.5, 10.6, 4.95), (0.08, 0.9, 0.08), mat('hierro', '#1a1a1a', 0.4, 0.8))
esfera('farola_luz', (-5.5, 10.2, 4.85), 0.14, mat_luz('farola_luz', '#ffd9a0', 8.0))
bpy.ops.object.light_add(type='SPOT', location=(-5.5, 10.2, 4.8)); L_F = bpy.context.object; L_F.data.energy = 900; L_F.data.spot_size = math.radians(95)
L_F.data.color = (1, 0.8, 0.55); L_F.rotation_euler = (0, 0, 0)

# ---------- el cuaderno del traductor (lejos de la casa) ----------
CU = V(60, 0, 0)
caja('mesa', CU + V(0, 0, -0.04), (1.6, 1.6, 0.04), pbr('fine_grained_wood', 1.2, nombre='mesa', tinte='#5a3e2a', bump=0.3))
M_PAP = mat('papel', '#efe6cf', 0.85)
caja('tapas', CU + V(0, 0, 0), (0.32, 0.46, 0.008), mat('tapas', '#3a1e18', 0.6))
for s_ in (-1, 1): caja('hojas', CU + V(0, s_ * 0.112, 0.008), (0.3, 0.215, 0.012 - 0.002 * s_), M_PAP)
caja('lomo', CU + V(0, 0, 0.012), (0.3, 0.006, 0.006), mat('lomo', '#b8ab90', 0.9))
M_RAYA = mat('raya', '#8fa3b8', 0.9)
for s_ in (-1, 1):
    for k in range(9): caja('raya', CU + V(0, s_ * (0.02 + k * 0.021) + (0.0 if s_ > 0 else -0.0), 0.0236), (0.27, 0.0012, 0.0004), M_RAYA)
caja('margen', CU + V(-0.105, 0, 0.0237), (0.0012, 0.42, 0.0004), mat('margen', '#c46a5a', 0.9))
BOLI = cilindro('boli', CU + V(0.19, -0.05, 0.008), 0.0055, 0.15, mat('boli', '#101010', 0.3)); BOLI.rotation_euler = (math.pi / 2, 0, 0.2)
caja('linterna', CU + V(0.3, 0.3, 0.02), (0.05, 0.2, 0.05), mat('linterna', '#202020', 0.4, 0.6))
bpy.ops.object.light_add(type='SPOT', location=tuple(CU + V(-0.5, 0.55, 0.75))); L_C = bpy.context.object; L_C.data.energy = 110; L_C.data.spot_size = math.radians(60)
L_C.data.spot_blend = 0.6; L_C.data.color = (1, 0.82, 0.6); L_C.rotation_euler = (CU - L_C.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='POINT', location=tuple(CU + V(0.4, -0.5, 0.8))); L_C2 = bpy.context.object; L_C2.data.energy = 4; L_C2.data.color = (0.7, 0.8, 1)

GIRO_CU = float(os.environ.get('GIRO_CU', '1.36'))
for o_ in [o for o in bpy.data.objects if o.location.x > 50 and o.parent is None and o.type != 'LIGHT']:
    d_ = o_.location - CU; c_, s_ = math.cos(GIRO_CU), math.sin(GIRO_CU)
    o_.location = CU + V(d_.x * c_ - d_.y * s_, d_.x * s_ + d_.y * c_, d_.z); o_.rotation_euler.z += GIRO_CU
# ================= planos =================
PLANOS = dict(
    fachada=dict(dur=5.0, cam=lambda k, t: (V(0.6 - 0.3 * t / 5, 19.5 - 1.8 * t / 5, 1.7), V(0, 0, 3.4), 24), f=4.0, foco=15.0, mano=0.01, niebla=0.012, bloom=0.8, tipo='anim', sol_rel=None),
    cuaderno=dict(dur=4, cam=lambda k, t: (CU + V(0.0, -0.001, 0.98), CU, 40, 1.05), f=5.6, foco=0.62, mano=0.002, fija=True, niebla=0.0, sol_rel=None),
)
PL = PLANOS[PLANO]
def actualiza(t, k, PL_): pass
renderizar(PLANOS, actualiza)
