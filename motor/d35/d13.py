# Nº 13 · Vidrio laminado (Bénédictus, 1903): el matraz roto en el suelo que no se deshace; parabrisas con grieta en tela de araña.
from comun import *
def build():
    base('abandoned_workshop', 0.7, rot=2.0, suelo='old_wood_floor', esc=1.2)
    esfera((0, 0, 0.09), 0.1, grieta('mz13', 40), (1, 1, 0.9), seg=48); cilindro((0, 0, 0.21), 0.025, 0.1, grieta('mz13b', 40), v=24)
    v = vidrio(); random.seed(5)
    for _ in range(8): caja((random.uniform(-.3, .3), random.uniform(-.3, .3), 0.002), (0.02, 0.012, 0.002), v, rot=(0, 0, random.uniform(0, 6)))
    luz('SPOT', (0.6, -0.8, 1.2), 60, '#ffe8c8', mira=(0, 0, 0.1), spot_size=0.6)
    B = Vector((40, 0, 0)); plano(B, (60, 60), pbr('asphalt_02', 3))
    caja(B + Vector((0, 0, 1.0)), (1.4, 0.01, 0.6), grieta('par13', 9), rot=(0.35, 0, 0))
    caja(B + Vector((0, 0.15, 0.62)), (1.6, 0.7, 0.12), mat('capo', '#1a1c20', 0.3, 0.6))
SHOTS = [dict(n='a', cam=(0.45, -0.5, 0.3), mira=(0, 0, 0.1), lens=55, dof=1.6),
         dict(n='b', cam=(40.0, -1.2, 1.15), mira=(40, 0.3, 1.0), lens=35, dof=4.0, pre=lambda e: hdri('countrytrax_midday', 1.0))]
