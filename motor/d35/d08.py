# Nº 8 · Velcro (de Mestral, 1941): cardos enganchados en una tela de lana en un prado; los ganchos «al microscopio».
from comun import *
def build():
    base('autumn_hill_view', 1.0, rot=0.0, suelo=None)
    plano((0, 0, 0), (40, 40), pbr('leafy_grass', 1.5)); caja((0, 0, 0.02), (0.8, 0.6, 0.04), mat_ruido('lana', '#3a2a22', '#5a4434', 60, 1.0, 0.6))
    mc = mat_ruido('cardo', '#4a3a1a', '#7a6030', 30, 0.9, 0.4); mg = mat('gancho', '#6a5226', 0.6); random.seed(9)
    for _ in range(12): cardo((random.uniform(-.25, .25), random.uniform(-.2, .2), 0.052), 0.012, mc, mg)
    B = Vector((40, 0, 0)); m2 = mat('gancho_m', '#c8a060', 0.5); fib = mat('fibra', '#8a7a6a', 0.8)
    for i in range(14):
        for j in range(9):
            p = B + Vector((i * 0.12 - 0.8, j * 0.12, 0)); entre(p, p + Vector((0, 0, 0.3)), 0.012, m2, v=8)
            entre(p + Vector((0, 0, 0.3)), p + Vector((0.05, 0, 0.33)), 0.012, m2, v=8); entre(p + Vector((0.05, 0, 0.33)), p + Vector((0.07, 0, 0.29)), 0.011, m2, v=8)
    for k in range(30): entre(B + Vector((-0.9, k * 0.035, 0.3 + random.uniform(-0.03, 0.03))), B + Vector((0.9, k * 0.035 + random.uniform(-.05, .05), 0.3)), 0.006, fib, v=6)
    caja(B + Vector((0, 0.5, -0.01)), (2.4, 1.6, 0.02), mat('base8', '#1a1410', 0.9))
    luz('AREA', B + Vector((0.5, -1.0, 1.2)), 60, '#ffe0c0', mira=B + Vector((0, 0.5, 0.2)), size=1); luz('AREA', B + Vector((-1.0, 1.5, 0.8)), 30, '#80a0ff', mira=B, size=1)
SHOTS = [dict(n='a', cam=(0.28, -0.32, 0.22), mira=(0, 0, 0.05), lens=60, dof=1.4),
         dict(n='b', cam=(40.6, -0.9, 0.7), mira=(40, 0.4, 0.25), lens=40, dof=2.0, pre=lambda e: cielo_color('#05070a', '#0a0c10', 0.3))]
