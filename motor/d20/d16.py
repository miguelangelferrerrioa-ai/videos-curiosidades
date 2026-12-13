# Nº 16 · Mike, el pollo sin cabeza (Fruita, Colorado, 1945): el tocón con el hacha, la silueta de Mike al atardecer y la carpa de feria.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(1945)
    hdri('rural_evening_road', 0.9, rot=3.2)
    plano((0, 0, 0), (400, 400), pbr('brown_mud_dry', 3))
    tabla_r = pbr('brown_planks_05', 2, tinte='#a03020', nombre='granero'); tabla = pbr('brown_planks_05', 2, nombre='tabla16')
    casa((-14, 22, 0), 12, 16, 7, m_pared=tabla_r, m_tejado=mat('tejado_g', '#2a2622', 0.7))
    casa((14, 30, 0), 7, 9, 4.5, m_pared=pbr('brown_planks_05', 2, tinte='#e8e0d0', nombre='casa16'), ventanas=ventanas_mat('v16', '#ffc070', 2))
    for i in range(24): cilindro((-20 + i * 2, 5, 0.6), 0.07, 1.2, tabla, v=6)
    for z in (0.5, 1.0): caja((3, 5, z), (48, 0.06, 0.12), tabla)
    modelo('tree_stump_01', (0, 0, 0), (0, 0, 0.4), 0.7)
    modelo('wooden_axe_02', (0.05, 0.05, 0.55), (0.0, -0.9, 0.3), 1.0)
    modelo('wooden_bucket_01', (1.0, 0.8, 0), (0, 0, 0), 1.0)
    plumas = mat('pluma', '#e8e0d2', 0.9)
    for _ in range(30): esfera((random.gauss(0, 0.8), random.gauss(0, 0.8), 0.02), 0.04, plumas, (1.6, 0.6, 0.15), rot=(0, 0, random.uniform(0, 6)))
    # Mike: silueta de pollo sin cabeza (cuello corto) contra el sol
    blanco = mat_ruido('pluma_b', '#d8d0c0', '#f2ece0', 6, 0.9, 0.3)
    ave((3.0, 6.5, 0), blanco, m_pata=mat('pata', '#d6a040', 0.6), escala=0.9, rot=-0.3, cabeza=False)
    cilindro((3.0 + 0.3 * math.cos(-0.3), 6.5 + 0.3 * math.sin(-0.3), 0.9), 0.06, 0.22, blanco, rot=(0, 0.5, -0.3))
    # carpa de feria (a x=300) con bombillas
    F = Vector((300, 0, 0))
    carp = mat_ruido('carpa', '#7a1010', '#e8d8b8', 1.2, 0.8, estirar=(8, 1, 1))
    cilindro(F + Vector((0, 10, 3)), 7, 6, carp, v=32); cilindro(F + Vector((0, 10, 8)), 7.2, 4, carp, r2=0.2, v=32)
    caja(F + Vector((0, 2.9, 3.2)), (6, 0.2, 2.6), mat('cartel', '#d8c08a', 0.8))
    bomb = mat('bomb', '#000000', emis='#ffd27a', fuerza=25)
    for i in range(16): esfera(F + Vector((-3 + i * 0.4, 2.75, 4.6)), 0.07, bomb); esfera(F + Vector((-3 + i * 0.4, 2.75, 1.8)), 0.07, bomb)
    for i in range(4): luz('POINT', F + Vector((-3 + i * 2, 2.0, 4.6)), 30, '#ffd27a')
    for k in range(6): modelo('wooden_lantern_01', F + Vector((-10 + k * 4, -2, 0)), (0, 0, 0), 2.0)
    return {}

SHOTS = [
    dict(n='a', cam=(1.6, -2.0, 0.9), mira=(0, 0.2, 0.55), lens=40, dof=2.8),
    dict(n='c', cam=(300 + 4, -9, 2.4), mira=(300, 3, 3.3), lens=35),
]
