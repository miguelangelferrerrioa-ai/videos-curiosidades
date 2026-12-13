# Nº 4 · El Hombre de Tollund: pantano con niebla, la zanja de turba y el cuerpo encogido en la turba.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(4)
    hdri('misty_farm_road', 0.6, rot=0.6)
    turba = pbr('brown_mud', 2, tinte='#5a4030', proy='MUNDO'); hierba_m = pbr('sparse_grass', 3, tinte='#a89870', proy='MUNDO')
    def zanja(x, y, h):
        if abs(x) < 3 and -12 < y < 12: return -1.6 + h * 0.2
        return h
    terreno(400, 260, 0.8, 0.05, hierba_m, fn=zanja)
    caja((0, 0, -0.9), (6, 24, 1.6), turba)
    for _ in range(40):
        x, y = random.uniform(-80, 80), random.uniform(10, 150)
        plano((x, y, 0.15), (random.uniform(3, 10), random.uniform(2, 6)), agua('charca', '#1a2024', 0.05), rot=(0, 0, random.uniform(0, 3)))
    m_h = mat_ruido('junco', '#6a6038', '#9a8c58', 3, 0.9)
    hierba_rapida((0, 40, 0), 70, 9000, m_h, 0.7)
    for k in range(6): modelo('dead_tree_trunk', (random.uniform(-40, 40), random.uniform(30, 120), 0), (0, 0, random.uniform(0, 6)), random.uniform(0.8, 1.4))
    # el cuerpo: silueta encogida, con la piel oscura de la turba
    piel = mat_ruido('piel4', '#3a2414', '#5a3a20', 20, 0.7, 0.5)
    B = Vector((0.3, 0, -1.42))
    ps = [esfera(B, 0.32, piel, (1.4, 0.55, 0.4)), esfera(B + Vector((0.6, 0.1, 0.05)), 0.13, piel, (1, 1, 1.1)),
          entre(B + Vector((-0.4, 0, 0)), B + Vector((0.1, -0.05, 0.05)), 0.12, piel), entre(B + Vector((0.1, -0.05, 0.05)), B + Vector((-0.2, -0.1, 0.0)), 0.1, piel),
          entre(B + Vector((0.3, 0.15, 0.05)), B + Vector((0.55, 0.2, 0.0)), 0.06, piel)]
    unir(ps, 'cuerpo')
    gorro = esfera(B + Vector((0.63, 0.1, 0.1)), 0.12, mat('gorro', '#2a1a10', 0.9), (1, 1, 0.8))
    for k in range(4): caja((-1.8 + k * 0.4, 0.5, -0.4), (0.12, 0.6, 0.12), mat('pala', '#4a3020', 0.9), rot=(0.4, 0, 0))
    luz('AREA', (2, -3, 2), 120, '#d8d0c0', mira=B, size=2)
    niebla(0.004, '#a8aca8', 500, 0.3)
    return {}

SHOTS = [
    dict(n='a', cam=(-6, -30, 1.8), mira=(0, 30, 0.5), lens=28),
    dict(n='c', cam=(0, -14, 1.5), mira=(0, 0, -1), lens=30),
]
