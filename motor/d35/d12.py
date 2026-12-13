# Nº 12 · Sacarina (Fahlberg, 1878): cena a la luz del quinqué con el pan; mesa de laboratorio con frascos.
from comun import *
def build():
    base('old_hall', 0.15, rot=0.8, suelo='old_wood_floor', esc=1.5)
    t = mesa((0, 0, 0), (1.6, 0.9), 0.78)
    modelo('vintage_oil_lamp', (0.45, 0.2, t), (0, 0, 0), 0.6); luz('POINT', (0.45, 0.2, t + 0.35), 25, '#ffb060', shadow_soft_size=0.05)
    cilindro((0, 0, t + 0.01), 0.14, 0.02, mat('plato', '#e8e4dc', 0.3), v=48)
    esfera((0, 0, t + 0.06), 0.09, pbr('bark_brown_01', 0.3, nombre='pan12', tinte='#e0a060'), (1.5, 0.9, 0.5))
    frasco((-0.35, 0.1, t), 0.03, 0.12, '#c8a050', 0.6)
    B = Vector((40, 0, 0)); t2 = mesa(B, (2.0, 0.8), 0.9); estante_frascos(B + Vector((0, 0.5, 1.3)), 15, 1.8, 3, 2)
    for k in range(5): frasco(B + Vector((-0.6 + k * 0.3, -0.1, t2)), 0.04, 0.16, ['#3a2010', '#d8c890', None, '#6a3a1a', '#f0f0e0'][k], 0.5)
    modelo('chemistry_set', B + Vector((0.5, 0.15, t2)), (0, 0, 0), 1.0); luz('POINT', B + Vector((0, -0.6, 1.9)), 40, '#ffc080')
SHOTS = [dict(n='a', cam=(0.6, -0.9, 1.15), mira=(0, 0.05, 0.85), lens=45, dof=2.0),
         dict(n='b', cam=(40.4, -1.5, 1.4), mira=(40, 0.2, 1.1), lens=35, dof=3.0)]
