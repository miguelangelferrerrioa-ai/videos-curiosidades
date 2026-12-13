# Nº 14 · Play-Doh: pared empapelada sucia de hollín con la masa limpiadora; mesa de colegio con masas de colores.
from comun import *
def build():
    base('cabin', 0.6, rot=0.0, suelo='old_wood_floor', esc=1.5)
    caja((0, 1.0, 1.6), (6, 0.1, 3.2), pbr('decrepit_wallpaper', 1.6, nombre='papel14', tinte='#7a7062'))
    t = mesa((0, 0.5, 0), (1.6, 0.7), 0.8)
    esfera((-0.2, 0.45, t + 0.05), 0.11, mat_ruido('masa', '#d8d2c0', '#efe9da', 8, 0.8, 0.2), (1.3, 1, 0.55))
    esfera((0.25, 0.4, t + 0.03), 0.08, mat_ruido('masa_s', '#4a4640', '#8a857a', 8, 0.8, 0.2), (1.2, 1, 0.4))
    caja((0.35, 0.94, 1.25), (0.5, 0.01, 0.35), mat('limpio', '#d8cfb8', 0.9))
    luz('AREA', (-1.2, -1.2, 2.2), 90, '#ffd8a8', mira=(0, 0.6, 1.0), size=1.5)
    B = Vector((40, 0, 0)); t2 = mesa(B, (1.4, 0.9), 0.65)
    cols = ['#d83a2a', '#2a6ad8', '#f2c21a', '#2aa84a', '#e86ab0', '#f07a1a']; random.seed(4)
    for k, c in enumerate(cols):
        esfera(B + Vector((-0.5 + k * 0.2, random.uniform(-0.2, 0.1), t2 + 0.04)), 0.07, mat('pd' + c, c, 0.55), (1.2, 1, 0.6))
        cilindro(B + Vector((-0.5 + k * 0.2, 0.3, t2 + 0.06)), 0.05, 0.12, mat('bote' + c, c, 0.4), v=32)
    luz('AREA', B + Vector((0.6, -1.2, 1.8)), 80, '#fff0d8', mira=B + Vector((0, 0, 0.7)), size=1.5)
SHOTS = [dict(n='a', cam=(0.6, -1.4, 1.25), mira=(-0.05, 0.6, 1.0), lens=40, dof=2.2),
         dict(n='b', cam=(40.6, -1.0, 1.25), mira=(40, 0, 0.7), lens=40, dof=2.0)]
