# Nº 12 · La Gran Guerra del Emú (Australia, 1932): emús corriendo en el trigal entre polvo y un camión con ametralladora.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def emu(loc, rot=0, paso=0.0):
    pl = mat_ruido('pluma_emu', '#2a2018', '#4a3a2a', 10, 0.95, 0.6); pata = mat('pata_emu', '#3a3028', 0.6)
    x, y, z = loc; ps = [esfera((x, y, z + 1.15), 1, pl, (0.62, 0.42, 0.45))]
    ps.append(esfera((x - 0.45, y, z + 1.1), 1, pl, (0.35, 0.36, 0.38)))
    ps.append(entre((x + 0.45, y, z + 1.25), (x + 0.72, y, z + 1.95), 0.07, pl, r2=0.05))
    ps.append(esfera((x + 0.78, y, z + 2.0), 0.12, pl, (1.4, 0.9, 0.9))); ps.append(cilindro((x + 0.95, y, z + 1.98), 0.035, 0.15, pata, rot=(0, math.pi / 2, 0), r2=0.01))
    for lado, fase in ((-1, paso), (1, paso + math.pi)):
        rod = (x + 0.15 * math.sin(fase), y + lado * 0.15, z + 0.55); pie = (x + 0.45 * math.sin(fase + 0.6), y + lado * 0.15, z + 0.05 + 0.2 * max(0, math.cos(fase)))
        ps.append(entre((x, y + lado * 0.15, z + 0.95), rod, 0.07, pl, r2=0.04)); ps.append(entre(rod, pie, 0.03, pata))
    return unir(ps, 'emu')

def build():
    nueva(1932)
    hdri('countrytrax_midday', 0.35, rot=2.4); luz('SUN', (0, 0, 50), 3.5, '#ffd09a', mira=(-30, 60, 0))
    suelo = pbr('dry_ground_01', 4, proy='MUNDO'); terreno(800, 160, 2.5, 0.015, suelo)
    trigo = mat_ruido('trigo', '#8a6a2a', '#c8a050', 3, 0.85, 0.2)
    espiga = mat('espiga', '#c8a050', 0.8)
    pro = [proto(sum([[entre((x, y, 0), (x + random.gauss(0, 0.04), y + random.gauss(0, 0.04), h), 0.012, trigo, r2=0.006, v=3), esfera((x, y, h), 0.025, espiga, (1, 1, 3), seg=5)]
             for x, y, h in [(random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), random.uniform(0.7, 1.1)) for _ in range(30)]], []), 'trigo') for _ in range(4)]
    for _ in range(1600):
        x, y = random.uniform(-45, 45), random.uniform(-12, 60)
        if abs(y - 10) < 4.5: continue
        copia(random.choice(pro), (x, y, 0), random.uniform(0, 6.3))
    random.seed(32)
    emus = [proto([emu((0, 0, 0), paso=k * 1.05)], 'emu') for k in range(6)]
    for i in range(30):
        copia(random.choice(emus), (random.uniform(-25, 25), random.uniform(7, 14), 0), math.pi + random.gauss(0, 0.2), random.uniform(0.9, 1.1))
    polvo = niebla(0.02, '#d8b880', 200, 0.6)
    # camión de 1932 con la ametralladora (silueta)
    T = Vector((14, -4, 0)); chapa = mat('chapa', '#2a2a24', 0.6, 0.3); rueda = mat('rueda', '#0a0a0a', 0.8)
    caja(T + Vector((0, 0, 1.2)), (4.5, 1.9, 0.9), chapa); caja(T + Vector((2.6, 0, 1.6)), (1.4, 1.8, 1.4), chapa); caja(T + Vector((3.6, 0, 1.2)), (1.2, 1.6, 0.8), chapa)
    for dx in (-1.4, 2.8):
        for dy in (-0.95, 0.95): cilindro(T + Vector((dx, dy, 0.5)), 0.5, 0.25, rueda, rot=(math.pi / 2, 0, 0))
    entre(T + Vector((-0.8, 0, 1.7)), T + Vector((-2.8, -0.6, 2.3)), 0.06, mat('canon', '#101010', 0.4, 1.0))
    caja(T + Vector((-0.6, 0, 1.9)), (0.4, 0.3, 0.4), mat('canon', '#101010', 0.4, 1.0))
    for k in range(2): persona(T + Vector((-0.3 + k * 0.8, 0.3 - k * 0.6, 1.65)), m_ropa=mat('uniforme', '#4a4430', 0.9), alto=1.7, rot=math.pi + 0.3)
    return {}

SHOTS = [
    dict(n='a', cam=(-10, 55, 2.0), mira=(0, 10, 1.2), lens=70, dof=5.6),
    dict(n='b', cam=(4, -16, 2.2), mira=(13, -3, 1.6), lens=35, vcam=(6, -14, 2.0)),
    dict(n='c', cam=(-30, -10, 14), mira=(0, 12, 0), lens=30),
]
