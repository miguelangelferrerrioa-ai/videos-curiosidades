# Nº 7 · Vulcanización (Goodyear, 1839): la estufa de hierro al rojo con el caucho chamuscado encima; neumáticos apilados.
from comun import *
def build():
    base('abandoned_workshop', 0.25, rot=3.0, suelo='old_wood_floor', esc=1.5)
    modelo('barrel_stove', (0, 0, 0), (0, 0, 0.3), 1.2); luz('POINT', (0, -0.45, 0.35), 40, '#ff5a1a'); luz('POINT', (0, 0, 1.3), 15, '#ff7a2a')
    esfera((0.05, -0.05, 1.06), 0.09, mat_ruido('caucho', '#100c0a', '#2a2018', 20, 0.6, 0.6), (1.4, 1, 0.35))
    caja((0, -0.36, 0.35), (0.18, 0.02, 0.12), mat('brasa', '#200000', 0.9, emis='#ff4a10', fuerza=8))
    t = mesa((1.1, 0.4, 0), (1.0, 0.6), 0.8); modelo('vintage_oil_lamp', (1.1, 0.5, t), (0, 0, 0), 0.6); luz('POINT', (1.1, 0.5, t + 0.35), 10, '#ffb060')
    B = Vector((40, 0, 0))
    for k in range(4): modelo('old_tyre', B + Vector((0, 0, 0.08 + k * 0.17)), (math.pi / 2, 0, k * 0.4), 1.2)
    for k in range(3): modelo('old_tyre', B + Vector((0.8, 0.3, 0.08 + k * 0.17)), (math.pi / 2, 0, k * 0.7), 1.2)
    luz('AREA', B + Vector((1.0, -1.5, 2.0)), 120, '#ffd8b0', mira=B + Vector((0.3, 0, 0.4)), size=1.5)
SHOTS = [dict(n='a', cam=(0.9, -1.4, 1.35), mira=(0.0, 0.0, 0.85), lens=40, dof=2.2),
         dict(n='b', cam=(41.4, -1.8, 1.0), mira=(40.3, 0.1, 0.5), lens=40, dof=3.0)]
