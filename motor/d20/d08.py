# Nº 8 · El unicornio, animal nacional de Escocia: unicornio de piedra encadenado en lo alto de una cruz de mercado, castillo en la niebla.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(8)
    hdri('cobblestone_parish_road', 0.5, rot=2.6)
    plano((0, 0, 0), (200, 200), pbr('cobblestone_01', 2.5, proy='MUNDO'))
    piedra = pbr('castle_brick_07', 2, tinte='#a8a49c', proy='MUNDO'); pied_lisa = pbr('rock_wall_08', 1.5, tinte='#bdb6aa')
    # cruz de mercado: base octogonal + columna + capitel
    cilindro((0, 0, 1.2), 3.2, 2.4, piedra, v=8); cilindro((0, 0, 2.6), 2.6, 0.4, pied_lisa, v=8)
    cilindro((0, 0, 5.6), 0.35, 6.0, pied_lisa, v=16); cilindro((0, 0, 8.8), 0.6, 0.5, pied_lisa, v=16)
    u = modelo('horse_statue_01', (0, 0, 9.05), (0, 0, 0.7), 11.0)
    oro = mat('oro8', '#c8a050', 0.35, 1.0)
    top, cen = cima(u, 0.93); fw = Vector((top.x - cen.x, top.y - cen.y, 0)).normalized()
    base = top + fw * 0.12 + Vector((0, 0, -0.05)); punta = base + fw * 0.55 + Vector((0, 0, 0.45))
    entre(base, punta, 0.05, oro, r2=0.003)
    cad = mat('cadena', '#3a3a3a', 0.4, 1.0); ps = []
    for k in range(44):
        a = k / 44 * 2 * math.pi
        bpy.ops.mesh.primitive_torus_add(major_radius=0.045, minor_radius=0.009, location=(0.6 * math.cos(a), 0.6 * math.sin(a), 9.75 + 0.12 * math.sin(a * 3)), rotation=(math.pi / 2 * (k % 2), 0, a))
        ps.append(bpy.context.object)
    o = unir(ps, 'cadena'); o.data.materials.clear(); o.data.materials.append(cad)
    # castillo en la niebla al fondo (en la loma)
    terreno(800, 120, 8, 0.01, pbr('sparse_grass', 4, proy='MUNDO'), loc=(0, 300, 0), fn=lambda x, y, h: h + max(0, 60 - abs(x) * 0.4) * (1 if y > 180 else 0))
    for x, w, h in [(-30, 30, 22), (0, 40, 28), (30, 24, 18), (14, 10, 40), (-18, 10, 34)]: caja((x, 320, 60 + h / 2), (w, 18, h), piedra)
    vm = ventanas_mat('v8', '#ffc070', 2)
    for k in range(10): caja((-30 + k * 7, 310.9, 70 + (k % 3) * 6), (1.0, 0.2, 1.6), vm)
    for x in range(-40, 41, 16): casa((x, 30, 0), 8, 10, 9, m_pared=piedra, m_tejado=mat('pizarra', '#2a2c30', 0.6), ventanas=vm, rot=math.pi / 2)
    niebla(0.012, '#9aa4ae', 900, 0.3)
    luz('AREA', (8, -10, 14), 2000, '#ffe8cc', mira=(0, 0, 9), size=4)
    return {}

SHOTS = [
    dict(n='a', cam=(4.5, -6, 10.2), mira=(0, 0, 10.0), lens=50, dof=6),
    dict(n='b', cam=(-6, -30, 2.0), mira=(0, 100, 30), lens=35),
    dict(n='c', cam=(-1.5, -4, 8.8), mira=(0, 0, 10.2), lens=85),
]
