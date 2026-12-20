# Vídeo 50 «Balloonfest 86: 1,5 millones de globos» — Blender cine, cámara documental.
# Cleveland 1986: plaza con la torre escalonada (Terminal Tower), una red enorme sobre una estructura con miles de globos de
# colores, gente; la suelta (los globos suben), la tormenta (globos caídos en la calle), una pista de aeropuerto con globos y el
# lago Erie gris con globos flotando y una lancha de rescate.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *

random.seed(50); rnd = random.Random(50)
LAGO = PLANO in ('lago', 'costa')
TORM = PLANO in ('tormenta', 'aeropuerto', 'lago', 'costa')
if PLANO == 'portada':   # ciudad oscura al atardecer azul, globos nítidos en primer término con luz de frente y recorte cian
    hdri('lakeside_night', 0.3, rot=0.8, fondo=FONDO, fondo_fuerza=1.0); niebla(0.004, '#14223c')
    sol_recorte((0.0, 1.0, 0.45), CIAN, 4.0); luz_area((6, -40, 10), (0, -12, 9), '#fff2e0', 9000, 14)
elif TORM: hdri('rural_winter_roadside', 0.7, rot=1.0, sol=(30, 160, 0.6, (0.85, 0.9, 1.0))); niebla(0.006, '#6a7078')
else: hdri('cedar_bridge_sunset_1' if PLANO == 'final' else 'cambridge', 1.1, rot=0.8, sol=(32, 150, 3.4, (1.0, 0.93, 0.82))); niebla(0.003, '#b8c4d0')

M_ASF = pbr('asphalt_02', 6, respaldo='#3a3a3a'); M_PLAZA = pbr('checkered_pavement_tiles', 3, respaldo='#9a948a'); M_HIERBA = pbr('leafy_grass', 6, respaldo='#5a7040')
M_PIEDRA = pbr('concrete_tile_facade', 3, tinte='#d8ccb0', respaldo='#c8bca0'); M_VID = mat('vid', '#14181e', 0.08); M_MARCO = mat('marco', '#8a8070', 0.6)
M_RED = mat('red', '#e8e8e8', 0.7); M_AGUA = mat_liquido('lago', '#3a4650', 0.06, vel=0.25); M_PISTA = pbr('asphalt_02', 10, tinte='#6a6a6a', respaldo='#4a4a4a')
M_LINEA = mat('linea', '#f0f0f0', 0.6); M_LAD = pbr('brick_4', 2, respaldo='#8a4a3a')
COLORES = ('#e02424', '#f0c020', '#2a68e0', '#20a050', '#f07020', '#9a3ad0', '#f0f0f0', '#e04a9a')
M_GLOBO = [mat(f'globo{k}', c, 0.25) for k, c in enumerate(COLORES)]

# ---------- ciudad y plaza ----------
suelo(terreno('suelo', 2000, 20, lambda x, y: 0, M_ASF))
caja('plaza', (0, 0, 0.01), (90, 90, 0.08), M_PLAZA)
def torre(c):
    E = edificio('terminal', c, 34, 34, 14, M_PIEDRA, M_VID, M_MARCO, alto_planta=3.6, rnd=rnd)
    z = 14 * 3.6 + 1.2
    for k, (w, h) in enumerate(((26, 40), (20, 30), (15, 22), (11, 14), (7, 10))):
        edificio(f'terminal_{k}', (0, 0, 0), w, w, max(1, round(h / 3.6)), M_PIEDRA, M_VID, M_MARCO, alto_planta=3.6, padre=E, rnd=rnd).location.z = z
        z += round(h / 3.6) * 3.6 + 1.2
    cilindro('aguja', (0, 0, z), 2.0, 14, M_PIEDRA, 16, E, r2=0.3)
    return E
torre((0, 75, 0))
for k, (x, y, an, pl) in enumerate(((-70, 40, 40, 10), (70, 40, 40, 12), (-70, -60, 40, 8), (70, -60, 40, 9), (-80, 120, 50, 14), (80, 120, 45, 7))):
    edificio(f'b{k}', (x, y, 0), an, 30, pl, rnd.choice((M_PIEDRA, M_LAD)), M_VID, M_MARCO, alto_planta=3.6, rnd=rnd)
for k in range(8): modelo('street_lamp_01', (-40 + k * 11, -44, 0), (0, 0, 0), 1.0)
bosque(('tree_small_02',), ((-44, 44), (-44, 44)), 14, lambda x, y: 0, rnd, (0.8, 1.1), evita=lambda x, y: abs(x) < 30 and abs(y) < 30)
# estructura y red
ESTR = vacio('estructura', (0, 0, 0)); ESTR['asentar'] = 1
for i in range(-3, 4):
    for j in range(-3, 4):
        if abs(i) in (3,) or abs(j) in (3,): cilindro('poste', (i * 8, j * 8, 0), 0.25, 18, M_MARCO, 8, ESTR)
RED = vacio('red', (0, 0, 18)); RED['asentar'] = 0
for k in range(-12, 13):
    caja('cuerda', (k * 2, 0, 0), (0.06, 50, 0.06), M_RED, padre=RED); caja('cuerda', (0, k * 2, 0), (50, 0.06, 0.06), M_RED, padre=RED)
# globos: una malla por color (instancias enlazadas)
_me = {}
def globo(c, m, s=1.0):
    if m.name not in _me:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.16); o = bpy.context.object
        for v in o.data.vertices: v.co.z *= 1.18 if v.co.z > 0 else 1.0
        o.data.materials.append(m); suave(o); _me[m.name] = o.data; bpy.data.objects.remove(o)
    o = obj('globo', _me[m.name], c, rnd.uniform(0, 6.3), (s, s, s)); o['asentar'] = 0; return o
NUBE = []   # bajo la red y luego subiendo
for k in range(2600):
    x, y, z = rnd.uniform(-23, 23), rnd.uniform(-23, 23), rnd.uniform(4, 17.8)
    NUBE.append((globo((x, y, z), rnd.choice(M_GLOBO)), x, y, z, rnd.uniform(0.6, 1.4), rnd.uniform(0, 6.3)))
SUELO_G = [globo((rnd.uniform(-40, 40), rnd.uniform(-60, 30), 0.17), rnd.choice(M_GLOBO), rnd.uniform(0.9, 1.1)) for _ in range(500)]
GENTE = [persona((rnd.uniform(-40, 40), rnd.uniform(-42, -26), 0), rnd.uniform(2.6, 3.6), rnd.choice(('#3a4a6a', '#6a2a2a', '#2a2a2a', '#4a6a3a', '#7a6a4a')), None, 0) for _ in range(40)]
VOLUNT = [persona((rnd.uniform(-20, 20), rnd.uniform(-20, 20), 0), rnd.uniform(0, 6.3), '#d8d0b0', 'gorra', 2) for _ in range(14)]

# ---------- aeropuerto (x = 600) ----------
AX = 600
suelo(caja('hierba_a', (AX, 0, -0.05), (600, 600, 0.05), M_HIERBA))
caja('pista', (AX, 0, 0.0), (45, 600, 0.06), M_PISTA)
for k in range(30): caja('raya', (AX, -290 + k * 20, 0.065), (0.9, 9, 0.01), M_LINEA)
for k in range(12): caja('cabecera', (AX - 16 + k * 3, -270, 0.065), (1.6, 20, 0.01), M_LINEA)
PISTA_G = [globo((AX + rnd.uniform(-20, 20), rnd.uniform(-260, 60), 0.17), rnd.choice(M_GLOBO), rnd.uniform(0.9, 1.1)) for _ in range(260)]
modelo('security_light', (AX + 26, -230, 0), (0, 0, math.pi), 1.0)
# ---------- lago Erie (x = 1200) ----------
LX = 1200
caja('agua', (LX, 0, -0.3), (2000, 2000, 0.3), M_AGUA)
suelo(terreno('orilla', 600, 80, lambda x, y: 4 * max(0, (y + 80) / 60) + 0.4 * noise.noise(Vector((x * 0.1, y * 0.1, 0))) - 0.6, pbr('coast_land_rocks_01', 4, respaldo='#6a6458'), loc=(LX, -180, 0)))
LAGO_G = []
for k in range(900):
    x, y = rnd.uniform(-60, 60), rnd.uniform(-40, 160)
    LAGO_G.append((globo((LX + x, y, 0.08), rnd.choice(M_GLOBO), rnd.uniform(0.9, 1.1)), x, y, rnd.uniform(0, 6.3)))
modelo('lifebuoy', (LX - 3, -118, 1.0), (0.3, 0.6, 0), 1.0); modelo('modular_wooden_pier', (LX + 10, -110, 0), (0, 0, 0), 1.0, asentar=False)

PLANOS = {
    'gancho':     dict(dur=4.0, cam=lambda k, t: (V(14, -60, 1.6).lerp(V(12, -55, 1.7), k), V(0, 40, 50), 28), sol_rel=130, f=2.8),
    'cleveland':  dict(dur=4.0, cam=lambda k, t: (V(-30, -70, 1.7), V(0, 60, 40), 26), sol_rel=80, f=2.8, fija=1),
    'red':        dict(dur=4.0, cam=lambda k, t: (V(-6, -21.5, 1.6).lerp(V(-3, -20, 1.8), k), V(4, 10, 9), 24), sol_rel=100, f=2.4),
    'suelta':     dict(dur=6.0, cam=lambda k, t: (V(10, -48, 1.6), V(0, 0, 18 + 40 * sm(0, 1, k)), 24), sol_rel=130, f=0),
    'tormenta':   dict(dur=5.0, cam=lambda k, t: (V(-6, -50, 0.5), V(6, -10, 0.6), 30), sol_rel=None, f=2.0, fija=1),
    'aeropuerto': dict(dur=3.0, cam=lambda k, t: (V(AX - 4, -280, 1.2), V(AX + 2, -150, 0), 30), sol_rel=None, f=2.4, fija=1),
    'lago':       dict(dur=6.0, cam=lambda k, t: (V(LX - 20 + 6 * k, -30, 1.4), V(LX + 4, 60, 0), 30), sol_rel=None, f=2.8),
    'costa':      dict(dur=4.0, cam=lambda k, t: (V(LX - 6, -126, 2.2), V(LX + 6, -60, 0), 30), sol_rel=None, f=2.4, fija=1),
    'final':      dict(dur=4.0, cam=lambda k, t: (V(10, -80, 1.6), V(0, 40, 70), 26), sol_rel=150, f=0, fija=1),
    'portada':    dict(dur=1.0, cam=lambda k, t: (V(2, -40, 3.0), V(0, 75, 46), 24), sol_rel=None, f=0, fija=1, bloom=0.7),
}
def actualiza(t, k, PL):
    p = PLANO
    for (o, x, y, z, v, f) in NUBE:
        if p in ('red', 'cleveland'): o.location = (x, y, z)
        elif p == 'suelta': u = max(0.0, t - 0.4); o.location = (x + 3 * math.sin(f + u) * u * 0.3, y + 2 * u * v, z + u * u * 2.4 * v + u * 3 * v)
        elif p == 'portada':   # nube densa de globos llenando el plano: cerca de la cámara grandes, al fondo contra la torre
            u = (f / 6.3); yy = -34 + u * 70; ww = 1.5 + (yy + 34) * 0.42
            o.location = (x / 23 * ww, yy, 3.0 + (z - 4) / 13.8 * (ww * 1.9) + (yy + 34) * 0.55)
        elif p in ('gancho', 'final'): o.location = (x * 4 + 6 * math.sin(f), y * 2 + 30, 25 + z * 5 * v + 8 * math.sin(f * 3))
        else: o.location = (0, 0, -9999)
    RED.location.z = 18 if p in ('red', 'cleveland') else -9999
    ESTR.location.z = -9999 if p == 'portada' else 0
    for o in SUELO_G: o.location.z = 0.17 if p == 'tormenta' else -9999
    for o in GENTE: o.location.z = 0 if p in ('cleveland', 'suelta', 'gancho', 'portada') else -9999
    for o in VOLUNT: o.location.z = 0 if p == 'red' else -9999
    for (o, x, y, f) in LAGO_G: o.location = (LX + x + 0.3 * math.sin(t * 0.8 + f), y, 0.08 + 0.05 * math.sin(t * 2 + f))
if PLANO in ('cleveland', 'gancho'): delante(PLANOS[PLANO], 'street_lamp_01', dist=3.0, lado=-0.45)
if PLANO == 'costa': delante(PLANOS[PLANO], 'rock_07', dist=2.0, lado=0.5)
if PLANO == 'portada':   # un globo grande en primer término con el ojo pintado, mirando a cámara
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.95, location=(2.9, -34.0, 4.0)); GO = bpy.context.object; GO.name = 'globo_ojo'
    for v in GO.data.vertices: v.co.z *= 1.18 if v.co.z > 0 else 1.0
    suave(GO); GO['asentar'] = 0; GO.data.materials.append(mat_ojo('globo_ojo', '#ffffff', base='#0f1a2e', proy_objeto=True, escala=0.95, rough=0.25))
    GO.rotation_euler = (Vector((2, -40, 3.0)) - GO.location).to_track_quat('-Y', 'Z').to_euler()
renderizar(PLANOS, actualiza)
