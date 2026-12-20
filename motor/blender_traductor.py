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
cilindro('pantalla', (0, 0, -0.68), 0.2, 0.18, mat_luz('pantalla', '#f0c890', 0.9), padre=LAMP, r2=0.06)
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
# ---------- molduras de techo en el pasillo y marco de la puerta lateral ----------
for x in (0.27, 1.83): caja('moldura', (x, -3.2, 2.5), (0.06, 2.4, 0.1), M_BLANCO)
caja('moldura_f', (1.05, -4.37, 2.5), (1.6, 0.06, 0.1), M_BLANCO)
for c, sz in (((0.26, -3.43, 0), (0.05, 0.05, 2.1)), ((0.26, -4.27, 0), (0.05, 0.05, 2.1)), ((0.26, -3.85, 2.05), (0.05, 0.9, 0.06))): caja('marco_lado', c, sz, M_BLANCO)
# ---------- plano animado continuo: la dueña pregunta, la casa golpea, ella reacciona ----------
ESC_T = dict(dice=1.6, arriba=2.65, golpe=3.35, baja=4.7, mira=9.2)
CARA = V(1.05, -4.05, 1.52); LAMPV = V(1.05, -3.3, 1.95)
def cam_escena(k, t):
    base = SENTADO + V(-0.1, 0, 0.35)
    sube = sm(ESC_T['arriba'] - 0.05, ESC_T['arriba'] + 0.6, t) * (1 - sm(ESC_T['baja'], ESC_T['baja'] + 0.8, t))
    obj = CARA.lerp(LAMPV, sube) + V(0, 0, -0.08 * sm(ESC_T['baja'], ESC_T['baja'] + 0.8, t))
    g = max(0.0, 1 - abs(t - ESC_T['golpe'] - 0.1) / 0.5)
    obj = obj + V(0.03 * math.sin(t * 37) * g, 0, 0.03 * math.sin(t * 29) * g)
    lente = 30 - 8 * sube + 10 * sm(6.4, 13.5, t)
    return (base + V(0, -0.12 * sm(6.4, 13.5, t), 0), obj, lente)
PLANOS['escena'] = dict(dur=13.9, cam=cam_escena, f=2.0, foco=1.5, mano=0.006, niebla=0.08, bloom=0.8, tipo='anim')
# ---------- plano POV junto a la puerta: solo se ve la sombra de la dueña ----------
POV0 = V(0.62, -2.95, 1.15)
def cam_sombra(k, t):
    T_ = ESC_T
    suelo = V(1.05, -3.95, 0.0); muro = V(1.75, -3.95, 0.85)
    obj = suelo.lerp(muro, sm(0.6, T_['dice'], t))
    sube = sm(T_['golpe'] - 0.05, T_['golpe'] + 0.45, t) * (1 - sm(T_['golpe'] + 1.3, T_['golpe'] + 2.1, t))
    obj = obj.lerp(LAMPV, sube)
    g = max(0.0, 1 - abs(t - T_['golpe'] - 0.1) / 0.5)
    resp = V(0.004 * math.sin(t * 1.3), 0, 0.006 * math.sin(t * 1.9))
    obj = obj + V(0.03 * math.sin(t * 37) * g, 0, 0.03 * math.sin(t * 29) * g) + resp
    empuje = sm(6.3, 13.5, t)
    return (POV0 + V(0.2 * empuje, -0.2 * empuje, -0.05 * empuje) + resp, obj, 15 + 3 * empuje)
PLANOS['sombra'] = dict(dur=13.9, cam=cam_sombra, f=5.6, foco=1.4, mano=0.005, niebla=0.06, bloom=0.5, tipo='anim')
# ---------- portada POV: la silueta de la dueña en el marco de la puerta, a contraluz ----------
PLANOS['portada'] = dict(dur=1, cam=lambda k, t: (V(0.75, -2.3, 1.6), V(1.85, -3.95, 1.05), 18), f=5.6, foco=1.6, mano=0.0, fija=True, niebla=0.10, niebla_color='#1a2238', bloom=0.9)
PLANOS['pared'] = dict(dur=4, cam=lambda k, t: (V(1.2, -2.62, 1.45), V(0.24, -2.75, 1.5), 22), f=4.0, foco=0.95, mano=0.002, fija=True, niebla=0.03)
# ---------- los tres sonidos, cada uno en su objeto: tabla que cruje, tubería que vibra, pasos en el techo ----------
TABLA = vacio('tabla_piv', (1.25, -3.0, 0.0))
caja('tabla', (0, -0.5, 0.0), (0.14, 1.0, 0.012), M_SUELO, padre=TABLA)
M_POLVO = mat_luz('polvo', '#d9cdb4', 0.15)
POLVO = [esfera('polvo', FUERA, 0.0018 + 0.0012 * (i % 3), M_POLVO, 2) for i in range(36)]
TUBOS = [o for o in bpy.data.objects if o.name.startswith(('tubo', 'abrazadera'))]
TUBO0 = {o.name: o.location.copy() for o in TUBOS}
def polvo(base, t0, t, sube=False, ancho=0.12, n=12, off=0):
    for i in range(n):
        p_ = POLVO[off + i]; u = t - t0 - (i % 4) * 0.03
        if u < 0 or u > 2.2: continue
        a_ = i * 2.39; r_ = ancho * (0.3 + (i * 37 % 10) / 14)
        dz = (0.05 + 0.18 * min(u, 1.2)) if sube else -(0.6 * u + 1.2 * u * u)
        p_.location = base + V(math.cos(a_) * r_ * min(1, u * 3), math.sin(a_) * r_ * min(1, u * 3), dz)
PLANOS['tabla'] = dict(dur=5.4, cam=lambda k, t: (V(1.62, -2.6, 0.32), V(1.25, -3.45, 0.0), 30), f=2.8, foco=0.75, mano=0.003, niebla=0.05, tipo='anim')
PLANOS['tubo'] = dict(dur=4.4, cam=lambda k, t: (V(1.35, -2.75, 0.62), V(1.8, -3.25, 0.25), 32), f=2.8, foco=0.75, mano=0.003, niebla=0.05, tipo='anim')
PLANOS['pisadas'] = dict(dur=2.8, cam=lambda k, t: (V(1.1, -2.6, 1.0), V(1.2, -3.6, 2.6), 22), f=2.8, foco=1.6, mano=0.004, niebla=0.06, tipo='anim')
PL = PLANOS[PLANO]

def actualiza(t, k, PL_):
    MOVIL.location = FUERA; LUZ_MOV.data.energy = 0; BRILLO_MOV.data.energy = 0; LUZ_ALT.data.energy = 0; LUZ_DESV.data.energy = 0
    FIG.location = FUERA; FIG_AND.location = FUERA; LIB.location = FUERA
    for p_ in POLIS: p_.location = FUERA
    for L_ in LINTERNAS: L_.data.energy = 0
    for p_ in POLVO: p_.location = FUERA
    DUENA.location = FUERA; TRAD.location = FUERA; PUERTA.rotation_euler.z = 0; LAMP.rotation_euler = (0, 0, 0); L_LAMP.data.energy = 30; L_HAB.location = V(-0.9, -4.1, 1.2); L_HAB.data.energy = 70; L_MESA.data.energy = 20; PUERTA_L.rotation_euler.z = math.radians(-28)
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
        TRAD.location = V(1.0, -2.55, 0); TRAD.rotation_euler.z = 0.1; FOCO.data.energy = 0
    elif PLANO in ('duena', 'duena2'):
        DUENA.location = V(1.05, -4.05, 0); DUENA.rotation_euler.z = math.pi; foco(V(1.05, -4.0, 1.4), 45)
        cab = DUENA.pose.bones['head']; cab.rotation_mode = 'XYZ'; cab.rotation_euler.x = -0.2 if PLANO == 'duena2' else 0.0
        nk = DUENA.pose.bones['neck02']; nk.rotation_mode = 'XYZ'; nk.rotation_euler.x = -0.08 if PLANO == 'duena2' else 0.0
    elif PLANO == 'pared':
        FOCO.data.energy = 0; L_MESA.data.energy = 28
        for o_ in bpy.data.objects:
            if (o_.name.startswith('cuadro') or o_.name.startswith('lienzo')) and o_.location.x < 0.5: o_.hide_render = True
    elif PLANO == 'tabla':   # un crujido largo: la tabla se hunde y suelta polvo
        FOCO.data.energy = 0
        u = max(0.0, t - 0.25); TABLA.rotation_euler.x = -0.035 * math.sin(min(u, 1.2) / 1.2 * math.pi) * (1 + 0.15 * math.sin(u * 40))
        polvo(V(1.25, -3.5, 0.01), 0.3, t, sube=True, n=14)
    elif PLANO == 'tubo':    # dos golpes: la tubería vibra y caen motas de las abrazaderas
        FOCO.location = V(1.3, -2.7, 0.9); FOCO.rotation_euler = (V(1.8, -3.25, 0.25) - FOCO.location).to_track_quat('-Z', 'Y').to_euler(); FOCO.data.energy = 25
        v_ = sum(math.exp(-(t - g_) * 6) * math.sin((t - g_) * 70) for g_ in (0.25, 0.6) if t > g_)
        for o_ in TUBOS: o_.location = TUBO0[o_.name] + V(0.006 * v_, 0, 0.003 * v_)
        polvo(V(1.8, -3.0, 0.3), 0.25, t, n=8); polvo(V(1.8, -3.6, 0.3), 0.6, t, n=8, off=8)
    elif PLANO == 'pisadas': # tres pasos encima: cae polvo del techo y la lámpara tiembla
        FOCO.data.energy = 0
        for j_, g_ in enumerate((0.2, 0.55, 0.9)): polvo(V(1.2, -3.4 - 0.35 * j_, 2.58), g_, t, n=10, off=10 * j_, ancho=0.2)
        v_ = sum(math.exp(-(t - g_) * 4) * math.sin((t - g_) * 25) for g_ in (0.2, 0.55, 0.9) if t > g_); LAMP.rotation_euler.x = 0.03 * v_
    elif PLANO == 'sombra':
        T_ = ESC_T
        x = -1.35 + 1.05 * sm(0.0, 1.35, t) - 0.18 * sm(T_['golpe'] + 0.05, T_['golpe'] + 0.45, t)
        paso = (sm(0.0, 1.35, t) - sm(1.3, 1.45, t)) if t < 1.45 else 0
        DUENA.location = V(x, -3.85 + 0.03 * math.sin(t * 7) * paso, 0.025 * abs(math.sin(t * 7)) * paso)
        DUENA.rotation_euler.z = -math.pi / 2 + 0.12 * sm(T_['dice'] - 0.2, T_['dice'] + 0.3, t) * (1 - sm(T_['golpe'], T_['golpe'] + 0.3, t))
        b_ = DUENA.pose.bones
        for nm in ('head', 'neck02'): b_[nm].rotation_mode = 'XYZ'
        b_['head'].rotation_euler = (-0.3 * sm(T_['golpe'], T_['golpe'] + 0.35, t), 0, 0.2 * sm(T_['dice'] - 0.2, T_['dice'] + 0.3, t))
        PUERTA_L.rotation_euler.z = math.radians(-80)
        L_HAB.location = V(-1.6, -3.85, 1.5); L_HAB.data.energy = 200; L_HAB.data.shadow_soft_size = 0.04
        L_MESA.data.energy = 8; FOCO.data.energy = 0
        u = max(0.0, t - T_['golpe']); LAMP.rotation_euler.x = 0.2 * math.exp(-u * 0.6) * math.sin(u * 4.2) if t > T_['golpe'] else 0
        parp = 1.0 if t < T_['golpe'] or t > T_['golpe'] + 1.2 else (0.25 if int(t * 14) % 3 == 0 else 1.0)
        L_LAMP.data.energy = 18 * parp; L_HAB.data.energy *= (0.6 + 0.4 * parp)
    elif PLANO == 'escena':
        T_ = ESC_T; foco(V(1.05, -4.0, 1.4), 45)
        atras = 0.25 * sm(T_['golpe'] + 0.05, T_['golpe'] + 0.5, t)
        DUENA.location = V(1.05, -4.05 - atras, 0); DUENA.rotation_euler.z = math.pi
        resp = math.sin(t * (1.7 + 1.3 * sm(T_['golpe'], T_['golpe'] + 1, t)))
        arriba_c = sm(T_['golpe'], T_['golpe'] + 0.35, t) * (1 - sm(T_['mira'], T_['mira'] + 1.2, t))
        ladea = 0.12 * sm(T_['dice'] - 0.2, T_['dice'] + 0.3, t) * (1 - sm(T_['arriba'], T_['arriba'] + 0.4, t))
        b_ = DUENA.pose.bones
        for nm in ('head', 'neck02', 'spine03', 'spine05'): b_[nm].rotation_mode = 'XYZ'
        b_['head'].rotation_euler = (-0.32 * arriba_c + 0.015 * resp, 0, ladea)
        b_['neck02'].rotation_euler = (-0.12 * arriba_c, 0, 0)
        b_['spine03'].rotation_euler = (0.012 * resp - 0.06 * sm(T_['golpe'], T_['golpe'] + 0.3, t) * (1 - sm(T_['golpe'] + 0.3, T_['golpe'] + 1.5, t)), 0, 0)
        b_['spine05'].rotation_euler = (0.008 * resp, 0, 0)
        u = max(0.0, t - T_['golpe']); LAMP.rotation_euler.x = 0.2 * math.exp(-u * 0.6) * math.sin(u * 4.2) if t > T_['golpe'] else 0
        parp = 1.0 if t < T_['golpe'] or t > T_['golpe'] + 1.2 else (0.25 if int(t * 14) % 3 == 0 else 1.0)
        L_LAMP.data.energy = 30 * parp
    elif PLANO == 'pasillo': FOCO.data.energy = 0
    elif PLANO == 'portada':   # silueta en la puerta: el cuarto de al lado muy iluminado detrás, el pasillo casi a oscuras
        DUENA.location = V(0.55, -3.85, 0); DUENA.rotation_euler.z = -math.pi / 2   # no se ve: solo su sombra, proyectada en la pared del pasillo
        for o_ in [DUENA] + list(DUENA.children_recursive): o_.visible_camera = False; o_.visible_glossy = False
        for o_ in bpy.data.objects:
            if o_.name.startswith(('cuadro', 'lienzo')) and o_.location.y < -3.4: o_.location.z = -50
        PUERTA_L.rotation_euler.z = math.radians(-95)
        L_HAB.location = V(-1.5, -3.85, 1.6); L_HAB.data.energy = 900; L_HAB.data.color = (1, 0.62, 0.22); L_HAB.data.shadow_soft_size = 0.03
        L_LAMP.data.energy = 2; L_MESA.data.energy = 0; FOCO.data.energy = 0

if PLANO == 'portada':   # recortes ámbar por detrás de la silueta y un relleno frío muy suave que dibuja el marco de la puerta
    from cortos_comun import luz_area, AMBAR, CIAN
    luz_area((0.6, -2.4, 2.4), (1.85, -3.3, 1.9), CIAN, 4, 0.6)
    from cortos_comun import calco_ojo, mat_ojo   # el ojo arañado en la pared, junto a la puerta
    calco_ojo((1.838, -3.3, 1.72), 0.28, (-1, 0, 0), mat_ojo('ojo_aranado', '#d8c8b0', rough=0.9))
renderizar(PLANOS, actualiza)
