# Vídeo 41 «Alguien vive en tu casa · Parte 3» — los DOS finales (A: abres los ojos / B: sales corriendo).
# Reutiliza el dormitorio de la Parte 2 (motor/blender_casa2.py hasta «planos») y añade: trampilla en el techo y desván
# (final A), puerta del dormitorio con pasillo, linternas y policías (final B), sirenas por la ventana y una libreta.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_casa3.py -- <salida_dir> [todos | "0,1.5"] [escala]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blender_casa2.py'), encoding='utf-8').read()
exec(_src.split('# ================= planos')[0].replace('from blender_base import *', 'from blender_base import *'))

# ---------- techo con hueco y trampilla (x 0…0.7, y -0.6…0) ----------
bpy.data.objects.remove(bpy.data.objects['techo'])
TX0, TX1, TY0, TY1, TZ = 0.0, 0.7, -0.6, 0.0, 2.6
for c, s in (((-1.0, 0, TZ), (2.0, 4.0, 0.02)), ((1.35, 0, TZ), (1.3, 4.0, 0.02)), ((0.35, -1.3, TZ), (0.7, 1.4, 0.02)), ((0.35, 1.0, TZ), (0.7, 2.0, 0.02))):
    caja('techo', c, s, M_TECHO)
M_TABLA = pbr('brown_planks_05', 1.2, nombre='tablas', bump=0.6); M_VIGA = pbr('old_wood_floor', 1.5, nombre='vigas', tinte='#9a8870')
for c, s in (((TX0 - 0.03, (TY0 + TY1) / 2, TZ - 0.04), (0.05, 0.66, 0.06)), ((TX1 + 0.03, (TY0 + TY1) / 2, TZ - 0.04), (0.05, 0.66, 0.06)),
             (((TX0 + TX1) / 2, TY0 - 0.03, TZ - 0.04), (0.76, 0.05, 0.06)), (((TX0 + TX1) / 2, TY1 + 0.03, TZ - 0.04), (0.76, 0.05, 0.06))):
    caja('marco_trampilla', c, s, M_BLANCO)
TRAMP = vacio('trampilla', ((TX0 + TX1) / 2, TY1, TZ))   # bisagra en el lado y = 0: se abre hacia abajo
caja('trampilla_hoja', (0, -0.3, -0.005), (0.68, 0.58, 0.025), M_TECHO, padre=TRAMP)
cilindro('trampilla_tirador', (0, -0.5, -0.03), 0.015, 0.03, M_POMO, padre=TRAMP)
# ---------- el desván: suelo de tablas con el mismo hueco, tejado a dos aguas con vigas, colchón y restos ----------
for c, s in (((-1.0, 0, TZ + 0.02), (2.0, 4.0, 0.03)), ((1.35, 0, TZ + 0.02), (1.3, 4.0, 0.03)), ((0.35, -1.3, TZ + 0.02), (0.7, 1.4, 0.03)), ((0.35, 1.0, TZ + 0.02), (0.7, 2.0, 0.03))):
    caja('desvan_suelo', c, s, M_TABLA)
CUM = TZ + 1.3
def losa(nombre, pts, m, grosor=0.03):
    """Plano de 4 esquinas con grosor (faldones del tejado, sin cajas giradas que atraviesen el techo)."""
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]; bm.faces.new(vs)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m); o = obj(nombre, me)
    so = o.modifiers.new('g', 'SOLIDIFY'); so.thickness = grosor; return o
Z0 = TZ + 0.05
for sx in (-1, 1):   # faldones del tejado (de la pared a la cumbrera)
    losa('tejado', [(sx * 2.0, -2.1, Z0), (sx * 2.0, 2.1, Z0), (0, 2.1, CUM), (0, -2.1, CUM)], M_TABLA)
for y in [-1.8 + 0.6 * k for k in range(7)]:   # cerchas: pares bajo el faldón y tirante
    for sx in (-1, 1):
        losa('par', [(sx * 1.9, y - 0.04, Z0 + 0.04), (sx * 1.9, y + 0.04, Z0 + 0.04), (0, y + 0.04, CUM - 0.12), (0, y - 0.04, CUM - 0.12)], M_VIGA, 0.1)
    pass   # sin tirantes: el colchón va directamente sobre las tablas
caja('cumbrera', (0, 0, CUM - 0.05), (0.1, 4.2, 0.12), M_VIGA)
caja('frontal1', (0, 2.05, TZ), (4.0, 0.03, 1.3), M_TABLA); caja('frontal2', (0, -2.05, TZ), (4.0, 0.03, 1.3), M_TABLA)
caja('colchon_desvan', (-0.9, 0.9, TZ + 0.035), (0.8, 1.8, 0.1), mat('colchon_sucio', '#8a7f6c', 0.95))
caja('manta_desvan', (-0.85, 0.7, TZ + 0.13), (0.75, 1.0, 0.04), mat('manta_desvan', '#3d3a33', 0.95))
for k, (x, y) in enumerate(((-0.3, 1.5), (-0.2, 1.6), (-1.5, -0.2))):
    cilindro('botella_d', (x, y, TZ + 0.035), 0.035, 0.22, mat(f'botella_d{k}', ['#4a6b3a', '#6f8fa3', '#7a4b2a'][k], 0.15))
modelo('cardboard_box_01', (-1.4, -1.0, TZ + 0.035), (0, 0, 0.4), 1.0, asentar=False)
modelo('cardboard_box_01', (1.3, 1.2, TZ + 0.035), (0, 0, 1.2), 0.8, asentar=False)
modelo('vintage_flashlight', (-0.45, 1.2, TZ + 0.05), (0, 0, 1.0), 1.0, asentar=False)
bpy.ops.object.light_add(type='POINT', location=(-0.6, 0.6, TZ + 0.5)); LUZ_DESV = bpy.context.object; LUZ_DESV.data.energy = 0; LUZ_DESV.data.color = (1.0, 0.75, 0.5)
# ---------- puerta del dormitorio (hueco x 0.6…1.5 en y = -2) y pasillo ----------
PUERTA = vacio('puerta', (0.6, -2.0, 0))
caja('puerta_hoja', (0.45, 0, 0), (0.88, 0.04, 2.08), M_BLANCO, padre=PUERTA)
for dz in (0.25, 1.15): caja('puerta_cuarteron', (0.45, -0.025, dz), (0.6, 0.012, 0.75), M_BLANCO, padre=PUERTA)
cilindro('pomo_puerta', (0.8, -0.05, 1.0), 0.028, 0.06, M_POMO, padre=PUERTA).rotation_euler.x = math.pi / 2
cilindro('pomo_puerta2', (0.8, 0.05, 1.0), 0.028, 0.06, M_POMO, padre=PUERTA).rotation_euler.x = -math.pi / 2
for c, s in (((0.56, -2.0, 0), (0.06, 0.12, 2.12)), ((1.54, -2.0, 0), (0.06, 0.12, 2.12)), ((1.05, -2.0, 2.09), (1.04, 0.12, 0.05))):
    caja('marco_puerta', c, s, M_BLANCO)
suelo(caja('pasillo_suelo', (1.05, -3.2, -0.02), (1.6, 2.4, 0.02), M_SUELO)); caja('pasillo_techo', (1.05, -3.2, 2.6), (1.6, 2.4, 0.02), M_TECHO)
for x in (0.24, 1.86): caja('pasillo_pared', (x, -3.2, 0), (0.02, 2.4, 2.6), M_PARED)
caja('pasillo_fondo', (1.05, -4.4, 0), (1.6, 0.02, 2.6), M_PARED)
M_POLI = mat('poli_ropa', '#141a26', 0.8); M_GORRA = mat('poli_gorra', '#0d111a', 0.6)
POLIS = [figura(f'poli{k}', FUERA, math.pi, m_ropa=M_POLI, m_piel=M_PIEL, gorro='gorra', m_gorro=M_GORRA, pose=0, alto=1.8) for k in range(2)]
for p_ in POLIS: p_['asentar'] = 0
LINTERNAS = []
for k in range(2):
    bpy.ops.object.light_add(type='SPOT'); L_ = bpy.context.object; L_.data.energy = 0; L_.data.spot_size = math.radians(22); L_.data.spot_blend = 0.4
    L_.data.color = (0.9, 0.95, 1.0); L_.data.shadow_soft_size = 0.02; LINTERNAS.append(L_)
def apunta(o, desde, hacia): o.location = desde; o.rotation_euler = (Vector(hacia) - Vector(desde)).to_track_quat('-Z', 'Y').to_euler()
# la libreta en el altillo (en Remotion se ve la página)
LIB = vacio('libreta', FUERA)
caja('libreta_tapa', (0, 0, 0), (0.15, 0.21, 0.012), mat('libreta_tapa', '#5b2a22', 0.6), padre=LIB)
caja('libreta_hoja', (0.0, 0.0, 0.012), (0.145, 0.2, 0.004), mat('libreta_hoja', '#e9e2cf', 0.9), padre=LIB)

for _m in ('cuero_fig',):   # el cinturón de la figura no debe brillar
    if _m in bpy.data.materials:
        _b = bpy.data.materials[_m].node_tree.nodes['Principled BSDF']; _b.inputs['Base Color'].default_value = (0.01, 0.01, 0.012, 1); _b.inputs['Roughness'].default_value = 0.95
# ================= planos =================
OJOS = V(0.42, 0.5, MZ + 0.24)
ARMARIO = V(-1.2, AY0, 1.05)
PLANOS = dict(
    # --- final A ---
    a_ojos=dict(dur=4.0, cam=lambda k, t: (OJOS + V(0, 0, -0.05), V(0.02, 0.8, 1.5), 12 + 1.5 * k), f=2.2, foco=0.95, mano=0.004, fija=True, niebla=0.06, bloom=0.8),
    a_techo=dict(dur=5.0, cam=lambda k, t: (OJOS + V(0, 0, -0.05), V(0.35, -0.3, TZ), 15 + 4 * k), f=2.4, foco=2.4, mano=0.004, fija=True, niebla=0.06),
    a_desvan=dict(dur=8.0, cam=lambda k, t: (V(0.4, -0.25, TZ + 0.55), V(-0.9, 0.9, TZ + 0.2), 14), f=2.4, foco=1.7, mano=0.004, fija=True, niebla=0.09),
    a_sirenas=dict(dur=3.0, cam=lambda k, t: (OJOS + V(0, 0, 0.05), V(2.0, 0.4, 1.35), 15), f=2.4, foco=1.8, mano=0.004, fija=True, niebla=0.07),
    a_vacio=dict(dur=6.0, cam=lambda k, t: (V(1.55, -0.9, 1.5), V(-0.2, 1.2, 0.9), 15), f=2.6, foco=2.5, mano=0.004, fija=True, niebla=0.06),
    # --- final B ---
    b_puerta=dict(dur=4.0, cam=lambda k, t: (V(1.12, -1.45, 1.38), V(1.42, -2.0, 1.0), 18), f=2.0, foco=0.65, mano=0.006, fija=True, niebla=0.06),
    b_detras=dict(dur=4.0, cam=lambda k, t: (V(1.25, -1.75, 1.55), V(-0.5, 1.1, 1.0), 15), f=2.4, foco=2.8, mano=0.006, fija=True, niebla=0.07),
    b_policia=dict(dur=4.0, cam=lambda k, t: (V(0.85, -0.6, 1.45), V(1.05, -2.6, 1.35), 16), f=2.4, foco=2.3, mano=0.006, fija=True, niebla=0.08, bloom=1.0),
    b_registro=dict(dur=6.0, cam=lambda k, t: (V(0.25, 0.25, 1.65), V(-1.2, 1.7, 1.95), 15), f=2.4, foco=1.9, mano=0.004, fija=True, niebla=0.09),
)
PL = PLANOS[PLANO]
EDREDON.hide_render = False; TUNEL.hide_render = True

def actualiza(t, k, PL_):
    MOVIL.location = FUERA; LUZ_MOV.data.energy = 0; BRILLO_MOV.data.energy = 0; LUZ_ALT.data.energy = 0; LUZ_DESV.data.energy = 0
    FIG.location = FUERA; FIG_AND.location = FUERA; LIB.location = FUERA
    for p_ in POLIS: p_.location = FUERA
    for L_ in LINTERNAS: L_.data.energy = 0
    for p in (P_IZQ, P_DER, A_IZQ, A_DER): p.rotation_euler.z = 0
    TRAMP.rotation_euler.x = 0; PUERTA.rotation_euler.z = 0
    P_IZQ.rotation_euler.z = -math.radians(85)   # en los dos finales el armario se quedó abierto
    if PLANO == 'a_ojos':      # inclinada sobre tu cama, la cara tapada por el pelo
        FIG.location = V(0.02, 0.86, 0); FIG.rotation_euler.z = math.radians(60)
        A_IZQ.rotation_euler.z = -math.radians(95); LUZ_ALT.data.energy = 14
    elif PLANO == 'a_techo':   # la trampilla del techo, entreabierta: algo de luz arriba
        TRAMP.rotation_euler.x = math.radians(40); LUZ_DESV.data.energy = 40
    elif PLANO == 'a_desvan':  # el desván: colchón, manta, botellas; entra la linterna de la policía por la trampilla
        TRAMP.rotation_euler.x = math.radians(95)
        apunta(LINTERNAS[0], V(0.45, -0.45, TZ + 0.25), V(-0.9, 0.9, TZ + 0.05)); LINTERNAS[0].data.energy = 45
        LUZ_DESV.data.energy = 1.5
    elif PLANO == 'a_sirenas': # la ventana: luces de la policía (Remotion las hace parpadear en rojo/azul)
        VENT.data.color = (0.35, 0.45, 1.0); VENT.data.energy = 120
    elif PLANO == 'a_vacio':   # nadie: el armario y el altillo abiertos, la trampilla abierta
        A_IZQ.rotation_euler.z = -math.radians(95); TRAMP.rotation_euler.x = math.radians(95); LUZ_DESV.data.energy = 3
    elif PLANO == 'b_puerta':  # el pomo de la puerta del dormitorio, que no gira
        pass
    elif PLANO == 'b_detras':  # miras atrás: la sombra de ella junto al armario abierto
        FIG.location = V(-0.55, 0.95, 0); FIG.rotation_euler.z = math.radians(-20)
        A_IZQ.rotation_euler.z = -math.radians(95); LUZ_ALT.data.energy = 14
    elif PLANO == 'b_policia': # la puerta se abre: dos policías con linternas en el pasillo
        PUERTA.rotation_euler.z = math.radians(80)
        for p_, pos in zip(POLIS, (V(0.85, -2.7, 0), V(1.35, -3.2, 0))): p_.location = pos
        apunta(LINTERNAS[0], V(0.95, -2.55, 1.35), V(0.75, -0.5, 1.4)); apunta(LINTERNAS[1], V(1.45, -3.05, 1.3), V(0.4, 0.4, 0.8))
        for L_ in LINTERNAS: L_.data.energy = 60
    elif PLANO == 'b_registro':  # la linterna en el altillo vacío; solo queda la libreta
        A_IZQ.rotation_euler.z = -math.radians(95); A_DER.rotation_euler.z = math.radians(95)
        LIB.location = V(-1.35, 1.65, 2.02); LIB.rotation_euler.z = 0.3
        apunta(LINTERNAS[0], V(0.45, 0.0, 1.75), V(-1.3, 1.7, 2.05)); LINTERNAS[0].data.energy = 70

renderizar(PLANOS, actualiza)
