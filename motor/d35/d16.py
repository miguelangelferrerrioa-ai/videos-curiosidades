# Nº 16 · Slinky (1943): un muelle bajando una escalera de madera en el taller de un ingeniero naval.
from comun import *
def build():
    base('abandoned_workshop', 0.8, rot=1.2, suelo='old_wood_floor', esc=1.5)
    m = pbr('brown_planks_05', 0.8, nombre='esc16', tinte='#6a4a30')
    for k in range(5): caja((0, k * 0.28, 0.09 + k * 0.09), (1.0, 0.28, 0.18 + k * 0.18), m)
    muelle((0.0, 0.30, 0.45), curva=lambda t: (0, 0.0) if False else (0, 0), vueltas=1, r=0.001)
    arco = lambda t: (0, 0.2 * math.sin(math.pi * t) - 0.18 * t)
    cu = muelle((0.0, 0.0, 0.0), vueltas=70, r=0.035, grosor=0.0028, curva=lambda t: (0, 0))
    bpy.data.objects.remove(cu)
    # arco del muelle entre el escalón 2 (y=0.42, z=0.45) y el 1 (y=0.14, z=0.27): hélice cuyo eje sigue una semicircunferencia
    m_ac = mat('acero', '#b8bcc0', 0.25, 1.0); cv = bpy.data.curves.new('arco', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = 0.0028; sp = cv.splines.new('POLY'); N = 70 * 24; sp.points.add(N - 1)
    c0 = Vector((0, 0.28, 0.36)); R = 0.17
    for i in range(N):
        t = i / N; th = math.pi * (1 - t); eje = c0 + Vector((0, R * math.cos(th), R * math.sin(th) * 1.1)); tg = Vector((0, -math.sin(th), math.cos(th))).normalized(); nn = Vector((1, 0, 0)); bn = tg.cross(nn)
        a = t * 70 * 2 * math.pi; p = eje + 0.035 * (math.cos(a) * nn + math.sin(a) * bn); sp.points[i].co = (p.x, p.y, p.z, 1)
    oo = bpy.data.objects.new('arco', cv); bpy.context.scene.collection.objects.link(oo); oo.data.materials.append(m_ac)
    muelle((0.3, 0.14, 0.27), vueltas=40, paso=0.006, r=0.035, grosor=0.0028)
    luz('AREA', (1.5, -1.2, 2.2), 120, '#ffd8a8', mira=(0, 0.4, 0.5), size=1.5)
    caja((0, 1.75, 0.45), (3, 0.6, 0.9), pbr('brown_planks_05', 1.0, nombre='mesa35', tinte='#7a5838'))
    modelo('vintage_radio_transceiver', (-0.9, 1.7, 0.9), (0, 0, 0.4), 1.0); modelo('mantel_clock_01', (0.8, 1.7, 0.9), (0, 0, -0.3), 1.0)
SHOTS = [dict(n='a', cam=(0.9, -0.8, 0.7), mira=(0.05, 0.35, 0.45), lens=50, dof=2.0),
         dict(n='b', cam=(-1.6, -2.4, 1.6), mira=(0, 0.7, 0.6), lens=35, dof=4.0)]
