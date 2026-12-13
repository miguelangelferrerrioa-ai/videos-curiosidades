# Nº 6 · Pósit (Silver y Fry): libro de himnos con notas amarillas en un banco de la iglesia; pared de oficina llena de notas.
from comun import *
def build():
    base('afrikaans_church_interior', 0.9, rot=0.0, suelo=None)
    plano((0, 0, 0), (40, 40), pbr('old_wood_floor', 1.5)); caja((0, 0, 0.42), (2.5, 0.45, 0.06), pbr('brown_planks_05', 1.0, nombre='mesa35', tinte='#7a5838'))
    tapa = mat('tapa', '#3a1410', 0.6); hoja = mat_ruido('papel6', '#b8ac90', '#d0c4a8', 50, 0.9, 0.05)
    caja((0, 0, 0.47), (0.24, 0.17, 0.035), hoja, rot=(0, 0, 0.2)); caja((0, 0, 0.452), (0.25, 0.18, 0.006), tapa, rot=(0, 0, 0.2))
    am = mat('postit', '#f6e04a', 0.8)
    for k in range(4): caja((0.08 - k * 0.05, 0.05 + 0.02 * k, 0.49), (0.04, 0.04, 0.002), am, rot=(0.3, 0, 0.2 + k * 0.05))
    luz('AREA', (0.6, -0.8, 1.4), 40, '#ffe8c0', mira=(0, 0, 0.45), size=1)
    B = Vector((40, 0, 0)); caja(B + Vector((0, 0.5, 1.5)), (5, 0.1, 3), pbr('beige_wall_001', 2.0)); random.seed(11)
    cols = ['#f6e04a', '#f6e04a', '#f6e04a', '#ff9ec8', '#8ee0f0', '#b8f070']
    for _ in range(140):
        c = random.choice(cols); caja(B + Vector((random.uniform(-1.6, 1.6), 0.44, random.uniform(0.8, 2.3))), (0.076, 0.002, 0.076), mat('pi' + c, c, 0.8), rot=(0, random.uniform(-.1, .1), 0))
    luz('AREA', B + Vector((0.8, -1.5, 2.0)), 150, '#fff4e0', mira=B + Vector((0, 0.5, 1.5)), size=2)
SHOTS = [dict(n='a', cam=(0.35, -0.45, 0.78), mira=(0, 0.02, 0.47), lens=50, dof=1.6),
         dict(n='b', cam=(40.7, -1.6, 1.5), mira=(40, 0.45, 1.55), lens=35, dof=4.0)]
