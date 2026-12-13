# Nº 9 · Super Glue (Coover, 1942/1951): el fusil con mira en la mesa de Kodak y la gota que pega dos placas; cabina de reactor en el hangar.
from comun import *
def build():
    base('machine_shop_02', 0.8, rot=0.7, suelo='concrete_floor_worn_001', esc=2.0)
    t = mesa((0, 0, 0), (1.8, 0.9), 0.85, mat('mesa_met', '#3a3e42', 0.4, 0.8))
    modelo('bolt_action_rifle_7_62', (0, 0.15, t + 0.03), (0, 0, 0.2), 1.0)
    v = vidrio(); cilindro((0.35, -0.2, t + 0.05), 0.03, 0.1, v, rot=(0, math.pi / 2, 0))
    caja((-0.3, -0.2, t + 0.003), (0.12, 0.08, 0.004), v); caja((-0.24, -0.2, t + 0.008), (0.12, 0.08, 0.004), v)
    esfera((-0.27, -0.2, t + 0.012), 0.008, mat('gota', '#f0f0e8', 0.02, trans=0.8))
    luz('AREA', (0.8, -1.2, 2.0), 120, '#f0f4ff', mira=(0, 0, 0.9), size=1.5)
    B = Vector((40, 0, 0)); alu = mat('alu', '#9aa0a6', 0.3, 1.0); esfera(B + Vector((0, 0, 1.0)), 1.0, alu, (4.0, 0.9, 0.7))
    esfera(B + Vector((1.4, 0, 1.55)), 0.55, vidrio('cupula', '#dff0ff'), (1.6, 0.7, 0.6))
SHOTS = [dict(n='a', cam=(0.7, -0.9, 1.25), mira=(0, 0, 0.9), lens=40, dof=2.5),
         dict(n='b', cam=(43.5, -3.5, 2.2), mira=(41.0, 0, 1.4), lens=35, dof=6.0, pre=lambda e: hdri('aircraft_workshop_01', 1.0))]
