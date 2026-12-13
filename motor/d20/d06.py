# Nº 6 · Pando: el bosque que es un solo ser vivo. Álamos dorados desde el aire y corte del suelo con la raíz común.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def alamo(loc, h, m_hoja, m_tronco):
    x, y, z = loc; ps = [cilindro((x, y, z + h * 0.4), h * 0.025, h * 0.8, m_tronco, v=8, r2=h * 0.012)]
    for _ in range(4):
        ps.append(esfera((x + random.gauss(0, h * 0.06), y + random.gauss(0, h * 0.06), z + h * random.uniform(0.6, 0.95)), h * random.uniform(0.12, 0.18), m_hoja, (1, 1, 1.4), seg=8))
    return ps

def build():
    nueva(6)
    hdri('autumn_hill_view', 0.5, rot=3.4); luz('SUN', (0, 0, 50), 3.0, '#ffd8a0', mira=(-40, 60, 0))
    suelo = pbr('forest_leaves_02', 3, proy='MUNDO')
    def loma(x, y, h): return h + 0.02 * y
    terreno(600, 200, 6, 0.01, suelo, fn=loma)
    oro = [mat_ruido('hoja6' + c, c, c2, 6, 0.8, 0.4) for c, c2 in (('#d8a018', '#f0c840'), ('#c88010', '#e8b030'), ('#e0b830', '#f4d860'))]
    tronco = mat_ruido('corteza6', '#d8d4c8', '#8a8478', 20, 0.8, 0.3, estirar=(1, 1, 8))
    random.seed(47); pro = [proto(alamo((0, 0, 0), 13, oro[k % 3], tronco), 'alamo') for k in range(8)]
    for _ in range(2600):
        x, y = random.uniform(-150, 150), random.uniform(-60, 200)
        if math.hypot(x, y + 20) < 8: continue
        copia(random.choice(pro), (x, y, 0.02 * y - 0.2), random.uniform(0, 6.3), random.uniform(0.8, 1.2))
    for i, (x, y) in enumerate([(-400, 500), (100, 600), (500, 450)]): montana((x, y, 0), 260, 180, mat_pendiente('m6', '#c8b8a0', '#6a6050', 0.7, 0.05), semilla=i)
    # corte del suelo (a x=800): tres troncos unidos por una raíz brillante
    R = Vector((800, 0, 0)); tierra_m = pbr('farm_soil', 1.5, nombre='tierra6')
    caja(R + Vector((0, 0, -2.5)), (16, 6, 5), tierra_m); plano(R, (40, 40), suelo)
    raiz = mat('raiz6', '#3a2a1a', 0.6, emis='#ffb040', fuerza=2.0); ps = []
    for k in range(5):
        x = -6 + k * 3; ps += alamo(R + Vector((x, 0, 0)), random.uniform(8, 11), oro[k % 3], tronco)
        ps.append(entre(R + Vector((x, -2.9, 0)), R + Vector((x + 0.3, -2.9, -1.5)), 0.12, raiz))
    unir(ps, 'corte')
    pts = [R + Vector((-7 + k * 0.7, -2.95, -1.5 - 0.3 * math.sin(k))) for k in range(21)]
    for a, b in zip(pts, pts[1:]): entre(a, b, 0.14, raiz)
    luz('AREA', R + Vector((0, -10, 2)), 600, '#ffe0b0', mira=R + Vector((0, 0, -1)), size=10)
    niebla(0.002, '#e8d8b8', 800, 0.4)
    return {}

SHOTS = [
    dict(n='a', cam=(-60, -110, 70), mira=(10, 80, 0), lens=35),
    dict(n='b', cam=(-3, -26, 1.7), mira=(2, 10, 6), lens=24),
    dict(n='c', cam=(800, -14, -0.5), mira=(800, 0, -0.6), lens=35),
]
