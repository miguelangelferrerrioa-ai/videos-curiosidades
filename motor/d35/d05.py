# Nº 5 · Microondas (Spencer, 1945): mesa del radar con el magnetrón y la chocolatina derretida; microondas antiguo con palomitas.
from comun import *
def build():
    base('machine_shop_02', 0.5, rot=1.5, suelo='concrete_floor_worn_001', esc=2.0)
    t = mesa((0, 0, 0), (2.0, 0.95), 0.79, mat('mesa_met', '#3a3e42', 0.4, 0.8))
    cob = mat('cobre', '#b8703a', 0.3, 1.0); cilindro((0, 0.15, t + 0.12), 0.1, 0.12, cob, v=48)
    for k in range(12): caja((0, 0.15, t + 0.06 + k * 0.012), (0.3, 0.3, 0.004), mat('aleta', '#a8aaae', 0.3, 1.0))
    caja((0, 0.15, t + 0.24), (0.06, 0.06, 0.12), cob); modelo('vintage_radio_transceiver', (-0.65, 0.2, t), (0, 0, 0.3), 1.0)
    caja((0.45, -0.2, t + 0.005), (0.16, 0.06, 0.01), mat('envol', '#8a1a1a', 0.5), rot=(0, 0, 0.3))
    esfera((0.5, -0.22, t + 0.01), 0.07, mat('choco', '#3a1a0a', 0.35), (1.4, 0.8, 0.08))
    luz('AREA', (0.5, -1.2, 2.0), 100, '#d8e8ff', mira=(0, 0, 0.9), size=1.5); luz('POINT', (0, 0.15, t + 0.4), 8, '#ff9a40')
    B = Vector((40, 0, 0)); t2 = mesa(B, (1.6, 0.8), 0.8); modelo('vintage_microwave', B + Vector((0, 0.1, t2)), (0, 0, 0), 1.0)
    pal = mat_ruido('palom', '#f0e8d0', '#fffaf0', 30, 0.9, 0.5); random.seed(12)
    for _ in range(40): esfera(B + Vector((random.uniform(-.5, .6), random.uniform(-.35, -.2), t2 + 0.015)), 0.016, pal, (random.uniform(0.8, 1.3), 1, 0.9), seg=8)
    luz('AREA', B + Vector((0.8, -1.4, 1.8)), 90, '#ffe8c8', mira=B + Vector((0, 0, 1.0)), size=1.5)
SHOTS = [dict(n='a', cam=(0.75, -0.95, 1.25), mira=(0.1, 0.0, 0.9), lens=40, dof=2.0),
         dict(n='b', cam=(40.7, -1.3, 1.3), mira=(40, 0.1, 1.05), lens=40, dof=2.5)]
