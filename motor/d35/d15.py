# Nº 15 · Corn Flakes (Kellogg): cocina del balneario con la olla de trigo, los rodillos y los copos; cuenco de cereales.
from comun import *
def build():
    base('old_hall', 0.7, rot=0.5, suelo='checkered_pavement_tiles', esc=1.2)
    t = mesa((0, 0, 0), (2.2, 1.0), 0.9)
    met = mat('olla', '#6a6e70', 0.35, 1.0); cilindro((-0.6, 0.1, t + 0.15), 0.22, 0.3, met, v=40)
    esfera((-0.6, 0.1, t + 0.27), 0.2, mat_ruido('trigo', '#a07838', '#d8b070', 40, 0.9, 0.4), (1, 1, 0.2))
    ac = mat('rodillo', '#9a9ea2', 0.2, 1.0)
    for dz in (0.0, 0.14): cilindro((0.35, 0.2, t + 0.1 + dz), 0.07, 0.7, ac, rot=(0, math.pi / 2, 0), v=40)
    cop = mat_ruido('copo', '#c88a3a', '#f0c070', 20, 0.7, 0.5); random.seed(3)
    caja((0.4, -0.25, t + 0.003), (0.9, 0.4, 0.006), mat('bandeja', '#3a3c3e', 0.4, 1.0))
    for _ in range(160): esfera((random.uniform(0.0, 0.8), random.uniform(-0.42, -0.08), t + 0.01), 0.025, cop, (1, random.uniform(0.6, 1), 0.12), rot=(random.uniform(-.3, .3), random.uniform(-.3, .3), random.uniform(0, 6)), seg=8)
    luz('AREA', (1.2, -1.5, 2.6), 150, '#ffe0b8', mira=(0, 0, 0.9), size=2)
    B = Vector((40, 0, 0)); t2 = mesa(B, (1.2, 0.8), 0.75)
    modelo('wooden_bowl_01', B + Vector((0, 0, t2)), (0, 0, 0), 1.0)
    esfera(B + Vector((0, 0, t2 + 0.05)), 0.12, mat('leche', '#f4f0e8', 0.3), (1, 1, 0.12))
    for _ in range(40): esfera(B + Vector((random.gauss(0, 0.06), random.gauss(0, 0.06), t2 + 0.07)), 0.02, cop, (1, 0.8, 0.15), rot=(random.uniform(-.5, .5), 0, random.uniform(0, 6)), seg=8)
    luz('AREA', B + Vector((0.8, -1.0, 1.8)), 60, '#ffe0b8', mira=B + Vector((0, 0, 0.8)), size=1)
SHOTS = [dict(n='a', cam=(1.3, -1.6, 1.5), mira=(0.1, -0.1, 1.0), lens=35, dof=3.0),
         dict(n='b', cam=(40.35, -0.45, 1.1), mira=(40, 0, 0.8), lens=50, dof=1.6)]
