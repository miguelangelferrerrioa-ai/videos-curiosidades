# Nº 9 · El «Bloop»: océano oscuro con un hidrófono y un iceberg que se parte.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(9)
    hdri('dalkey_view', 0.6, rot=1.0)
    mar = agua('mar9', '#06141c', 0.08); plano((0, 0, 0), (4000, 4000), mar)
    hielo = pbr('snow_02', 8, tinte='#d8ecf8'); azul = mat('hielo_az', '#7fb8d8', 0.15, trans=0.3)
    # iceberg partido en dos bloques
    for k, (x, rz, s) in enumerate([(-28, 0.15, 1.0), (16, -0.25, 0.8)]):
        o = montana((x, 260, -10), 40 * s, 60 * s, hielo, rugoso=0.35, semilla=k + 3); o.rotation_euler.y = rz
    caja((-6, 252, 20), (6, 30, 40), azul, rot=(0, 0.1, 0))
    for _ in range(30): roca((random.uniform(-40, 40), random.uniform(200, 240), 0.5), random.uniform(0.6, 2.5), hielo, semilla=random.randint(0, 99))
    # bajo el agua (z<0): hidrófono colgado de un cable
    H = Vector((0, 0, -40)); metal = mat('hidro', '#c8b070', 0.3, 1.0)
    entre(H + Vector((0, 0, 40)), H + Vector((0, 0, 1.2)), 0.02, mat('cable', '#111', 0.5))
    cilindro(H, 0.3, 1.8, metal); esfera(H + Vector((0, 0, -0.9)), 0.3, metal); cilindro(H + Vector((0, 0, 0.6)), 0.35, 0.1, mat('banda', '#202020', 0.4))
    luz('SPOT', H + Vector((3, -6, 25)), 8000, '#5fa0c8', mira=H, spot_size=0.6, spot_blend=1.0)
    plano((0, 0, -0.02), (4000, 4000), mat('techo_mar', '#0a2a3a', 0.2, emis='#163c50', fuerza=0.2), rot=(math.pi, 0, 0))
    caja((0, 0, -100.3), (600, 600, 200), mat('fondo_mar', '#000000', emis='#04202c', fuerza=1.0))
    v = niebla(0.02, '#0a3a50', 300, 0.6); v.location = (0, 0, -150); v.scale = (1, 1, 0.98)
    pt = mat('part9', '#000', emis='#80b8d0', fuerza=1.0); pp = proto([esfera((random.uniform(-3, 3), random.uniform(-3, 3), random.uniform(-3, 3)), 0.02, pt, seg=4) for _ in range(40)], 'part')
    for _ in range(30): copia(pp, H + Vector((random.uniform(-12, 12), random.uniform(-6, 20), random.uniform(-8, 8))), random.uniform(0, 6))
    return {}

SHOTS = [
    dict(n='a', cam=(-120, -60, 8), mira=(-5, 250, 25), lens=50),
    dict(n='b', cam=(2.2, -4.5, -39.4), mira=(0, 0, -40), lens=35, dof=4.5),
    dict(n='c', cam=(-6, 140, 4), mira=(-6, 252, 22), lens=40),
]
