# Nº 7 · La inundación de melaza de Boston (1919): el tanque enorme en el puerto y la ola marrón entre las casas y el tren elevado.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(1919)
    hdri('petit_port', 0.7, rot=0.5)
    plano((0, 0, 0), (600, 600), pbr('cobblestone_01', 2.5, proy='MUNDO'))
    mar = agua('mar7', '#1a2a2e', 0.1); plano((0, -140, -0.5), (800, 200), mar)
    chapa = pbr('concrete', 3, tinte='#5a5650', nombre='chapa7'); acero = mat('acero7', '#2a2826', 0.5, 0.8)
    # tanque: 27 m de diámetro, 15 m de alto, con remaches
    T = Vector((0, -40, 0)); cilindro(T + Vector((0, 0, 7.5)), 13.5, 15, chapa, v=64); cilindro(T + Vector((0, 0, 15.3)), 13.6, 0.6, acero, v=64, r2=2)
    for z in range(1, 15, 2): cilindro(T + Vector((0, 0, z)), 13.56, 0.08, acero, v=64)
    ladr = [pbr('brick_4', 1.2, nombre=f'l7{i}', tinte=t, proy='MUNDO') for i, t in enumerate(['#ffffff', '#c8a890', '#a89080'])]
    vm = ventanas_mat('v7', '#ffcf8a', 0.6)
    for k in range(12):
        casa((-70 + k * 12, 20 + (k % 2) * 3, 0), 10, 12, random.uniform(9, 14), m_pared=ladr[k % 3], m_tejado=mat('tej7', '#2a2422', 0.7), ventanas=vm, rot=math.pi / 2)
    # tren elevado: vigas y pilares de hierro
    for x in range(-80, 81, 10):
        for y in (4, 9): caja((x, y, 4), (0.5, 0.5, 8), acero)
    caja((0, 6.5, 8.2), (170, 6, 0.6), acero); caja((0, 4.2, 8.9), (170, 0.3, 0.8), acero); caja((0, 8.8, 8.9), (170, 0.3, 0.8), acero)
    caja((10, 6.5, 10.2), (22, 3.0, 3.2), mat('vagon', '#3a2a20', 0.6))
    # la ola de melaza: terreno marrón brillante que sale del tanque roto
    mel = mat('melaza', '#2a1204', 0.08); mel.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = 0.2
    def ola(x, y, h):
        d = math.hypot(x - T.x, y - T.y); frente = 32
        return max(-0.3, 4.2 * math.exp(-((d - frente) / 7) ** 2) + 1.2 * (d < frente) + h * 0.4)
    terreno(180, 240, 1.0, 0.08, mel, loc=(0, -10, 0.02), fn=ola, nombre='ola')
    for _ in range(60): caja((random.uniform(-40, 40), random.uniform(-10, 15), random.uniform(0.5, 4)), (random.uniform(0.5, 2), 0.1, random.uniform(0.2, 1)), mat('tabla7', '#4a3a2a', 0.9), rot=(random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3)))
    niebla(0.004, '#b8b0a4', 500, 0.3)
    return {}

SHOTS = [
    dict(n='a', cam=(30, 6.5, 10.2), mira=(0, -40, 6), lens=28),
    dict(n='b', cam=(-22, 2, 2.5), mira=(-5, -30, 3), lens=24),
    dict(n='c', cam=(60, -10, 40), mira=(0, -15, 0), lens=30),
]
