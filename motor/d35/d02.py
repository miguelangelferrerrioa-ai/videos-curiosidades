# Nº 2 · Penicilina (Fleming, 1928): la placa de Petri con el moho y el círculo limpio; el laboratorio desordenado.
from comun import *
def build():
    base('abandoned_workshop', 0.7, rot=0.6, suelo='old_wood_floor', esc=1.5)
    t = mesa((0, 0, 0), (1.6, 0.8), 0.85); placa((0, 0, t), True, 1)
    for k in range(5): placa((0.13 + 0.02 * k, 0.12, t + 0.017 * k), False, k + 2)
    modelo('vintage_microscope', (-0.3, 0.15, t), (0, 0, 0.5), 1.0); luz('AREA', (0.3, -0.5, 1.4), 30, '#fff0d8', mira=(0, 0, t), size=0.6)
    B = Vector((40, 0, 0)); t2 = mesa(B, (2.0, 0.85), 0.85); estante_frascos(B + Vector((0, 0.55, 1.3)), 15, 1.8, 3, 14)
    for k in range(6): placa(B + Vector((-0.6 + (k % 3) * 0.14, -0.1 + (k // 3) * 0.12, t2 + 0.017 * (k % 2))), k == 4, 20 + k)
    modelo('vintage_microscope', B + Vector((0.5, 0.1, t2)), (0, 0, -0.4), 1.0); frasco(B + Vector((0.2, -0.15, t2)), 0.04, 0.15, '#c8a030', 0.4)
    luz('AREA', B + Vector((-1.0, -1.0, 2.0)), 150, '#e0e8ff', mira=B + Vector((0, 0, 0.9)), size=2)
SHOTS = [dict(n='a', cam=(0.32, -0.42, 1.15), mira=(0.03, 0.03, 0.86), lens=55, dof=1.6),
         dict(n='b', cam=(40.6, -1.4, 1.45), mira=(40, 0.1, 1.0), lens=35, dof=3.0)]
