# Nº 11 · Las abejas reconocen caras: campo de flores con abejas al atardecer y el laboratorio con el microscopio y las fotos de caras.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def abeja(loc, rot=0, s=0.06):
    neg = mat('abeja_n', '#0a0806', 0.5); am = mat('abeja_a', '#c88a10', 0.5); ala = mat('ala', '#d8e8f0', 0.05, trans=0.8)
    x, y, z = loc; ps = []
    for k in range(4): ps.append(esfera((x - k * 0.5 * s, y, z), 0.42 * s, am if k % 2 == 0 else neg, (1.0, 0.9, 0.9)))
    ps.append(esfera((x + 0.55 * s, y, z + 0.05 * s), 0.4 * s, neg)); ps.append(esfera((x + 1.0 * s, y, z + 0.08 * s), 0.3 * s, neg))
    for lado in (-1, 1): ps.append(esfera((x + 0.2 * s, y + lado * 0.7 * s, z + 0.45 * s), 1, ala, (0.6 * s, 0.35 * s, 0.03 * s), rot=(lado * 0.4, 0, lado * 0.3)))
    o = unir(ps, 'abeja'); o.rotation_euler.z = rot; return o

def build():
    nueva(11)
    hdri('citrus_orchard', 0.6, rot=0.8); luz('SUN', (0, 0, 40), 2.5, '#ffcf90', mira=(-20, 30, 0))
    plano((0, 0, 0), (200, 200), pbr('leafy_grass', 3, proy='MUNDO'))
    tallo = mat('tallo', '#2a4a1a', 0.7); colores = ['#e8d040', '#f2f0e8', '#c060c0', '#e89030']
    pro = []
    for k in range(5):
        ps = []
        for _ in range(25):
            x, y = random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5); h = random.uniform(0.25, 0.6); c = random.choice(colores)
            ps.append(entre((x, y, 0), (x, y, h), 0.006, tallo, v=4)); ps.append(esfera((x, y, h), 0.04, mat('flor' + c, c, 0.7), (1, 1, 0.35), seg=8))
        pro.append(proto(ps, 'flores'))
    for _ in range(110): copia(random.choice(pro), (random.uniform(-7, 7), random.uniform(-3, 16), 0), random.uniform(0, 6.3))
    for i in range(12):
        abeja((random.uniform(-1.5, 1.5), random.uniform(-0.5, 4), random.uniform(0.4, 0.9)), rot=random.uniform(0, 6))
    abeja((0.15, 0.4, 0.55), rot=2.6, s=0.06)
    # laboratorio (a +500)
    Lb = Vector((500, 0, 0))
    plano(Lb, (20, 20), pbr('old_wood_floor', 2)); caja(Lb + Vector((0, 3, 2)), (10, 0.2, 4), pbr('concrete', 2, tinte='#c8c4bc'))
    caja(Lb + Vector((0, 1.2, 0.9)), (3.2, 1.4, 0.06), pbr('brown_planks_05', 1.5))
    for sx in (-1.5, 1.5):
        for sy in (0.6, 1.8): caja(Lb + Vector((sx, sy, 0.45)), (0.06, 0.06, 0.9), mat('pata_m', '#222', 0.5, 1.0))
    modelo('vintage_microscope', Lb + Vector((-0.6, 1.3, 0.93)), (0, 0, 0.6), 1.0)
    # tablero con 4 «fotos de caras» (siluetas: las caras reales las pone Remotion si hace falta)
    caja(Lb + Vector((0.8, 1.6, 1.2)), (0.9, 0.05, 0.6), mat('carton', '#d8d0c0', 0.9), rot=(0.5, 0, 0))
    for k in range(4):
        px = 0.48 + (k % 2) * 0.42; pz = 1.33 - (k // 2) * 0.26
        caja(Lb + Vector((px, 1.56 - (k // 2) * 0.12, pz)), (0.3, 0.01, 0.2), mat('foto%d' % k, ['#8a7a6a', '#6a6a7a', '#9a8a7a', '#7a6a5a'][k], 0.7), rot=(0.5, 0, 0))
    esfera(Lb + Vector((0.8, 1.3, 1.15)), 0.02, mat('gota_az', '#ffffff', 0.0, trans=1.0))
    abeja(Lb + Vector((0.7, 1.25, 1.2)), rot=1.6, s=0.012)
    modelo('vintage_oil_lamp', Lb + Vector((1.3, 1.4, 0.93)), (0, 0, 0), 1.0)
    luz('AREA', Lb + Vector((-2, -2, 3)), 120, '#ffe8c8', mira=Lb + Vector((0, 1.2, 1)), size=2); luz('POINT', Lb + Vector((1.3, 1.4, 1.3)), 30, '#ffb060')
    return {}

SHOTS = [
    dict(n='a', cam=(0.7, -0.2, 0.62), mira=(0.15, 0.4, 0.55), lens=85, dof=1.2),
    dict(n='b', cam=(-2.5, -2, 1.0), mira=(1.5, 6, 0.6), lens=35, dof=2.8),
    dict(n='c', cam=(500 - 0.6, -0.4, 1.35), mira=(500 + 0.2, 1.4, 1.0), lens=30, dof=4.0),
]
