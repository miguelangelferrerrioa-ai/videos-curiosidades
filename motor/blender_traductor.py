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
cilindro('lampara', (1.05, -3.3, 2.5), 0.16, 0.1, mat('lampara', '#d9d2c3', 0.4)); cilindro('cable_l', (1.05, -3.3, 2.58), 0.006, 0.02, M_POMO)
caja('mancha', (1.05, -3.6, 2.585), (0.5, 0.35, 0.004), mat('mancha', '#6b5a44', 1.0))
# ---------- la libreta abierta y la linterna, en el suelo del pasillo ----------
LIB2 = vacio('libreta2', (0.75, -2.95, 0.005)); LIB2.rotation_euler.z = 0.25
caja('lib_tapa', (0, 0, 0), (0.3, 0.21, 0.01), mat('lib_tapa', '#3a1e18', 0.6), padre=LIB2)
caja('lib_hojas', (0, 0, 0.01), (0.29, 0.2, 0.008), mat('lib_hojas', '#e6dcc4', 0.9), padre=LIB2)
caja('lib_lomo', (0, 0, 0.018), (0.004, 0.2, 0.002), mat('lib_lomo', '#2a1a14', 0.8), padre=LIB2)
cilindro('boli', (0.62, -3.12, 0.007), 0.005, 0.14, mat('boli', '#101010', 0.3)).rotation_euler = (math.pi / 2, 0, 0.9)
LINT_O = cilindro('linterna_obj', (0.95, -3.2, 0.02), 0.02, 0.18, mat('linterna', '#1b1b1b', 0.4, 0.6)); LINT_O.rotation_euler = (math.pi / 2, 0, -0.4)
bpy.ops.object.light_add(type='SPOT'); FOCO = bpy.context.object; FOCO.data.spot_size = math.radians(40); FOCO.data.spot_blend = 0.5; FOCO.data.color = (1, 0.92, 0.8); FOCO.data.shadow_soft_size = 0.02
# ---------- la dueña: bata y pelo corto, al fondo del pasillo ----------
DUENA = persona('duena', FUERA, 0.0, sexo=0.0, edad=0.75, peso=0.55, alto=0.4, piel='old_caucasian_female', pelo='bob02', ropa=['female_elegantsuit01', 'shoes01'])

# ================= planos =================
SENTADO = V(1.05, -2.55, 0.85)   # sentado en el suelo del pasillo, la espalda contra la puerta del dormitorio
PLANOS = dict(
    pasillo=dict(dur=4, cam=lambda k, t: (SENTADO, V(1.1, -4.4, 0.95), 16), f=2.4, foco=1.8, mano=0.003, fija=True, niebla=0.08, bloom=0.8),
    techo=dict(dur=4, cam=lambda k, t: (SENTADO + V(0, -0.2, 0), V(1.05, -3.3, 2.6), 15), f=2.4, foco=1.0, mano=0.003, fija=True, niebla=0.08),
    tuberia=dict(dur=4, cam=lambda k, t: (V(1.45, -2.6, 0.55), V(1.8, -3.8, 0.28), 22), f=2.0, foco=1.0, mano=0.003, fija=True, niebla=0.06),
    libreta=dict(dur=4, cam=lambda k, t: (V(0.8, -2.72, 0.5), V(0.74, -2.98, 0.0), 26), f=2.2, foco=0.53, mano=0.003, fija=True, niebla=0.03),
    duena=dict(dur=4, cam=lambda k, t: (SENTADO + V(-0.1, 0, 0.35), V(1.05, -4.05, 1.5), 34), f=2.4, foco=1.55, mano=0.003, fija=True, niebla=0.08, bloom=0.8),
)
PL = PLANOS[PLANO]

def actualiza(t, k, PL_):
    MOVIL.location = FUERA; LUZ_MOV.data.energy = 0; BRILLO_MOV.data.energy = 0; LUZ_ALT.data.energy = 0; LUZ_DESV.data.energy = 0
    FIG.location = FUERA; FIG_AND.location = FUERA; LIB.location = FUERA
    for p_ in POLIS: p_.location = FUERA
    for L_ in LINTERNAS: L_.data.energy = 0
    DUENA.location = FUERA; PUERTA.rotation_euler.z = 0
    # tu linterna, en el suelo, apunta al fondo del pasillo
    def foco(hacia, e): FOCO.location = LINT_O.location + V(0, 0, 0.03); FOCO.rotation_euler = (Vector(hacia) - FOCO.location).to_track_quat('-Z', 'Y').to_euler(); FOCO.data.energy = e
    foco(V(1.1, -4.4, 0.8), 45)
    if PLANO == 'techo': foco(V(1.05, -3.4, 2.6), 45)
    elif PLANO == 'tuberia': foco(V(1.82, -3.6, 0.6), 40)
    elif PLANO == 'libreta': FOCO.location = V(0.95, -2.75, 0.55); FOCO.rotation_euler = (V(0.74, -2.98, 0) - FOCO.location).to_track_quat('-Z', 'Y').to_euler(); FOCO.data.energy = 18
    elif PLANO == 'duena': DUENA.location = V(1.05, -4.05, 0); DUENA.rotation_euler.z = math.pi; foco(V(1.05, -4.0, 1.4), 45)
    elif PLANO == 'pasillo': DUENA.location = V(1.15, -4.15, 0); DUENA.rotation_euler.z = math.pi + 0.15

renderizar(PLANOS, actualiza)
