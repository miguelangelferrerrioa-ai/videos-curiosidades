# Nº 3 · Marcapasos (Greatbatch, 1956): mesa de electrónica con el osciloscopio dando pulsos; el marcapasos sobre tela azul.
from comun import *
def build():
    base('machine_shop_02', 0.45, rot=2.2, suelo='concrete_floor_worn_001', esc=2.0)
    t = mesa((0, 0, 0), (1.8, 0.85), 0.8)
    modelo('circuit_board', (0, -0.05, t), (0, 0, 0.1), 1.0); modelo('retro_multimeter', (0.55, 0.1, t), (0, 0, -0.4), 1.0)
    caja((-0.55, 0.15, t + 0.17), (0.4, 0.35, 0.34), mat('osc', '#3a4048', 0.5, 0.5)); caja((-0.55, -0.026, t + 0.19), (0.26, 0.01, 0.2), mat('osc_p', '#000000', emis='#0a2010', fuerza=1))
    g = mat('traza', '#000000', emis='#6aff8a', fuerza=8); x0 = -0.67
    pts = [(0, 0), (0.05, 0), (0.055, 0.07), (0.06, -0.02), (0.065, 0), (0.12, 0), (0.125, 0.07), (0.13, -0.02), (0.135, 0), (0.19, 0), (0.195, 0.07), (0.2, -0.02), (0.205, 0), (0.24, 0)]
    for (a, b), (c, d) in zip(pts, pts[1:]): entre((x0 + a, -0.033, t + 0.17 + b), (x0 + c, -0.033, t + 0.17 + d), 0.0025, g, v=6)
    random.seed(13); cols = ['#a04020', '#202020', '#3060c0', '#d0a020']
    for _ in range(10):
        c = random.choice(cols); cilindro((random.uniform(0.1, 0.5), random.uniform(-0.35, -0.2), t + 0.006), 0.006, 0.03, mat('res' + c, c, 0.5), rot=(0, math.pi / 2, random.uniform(0, 3)), v=10)
    luz('AREA', (0.5, -1.2, 1.9), 90, '#e8f0ff', mira=(0, 0, 0.85), size=1.5)
    B = Vector((40, 0, 0)); t2 = mesa(B, (1.2, 0.8), 0.8); caja(B + Vector((0, 0, t2 + 0.003)), (1.0, 0.7, 0.006), mat_ruido('tela3', '#1a3a7a', '#2a4a8a', 80, 1.0, 0.3))
    esfera(B + Vector((0, 0, t2 + 0.018)), 0.045, mat('titanio', '#a8acb0', 0.25, 1.0), (1.2, 1, 0.3))
    caja(B + Vector((0, 0.05, t2 + 0.02)), (0.04, 0.025, 0.02), mat('cabezal', '#dfe8e0', 0.1, trans=0.5))
    curva_bezier([B + Vector((x, y, t2 + 0.02)) for x, y in [(0, 0.07), (0.1, 0.18), (0.25, 0.1), (0.35, 0.22)]], 0.004, mat('cable_m', '#e8e4dc', 0.4))
    luz('AREA', B + Vector((0.4, -0.8, 1.3)), 40, '#ffffff', mira=B + Vector((0, 0, 0.8)), size=0.8)
SHOTS = [dict(n='a', cam=(0.45, -0.95, 1.15), mira=(-0.25, 0.0, 0.95), lens=40, dof=2.0),
         dict(n='b', cam=(40.22, -0.32, 1.02), mira=(40.05, 0.05, 0.81), lens=55, dof=1.4)]
