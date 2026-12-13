# Nº 11 · Teflón (Plunkett, 1938): la bombona en la báscula de la planta química; la bombona cortada con el polvo blanco.
from comun import *
def bombona(loc, m, rot=None):
    x, y, z = loc
    if rot: cilindro((x, y, z), 0.13, 0.5, m, rot=rot, v=40); return
    cilindro((x, y, z + 0.65), 0.13, 1.3, m, v=40); esfera((x, y, z + 1.3), 0.13, m, (1, 1, 0.5)); cilindro((x, y, z + 1.42), 0.03, 0.1, mat('valv', '#8a6a3a', 0.3, 1.0))
def build():
    base('industrial_workshop_foundry', 0.8, rot=0.3, suelo='concrete_floor_worn_001', esc=2.0)
    acero = mat('bomb11', '#5a6a5e', 0.35, 0.9)
    for k in range(5): bombona((-1.3 + k * 0.32, 0.8, 0), acero)
    caja((0, 0, 0.05), (0.6, 0.6, 0.1), mat('bascula', '#2a2c2e', 0.5, 0.8)); bombona((0, 0, 0.1), acero)
    caja((0.45, 0, 0.6), (0.05, 0.3, 1.2), mat('poste', '#3a3c3e', 0.5, 0.8)); cilindro((0.45, -0.16, 1.1), 0.13, 0.03, mat('esfera11', '#e8e4d8', 0.3), rot=(math.pi / 2, 0, 0), v=40)
    luz('AREA', (1.0, -1.5, 2.5), 200, '#d8e4f0', mira=(0, 0, 0.8), size=2)
    B = Vector((40, 0, 0)); t = mesa(B, (1.6, 0.8), 0.85, mat('mesa_met', '#3a3e42', 0.4, 0.8))
    for s in (-1, 1): bombona(B + Vector((s * 0.28, 0, t + 0.13)), acero, rot=(0, math.pi / 2, 0))
    pol = mat_ruido('polvo11', '#e8e8e4', '#ffffff', 30, 0.95, 0.5)
    for s in (-1, 1): cilindro(B + Vector((s * 0.03, 0, t + 0.13)), 0.12, 0.012, pol, rot=(0, math.pi / 2, 0), v=40)
    random.seed(6)
    for _ in range(60): esfera(B + Vector((random.gauss(0, 0.12), random.gauss(-0.15, 0.08), t + 0.005)), 0.012, pol, (1, 1, 0.4), seg=8)
    luz('AREA', B + Vector((0.6, -1.2, 1.8)), 90, '#e0e8f0', mira=B + Vector((0, 0, 0.9)), size=1.2)
SHOTS = [dict(n='a', cam=(1.4, -2.2, 1.3), mira=(0, 0.2, 0.9), lens=35, dof=3.5),
         dict(n='b', cam=(40.5, -0.8, 1.25), mira=(40, 0, 0.95), lens=50, dof=1.6)]
