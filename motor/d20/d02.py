# Nº 2 · Isla Bouvet: isla helada con acantilados y olas; el bote solitario en la laguna.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(2)
    hdri('dalkey_view', 0.7, rot=2.2)
    mar = agua('mar2', '#0a1a22', 0.12); plano((0, 0, 0), (6000, 6000), mar)
    hielo = mat_pendiente('isla2', '#eaf0f6', '#1c1e22', 0.55, 0.03, 0.6)
    isla = montana((0, 600, -60), 520, 420, hielo, rugoso=0.3, semilla=11)
    for _ in range(80): roca((random.uniform(-500, 500), random.uniform(80, 200), 0), random.uniform(3, 12), pbr('rock_wall_08', 6, tinte='#5a5a5a', nombre='roca2'), semilla=random.randint(0, 999))
    espuma = mat('espuma', '#e8eef2', 0.6, alpha=0.8)
    for _ in range(120):
        x = random.uniform(-500, 500); plano((x, random.uniform(150, 210), 0.2), (random.uniform(8, 30), random.uniform(1, 4)), espuma, rot=(0, 0, random.uniform(-0.3, 0.3)))
    # bote abandonado en la laguna (a x=2000)
    B = Vector((2000, 0, 0)); plano(B + Vector((0, 0, 0.05)), (200, 200), agua('laguna', '#122a30', 0.03))
    modelo('ship_pinnace', B, (0, 0, 0.6), 0.3)
    for k, (x, y) in enumerate([(-30, 60), (40, 70), (0, 120)]): montana(B + Vector((x, y, -5)), 40, 50, hielo, semilla=k + 20)
    niebla(0.0003, '#b8c4cc', 2000, 0.3)
    return {}

SHOTS = [
    dict(n='a', cam=(-500, -700, 60), mira=(0, 500, 120), lens=40),
    dict(n='b', cam=(120, 40, 4), mira=(-60, 170, 12), lens=30),
]
