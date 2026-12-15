# Vídeo 40 «Alguien vive en tu casa · Parte 2» (serie POV; ganó la B: finges dormir y llamas a la policía en silencio).
# El MISMO dormitorio de la Parte 1 (armario con altillo a la izquierda de la cama, ventana a la derecha), de noche, con las
# reglas del 2026-12-14: muebles reales de Poly Haven (cama, mesilla), texturas PBR, HDRI de noche, niebla de volumen,
# planos cerrados a la altura de tus ojos con primer plano desenfocado, base 24 fps y clasificación fija/animada.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_casa2.py -- <salida_dir> [todos | "0,1.5"] [escala]
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

cam_d.clip_start = 0.01
hdri('moonless_golf', fuerza=0.9, rot=1.2, fondo='#0b1426', fondo_fuerza=0.6)

# ---------- materiales ----------
M_PARED = pbr('beige_wall_001', 2.0, tinte='#cfc8bb', bump=0.3); M_TECHO = mat('techo', '#d8d4cc', 0.95)
M_SUELO = pbr('wood_floor_worn', 2.5, bump=0.5)
M_ARM = pbr('fine_grained_wood', 1.2, nombre='arm_madera', tinte='#ffffff', bump=0.2); M_POMO = mat('pomo', '#8a8a8a', 0.3, 1.0)
M_INT = mat('interior_armario', '#2a221b', 0.9); M_BLANCO = mat('blanco_marco', '#e9e7e1', 0.5)
M_NORD = pbr('knitted_fleece', 0.35, nombre='nordico', tinte='#5a7088', bump=0.8)
M_SABANA = pbr('rough_linen', 0.4, nombre='sabana', tinte='#e8e4dc', bump=0.5)
M_ALFOMBRA = pbr('dirty_carpet', 1.0, nombre='alfombra', tinte='#8a7a66')
M_FIG = mat('fig_ropa', '#1c1c20', 0.95); M_PIEL = mat('fig_piel', '#a88a76', 0.7); M_PELO = mat('fig_pelo', '#060505', 0.95)
# el edredón deja pasar algo de luz (la del móvil se ve a través)
_n = M_NORD.node_tree.nodes; _bs = _n['Principled BSDF']
try: _bs.inputs['Subsurface Weight'].default_value = 0.35; _bs.inputs['Subsurface Radius'].default_value = (0.6, 0.6, 0.7); _bs.inputs['Subsurface Scale'].default_value = 0.08
except Exception: pass

# ================= DORMITORIO: 4 × 4 m, 2.6 de alto (mismas medidas que la Parte 1) =================
suelo(caja('suelo', (0, 0, -0.02), (4, 4, 0.02), M_SUELO)); caja('techo', (0, 0, 2.6), (4, 4, 0.02), M_TECHO)
caja('pared_fondo', (0, 2.01, 0), (4, 0.02, 2.6), M_PARED); caja('pared_izq', (-2.01, 0, 0), (0.02, 4, 2.6), M_PARED)
# pared derecha con ventana (hueco y = 0…1, z = 0.9…2.1): marco hundido, travesaño y cortina
for c, s in (((2.01, -1.0, 0), (0.02, 2.0, 2.6)), ((2.01, 1.5, 0), (0.02, 1.0, 2.6)), ((2.01, 0.5, 0), (0.02, 1.0, 0.9)), ((2.01, 0.5, 2.1), (0.02, 1.0, 0.5))):
    caja('pared_der', c, s, M_PARED)
caja('alfeizar', (1.95, 0.5, 0.87), (0.16, 1.1, 0.03), M_BLANCO)
for y in (0.0, 0.5, 1.0): caja('marco_v', (2.0, y, 0.9), (0.08, 0.05, 1.2), M_BLANCO)
for z in (0.9, 1.5, 2.07): caja('marco_h', (2.0, 0.5, z), (0.08, 1.0, 0.04), M_BLANCO)
M_CORT = pbr('rough_linen', 0.5, nombre='cortina', tinte='#7d8a96', bump=0.6)
for k in range(9):   # cortina recogida a un lado (pliegues)
    cilindro('cortina', (1.9, -0.12 - k * 0.035 + 0.02 * math.sin(k * 2.1), 0.0), 0.03, 2.4, M_CORT, v=10)
# pared de la puerta (y = -2) con hueco x = 0.6…1.5
for c, s in (((-0.7, -2.01, 0), (2.6, 0.02, 2.6)), ((1.75, -2.01, 0), (0.5, 0.02, 2.6)), ((1.05, -2.01, 2.1), (0.9, 0.02, 0.5))):
    caja('pared_puerta', c, s, M_PARED)
caja('rodapie', (0, 1.99, 0), (4, 0.015, 0.09), M_BLANCO); caja('rodapie2', (-1.99, 0, 0), (0.015, 4, 0.09), M_BLANCO)
caja('alfombra', (0.4, 0.2, -0.005), (1.5, 1.1, 0.012), M_ALFOMBRA)
caja('cuadro', (-1.99, -0.2, 1.3), (0.03, 0.7, 0.5), mat('cuadro', '#3f5463', 0.6))

# --- el armario (igual que en la Parte 1): x = -1.95…-0.45, y = 1.4…2.0; cuerpo hasta 1.95 y altillo 1.97…2.55 ---
AX0, AX1, AY0, AY1 = -1.95, -0.45, 1.4, 2.0
caja('arm_fondo', ((AX0 + AX1) / 2, AY1 - 0.02, 0), (AX1 - AX0, 0.02, 2.55), M_INT)
for x in (AX0 + 0.01, AX1 - 0.01): caja('arm_lado', (x, (AY0 + AY1) / 2, 0), (0.025, 0.6, 2.56), M_ARM)
for z in (0.0, 1.95, 2.53): caja('arm_tabla', ((AX0 + AX1) / 2, (AY0 + AY1) / 2, z), (AX1 - AX0, 0.6, 0.025), M_ARM)
caja('arm_zocalo', ((AX0 + AX1) / 2, AY0 + 0.03, 0), (AX1 - AX0, 0.04, 0.08), M_ARM)
caja('barra', ((AX0 + AX1) / 2, 1.72, 1.74), (1.4, 0.02, 0.02), M_POMO)
rnd = random.Random(3)
for k in range(9):   # ropa colgada
    x = AX0 + 0.15 + k * 0.14 + rnd.uniform(-0.02, 0.02); h = rnd.uniform(0.6, 0.85)
    caja('ropa', (x, 1.72, 1.72 - h), (0.04, 0.42, h), mat(f'ropa{k}', rnd.choice(['#2f3a4a', '#5b5b5b', '#7a3e32', '#b8b2a4', '#1d1d1d']), 0.95))
# el altillo (la cama de la mujer de la Parte 1): colchón fino, manta, farolillo
caja('colchon_alt', ((AX0 + AX1) / 2, 1.7, 1.965), (1.4, 0.56, 0.08), M_SABANA)
caja('manta_alt', ((AX0 + AX1) / 2 + 0.15, 1.68, 2.04), (1.0, 0.5, 0.05), mat('manta_alt', '#5a3e30', 0.95))
cilindro('farolillo', (AX1 - 0.2, 1.65, 1.98), 0.05, 0.16, mat_luz('farolillo', '#ffcf8a', 6.0))
bpy.ops.object.light_add(type='POINT', location=(AX1 - 0.2, 1.62, 2.25)); LUZ_ALT = bpy.context.object; LUZ_ALT.data.energy = 0
LUZ_ALT.data.color = (1.0, 0.72, 0.42); LUZ_ALT.data.shadow_soft_size = 0.05
def puerta(nombre, xb, ancho, z0, alto, signo):
    """Hoja con bastidor y cuarterón (molduras), pomo y bisagra en xb."""
    piv = vacio(nombre, (xb, AY0 - 0.012, z0))
    caja(nombre + '_hoja', (signo * ancho / 2, 0, 0), (ancho - 0.006, 0.022, alto - 0.006), M_ARM, padre=piv)
    for dz in (0.09, alto - 0.11): caja(nombre + '_mh', (signo * ancho / 2, -0.014, dz), (ancho - 0.14, 0.012, 0.025), M_ARM, padre=piv)
    for dx in (0.08, ancho - 0.08): caja(nombre + '_mv', (signo * dx, -0.014, 0.09), (0.025, 0.012, alto - 0.18), M_ARM, padre=piv)
    pm = cilindro(nombre + '_pomo', (signo * (ancho - 0.06), -0.04, alto * 0.5 if alto > 1 else alto * 0.3), 0.012, 0.03, M_POMO, padre=piv)
    pm.rotation_euler.x = math.pi / 2
    return piv
P_IZQ = puerta('p_izq', AX0, 0.75, 0.03, 1.9, 1); P_DER = puerta('p_der', AX1, 0.75, 0.03, 1.9, -1)
A_IZQ = puerta('a_izq', AX0, 0.75, 1.97, 0.56, 1); A_DER = puerta('a_der', AX1, 0.75, 1.97, 0.56, -1)

# --- la cama (Poly Haven), colchón, sábana, edredón y almohadas; mesilla real con lámpara apagada ---
BX, BY = 0.8, 1.0
modelo('old_bed_frame', (BX, BY, 0), (0, 0, math.pi), 1.0, asentar=False)
MZ = 0.6   # altura del colchón (se ajusta mirando las pruebas)
caja('colchon', (BX, BY + 0.02, MZ - 0.2), (0.86, 1.86, 0.2), M_SABANA)
def manta(nombre, x0, x1, y0, y1, altura, m, nx=40, ny=60, grosor=0.03):
    """Edredón como malla: altura(x, y) da la forma (bultos del cuerpo, túnel sobre la cabeza); cae por los lados."""
    bm = bmesh.new(); vs = []
    for j in range(ny + 1):
        fila = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            fila.append(bm.verts.new((x, y, altura(x, y) + 0.004 * noise.noise(Vector((x * 9, y * 9, 0))))))
        vs.append(fila)
    for j in range(ny):
        for i in range(nx): bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = obj(nombre, me); sol_ = o.modifiers.new('grosor', 'SOLIDIFY'); sol_.thickness = grosor; suave(o)
    sb = o.modifiers.new('sub', 'SUBSURF'); sb.levels = 1; sb.render_levels = 1
    return o
def lados(x, y, z, abre=False):   # el edredón cae por los bordes de la cama (abre: deja la rendija junto a tu cabeza)
    d = max(0.0, abs(x - BX) - 0.42); caida = min(0.3, d * 3.0)
    if abre and x < BX: caida *= 1 - math.exp(-((y - 1.6) / 0.22) ** 2)
    return z - caida
def cuerpo(x, y):     # bulto de una persona tumbada de lado (cabeza hacia la pared, y alto)
    b = 0.13 * math.exp(-((x - BX) / 0.22) ** 2) * sm(0.15, 0.45, y) * (1 - sm(1.35, 1.6, y))
    return MZ + 0.02 + b + 0.02 * math.sin(y * 7)
def tunel(x, y):      # para «sabana»: el edredón te tapa la cabeza y abre una rendija hacia el armario (x bajas)
    b = cuerpo(x, y)
    cab = 0.34 * math.exp(-((y - 1.6) / 0.28) ** 2) * sm(BX - 0.52, BX - 0.18, x)
    return max(b, MZ + 0.02 + cab)
EDREDON = manta('edredon', BX - 0.62, BX + 0.62, BY - 0.95, BY + 0.62, lambda x, y: lados(x, y, cuerpo(x, y)), M_NORD)
TUNEL = manta('edredon_tunel', BX - 0.62, BX + 0.62, BY - 0.95, BY + 0.85, lambda x, y: lados(x, y, tunel(x, y), True), M_NORD)
for x in (BX - 0.2, BX + 0.22): esfera('almohada', (x, BY + 0.78, MZ + 0.07), 0.3, M_SABANA, s=(0.85, 0.5, 0.22))
modelo('ClassicNightstand_01', (BX + 0.78, BY + 0.72, 0), (0, 0, math.pi), 1.0, asentar=False)
cilindro('lampara_pie', (BX + 0.78, BY + 0.75, 0.7), 0.04, 0.18, M_BLANCO); cilindro('lampara_pantalla', (BX + 0.78, BY + 0.75, 0.86), 0.13, 0.18, mat('pantalla_l', '#efe4cc', 0.9), v=24, r2=0.09)

# --- el móvil (en tu mano, bajo el edredón) con la pantalla encendida ---
MOVIL = vacio('movil', FUERA)
caja('movil_cuerpo', (0, 0, -0.004), (0.074, 0.155, 0.008), mat('movil', '#111214', 0.25, 0.4), padre=MOVIL)
PANT = caja('movil_pantalla', (0, 0, 0.0035), (0.068, 0.148, 0.0012), mat_luz('pantalla', '#cfe0ff', 1.2), padre=MOVIL)
bpy.ops.object.light_add(type='AREA'); LUZ_MOV = bpy.context.object; LUZ_MOV.data.size = 0.07; LUZ_MOV.data.size_y = 0.15
LUZ_MOV.data.shape = 'RECTANGLE'; LUZ_MOV.data.color = (0.78, 0.86, 1.0); LUZ_MOV.data.energy = 0; LUZ_MOV.parent = MOVIL; LUZ_MOV.location = (0, 0, 0.01)
LUZ_MOV.rotation_euler = (math.pi, 0, 0)   # el área ilumina hacia -Z local; la giramos para que salga por la pantalla
bpy.ops.object.light_add(type='POINT'); BRILLO_MOV = bpy.context.object; BRILLO_MOV.data.energy = 0; BRILLO_MOV.data.color = (0.78, 0.86, 1.0)
BRILLO_MOV.data.shadow_soft_size = 0.03

# --- la figura (la mujer del altillo): cuerpo orgánico, ropa oscura y pelo largo ---
FIG = figura('figura', FUERA, 0.0, m_ropa=M_FIG, m_piel=M_PIEL, gorro=None, pose=0, alto=1.62)
FIG['asentar'] = 0
pelo = esfera('pelo', (0, 0.02, 1.62), 0.13, M_PELO, s=(1.0, 1.05, 1.9)); pelo.parent = FIG; pelo.location = (0, 0.03, 1.74)
pelo2 = esfera('pelo2', (0, 0, 0), 0.12, M_PELO, s=(1.05, 0.7, 1.6)); pelo2.parent = FIG; pelo2.location = (0, 0.06, 1.45)
for _f in ():
    pass
FIG_AND = figura('figura_and', FUERA, 0.0, m_ropa=M_FIG, m_piel=M_PIEL, gorro=None, pose=1, alto=1.62); FIG_AND['asentar'] = 0
for e_, l_ in ((esfera('pelo3', (0, 0, 0), 0.13, M_PELO, s=(1.0, 1.05, 1.9)), (0, 0.03, 1.74)), (esfera('pelo4', (0, 0, 0), 0.12, M_PELO, s=(1.05, 0.7, 1.6)), (0, 0.06, 1.45))):
    e_.parent = FIG_AND; e_.location = l_

for _F in (FIG, FIG_AND):
    _c = esfera('pelo_cara', (0, 0, 0), 0.125, M_PELO, s=(1.0, 0.9, 2.0)); _c.parent = _F; _c.location = (0, -0.045, 1.62)
# --- luz de luna por la ventana, relleno muy bajo y la niebla del cuarto ---
bpy.ops.object.light_add(type='SUN'); LUNA = bpy.context.object; LUNA.data.energy = 4.0; LUNA.data.color = (0.55, 0.68, 1.0); LUNA.data.angle = math.radians(1.5)
LUNA.rotation_euler = (Vector((-1.0, 0.35, -0.55))).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA', location=(1.92, 0.5, 1.5), rotation=(0, -math.pi / 2, 0)); VENT = bpy.context.object
VENT.data.size = 1.0; VENT.data.size_y = 1.2; VENT.data.shape = 'RECTANGLE'; VENT.data.energy = 140; VENT.data.color = (0.5, 0.62, 1.0)
bpy.ops.object.light_add(type='AREA', location=(0.3, 0.0, 2.5)); RELL = bpy.context.object; RELL.data.size = 2.5; RELL.data.energy = 25; RELL.data.color = (0.6, 0.7, 1.0)
niebla(0.06, '#9fb0c8', ancho=12)

# ================= planos =================
HEAD = V(BX - 0.05, BY + 0.62, MZ + 0.2)        # tus ojos, tumbado sobre la almohada
ARMARIO = V(-1.2, AY0, 1.05)
OJOS = V(0.42, 0.5, MZ + 0.24)   # tumbado más abajo en la cama, la cabeza girada hacia el armario (como en la Parte 1)
def cam_sabana(k, t):    # bajo el edredón, de lado mirando al armario por la rendija; el móvil delante
    return (HEAD + V(0.02, 0, -0.02), V(-1.0, 1.55, 0.95), 15)
def cam_luz(k, t):       # desde la esquina de la puerta: tu edredón brilla en la oscuridad, junto al armario entreabierto
    return (V(1.55 - 0.05 * k, -0.7, 1.45), V(-0.1, 1.45, 0.75), 17)
def cam_armario(k, t):   # tumbado, asomado por el borde del edredón: el armario entreabierto en la oscuridad
    return (OJOS, ARMARIO + V(0.0, 0.0, 0.1), 14 + 2 * k)
def cam_sombra(k, t):    # contrapicado desde la almohada: alguien de pie junto a tu cama
    return (OJOS + V(0, 0, -0.04), V(-0.45, 1.1, 1.5), 12)
def cam_vista(k, t): return (V(1.7, -1.8, 2.2), V(-0.3, 1.2, 0.5), 10)
PLANOS = dict(
    vista=dict(dur=1.0, cam=cam_vista, f=0, mano=0, fija=True, niebla=0.0),   # solo para depurar
    sabana=dict(dur=9.7, cam=cam_sabana, f=1.8, foco=0.24, mano=0.004, fija=True, niebla=0.05, bloom=0.8),
    luz=dict(dur=2.6, cam=cam_luz, f=2.4, foco=2.4, mano=0.006, fija=True, niebla=0.07),
    armario=dict(dur=6.0, cam=cam_armario, f=2.2, foco=1.95, mano=0.004, fija=True, niebla=0.07),
    pasos=dict(dur=3.4, cam=lambda k, t: (OJOS, ARMARIO.lerp(V(-0.75, 1.05, 1.25), sm(0.8, 3.4, t)), 14 + 3 * k), f=2.2, foco=1.3, mano=0.006, niebla=0.07),
    sombra=dict(dur=13.0, cam=cam_sombra, f=2.4, foco=1.3, mano=0.004, fija=True, niebla=0.06, bloom=0.8),
)
PL = PLANOS[PLANO]
EDREDON.hide_render = PLANO == 'sabana'; TUNEL.hide_render = PLANO != 'sabana'

def actualiza(t, k, PL_):
    MOVIL.location = FUERA; LUZ_MOV.data.energy = 0; BRILLO_MOV.data.energy = 0; LUZ_ALT.data.energy = 0
    FIG.location = FUERA; FIG_AND.location = FUERA
    for p in (P_IZQ, P_DER, A_IZQ, A_DER): p.rotation_euler.z = 0
    if PLANO == 'sabana':   # el móvil a 25 cm, inclinado hacia ti; su luz llena el túnel de tela
        c, o = cam_sabana(0, 0)[:2]; d = (Vector(o) - Vector(c)).normalized()
        MOVIL.location = Vector(c) + d * 0.3 + V(0, 0, -0.1)
        MOVIL.rotation_euler = (Vector(c) - MOVIL.location).to_track_quat('Z', 'Y').to_euler()
        LUZ_MOV.data.energy = 0.6; BRILLO_MOV.location = MOVIL.location + (Vector(c) - MOVIL.location) * 0.3; BRILLO_MOV.data.energy = 0.25
        P_DER.rotation_euler.z = math.radians(9)
    elif PLANO == 'luz':    # la rendija: tu edredón brilla por dentro
        P_DER.rotation_euler.z = math.radians(9)
        BRILLO_MOV.location = V(BX - 0.3, BY + 0.62, MZ + 0.12); BRILLO_MOV.data.energy = 3.0
    elif PLANO == 'armario':
        P_IZQ.rotation_euler.z = -math.radians(28)
    elif PLANO == 'pasos':   # la puerta cruje y se abre; ella sale y da dos pasos hacia tu cama
        P_IZQ.rotation_euler.z = -math.radians(28 + 55 * sm(0.1, 1.4, t))
        a = sm(1.0, 3.4, t)
        FIG_AND.location = V(-1.15, 1.7, 0).lerp(V(-0.75, 1.0, 0), a) + V(0, 0, 0.015 * abs(math.sin(t * 5)))
        FIG_AND.rotation_euler.z = math.radians(35) + math.radians(30) * a
    elif PLANO == 'sombra':  # de pie junto a la cama, a contraluz del farolillo del altillo abierto
        P_IZQ.rotation_euler.z = -math.radians(85); A_IZQ.rotation_euler.z = -math.radians(95); LUZ_ALT.data.energy = 18
        FIG.location = V(-0.45, 1.1, 0); FIG.rotation_euler.z = math.radians(53)
        

# pantalla del móvil proyectada (para poner la interfaz encima en Remotion)
def guardar_pantalla():
    from bpy_extras.object_utils import world_to_camera_view
    bpy.context.view_layer.update()
    pts = [world_to_camera_view(sc, cam, PANT.matrix_world @ Vector((sx * 0.034, sy * 0.074, 0.0007))) for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    json.dump([[round(p.x * 1080, 1), round((1 - p.y) * 1920, 1)] for p in pts], open(os.path.join(SALIDA, 'pantalla.json'), 'w'))
    print('PANTALLA', [[round(p.x * 1080), round((1 - p.y) * 1920)] for p in pts])
if PLANO == 'sabana':
    bpy.app.handlers.render_post.append(lambda *a: guardar_pantalla())
renderizar(PLANOS, actualiza)
