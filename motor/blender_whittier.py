# Vídeo 36 «Whittier: el pueblo que vive en un solo edificio» (Alaska) — Blender cine, cámara documental.
# Franja llana entre el fiordo (Passage Canal, y>60) y montañas nevadas; la torre Begich (14 plantas), el colegio enfrente
# unido por un túnel, el puerto, y al oeste la boca del túnel Anton Anderson (un carril, coches y tren por turnos).
# Estados: hoy de día, la construcción en los años 50 (cuartel), corte de la torre, túnel del colegio, la noche que cierra.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

random.seed(272)
NOCHE = PLANO in ('noche', 'final')
EPOCA = PLANO == 'cuartel'
if NOCHE:
    hdri('rogland_clear_night', 1.0, rot=1.0); niebla(0.0012, '#22304a')
else:
    L_ = {'gancho': (9, 150, 3.4, (1.0, 0.85, 0.7)), 'boca': (14, 100, 3.6, (1.0, 0.86, 0.72)), 'montana': (14, 100, 3.6, (1.0, 0.86, 0.72))}.get(PLANO, (16, 170, 3.6, (1.0, 0.92, 0.84)))
    hdri('rural_winter_roadside', 0.8, rot=1.5, sol=L_)
    niebla(0.0012, '#c9d4de')

M_NIEVE = pbr('snow_02', 4, respaldo='#e6ecf3')
M_ROCA = mat_ladera('aerial_rocks_02', 'snow_02', 40.0, 6.0, 0.72)
M_AGUA = mat_liquido('agua', '#16323a', 0.04, 0.05, 0.25, 0.25, c2='#24464f')
M_HORM = pbr('concrete_tile_facade', 4, tinte='#ffffff', respaldo='#d8d0c0')
M_HORM2 = pbr('factory_wall', 4, tinte='#c0c4c8', respaldo='#9a9da2')
M_AZULT = mat('azul_torre', '#3a5a7a', 0.6)
M_VIDRIO = mat('vidrio', '#1a2028', 0.12)
M_LUZV = mat_luz('luzv', '#ffcf8a', 3.5 if NOCHE else 0.0)
M_ASF = pbr('asphalt_snow', 5, respaldo='#45454a')
M_VIA = mat('via', '#4a4440', 0.5, 0.7)
M_TREN_A = mat('tren_azul', '#1f3f7a', 0.5); M_TREN_Y = mat('tren_amar', '#e8b32a', 0.5)
M_OLIVA = mat('oliva', '#4b5230', 0.8); M_GRUA = mat('grua', '#c9a227', 0.6, 0.4)
M_ROJO = mat_luz('semaforo_rojo', '#ff2a1a', 8); M_VERDE = mat_luz('semaforo_verde', '#2aff5a', 8)
M_NEGRO = mat('negro', '#050505', 1.0)
M_TUNEL = mat_luz('tunel_col', '#ffd23f', 6)
M_ABETO = mat_ruido('abeto', '#1d3324', '#2f4a32', 1.5, 0.9, 0.3, aleatorio=True)
M_TRONCO = mat('tronco', '#3a2c22', 0.9)
SALAS = [mat_luz(f'sala{k}', c, 1.1) for k, c in enumerate(('#ffcf8a', '#9fd3ff', '#ffd23f', '#ff9a6a', '#b8ffb0', '#f2f2f2'))]

# ---------- terreno: fiordo al norte, montañas al sur, al oeste y al otro lado del agua ----------
def alt(x, y):
    n = noise.noise(Vector((x * 0.003, y * 0.003, 0.5))); n2 = noise.noise(Vector((x * 0.012, y * 0.012, 2.0)))
    z = -6 * sm(40, 70, y)                                          # orilla del fiordo
    z += (700 + 220 * n) * sm(-110, -650, y) * (1 + 0.15 * n2)      # montaña al sur (Maynard Mountain)
    z += (650 + 200 * n) * sm(-572, -700, x) * sm(60, -120, y)     # montaña al oeste (boca del túnel)
    z += (900 + 250 * n) * sm(900, 1500, y)                         # montañas al otro lado del fiordo
    z += (500 + 150 * n) * sm(700, 1400, x)                         # cierre del valle al este
    return z
terreno('terreno', 5000, 320, alt, M_ROCA)
bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 2500, -0.5)); bpy.context.object.data.materials.append(M_AGUA)
caja('llano_nieve', (100, -15, -0.2), (1300, 150, 0.25), M_NIEVE)
caja('carretera', (-180, -40, 0.06), (900, 7, 0.06), M_ASF); caja('calle', (0, -22, 0.06), (220, 6, 0.06), M_ASF)
for dy in (-1.0, 1.0): caja('carril', (-180, -48 + dy * 0.75, 0.1), (900, 0.12, 0.12), M_VIA)
rnd = random.Random(5)
# árboles REALES (regla 2026-12-14: nada de conos): abetos y pinos de Poly Haven con la malla compartida
bosque(('fir_tree_01', 'pine_tree_01', 'fir_sapling'), ((-900, 900), (-420, -90)), 220 if QUE != 'todos' else 140, alt, rnd, (0.8, 1.4), max_alt=380)
bosque(('fir_tree_01', 'pine_tree_01'), ((-120, 120), (-85, -66)), 18, alt, rnd, (0.9, 1.2))

# ---------- la torre Begich: 14 plantas, una losa con dos alas escalonadas ----------
PLANTA = 3.0; NP = 14
TORRE = vacio('torre', (0, 0, 0))
CAPAS = []   # (número de planta, objetos) para la construcción
FACHADA_N = []   # paneles de la cara frontal (y<0), que se quitan en el corte
def ala(x0, ancho, fondo, plantas):
    for p in range(plantas):
        objs = []
        z = 0.4 + p * PLANTA
        objs.append(caja('losa', (x0, 0, z), (ancho, fondo, 0.35), M_HORM, padre=TORRE))
        for lado in (-1, 1):
            f = caja('fachada', (x0, lado * fondo / 2, z + 0.35), (ancho, 0.3, PLANTA - 0.35), M_HORM, padre=TORRE); objs.append(f)
            if lado < 0: FACHADA_N.append(f)
            n = int(ancho / 3.0)
            for c in range(n):
                u = x0 - ancho / 2 + (c + 0.5) * ancho / n
                v = caja('vent', (u, lado * (fondo / 2 + 0.17), z + 1.1), (1.6, 0.08, 1.3), M_LUZV if (NOCHE and rnd.random() < 0.55) else M_VIDRIO, padre=TORRE)
                objs.append(v)
                if lado < 0: FACHADA_N.append(v)
        for lado in (-1, 1): objs.append(caja('testero', (x0 + lado * ancho / 2, 0, z + 0.35), (0.3, fondo, PLANTA - 0.35), M_HORM, padre=TORRE))
        # salas interiores de colores (solo se ven en el corte)
        for c in range(4):
            s = caja('sala', (x0 - ancho / 2 + (c + 0.5) * ancho / 4, 0.5, z + 0.36), (ancho / 4 - 0.6, fondo - 2, PLANTA - 0.8), SALAS[(p + c) % len(SALAS)], padre=TORRE); s['sala'] = 1; objs.append(s)
        CAPAS.append((p, objs))
    CAPAS[-1][1].append(caja('cubierta', (x0, 0, 0.4 + plantas * PLANTA), (ancho + 0.4, fondo + 0.4, 0.5), M_AZULT, padre=TORRE))
    CAPAS[-1][1].append(caja('franja', (x0, -fondo / 2 - 0.2, 0.4 + plantas * PLANTA - 0.6), (ancho, 0.1, 0.6), M_AZULT, padre=TORRE))
M_MARCO = mat('marco', '#2c3440', 0.45, 0.6); M_CORNISA = pbr('concrete', 3, tinte='#b8bcc0', respaldo='#b0b0b0')
if PLANO in ('cuartel', 'corte'):
    ala(0, 33, 17, NP); ala(-27, 21, 15, 11); ala(24, 15, 14, 8)
else:   # fachadas con ventanas hundidas, marcos, alféizares, impostas y cornisa (motor/blender_base.edificio)
    for nom, x0, an, fo, pl in (('torre_c', 0, 33, 17, NP), ('torre_o', -27, 21, 15, 11), ('torre_e', 24, 15, 14, 8)):
        edificio(nom, (x0, 0, 0.4), an, fo, pl, M_HORM, M_VIDRIO, M_MARCO, M_CORNISA, PLANTA, 3.0, m_luz=M_LUZV, p_luz=0.55 if NOCHE else 0.0, rnd=rnd, padre=TORRE)
        caja(nom + '_franja', (x0, -fo / 2 - 0.5, 0.4 + pl * PLANTA - 0.2), (an + 0.9, 0.12, 0.75), M_AZULT, padre=TORRE)
caja('zocalo', (-3, 0, 0), (82, 19, 0.5), M_HORM2, padre=TORRE)
# colegio enfrente (al sur), unido por un túnel enterrado
COLE = vacio('colegio', (0, -62, 0))
edificio('cole', (0, 0, 0), 46, 20, 2, M_HORM2, M_VIDRIO, M_MARCO, M_CORNISA, 3.4, 4.0, m_luz=M_LUZV, p_luz=0.8 if NOCHE else 0, rnd=rnd, padre=COLE)
TUNEL_COL = caja('tunel_colegio', (0, -31, 0.15), (3.0, 44, 0.2), M_TUNEL)   # el recorrido brilla en el plano «colegio»
# puerto y otros edificios (el Buckner abandonado, naves)
edificio('buckner', (330, -30, 0), 70, 22, 6, M_HORM2, M_NEGRO, M_MARCO, M_CORNISA, 3.3, 3.5, rnd=rnd)
edificio('nave', (150, 30, 0), 40, 18, 2, M_HORM2, M_VIDRIO, M_MARCO, M_CORNISA, 4.5, 5.0, rnd=rnd); edificio('nave2', (210, 34, 0), 30, 16, 2, M_HORM2, M_VIDRIO, M_MARCO, M_AZULT, 4.0, 5.0, rnd=rnd)
for k in range(14): caja('muelle', (60 + k * 12, 58, -0.6), (8, 22, 1.2), M_HORM2)
for k in range(8):
    b = vacio('barco', (80 + k * 20, 78 + rnd.uniform(-3, 3), 0), rnd.uniform(-0.1, 0.1))
    caja('casco', (0, 0, -0.6), (4, 12, 1.8), mat(f'casco{k}', rnd.choice(('#f2f2f2', '#b3261e', '#2a4a6a')), 0.5), padre=b); caja('cab', (0, -1, 1.2), (3, 4, 2), M_HORM, padre=b)

# ---------- túnel Anton Anderson: boca en la montaña del oeste ----------
BX = -560
BOCA = vacio('boca', (BX, -44, 0))
caja('portal', (0, 0, 0), (14, 26, 12), M_HORM, padre=BOCA); caja('nieve_portal', (0, 0, 12), (15, 27, 0.8), M_NIEVE, padre=BOCA); caja('hueco', (-0.5, 0, 0), (14.2, 7.5, 6.5), M_NEGRO, padre=BOCA)
caja('visera', (6, 0, 9), (6, 28, 0.8), M_HORM2, padre=BOCA)
SEM = vacio('semaforo', (BX + 16, -36, 0))
cilindro('poste', (0, 0, 0), 0.12, 5, M_VIA, 8, SEM); caja('caja_sem', (0, 0, 5), (0.5, 0.5, 1.4), M_NEGRO, padre=SEM)
LUZ_R = esfera('luz_r', (BX + 16, -36.3, 6.0), 0.22, M_ROJO, 2); LUZ_V = esfera('luz_v', (BX + 16, -36.3, 5.3), 0.22, M_VERDE, 2)
BARRERA = vacio('barrera', (BX + 20, -38.5, 1.2))
caja('brazo', (4, 0, 0), (8, 0.25, 0.25), mat('barrera', '#ee3333', 0.5), padre=BARRERA)
TREN = vacio('tren', (BX, -48, 0.2))
for k in range(4):
    caja('vagon', (-k * 15.5, 0, 0.4), (14.5, 3.2, 4.2), M_TREN_A if k % 2 == 0 else M_TREN_Y, padre=TREN)
COCHES = []
for k in range(6):
    c = vacio('coche', (0, 0, 0)); caja('c', (0, 0, 0.3), (4.4, 1.9, 1.3), mat(f'coche{k}', rnd.choice(('#b3261e', '#e8e8e8', '#2a4a6a', '#333')), 0.3, 0.3), padre=c)
    caja('cab', (-0.3, 0, 1.6), (2.4, 1.7, 0.8), M_VIDRIO, padre=c); COCHES.append(c)
if NOCHE:
    for p in ((BX + 12, -30), (BX + 30, -30), (-40, -26), (40, -26)):
        bpy.ops.object.light_add(type='POINT', location=(p[0], p[1], 7)); l = bpy.context.object; l.data.energy = 4000; l.data.color = (1, 0.75, 0.45)


# ---------- detalles reales (Poly Haven CC0): postes de luz, vallas, focos, barreras, hidrantes, rocas ----------
for k in range(-6, 7):
    modelo('modular_electricity_poles', (k * 34, -27.5, 0), (0, 0, 0), 1.0)
for x in (-30, -10, 12, 34): modelo('street_lamp_02', (x, -17.5, 0), (0, 0, math.pi), 1.0)
for x in (-20, 20): modelo('fire_hydrant', (x, -18.5, 0), (0, 0, 0), 1.0)
for k in range(8): modelo('concrete_road_barrier', (BX + 30 + k * 3.2, -35.2, 0), (0, 0, 0), 1.0)
modelo('flood_lights', (BX + 22, -30, 0), (0, 0, math.pi / 2), 1.0); modelo('utility_box_01', (BX + 24, -33, 0), (0, 0, math.pi / 2), 1.0)
for k in range(10): modelo('modular_chainlink_fence', (60 + k * 3.0, 46, 0), (0, 0, 0), 1.0)
for k in range(6): modelo('Barrel_01', (70 + rnd.uniform(0, 20), 40 + rnd.uniform(-3, 3), 0), (0, 0, rnd.uniform(0, 6)), 1.0)
for k in range(14):
    x = rnd.uniform(-200, 250); y = rnd.uniform(-110, -80); modelo(rnd.choice(('boulder_01', 'rock_07', 'rock_09')), (x, y, alt(x, y) - 0.3), (0, 0, rnd.uniform(0, 6)), rnd.uniform(1.5, 4))
modelo('exterior_aircon_unit', (16, -8.9, 0.5), (0, 0, math.pi), 1.0); modelo('security_light', (-10, -8.7, 3.5), (0, 0, math.pi), 1.0)

# ---------- años 50: la construcción del cuartel ----------
GRUA = vacio('grua', (20, -16, 0))
caja('torre_g', (0, 0, 0), (1.6, 1.6, 52), M_GRUA, padre=GRUA); caja('pluma', (-14, 0, 51), (46, 1.2, 1.4), M_GRUA, padre=GRUA)
caja('contrapeso', (10, 0, 49.5), (4, 2, 2.5), M_HORM2, padre=GRUA)
CAMIONES = []
for k in range(4):
    c = vacio('camion', (-60 + k * 14, -26 - (k % 2) * 6, 0), 0.05 * k)
    caja('cab', (3, 0, 0.5), (2.4, 2.5, 2.4), M_OLIVA, padre=c); caja('caja', (-1.6, 0, 0.5), (6, 2.6, 2.8), M_OLIVA, padre=c)
    for xx in (2.8, -0.5, -3.2):
        for yy in (-1.3, 1.3): cilindro('rueda', (xx, yy, 0), 0.55, 0.35, M_NEGRO, 10, c).rotation_euler.x = math.pi / 2
    CAMIONES.append(c)

# ---------- planos ----------
def orbita(c, r, a0, a1, z0, z1):
    return lambda k, t: (V(c[0] + math.cos(a0 + (a1 - a0) * k) * r, c[1] + math.sin(a0 + (a1 - a0) * k) * r, z0 + (z1 - z0) * k), V(c[0], c[1], 18), 30)
PLANOS = {
    'gancho':  dict(dur=6.5, cam=lambda k, t: (V(-44, -38, 1.6).lerp(V(-36, -30, 1.8), k), V(0, -4, 20 + 4 * k), 24), f=2.2, foco=48),
    'torre':   dict(dur=6.0, cam=lambda k, t: (V(-78, -70, 1.8).lerp(V(-62, -58, 2.2), k), V(0, 0, 16 + 8 * k), 30), sol_rel=60, f=4.0),
    'cuartel': dict(dur=6.5, cam=lambda k, t: (V(-95, -90, 14).lerp(V(-85, -96, 16), k), V(0, 0, 14), 30)),
    'corte':   dict(dur=6.5, cam=orbita((0, 0), 85, -1.75, -1.35, 25, 30)),
    'colegio': dict(dur=6.0, cam=lambda k, t: (V(-70, -120, 60).lerp(V(-55, -110, 50), k), V(0, -30, 0), 30)),
    'montana': dict(dur=5.5, cam=lambda k, t: (V(-200, 40, 6), V(-560, -200, 120 + 260 * k), 24)),
    'boca':    dict(sol_rel=50, dur=7.0, cam=lambda k, t: (V(BX + 75, -16, 3.0).lerp(V(BX + 62, -20, 3.2), k), V(BX + 6, -44, 14), 26)),
    'noche':   dict(dur=6.5, cam=lambda k, t: (V(BX + 48, -22, 2.4).lerp(V(BX + 42, -25, 2.5), k), V(BX + 10, -42, 4), 28)),
    'final':   dict(dur=1.0, cam=lambda k, t: (V(-36, -33, 1.7), V(0, -4, 24), 24), f=2.0, foco=46, niebla=0.0025, niebla_color='#2a3850'),
}
def actualiza(t, k, PL):
    p = PLANO
    # construcción: plantas que aparecen de una en una (años 50)
    for n, objs in CAPAS:
        visible = (n < 2 + 12 * k) if EPOCA else True
        for o in objs:
            if 'z0' not in o: o['z0'] = o.location.z
            o.location.z = o['z0'] if visible else -9999
            if o.get('sala'): o.hide_render = p != 'corte'
    for o in FACHADA_N: o.hide_render = p == 'corte'
    GRUA.location = (20, -16, 0) if EPOCA else FUERA; GRUA.rotation_euler.z = 0.4 * math.sin(t * 0.5) if EPOCA else 0
    for i, c in enumerate(CAMIONES): c.location = (-60 + i * 14 + (6 * t / 6.5 if i % 2 else 0), -26 - (i % 2) * 6, 0) if EPOCA else FUERA
    COLE.location = (0, -62, 0)
    TUNEL_COL.hide_render = p != 'colegio'; TUNEL_COL.scale.y = max(0.01, sm(0.8, 4.0, t)) if p == 'colegio' else 1
    TUNEL_COL.location.y = -9 - 22 * TUNEL_COL.scale.y
    # boca: el tren sale del túnel; de noche la barrera baja y el semáforo se pone en rojo
    TREN.location = (BX + 2 + 20 * t if p == 'boca' else (BX - 500), -48, 0.2)
    rojo = p in ('noche', 'final') and t > 1.5 or p == 'boca'
    LUZ_R.hide_render = not rojo; LUZ_V.hide_render = rojo
    BARRERA.rotation_euler.y = -math.radians(80) * (1 - sm(1.5, 3.5, t)) if p == 'noche' else (0 if p == 'final' else -math.radians(80))
    for i, c in enumerate(COCHES):
        if p in ('boca', 'gancho', 'colegio'): c.location = (BX + 40 + i * 18 + (6 * t if p == 'boca' else 0), -38.5, 0.1)
        elif p == 'noche': c.location = (BX + 30 - 9 * sm(0, 1.8, t), -38.5, 0.1) if i == 0 else FUERA
        else: c.location = FUERA
# primer plano desenfocado (rama de abeto y farola) en los planos cercanos
if PLANO in ('gancho', 'final'):
    delante(PLANOS[PLANO], 'fir_tree_01', dist=6.0, lado=-0.8, baja=5.0, escala=1.0)
    delante(PLANOS[PLANO], 'street_lamp_02', dist=7.0, lado=0.5, escala=1.0)
renderizar(PLANOS, actualiza)
