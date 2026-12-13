# Nº 3 · Kyū-Shirataki: andén de madera en la nieve, tren de un vagón, una chica esperando sola.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(3)
    hdri('rural_winter_roadside', 0.7, rot=1.8)
    nieve = pbr('snow_02', 5, proy='MUNDO'); terreno(600, 200, 1.5, 0.02, nieve)
    for i, (x, y) in enumerate([(-200, 300), (150, 340), (400, 260)]): montana((x, y, 0), 200, 110, mat_pendiente('m3', '#eef2f6', '#3a4048', 0.6, 0.05), semilla=i + 7)
    # vías
    hierro = mat('riel', '#3a3a3a', 0.3, 1.0); trav = mat('traviesa', '#3a2a1e', 0.9)
    caja((0, 0, 0.35), (600, 0.08, 0.12), hierro); caja((0, 1.07, 0.35), (600, 0.08, 0.12), hierro)
    tv = proto([caja((x, 0.53, 0.22), (0.25, 2.4, 0.15), trav) for x in range(0, 20)], 'trav')
    for k in range(-15, 15): copia(tv, (k * 20, 0, 0))
    # andén de madera con caseta y cartel
    tabla = pbr('brown_planks_05', 1.5, proy='MUNDO'); caja((0, -3.2, 0.5), (24, 3.2, 1.0), tabla); plano((0, -3.2, 1.02), (24, 3.2), nieve)
    caja((-6, -4.5, 2.2), (3, 1.6, 2.4), tabla); caja((-6, -4.5, 3.5), (3.6, 2.2, 0.15), mat('tejado3', '#2a2a2c', 0.6))
    caja((4, -4.3, 2.4), (2.4, 0.1, 0.7), mat('cartel3', '#f2f0e8', 0.6)); 
    for dx in (-1, 1): caja((4 + dx, -4.3, 1.6), (0.08, 0.08, 1.4), tabla)
    modelo('street_lamp_02', (-9, -4.4, 1.0), (0, 0, 0), 2.4)
    modelo('painted_wooden_bench', (0, -4.2, 1.0), (0, 0, 0), 1.0)
    persona((1.5, -2.6, 1.0), m_ropa=mat('abrigo3', '#1a2a4a', 0.8), alto=1.58, rot=math.pi / 2)
    caja((1.75, -2.6, 1.85), (0.35, 0.12, 0.25), mat('mochila', '#7a2a2a', 0.8))
    # tren de un vagón (blanco y verde, estilo JR Hokkaido)
    W = Vector((-40, 0.53, 0)); bl = mat('tren_b', '#e8e6e0', 0.4, 0.2); vd = mat('tren_v', '#2a7a4a', 0.4, 0.2); vm = mat('vent3', '#1a2028', 0.1, emis='#ffe6b0', fuerza=1.0)
    caja(W + Vector((0, 0, 2.2)), (20, 2.9, 3.0), bl); caja(W + Vector((0, 0, 1.5)), (20.05, 2.95, 0.35), vd)
    for k in range(7): caja(W + Vector((-8 + k * 2.6, -1.47, 2.6)), (1.6, 0.05, 0.9), vm)
    luz('SPOT', W + Vector((10.2, 0, 2.0)), 3000, '#fff2d0', mira=W + Vector((60, 0, 0.5)), spot_size=0.6)
    for _ in range(60): modelo('fir_tree_01', (random.uniform(-150, 150), random.uniform(15, 80), 0), (0, 0, random.uniform(0, 6)), random.uniform(0.8, 1.4))
    nv = mat('copo', '#ffffff', 0.5, emis='#ffffff', fuerza=0.5)
    pp = proto([esfera((random.uniform(-3, 3), random.uniform(-3, 3), random.uniform(-3, 3)), 0.025, nv, seg=4) for _ in range(50)], 'copos')
    for _ in range(40): copia(pp, (random.uniform(-20, 20), random.uniform(-15, 10), random.uniform(2, 8)), random.uniform(0, 6))
    niebla(0.006, '#dfe6ee', 700, 0.3)
    return {}

SHOTS = [
    dict(n='a', cam=(14, -14, 2.4), mira=(-4, -2, 2), lens=30),
    dict(n='c', cam=(-60, -30, 12), mira=(-30, 0, 1), lens=35),
]
