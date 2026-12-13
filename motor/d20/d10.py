# Nº 10 · Longyearbyen: prohibido morir. Casas de colores en la nieve, cementerio de cruces blancas, corte del permafrost con ataúdes.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(10)
    hdri('horn-koppe_snow', 0.25, rot=2.0); luz('SUN', (0, 0, 50), 0.8, '#ffb890', mira=(80, 120, 0))
    nieve = pbr('snow_02', 6, proy='MUNDO'); roca = mat_pendiente('ladera', '#e4eaf0', '#2a2e34', 0.55, 0.06)
    terreno(600, 220, 2.0, 0.02, nieve)
    for i, (x, y, r, h) in enumerate([(-120, 260, 140, 120), (90, 300, 160, 140), (260, 200, 120, 90), (-300, 180, 140, 100)]): montana((x, y, -5), r, h, roca, semilla=i)
    cols = ['#b8352a', '#2e5c8a', '#d9a428', '#3c7a4a', '#7a3a6a', '#e0dccf']
    vm = ventanas_mat('vent10', '#ffcf8a', 3)
    for k in range(22):
        x = -60 + (k % 11) * 11 + random.uniform(-1, 1); y = 20 + (k // 11) * 16
        casa((x, y, 1.0), 6, 9, 4.5, m_pared=pbr('brown_planks_05', 2, nombre='tabla' + cols[k % 6], tinte=cols[k % 6], proy='MUNDO'), m_tejado=mat('tej10', '#1a1a1c', 0.6), ventanas=vm, rot=math.pi / 2)
        caja((x, y, 0.5), (6.2, 9.2, 1.0), mat('pilotes', '#2a241e', 0.9))
    # cementerio en la ladera (a x=+300)
    C = Vector((300, -40, 0)); blanco = mat('cruz10', '#f2f2ee', 0.5)
    def ladera(x, y, h): return h + max(0, (y - C.y)) * 0.25 if abs(x - C.x) < 120 else h
    terreno(240, 160, 1.2, 0.03, nieve, loc=(C.x, C.y + 40, 0), fn=ladera, nombre='ladera')
    ps = []
    for i in range(6):
        for j in range(5):
            x = C.x - 10 + i * 4; y = C.y + 6 + j * 4; z = (y - C.y) * 0.25 + 0.0
            ps.append(caja((x, y, z + 0.6), (0.12, 0.12, 1.2), blanco)); ps.append(caja((x, y, z + 0.95), (0.6, 0.12, 0.12), blanco))
    unir(ps, 'cruces')
    caja(C + Vector((2, 2, 0.5)), (30, 0.1, 1.0), mat('valla', '#3a3028', 0.9))
    # corte del permafrost (a y=-600): bloque de tierra helada con ataúdes
    P = Vector((0, -600, 0)); hielo = pbr('mossy_rock', 2, tinte='#8aa0b0', nombre='perma')
    caja(P + Vector((0, 0, -3)), (14, 6, 6), hielo); plano(P + Vector((0, 0, 0.01)), (40, 40), nieve)
    madera = pbr('brown_planks_05', 1, tinte='#5a3a24', nombre='ataud')
    for k, (dx, dz) in enumerate([(-4, -1.8), (0.5, -2.6), (4.5, -1.6)]):
        caja(P + Vector((dx, -3.05, dz)), (2.0, 0.1, 0.65), madera)
    caja(P + Vector((0, -3.01, -3)), (14, 0.02, 6), mat('escarcha', '#cfe4f2', 0.3, alpha=0.15))
    luz('AREA', P + Vector((0, -8, 1)), 400, '#bfe0ff', mira=P + Vector((0, 0, -2)), size=8)
    niebla(0.004, '#c8d4e4', 600, 0.4)
    return {}

SHOTS = [
    dict(n='a', cam=(-10, -40, 6), mira=(-5, 30, 4), lens=35),
    dict(n='b', cam=(292, -48, 9), mira=(300, -24, 5), lens=35),
]
