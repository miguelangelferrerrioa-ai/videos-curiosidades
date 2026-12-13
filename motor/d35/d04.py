# Nº 4 · Rayos X (Röntgen, 1895): laboratorio a oscuras, el tubo que brilla y la pantalla fluorescente; la radiografía de la mano con anillo.
from comun import *
def build():
    base('old_hall', 0.04, rot=0.0, suelo='old_wood_floor', esc=1.5)
    t = mesa((0, 0, 0), (2.0, 0.9), 0.8)
    esfera((-0.4, 0, t + 0.25), 0.11, vidrio('vid4', '#e0ffe8'), (1.6, 1, 1)); esfera((-0.4, 0, t + 0.25), 0.04, mat('glow4', '#000000', emis='#60ff90', fuerza=20))
    for s in (-1, 1): entre((-0.4 + s * 0.17, 0, t + 0.25), (-0.4 + s * 0.3, 0, t + 0.25), 0.01, mat('cobre', '#b8703a', 0.3, 1.0))
    for s in (-1, 1): cilindro((-0.4 + s * 0.3, 0, t + 0.125), 0.012, 0.25, mat('soporte', '#2a2a2a', 0.5, 0.6))
    caja((0.55, 0.05, t + 0.2), (0.3, 0.01, 0.3), mat('pantalla4', '#102010', 0.5, emis='#7aff9a', fuerza=1.2))
    luz('POINT', (-0.4, 0, t + 0.25), 8, '#60ff90'); luz('POINT', (0.55, -0.1, t + 0.2), 4, '#7aff9a')
    B = Vector((40, 0, 0)); caja(B + Vector((0, 0, 1.0)), (0.9, 0.01, 1.2), mat('placa', '#050a10', 0.4, emis='#203040', fuerza=1.5))
    hu = mat('hueso', '#000000', emis='#cfe6ff', fuerza=4)
    def hueso(a, b, r): entre(B + Vector((a[0], -0.02, a[1])), B + Vector((b[0], -0.02, b[1])), r, hu, v=10)
    hueso((-0.03, 0.45), (-0.04, 0.80), 0.022); hueso((0.05, 0.45), (0.07, 0.80), 0.018)
    dedos = [(-0.16, 1.02, -0.32, 1.18), (-0.07, 1.05, -0.09, 1.42), (0.02, 1.06, 0.02, 1.48), (0.1, 1.05, 0.13, 1.42), (0.18, 1.02, 0.25, 1.32)]
    for i, (x0, z0, x1, z1) in enumerate(dedos):
        bx = (-0.08 + i * 0.065, 0.84); hueso(bx, (x0, z0), 0.014); hueso((x0, z0), ((x0 + x1) / 2, (z0 + z1) / 2), 0.011); hueso(((x0 + x1) / 2, (z0 + z1) / 2), (x1, z1), 0.009)
    cilindro(B + Vector((0.13, -0.03, 1.15)), 0.028, 0.012, mat('anillo', '#000000', emis='#ffffff', fuerza=12), rot=(math.pi / 2, 0, 0.3))
SHOTS = [dict(n='a', cam=(0.4, -1.3, 1.25), mira=(0.05, 0, 1.0), lens=40, dof=2.5),
         dict(n='b', cam=(40.0, -1.9, 1.0), mira=(40, 0, 1.0), lens=50, pre=lambda e: cielo_color('#000000', '#000000', 0))]
