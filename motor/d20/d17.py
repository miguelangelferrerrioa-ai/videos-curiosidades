# Nº 17 · Tardígrados: el «osito de agua» en el musgo, la cápsula FOTON en órbita y la gota que lo despierta.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def tardigrado(loc, rot=0, escala=1.0, seco=False):
    piel = mat_ruido('piel_tard', '#9c8466', '#d4bfa0', 6, 0.45, 0.3) if not seco else mat_ruido('piel_seca', '#6a5a46', '#8c7a60', 8, 0.8, 0.6)
    x, y, z = loc; s = escala; ps = []
    for i in range(5):                                    # cuerpo en segmentos
        ps.append(esfera((x - 0.9 * s + i * 0.45 * s, y, z + 0.45 * s), (0.42 if 0 < i < 4 else 0.34) * s, piel, (1.0, 0.95, 0.85)))
    ps.append(esfera((x + 1.05 * s, y, z + 0.42 * s), 0.28 * s, piel, (1.1, 1, 0.9)))                 # cabeza
    ps.append(cilindro((x + 1.33 * s, y, z + 0.4 * s), 0.07 * s, 0.1 * s, mat('boca', '#3a2a1a', 0.5), rot=(0, math.pi / 2, 0)))
    for lado in (-1, 1):
        ps.append(esfera((x + 1.15 * s, y + lado * 0.15 * s, z + 0.55 * s), 0.035 * s, mat('ojo', '#050505', 0.1)))
        for k in range(4):
            px = x - 0.95 * s + k * 0.6 * s; py = y + lado * 0.34 * s
            pie = (px + 0.05 * s, py + lado * 0.22 * s, z + 0.03 * s)
            ps.append(entre((px, py, z + 0.35 * s), pie, 0.11 * s, piel, r2=0.08 * s))
            for g in range(3):
                ps.append(entre(pie, (pie[0] + (g - 1) * 0.05 * s + 0.06 * s, pie[1] + lado * 0.07 * s, z - 0.02 * s), 0.012 * s, mat('una', '#2a2016', 0.4), r2=0.002 * s, v=6))
    o = unir(ps, 'tardigrado'); o.rotation_euler.z = rot; return o

def musgo(c, area, n, alto=0.6):
    verde = mat_ruido('musgo', '#1b3a12', '#4f7a26', 4, 0.8, 0.4); ps = []
    for _ in range(n):
        p = (c[0] + random.uniform(-area, area), c[1] + random.uniform(-area, area), c[2])
        h = alto * random.uniform(0.6, 1.4); ps.append(entre(p, (p[0] + random.gauss(0, 0.08), p[1] + random.gauss(0, 0.08), p[2] + h), 0.025, verde, r2=0.01, v=5))
        if random.random() < 0.5: ps.append(esfera((p[0], p[1], p[2] + h), 0.05, verde, seg=6))
    return unir(ps, 'musgo')

def build():
    nueva(17)
    hdri('misty_pines', 0.7, rot=0.5)
    # --- macro del musgo: rocas con musgo reales, gotas de rocío y el tardígrado diminuto ---
    plano((0, 0, 0), (60, 60), pbr('forest_ground_04', 1.5))
    modelo('rock_moss_set_01', (0, 1.2, 0), (0, 0, 0.3), 1.0); modelo('rock_moss_set_02', (-1.5, 3.5, 0), (0, 0, 2.0), 1.2)
    for k in range(5): modelo('fern_02', (random.uniform(-3, 3), random.uniform(2, 6), 0), (0, 0, random.uniform(0, 6)), 1.0)
    vidrio = mat('rocio', '#ffffff', 0.0, trans=1.0)
    for _ in range(60): esfera((random.uniform(-1.2, 1.2), random.uniform(0.4, 2.2), random.uniform(0.05, 0.6)), random.uniform(0.004, 0.015), vidrio, (1, 1, 0.8), seg=16)
    tardigrado((0.15, 0.25, 0.0), rot=-0.4, escala=0.004)
    luz('AREA', (-1.5, -2, 2), 60, '#fff0d8', mira=(0, 0.5, 0.2), size=1.5)
    # --- la gota que lo despierta (a +200): plano macro con gota grande y fondo desenfocado ---
    G = Vector((200, 0, 0))
    plano(G, (60, 60), pbr('forest_ground_04', 1.5)); modelo('rock_moss_set_01', G + Vector((0, 0.4, -0.3)), (0, 0, 1.2), 1.0)
    esfera(G + Vector((0.0, 0.0, 0.42)), 0.06, vidrio, (1.2, 1.1, 0.75), seg=64)
    luz('AREA', G + Vector((-1, -1.2, 1.2)), 40, '#fff0d8', mira=G + Vector((0, 0, 0.4)), size=1); luz('POINT', G + Vector((0.4, 0.6, 0.7)), 5, '#bfe0ff')
    # --- la cápsula en órbita (a +5000): Tierra real debajo ---
    O = Vector((5000, 0, 0))
    tierra(O + Vector((0, 0, -620)), 600, sol_dir=(0.5, -0.4, 0.6), luces=0.0, rot=(0.3, 0.2, 1.0))
    luz('SUN', O + Vector((0, 0, 50)), 5, '#fff6e8', mira=O + Vector((-6, 5, -8)))
    blanco = mat_ruido('pintura', '#c8c8c4', '#e8e8e4', 30, 0.45, 0.15)
    oro = mat_ruido('mylar', '#8a5a18', '#e0b050', 40, 0.25, 0.8, metal=1.0); panel = mat_ruido('celdas', '#0a1430', '#1a2a58', 60, 0.15, 0.2, metal=0.5)
    esfera(O, 1.15, blanco, seg=64); cilindro(O + Vector((0, 0, -1.6)), 1.1, 1.6, oro, v=48); cilindro(O + Vector((0, 0, -2.6)), 0.9, 0.6, blanco, r2=0.6, v=48)
    for k in range(12): cilindro(O + Vector((1.1 * math.cos(k / 2), 1.1 * math.sin(k / 2), -1.6)), 0.03, 1.6, mat('tubo', '#555', 0.3, 1.0), v=8)
    caja(O + Vector((0, -1.25, 0.2)), (0.9, 0.06, 0.6), blanco); caja(O + Vector((0, -1.45, 0.62)), (0.9, 0.5, 0.04), oro, rot=(0.9, 0, 0))
    for sg in (-1, 1): caja(O + Vector((sg * 2.8, 0, -1.6)), (3.4, 0.03, 1.1), panel); entre(O + Vector((sg * 1.1, 0, -1.6)), O + Vector((sg * 1.2, 0, -1.6)), 0.04, blanco)
    neg = mat('espacio', '#000000', 1.0, emis='#000000', fuerza=0.0); bpy.ops.mesh.primitive_uv_sphere_add(radius=2500, location=O, segments=32, ring_count=16); bpy.context.object.data.materials.append(neg)
    for _ in range(600): esfera(O + Vector((random.uniform(-1, 1), random.uniform(0.2, 1), random.uniform(-0.2, 1))).normalized() * 2400, 1.5, mat('estrella17', '#000', emis='#ffffff', fuerza=3), seg=4)
    return {}

SHOTS = [
    dict(n='a', cam=(2.2, -3.0, 0.9), mira=(0.2, 1.0, 0.5), lens=85, dof=2.8),
    dict(n='b', cam=(5000 + 5, -6.5, 1.5), mira=(5000, 0, -1.0), lens=35, vcam=(5000 + 4, -7.5, 1.0)),
    dict(n='c', cam=(200 + 0.25, -0.35, 0.5), mira=(200, 0, 0.42), lens=85, dof=2.8),
]
