# Nº 14 · Baarle (Bélgica / Países Bajos): la raya de cruces blancas cruza la calle y entra en una tienda; casa partida con dos puertas.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def cruces(a, b, m, paso=0.4, tam=0.26):
    a, b = Vector(a), Vector(b); d = b - a; n = int(d.length / paso); u = d.normalized(); v = Vector((-u.y, u.x, 0))
    ps = []
    for k in range(n + 1):
        p = a + u * (k * paso) + Vector((0, 0, 0.012))
        ps.append(caja(p, (tam, 0.035, 0.01), m, rot=(0, 0, math.atan2(u.y, u.x) + math.pi / 4)))
        ps.append(caja(p, (tam, 0.035, 0.01), m, rot=(0, 0, math.atan2(u.y, u.x) - math.pi / 4)))
    return unir(ps, 'raya')

def fachada(x0, y, ancho, alto, m, rot=0, puertas=1, color_puerta='#2a1a12', escaparate=False):
    ps = [caja((x0, y, alto / 2), (ancho, 8, alto), m)]
    tj = mat('tejado_b', '#1c1816', 0.6)
    me = bpy.data.meshes.new('t'); hw = ancho / 2 + 0.1
    me.from_pydata([(-hw, -4.2, alto), (hw, -4.2, alto), (0, -4.2, alto + 3), (-hw, 4.2, alto), (hw, 4.2, alto), (0, 4.2, alto + 3)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)])
    t = bpy.data.objects.new('t', me); lib.sc.collection.objects.link(t); t.location = (x0, y, 0); t.data.materials.append(tj); ps.append(t)
    vm = ventanas_mat('vent_b', dia=True); marco = mat('marco', '#e8e4dc', 0.5)
    for k in range(max(1, int(ancho // 2.6))):
        x = x0 - ancho / 2 + 1.3 + k * 2.6
        ps.append(caja((x, y - 4.02, alto * 0.72), (1.1, 0.06, 1.5), vm)); ps.append(caja((x, y - 4.0, alto * 0.72), (1.3, 0.04, 1.7), marco))
    for k in range(puertas):
        x = x0 - ancho / 4 + k * ancho / 2 if puertas > 1 else x0
        ps.append(caja((x, y - 4.03, 1.1), (1.0, 0.08, 2.2), mat('puerta' + color_puerta, color_puerta, 0.5)))
    if escaparate: ps.append(caja((x0 + ancho / 4, y - 4.03, 1.4), (ancho / 2.6, 0.06, 2.0), mat('escap', '#000000', 0.1, emis='#ffe2b0', fuerza=0.8)))
    o = unir(ps, 'fachada'); return o

def build():
    nueva(14)
    hdri('cobblestone_parish_road', 0.9, rot=0.4)
    adoq = pbr('cobblestone_01', 2.5, proy='MUNDO'); acera = pbr('concrete', 2, proy='MUNDO')
    plano((0, 0, 0), (80, 80), adoq)
    for y in (-6, 6): caja((0, y, 0.07), (80, 2.4, 0.14), acera)
    ladr = [pbr('brick_4', 1.2, nombre=f'ladr{i}', tinte=t, proy='MUNDO') for i, t in enumerate(['#ffffff', '#e8c8b0', '#c8b8a8', '#f0dcc8'])]
    blanco = mat('cruz', '#f4f4f0', 0.4)
    x = -30; i = 0
    while x < 30:
        w = random.uniform(5, 8); fachada(x + w / 2, 11.3, w, random.uniform(6, 9), ladr[i % 4], puertas=2 if abs(x + w / 2) < 3 else 1, escaparate=random.random() < 0.4); x += w + 0.1; i += 1
    x = -30
    while x < 30:
        w = random.uniform(5, 8); o = fachada(x + w / 2, 11.3, w, random.uniform(6, 9), ladr[(i + 1) % 4]); from mathutils import Matrix; o.data.transform(Matrix.Rotation(math.pi, 4, 'Z')); o.location.y = -11.3; x += w + 0.1; i += 1
    # la raya de la frontera: cruza la calle en diagonal y entra por la puerta de la casa del centro
    cruces((-3, -12, 0.14), (0.0, 7.2, 0.14), blanco)
    for sgn, txt in ((-1, 'B'), (1, 'NL')):
        caja((sgn * 1.6, 7.15, 0.16), (1.2, 0.6, 0.02), mat('placa' + txt, '#1a3a8a' if txt == 'B' else '#d02020', 0.5))
    for k in range(5): modelo('street_lamp_01', (-20 + k * 10, -7, 0.14), (0, 0, 0), 1.0)
    luz('AREA', (6, -14, 8), 600, '#ffe8d0', mira=(0, 6, 1), size=6)
    return {}

SHOTS = [
    dict(n='a', cam=(-4, -5.5, 1.7), mira=(-0.5, 7, 1.0), lens=20),
    dict(n='b', cam=(0.3, -1.5, 1.6), mira=(0, 8, 2.2), lens=24),
    dict(n='c', cam=(3, -6, 14), mira=(-0.5, 2, 0), lens=22),
]
