# Nº 13 · Tiburón de Groenlandia: la silueta lenta bajo el hielo, con haces de luz azul que entran por las grietas.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def tiburon(loc, rot=0, L_=6.0):
    piel = mat_ruido('piel_tib', '#2a2a28', '#4a4640', 8, 0.55, 0.4)
    ps = [esfera(loc, 1, piel, (L_ / 2, L_ * 0.09, L_ * 0.1), seg=48)]
    x, y, z = loc
    ps.append(cilindro((x - L_ * 0.55, y, z + 0.05), L_ * 0.07, L_ * 0.25, piel, rot=(0, math.pi / 2 + 0.25, 0), r2=0.02))     # cola
    ps.append(esfera((x - L_ * 0.66, y, z + 0.25), 1, piel, (0.35, 0.05, 0.6), rot=(0, 0.6, 0)))
    ps.append(esfera((x - L_ * 0.66, y, z - 0.18), 1, piel, (0.25, 0.04, 0.35), rot=(0, -0.6, 0)))
    for lado in (-1, 1): ps.append(esfera((x + L_ * 0.18, y + lado * L_ * 0.12, z - 0.18), 1, piel, (0.45, 0.4, 0.05), rot=(lado * 0.4, 0, lado * 0.5)))
    ps.append(esfera((x - L_ * 0.05, y, z + L_ * 0.1), 1, piel, (0.3, 0.04, 0.22)))
    ps.append(esfera((x - L_ * 0.28, y, z + L_ * 0.085), 1, piel, (0.22, 0.03, 0.16)))
    o = unir(ps, 'tiburon'); o.rotation_euler.z = rot; return o

def build():
    nueva(13)
    cielo_color('#06202c', '#020a10', 1.0)
    # hielo arriba con grietas que dejan pasar luz
    hielo = mat('hielo13', '#0a2a3a', 0.3, emis='#1a5070', fuerza=0.6); plano((0, 0, 12), (400, 400), hielo)
    for i in range(7):
        x, y = random.uniform(-30, 30), random.uniform(-10, 40)
        luz('SPOT', (x, y, 11.6), 60000, '#7fc8ff', mira=(x + random.uniform(-3, 3), y + random.uniform(-3, 3), -10), spot_size=0.18, spot_blend=0.8, shadow_soft_size=0.5)
    agua_v = niebla(0.02, '#2a6a8a', 160, 0.7); agua_v.location = (0, 0, 0)
    fondo = pbr('brown_mud', 6, tinte='#4a5a5a'); terreno(200, 100, 3, 0.05, fondo, loc=(0, 0, -14))
    tiburon((0, 8, 2), rot=0.35, L_=6.5)
    tiburon((-25, 40, 6), rot=-0.6, L_=5.0)
    # partículas en suspensión
    pt = mat('nieve_mar', '#000000', emis='#9fd8ff', fuerza=1.5)
    pp = proto([esfera((random.uniform(-3, 3), random.uniform(-3, 3), random.uniform(-3, 3)), 0.03, pt, seg=4) for _ in range(40)], 'part')
    for _ in range(40): copia(pp, (random.uniform(-20, 20), random.uniform(-15, 40), random.uniform(-6, 9)), random.uniform(0, 6))
    luz('AREA', (8, -10, 6), 3000, '#5fa8d0', mira=(0, 8, 2), size=6)
    return {}

SHOTS = [
    dict(n='a', cam=(9, -10, 1), mira=(0, 8, 3), lens=30),
    dict(n='b', cam=(-6, -4, -3), mira=(0, 10, 8), lens=20),
    dict(n='c', cam=(-1, 4, -4), mira=(0.5, 8.5, 6), lens=24),
]
