# Serie «El traductor de casas» (vídeo 52…): la casa de la Parte 3 de «Alguien vive en tu casa» (dormitorio + pasillo) con
# tubería de cobre en el pasillo, tu linterna y tu libreta en el suelo, y la dueña (persona realista de MPFB) al fondo.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_traductor.py -- <salida_dir> [todos | "0"] [escala]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'blender_casa3.py'), encoding='utf-8').read().split('\n# ================= planos =')[0])
from personas import persona

# ---------- tubería de cobre por la pared del pasillo (x = 1.84) con abrazaderas ----------
M_COBRE = mat('cobre', '#9a5a36', 0.35, 1.0)
for z in (0.25, 2.3): caja('tubo', (1.80, -3.2, z - 0.022), (0.045, 2.4, 0.045), M_COBRE)
for y in (-2.4, -3.0, -3.6, -4.2):
    for z in (0.25, 2.3): caja('abrazadera', (1.83, y, z - 0.03), (0.03, 0.03, 0.06), M_POMO)
caja('tubo_v', (1.80, -4.33, 0.25), (0.045, 0.045, 2.05), M_COBRE)
# cuadros, rodapié y lámpara del techo del pasillo
for y, h in ((-2.9, 0.5), (-3.7, 0.35)):
    caja('cuadro', (0.27, y, 1.35), (0.03, h, h * 1.3), mat('marco_cuadro', '#2a1d14', 0.5)); caja('lienzo', (0.29, y, 1.35 + h * 0.08), (0.01, h * 0.8, h * 1.1), mat('lienzo', '#4a4f45', 0.9))
for x in (0.25, 1.85): caja('rodapie', (x, -3.2, 0), (0.025, 2.4, 0.1), M_BLANCO)
# lámpara colgante encendida (puede balancearse)
LAMP = vacio('lampara_piv', (1.05, -3.3, 2.59))
cilindro('cordon', (0, 0, -0.5), 0.005, 0.5, M_POMO, padre=LAMP)
cilindro('pantalla', (0, 0, -0.68), 0.2, 0.18, mat('pantalla', '#c9b48a', 0.6), padre=LAMP, r2=0.06)
esfera('bombilla', (0, 0, -0.62), 0.045, mat_luz('bombilla', '#ffcf8a', 8.0)).parent = LAMP
bpy.ops.object.light_add(type='POINT', location=(0, 0, -0.62)); L_LAMP = bpy.context.object; L_LAMP.parent = LAMP; L_LAMP.data.energy = 30; L_LAMP.data.color = (1, 0.75, 0.45); L_LAMP.data.shadow_soft_size = 0.05
caja('mancha', (1.05, -3.6, 2.585), (0.5, 0.35, 0.004), mat('mancha', '#6b5a44', 1.0))
# consola con lámpara de mesa encendida
caja('consola', (0.45, -3.0, 0), (0.32, 0.8, 0.78), pbr('fine_grained_wood', 1.0, nombre='consola', tinte='#6b4a30', bump=0.2))
cilindro('lamp_base', (0.45, -2.8, 0.78), 0.06, 0.3, M_POMO); cilindro('lamp_pant', (0.45, -2.8, 1.04), 0.14, 0.2, mat_luz('lamp_pant', '#f2c98a', 1.6), r2=0.09)
bpy.ops.object.light_add(type='POINT', location=(0.45, -2.8, 1.1)); L_MESA = bpy.context.object; L_MESA.data.energy = 20; L_MESA.data.color = (1, 0.72, 0.42); L_MESA.data.shadow_soft_size = 0.1
for k in range(3): caja('libro', (0.42, -3.25 + 0.05 * k, 0.78), (0.18, 0.04, 0.24 - 0.03 * k), mat(f'libro{k}', ['#5a2a22', '#26384a', '#4a4a2a'][k], 0.8))
# puerta entreabierta a la izquierda (al fondo) con luz cálida en la habitación de al lado
for o in [o for o in bpy.data.objects if o.name.startswith('pasillo_pared') and o.location.x < 0.5]: bpy.data.objects.remove(o)
for c, sz in (((0.24, -2.7, 0), (0.02, 1.5, 2.6)), ((0.24, -4.33, 0), (0.02, 0.15, 2.6)), ((0.24, -3.85, 2.05), (0.02, 0.8, 0.55))):
    caja('pared_izq_pas', c, sz, M_PARED)
PUERTA_L = vacio('puerta_lado', (0.24, -3.45, 0)); caja('hoja_lado', (0, -0.4, 0), (0.04, 0.8, 2.04), M_BLANCO, padre=PUERTA_L); PUERTA_L.rotation_euler.z = math.radians(-28)
for c, sz in (((-0.7, -3.85, -0.02), (1.9, 1.8, 0.02)), ((-0.7, -3.85, 2.6), (1.9, 1.8, 0.02)), ((-1.65, -3.85, 0), (0.02, 1.8, 2.6)), ((-0.7, -4.75, 0), (1.9, 0.02, 2.6)), ((-0.7, -2.95, 0), (1.9, 0.02, 2.6))):
    caja('habitacion', c, sz, M_PARED)
bpy.ops.object.light_add(type='POINT', location=(-0.9, -4.1, 1.2)); L_HAB = bpy.context.object; L_HAB.data.energy = 70; L_HAB.data.color = (1, 0.7, 0.4)
# ---------- la libreta abierta y la linterna, en el suelo del pasillo ----------
LIB2 = vacio('libreta2', (0.75, -2.95, 0.005)); LIB2.rotation_euler.z = 0.25
caja('lib_tapa', (0, 0, 0), (0.3, 0.21, 0.01), mat('lib_tapa', '#3a1e18', 0.6), padre=LIB2)
caja('lib_hojas', (0, 0, 0.01), (0.29, 0.2, 0.008), mat('lib_hojas', '#e6dcc4', 0.9), padre=LIB2)
caja('lib_lomo', (0, 0, 0.018), (0.004, 0.2, 0.002), mat('lib_lomo', '#2a1a14', 0.8), padre=LIB2)
BOLI = cilindro('boli', (0.62, -3.12, 0.007), 0.005, 0.14, mat('boli', '#101010', 0.3)); BOLI.rotation_euler = (math.pi / 2, 0, 0.9)
LINT_O = cilindro('linterna_obj', (0.95, -3.2, 0.02), 0.02, 0.18, mat('linterna', '#1b1b1b', 0.4, 0.6)); LINT_O.rotation_euler = (math.pi / 2, 0, -0.4)
bpy.ops.object.light_add(type='SPOT'); FOCO = bpy.context.object; FOCO.data.spot_size = math.radians(40); FOCO.data.spot_blend = 0.5; FOCO.data.color = (1, 0.92, 0.8); FOCO.data.shadow_soft_size = 0.02
# ---------- la dueña: bata y pelo corto, al fondo del pasillo ----------
TRAD = persona('traductor', FUERA, 0.0, sexo=1.0, edad=0.55, peso=0.45, alto=0.65, piel='middleage_caucasian_male', pelo='short02', ropa=['male_elegantsuit01', 'shoes02', 'fedora01'])
DUENA = persona('duena', FUERA, 0.0, sexo=0.0, edad=0.75, peso=0.55, alto=0.4, piel='old_caucasian_female', pelo='bob02', ropa=['female_elegantsuit01', 'shoes01'])

# ================= planos =================
SENTADO = V(1.05, -2.55, 0.85)   # sentado en el suelo del pasillo
CAE0 = V(0.86, -2.86, 0.6)
PLANOS = dict(
    pasillo=dict(dur=4, cam=lambda k, t: (SENTADO + V(0.1, 0.2, 0.15), V(0.9, -4.4, 1.0), 15), f=2.4, foco=1.8, mano=0.003, fija=True, niebla=0.08, bloom=0.8),
    hombro=dict(dur=4, cam=lambda k, t: (V(1.38, -2.12, 1.66), V(0.95, -4.1, 1.25), 18), f=2.0, foco=0.75, mano=0.003, fija=True, niebla=0.08, bloom=0.8),
    tuberia=dict(dur=4, cam=lambda k, t: (V(1.45, -2.6, 0.55), V(1.8, -3.8, 0.28), 22), f=2.0, foco=1.0, mano=0.003, fija=True, niebla=0.06),
    libreta=dict(dur=4, cam=lambda k, t: (V(0.8, -2.72, 0.5), V(0.74, -2.98, 0.0), 26), f=2.2, foco=0.53, mano=0.003, fija=True, niebla=0.03),
    boli=dict(dur=1.4, cam=lambda k, t: (V(1.3, -2.55, 0.16), V(0.84, -2.92, 0.1), 24), f=2.0, foco=0.5, mano=0.002, niebla=0.03, tipo='anim'),
    golpe=dict(dur=2.6, cam=lambda k, t: (SENTADO + V(-0.05, 0, 0.1), V(1.05, -3.3, 2.0), 18), f=2.4, foco=1.2, mano=0.006, niebla=0.08, bloom=0.8, tipo='anim'),
    duena=dict(dur=4, cam=lambda k, t: (SENTADO + V(-0.1, 0, 0.35), V(1.05, -4.05, 1.5), 34), f=2.4, foco=1.55, mano=0.003, fija=True, niebla=0.08, bloom=0.8),
    duena2=dict(dur=4, cam=lambda k, t: (SENTADO + V(-0.1, 0, 0.35), V(1.05, -4.05, 1.55), 40), f=2.4, foco=1.55, mano=0.003, fija=True, niebla=0.08, bloom=0.8),
)
PL = PLANOS[PLANO]

def actualiza(t, k, PL_):
    MOVIL.location = FUERA; LUZ_MOV.data.energy = 0; BRILLO_MOV.data.energy = 0; LUZ_ALT.data.energy = 0; LUZ_DESV.data.energy = 0
    FIG.location = FUERA; FIG_AND.location = FUERA; LIB.location = FUERA
    for p_ in POLIS: p_.location = FUERA
    for L_ in LINTERNAS: L_.data.energy = 0
    DUENA.location = FUERA; TRAD.location = FUERA; PUERTA.rotation_euler.z = 0; LAMP.rotation_euler = (0, 0, 0)
    def foco(hacia, e): FOCO.location = LINT_O.location + V(0, 0, 0.03); FOCO.rotation_euler = (Vector(hacia) - FOCO.location).to_track_quat('-Z', 'Y').to_euler(); FOCO.data.energy = e
    foco(V(1.1, -4.4, 0.8), 35)
    if PLANO == 'tuberia': foco(V(1.82, -3.6, 0.6), 40)
    elif PLANO == 'libreta': FOCO.location = V(0.95, -2.75, 0.55); FOCO.rotation_euler = (V(0.74, -2.98, 0) - FOCO.location).to_track_quat('-Z', 'Y').to_euler(); FOCO.data.energy = 18
    elif PLANO == 'boli':   # se te cae el bolígrafo: cae, rebota y rueda
        g = 9.8; tc = math.sqrt(2 * (CAE0.z - 0.007) / g)
        if t < tc: z = CAE0.z - 0.5 * g * t * t; xy = 0.0
        else: u = t - tc; z = 0.007 + max(0.0, 0.08 * math.sin(min(u, 0.25) / 0.25 * math.pi)) * math.exp(-u * 3); xy = min(u, 0.9) * 0.12
        BOLI.location = V(CAE0.x - xy * 0.6, CAE0.y + xy, z); BOLI.rotation_euler = (math.pi / 2, 0, 0.9 + t * 4.0)
        FOCO.location = V(1.1, -2.6, 0.7); FOCO.rotation_euler = (V(0.85, -2.9, 0.05) - FOCO.location).to_track_quat('-Z', 'Y').to_euler(); FOCO.data.energy = 40
    elif PLANO == 'golpe':  # la casa golpea: la lámpara se balancea
        u = max(0.0, t - 0.3); LAMP.rotation_euler.x = 0.22 * math.exp(-u * 0.7) * math.sin(u * 4.2)
    elif PLANO == 'hombro':
        TRAD.location = V(1.0, -2.55, 0); TRAD.rotation_euler.z = 0.1
        DUENA.location = V(0.95, -4.1, 0); DUENA.rotation_euler.z = math.pi
    elif PLANO in ('duena', 'duena2'):
        DUENA.location = V(1.05, -4.05, 0); DUENA.rotation_euler.z = math.pi; foco(V(1.05, -4.0, 1.4), 45)
        cab = DUENA.pose.bones['head']; cab.rotation_mode = 'XYZ'; cab.rotation_euler.x = -0.2 if PLANO == 'duena2' else 0.0
        nk = DUENA.pose.bones['neck02']; nk.rotation_mode = 'XYZ'; nk.rotation_euler.x = -0.08 if PLANO == 'duena2' else 0.0
    elif PLANO == 'pasillo': DUENA.location = V(1.2, -4.15, 0); DUENA.rotation_euler.z = math.pi + 0.15

renderizar(PLANOS, actualiza)
