# Nº 19 · Whittier (Alaska): la torre Begich entre montañas nevadas, la torre abierta por dentro y el túnel que cierra de noche.
import bpy, math, random, os
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(19)
    hdri('horn-koppe_snow', 0.5, rot=1.2); luz('SUN', (0, 0, 50), 1.2, '#ffc8a0', mira=(60, 120, 0))
    nieve = pbr('snow_02', 6, proy='MUNDO'); roca_m = mat_ruido('roca', '#1e2226', '#3a4048', 2, 0.9, 0.5)
    mont = mat_pendiente('montana', '#e6ecf2', '#2c3138', 0.72, 0.05)
    terreno(1400, 220, 4, 0.01, nieve, loc=(0, 0, -0.3))
    agua_m = agua('fiordo', '#0a1820', 0.03); plano((0, -330, 0.4), (1400, 500), agua_m)
    for i, (x, y, r, h) in enumerate([(-170, 330, 150, 210), (60, 380, 190, 260), (290, 300, 140, 190), (-400, 150, 160, 200), (420, 80, 150, 170), (-20, 600, 250, 330)]):
        montana((x, y, -5), r, h, mont, 0.3, semilla=i)
    # la torre: bloque largo de 14 plantas
    hormigon = pbr('concrete', 3, tinte='#d8cfc0')
    luzv = ventanas_mat('vent', '#ffc27a', 3.0); oscura = mat('vent_osc', '#0b0e12', 0.2)
    T = Vector((0, 20, 0)); W, D, P = 34, 14, 3.0
    fach = caja(T + Vector((0, 0, P * 7)), (W, D, P * 14), hormigon, nombre='torre')
    random.seed(3); vs = []
    for pl in range(14):
        for k in range(11):
            m = luzv if random.random() < 0.45 else oscura
            vs.append(caja(T + Vector((-W / 2 + 2 + k * 3, -D / 2 - 0.05, P * pl + 1.6)), (1.6, 0.1, 1.3), m))
    unir(vs, 'ventanas')
    caja(T + Vector((W / 2 - 4, 0, P * 14 + 1.5)), (6, 8, 3), hormigon)       # caseta de la azotea
    # pueblo: naves y casitas bajas
    for i in range(10):
        casa((random.uniform(-80, 80), random.uniform(-40, -15), 0), random.uniform(5, 9), random.uniform(7, 12), random.uniform(3, 5), rot=random.uniform(-0.2, 0.2), m_tejado=nieve)
    for i in range(40): modelo('fir_tree_01', (random.uniform(-150, 150), random.uniform(50, 110), 0), (0, 0, random.uniform(0, 6)), random.uniform(0.8, 1.3))
    farola = mat('farola', '#000000', emis='#ffb060', fuerza=20)
    for i in range(6):
        cilindro((-60 + i * 25, -10, 3), 0.15, 6, mat('poste', '#222', 0.6)); esfera((-60 + i * 25, -10, 6.1), 0.3, farola)
        luz('POINT', (-60 + i * 25, -10, 5.8), 400, '#ffb060', shadow_soft_size=0.3)
    niebla(0.0012, '#9aa8b8', 1600)
    # --- interior (corte): otra torre igual pero sin fachada, lejos ---
    C = Vector((0, 2000, 0)); suelo = mat('suelo_int', '#3a342c', 0.8); pared = mat('pared_int', '#c9b9a0', 0.9)
    plano(C + Vector((0, 0, -0.1)), (200, 200), nieve)
    usos = ['tienda', 'correos', 'clinica', 'casa', 'casa', 'comisaria', 'casa', 'casa', 'casa', 'casa']
    for pl in range(10):
        z = P * pl; caja(C + Vector((0, 0, z)), (W, D, 0.25), suelo); caja(C + Vector((0, D / 2, z + P / 2)), (W, 0.2, P), pared)
        for k in range(5):
            x = -W / 2 + 3.4 + k * 6.8; caja(C + Vector((x - 3.4, 0, z + P / 2)), (0.2, D, P), pared)
            col = random.choice(['#ffcf8a', '#ffe2b0', '#ffd49a', '#bcd4ff'])
            luz('POINT', C + Vector((x, -1, z + P - 0.6)), 60, col, shadow_soft_size=0.4)
            if random.random() < 0.7: persona(C + Vector((x + random.uniform(-1.5, 1.5), random.uniform(-3, 3), z + 0.12)), alto=1.7, rot=random.uniform(0, 6))
            if random.random() < 0.6: caja(C + Vector((x + 1, 3, z + 0.5)), (2.0, 1.0, 0.8), mat('mueble', '#5a3e28', 0.7))
    caja(C + Vector((0, 0, P * 10)), (W, D, 0.25), suelo)
    luz('AREA', C + Vector((0, -40, 20)), 2000, '#8aa0c0', mira=C + Vector((0, 0, 12)), size=30)
    # --- túnel de noche ---
    U = Vector((3000, 0, 0))
    def acantilado(x, y, h):
        u = (y - U.y - 17) / 6.0; s_ = 1 / (1 + math.exp(-u * 3))
        return s_ * (h * 4 + 45 + 10 * math.sin(x * 0.05)) + max(0, (y - U.y - 25)) * 0.5
    terreno(220, 220, 4, 0.06, mont, loc=(U.x, U.y + 40, 0), fn=acantilado, nombre='acantilado', semilla=3)
    carretera = pbr('asphalt_snow', 4) if os.path.exists(os.path.join(PH, 'tex', 'asphalt_snow')) else pbr('asphalt_02', 4)
    plano(U + Vector((0, -20, 0.05)), (8, 70), carretera)
    portal = caja(U + Vector((0, 14, 4.5)), (14, 6, 9), hormigon)
    caja(U + Vector((0, 10.9, 3)), (6.5, 0.2, 6), mat('negro', '#000000', 1.0))
    roja = mat('semaforo_rojo', '#000000', emis='#ff1a10', fuerza=40)
    cilindro(U + Vector((-5, 5, 2.5)), 0.12, 5, mat('poste', '#222', 0.6)); caja(U + Vector((-5, 4.9, 5.4)), (0.6, 0.5, 1.6), mat('negro', '#000000', 1.0))
    esfera(U + Vector((-5, 4.6, 5.8)), 0.2, roja); luz('POINT', U + Vector((-5, 4.3, 5.8)), 300, '#ff2010', shadow_soft_size=0.2)
    caja(U + Vector((0, 3, 1.1)), (7, 0.15, 0.25), mat('barrera', '#d01010', 0.5))     # barrera bajada
    for k in range(8): caja(U + Vector((-3 + k * 0.85, 2.9, 1.1)), (0.4, 0.18, 0.27), mat('blanco', '#e8e8e8', 0.5))
    luz('SPOT', U + Vector((8, -20, 9)), 20000, '#ffd8a0', mira=U + Vector((0, 8, 2)), spot_size=0.6, spot_blend=0.5)
    luz('AREA', U + Vector((-10, -30, 15)), 3000, '#7f95c0', mira=U + Vector((0, 20, 10)), size=20)
    for i in range(14): modelo('fir_tree_01', U + Vector((random.uniform(-40, 40), random.uniform(-6, 8), 0)), (0, 0, random.uniform(0, 6)), random.uniform(0.7, 1.1))
    return {}

SHOTS = [
    dict(n='a', cam=(-110, -190, 18), mira=(0, 60, 40), lens=35, vcam=(-60, -150, 16), vmira=(0, 40, 45)),
    dict(n='b', cam=(14, 2000 - 34, 15), mira=(0, 2000, 13), lens=32),
    dict(n='c', cam=(3000 + 9, -42, 4.5), mira=(3000, 10, 4.5), lens=35),
]
