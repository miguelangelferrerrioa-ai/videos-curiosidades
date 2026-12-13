# Nº 10 · Malva de Perkin (1856): laboratorio casero victoriano con el matraz morado; telas moradas colgando.
from comun import *
def build():
    base('cabin', 0.35, rot=2.5, suelo='old_wood_floor', esc=1.5)
    t = mesa((0, 0, 0), (1.6, 0.8), 0.8); matraz((0, 0, t), 0.1, '#6a1a8a', 0.6); matraz((-0.35, 0.15, t), 0.07, '#1a1010')
    modelo('bunsen_burner', (0.3, 0.05, t), (0, 0, 0), 1.0); modelo('vintage_oil_lamp', (-0.6, 0.25, t), (0, 0, 0), 0.6)
    luz('POINT', (-0.6, 0.25, t + 0.4), 20, '#ffb060'); luz('POINT', (0, 0, t + 0.12), 6, '#b040ff')
    estante_frascos((0, 0.6, 1.3), 12, 1.6, 3, 7)
    B = Vector((40, 0, 0)); random.seed(8)
    for k in range(7):
        caja(B + Vector((-1.5 + k * 0.5, 0, 1.1)), (0.42, 0.01, 2.0), mat_ruido('tela' + str(k % 3), ['#5a1070', '#7a2a9a', '#4a0a5a'][k % 3], '#9a50c0', 3, 0.9, 0.2, estirar=(1, 1, 6)), rot=(0, 0, random.uniform(-.15, .15)))
    caja(B + Vector((0, 0, 2.15)), (4, 0.04, 0.04), mat('barra', '#3a2a1a', 0.6)); luz('AREA', B + Vector((1.0, -2.0, 2.0)), 150, '#ffe8d0', mira=B + Vector((0, 0, 1.1)), size=2)
SHOTS = [dict(n='a', cam=(0.55, -0.9, 1.15), mira=(0, 0, 0.92), lens=45, dof=2.0),
         dict(n='b', cam=(41.3, -2.6, 1.3), mira=(40, 0, 1.2), lens=35, dof=4.0)]
