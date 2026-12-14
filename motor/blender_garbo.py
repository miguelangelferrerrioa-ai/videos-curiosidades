# Vídeo 37 «Garbo: el español que engañó a Hitler con 27 espías inventados» — Blender cine, cámara documental.
# Zonas: el despacho (mesa, máquina de escribir, radio, tablero con 27 fichas e hilos rojos) en el origen; la habitación de
# Lisboa (misma mesa, ventana a tejados rojos y al Tajo); una calle del Eixample de Barcelona (x=300); la puerta de la
# embajada (x=600); la mesa-mapa del Canal de la Mancha (x=-300); la playa de Calais con búnkeres (x=-900).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

random.seed(1944); rnd = random.Random(27)
if PLANO == 'calais':
    hdri('misty_farm_road', 0.9, rot=1.0); niebla(0.003, '#9aa5ae')
elif PLANO == 'barcelona':
    hdri('cobblestone_parish_road', 0.8, rot=2.0, sol=(38, 130, 3.2, (1.0, 0.9, 0.76))); niebla(0.004, '#d8c8b0')
elif PLANO == 'embajada':
    hdri('cedar_bridge_sunset_1', 0.7, rot=0.5, sol=(10, 250, 2.6, (1.0, 0.72, 0.5))); niebla(0.006, '#c8a888')
elif PLANO in ('lisboa', 'telegrama'):
    hdri('petit_port', 0.35, rot=3.0, sol=(24, 92, 6.0, (1.0, 0.82, 0.6))); niebla(0.012, '#fff4e0', ancho=11)
else:
    hdri('old_hall', 0.06, fondo='#0b0d12', fondo_fuerza=1.0); niebla(0.02, '#3a3026', ancho=14)

M_MADERA = pbr('brown_planks_05', 1.0, tinte='#8a6440', respaldo='#5a3a22')
M_PARED = pbr('damaged_plaster', 2.5, tinte='#b8a68a', respaldo='#6e6553')
M_SUELO = pbr('old_wood_floor', 2.0, respaldo='#3a2a1a')
M_CORCHO = mat_ruido('corcho', '#8a6a3e', '#a98550', 8, 0.95, 0.3)
M_PAPEL = mat_ruido('papel', '#e8dfc8', '#f3ecda', 4, 0.9, 0.02)
M_FICHA_ON = mat_luz('ficha_on', '#ffd23f', 0.5)
M_HILO = mat('hilo', '#b3141e', 0.6)
M_NEGRO = mat('negro_brillo', '#0e0e10', 0.25, 0.3)
M_METAL = mat('metal', '#9a9a9a', 0.3, 1.0)
M_LATON = mat('laton', '#b08a3a', 0.3, 1.0)
M_TECLA = mat('tecla', '#e8e4d8', 0.4)
M_RADIO = mat_ruido('radio', '#3c3a2c', '#4b4836', 3, 0.6, 0.05)
M_DIAL = mat_luz('dial', '#ffb347', 2.5)
M_VIDRIO = mat('vidrio', '#20262c', 0.1)
M_MAR = mat_ruido('mar_mapa', '#6d8a99', '#7f9cab', 3, 0.8, 0.05)
M_TIERRA = mat_ruido('tierra_mapa', '#d9c9a0', '#e8dcb8', 3, 0.85, 0.05)
M_FICHA_R = mat('ficha_roja', '#a8121c', 0.5); M_FICHA_A = mat('ficha_azul', '#1c3a8a', 0.5); M_FICHA_G = mat('ficha_gris', '#4a4a48', 0.5)
M_FACH = [pbr('beige_wall_001', 3, tinte=c, respaldo=c) for c in ('#f0dcc0', '#e8c4a4', '#f4ece0', '#d8b898')]
M_TEJA = mat_ruido('teja', '#9a4a2a', '#b8603a', 2, 0.8, 0.2)
M_ADOQUIN = pbr('cobblestone_01', 2.5, respaldo='#7a756a')
M_HIERRO = mat('hierro', '#1c1c1c', 0.5, 0.6)
M_ARENA = pbr('coast_sand_01', 5, respaldo='#b0a385')
M_AGUA = mat_liquido('agua', '#3f4f55', 0.06, 0.08, 0.3, 0.4, c2='#56676c')
M_HORM = pbr('concrete', 3, tinte='#c8c4b8', respaldo='#8a8a84')
M_UNIF = mat('uniforme', '#4c4f3a', 0.9); M_CARA = mat('cara', '#c9a080', 0.7); M_CASCO = mat('casco', '#3d4234', 0.5, 0.2)
M_PUERTA = mat_ruido('puerta', '#1e2a22', '#2a382e', 2, 0.4, 0.1)
M_CINTA = mat('cinta_roja', '#a01622', 0.6); M_CINTA2 = mat('cinta_rosa', '#d05a70', 0.6); M_BLANCO = mat('blanco', '#eeeeee', 0.6)
M_PLATA = mat('plata', '#d4d4d4', 0.25, 1.0)

# ---------- despacho / habitación de Lisboa (origen) ----------
caja('suelo', (0, 0, 0), (12, 10, 0.1), M_SUELO)
caja('pared_fondo', (0, 4.0, 0), (12, 0.2, 4), M_PARED); caja('pared_izq', (-5, 0, 0), (0.2, 10, 4), M_PARED)
caja('pared_der_a', (5, 2.6, 0), (0.2, 3, 4), M_PARED); caja('pared_der_b', (5, -2.8, 0), (0.2, 4.4, 4), M_PARED)
caja('pared_der_bajo', (5, 0, 0), (0.2, 2.4, 1.0), M_PARED); caja('pared_der_alto', (5, 0, 3.0), (0.2, 2.4, 1.0), M_PARED)   # hueco de ventana
for z in (1.0, 3.0): caja('marco', (5, 0, z - 0.05), (0.25, 2.5, 0.1), M_MADERA)
caja('techo', (0, 0, 4), (12, 10, 0.1), M_PARED)
MESA = vacio('mesa', (0, 0.5, 0))
caja('tablero', (0, 0, 0.74), (2.2, 1.1, 0.06), M_MADERA, padre=MESA)
for x in (-1.0, 1.0):
    for y in (-0.48, 0.48): caja('pata', (x, y, 0), (0.07, 0.07, 0.74), M_MADERA, padre=MESA)
# máquina de escribir
MAQ = vacio('maquina', (0.0, 0.25, 0.8))
caja('cuerpo', (0, 0, 0), (0.46, 0.38, 0.12), M_NEGRO, padre=MAQ); caja('rampa', (0, -0.08, 0.1), (0.44, 0.24, 0.06), M_NEGRO, padre=MAQ).rotation_euler.x = -0.35
for f in range(4):
    for c in range(10 - (f % 2)):
        cilindro('tecla', (-0.19 + c * 0.042 + (f % 2) * 0.021, -0.15 + f * 0.05, 0.12 + f * 0.022), 0.015, 0.02, M_TECLA, 10, MAQ)
CARRO = cilindro('carro', (0, 0.15, 0.2), 0.035, 0.52, M_NEGRO, 16, MAQ); CARRO.rotation_euler.y = math.pi / 2; CARRO.location = (0, 0.15, 0.24)
HOJA = caja('hoja', (0, 0.2, 0.24), (0.3, 0.004, 0.3), M_PAPEL, padre=MAQ); HOJA.rotation_euler.x = -0.25
# papeles, guías, lámpara de mesa, radio y manipulador Morse
for k in range(6): caja('papel', (-0.75 + rnd.uniform(-0.15, 0.15), 0.2 + rnd.uniform(-0.25, 0.25), 0.775 + k * 0.003), (0.24, 0.32, 0.002), M_PAPEL, rnd.uniform(-0.4, 0.4))
for k, c in enumerate(('#6a1c1c', '#1c3a5a', '#2c4a2c')): caja('guia', (0.72, 0.1 + k * 0.02, 0.78 + k * 0.035), (0.2, 0.28, 0.034), mat(f'guia{k}', c, 0.6), rnd.uniform(-0.2, 0.2))
LAMP = vacio('lampara', (-0.8, 0.75, 0.77))
cilindro('pie', (0, 0, 0), 0.09, 0.03, M_LATON, 16, LAMP); cilindro('brazo', (0, 0, 0.03), 0.012, 0.42, M_LATON, 8, LAMP)
cilindro('pantalla', (0, 0, 0.36), 0.16, 0.14, mat('verde', '#1c4a2a', 0.3), 16, LAMP, r2=0.07)
LAMP.location = FUERA; modelo('desk_lamp_arm_01', (-0.85, 0.75, 0.77), (0, 0, 0.6), 1.0)
modelo('wooden_bookshelf_worn', (-4.6, 2.2, 0), (0, 0, math.pi / 2), 1.0); modelo('book_encyclopedia_set_01', (-4.5, 2.2, 1.05), (0, 0, math.pi / 2), 1.0)
modelo('mantel_clock_01', (-4.5, 1.6, 1.75), (0, 0, math.pi / 2), 1.0); modelo('painted_wooden_chair_01', (0.1, -0.5, 0), (0, 0, math.pi), 1.0)
bpy.ops.object.light_add(type='SPOT', location=(-0.8, 0.75, 1.1)); FOCO = bpy.context.object; FOCO.data.energy = 120; FOCO.data.spot_size = math.radians(110); FOCO.data.color = (1, 0.78, 0.5); FOCO.data.shadow_soft_size = 0.05
RADIO = vacio('radio', (0.75, 0.65, 0.77)); modelo('vintage_radio_transceiver', (0.75, 0.62, 0.77), (0, 0, 0), 1.0, padre=None)
MORSE = vacio('morse', (0.45, 0.05, 0.77)); caja('base', (0, 0, 0), (0.1, 0.18, 0.02), M_MADERA, padre=MORSE); caja('palanca', (0, -0.02, 0.03), (0.02, 0.14, 0.012), M_LATON, padre=MORSE)
# tablero de corcho con 27 fichas e hilos rojos
TAB = vacio('tablero_corcho', (-1.6, 3.85, 1.0))
caja('corcho', (0, 0, 0), (2.8, 0.05, 1.8), M_CORCHO, padre=TAB); caja('marco_c', (0, 0.03, -0.05), (2.9, 0.04, 1.9), M_MADERA, padre=TAB)
FICHAS = []
for k in range(27):
    c_, f_ = k % 7, k // 7
    p = Vector((-1.18 + c_ * 0.39 + rnd.uniform(-0.05, 0.05), -0.04, 0.2 + f_ * 0.4 + rnd.uniform(-0.05, 0.05)))
    fi = caja(f'ficha{k}', p, (0.24, 0.008, 0.16), M_PAPEL, padre=TAB); fi.rotation_euler.y = rnd.uniform(-0.12, 0.12)
    cilindro('chincheta', (p.x, p.y - 0.01, p.z + 0.13), 0.012, 0.01, M_FICHA_R, 8, TAB).rotation_euler.x = math.pi / 2
    FICHAS.append((fi, p))
for k in range(26):   # hilos de la red (cada agente al siguiente y alguno cruzado)
    a = FICHAS[k][1]; b = FICHAS[(k * 5 + 3) % 27][1] if k % 3 == 0 else FICHAS[k + 1][1]
    d = b - a; L = d.length
    if L < 0.01: continue
    h = cilindro('hilo', ((a + b) / 2) - Vector((0, 0.025, L / 2)), 0.004, L, M_HILO, 4, TAB)
    h.location = ((a + b) / 2) + Vector((0, -0.025, 0)); h.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
bpy.ops.object.light_add(type='SPOT', location=(-1.0, 1.2, 3.4)); fb = bpy.context.object; fb.data.energy = 220; fb.data.spot_size = math.radians(55); fb.data.spot_blend = 0.6; fb.data.color = (1, 0.8, 0.55)
fb.rotation_euler = (Vector((-1.6, 3.85, 1.9)) - fb.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA', location=(0, -1, 3.6)); LUZ_TECHO = bpy.context.object; LUZ_TECHO.data.energy = 60; LUZ_TECHO.data.size = 3; LUZ_TECHO.data.color = (1, 0.85, 0.65)
# vista de Lisboa por la ventana: tejados rojos que bajan hasta el Tajo
LISBOA = vacio('lisboa', (0, 0, 0))
for k in range(140):
    x = rnd.uniform(14, 160); y = rnd.uniform(-60, 60); z = -8 - x * 0.12
    w_, d_ = rnd.uniform(5, 10), rnd.uniform(5, 9); h_ = rnd.uniform(6, 12)
    pl = max(2, int(h_ // 3)); edificio('casa_l', (x, y, z), w_, d_, pl, M_FACH[k % 4], M_VIDRIO, M_BLANCO, M_FACH[(k + 1) % 4], 3.0, 2.6, rnd=rnd, padre=LISBOA)
    tejado_dos_aguas('tej_l', (x, y, z + pl * 3.0 + 1.25), w_ + 0.6, d_ + 0.6, 1.6, M_TEJA, padre=LISBOA)
bpy.ops.mesh.primitive_plane_add(size=2000, location=(1180, 0, -30)); TAJO = bpy.context.object; TAJO.data.materials.append(M_AGUA); TAJO.parent = LISBOA

# ---------- la mesa-mapa del Canal de la Mancha (x=-300) ----------
MX, MY = -300, 0
def lonlat(lon, lat): return Vector((MX + (lon - 0.0) * 0.55, MY + (lat - 50.3) * 0.86, 0.86))
INGL = [(-5.7, 50.06), (-4.14, 50.37), (-3.5, 50.6), (-2.45, 50.52), (-1.4, 50.8), (-0.14, 50.82), (0.9, 50.9), (1.31, 51.13), (1.44, 51.38), (0.9, 51.5), (1.7, 52.0), (1.8, 52.6), (0.0, 52.8), (-3.0, 52.8), (-5.0, 51.6), (-5.7, 51.0)]
FRAN = [(-4.8, 48.4), (-4.0, 48.7), (-2.0, 48.65), (-1.6, 48.84), (-1.94, 49.72), (-1.62, 49.65), (-1.26, 49.67), (-1.18, 49.42), (-0.25, 49.29), (0.1, 49.49), (1.08, 49.93), (1.6, 50.73), (1.85, 50.95), (2.37, 51.04), (3.2, 51.35), (4.0, 51.4), (4.0, 47.8), (-4.8, 47.8)]
def tierra(nombre, pts):
    bm = bmesh.new(); vs = [bm.verts.new(lonlat(*p)) for p in pts]; f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f]);
    for v in [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]: v.co.z += 0.012
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(M_TIERRA); return obj(nombre, me)
caja('mesa_mapa', (MX, MY + 0.6, 0), (5.5, 4.6, 0.86), M_MADERA); caja('mar', (MX, MY + 0.6, 0.86), (5.3, 4.4, 0.004), M_MAR)
tierra('inglaterra', INGL); tierra('francia', FRAN)
def flecha(nombre, a, b, m):
    a, b = lonlat(*a), lonlat(*b); d = b - a; L = d.length
    r = vacio(nombre, a + Vector((0, 0, 0.02)), math.atan2(d.y, d.x))
    caja('cuerpo', (L * 0.4, 0, 0), (L * 0.8, 0.09, 0.03), m, padre=r)
    c = cilindro('punta', (L * 0.8, 0, 0.0), 0.12, 0.03, m, 3, r); c.rotation_euler.z = 0; c.location = (L * 0.86, 0, 0)
    r['L'] = L; return r
FLECHA_N = flecha('normandia', (-1.0, 50.7), (-0.6, 49.5), M_FICHA_R)
FLECHA_C = flecha('calais_falsa', (1.2, 51.15), (1.85, 50.95), M_FICHA_R)
FLECHAS_F = [flecha(f'falsa{k}', (0.4 + k * 0.35, 51.6), (1.6 + k * 0.1, 51.0), M_FICHA_A) for k in range(3)]
DIVS = []
for k in range(10):   # divisiones alemanas (bloques grises) que se quedan junto a Calais
    p = lonlat(1.9 + (k % 4) * 0.25, 50.5 + (k // 4) * 0.22) + Vector((0, 0, 0.02)); DIVS.append(caja('division', p, (0.1, 0.06, 0.05), M_FICHA_G))
bpy.ops.object.light_add(type='SPOT', location=(MX, MY + 0.4, 4.2)); l = bpy.context.object; l.data.energy = 260; l.data.spot_size = math.radians(80); l.data.spot_blend = 0.7; l.data.color = (1, 0.85, 0.65); l.rotation_euler = (0, 0, 0)
caja('suelo_m', (MX, MY, 0), (16, 16, 0.05), M_SUELO)

# ---------- Barcelona: una calle del Eixample (x=300) ----------
BX = 300
caja('calle_bcn', (BX, 0, 0), (30, 300, 0.05), M_ADOQUIN)
for lado in (-1, 1):
    for k in range(9):
        y = -120 + k * 30; h = rnd.choice((17, 20, 23))
        r = edificio('edif_bcn', (BX + lado * 18, y, 0), 12, 26, h // 3 - 1, M_FACH[(k + (lado > 0)) % 4], M_VIDRIO, M_HIERRO, M_FACH[2], 3.4, 4.2, rnd=rnd, zocalo=M_HORM)
        for p_ in range(1, h // 3 - 1):
            for c in range(6):
                yy = -10.5 + c * 4.2 + 2.1; z = p_ * 3.4 + 0.45
                caja('balcon', (-lado * 6.55, yy, z), (1.0, 1.9, 0.12), M_FACH[2], padre=r)
                caja('baranda', (-lado * 7.0, yy, z + 0.1), (0.04, 1.9, 0.9), M_HIERRO, padre=r)
for dx in (-0.7, 0.7): caja('via_tranvia', (BX + dx, 0, 0.05), (0.1, 300, 0.04), M_METAL)
TRANVIA = vacio('tranvia', (BX, -40, 0.1))
caja('caja_t', (0, 0, 0.5), (2.4, 9, 2.6), mat('tranvia', '#c9a227', 0.5), padre=TRANVIA); caja('techo_t', (0, 0, 3.1), (2.6, 9.4, 0.25), M_HIERRO, padre=TRANVIA)
for k in range(5): caja('vent_t', (1.22, -3.4 + k * 1.7, 1.6), (0.04, 1.2, 0.9), M_VIDRIO, padre=TRANVIA)
def persona(nombre, c, m=M_UNIF, alto=1.75, sombrero=True, rz=None, pose=None):
    # cuerpo orgánico (motor/blender_base.figura): soldados con casco, civiles con sombrero de ala
    mil = m is M_UNIF
    return figura(nombre, c, rnd.uniform(0, 6.28) if rz is None else rz, m, M_CARA, 'casco' if mil else ('sombrero' if sombrero else None),
                  M_CASCO if mil else M_HIERRO, rnd.choice((0, 1)) if pose is None else pose, alto)
for k in range(14): persona('peaton', (BX + rnd.uniform(-13, 13), rnd.uniform(-90, 60), 0), mat(f'abrigo{k}', rnd.choice(('#2a2a2a', '#4a3a2a', '#3a3a4a', '#5a4a3a')), 0.9))

# ---------- la embajada (x=600): la puerta que se cierra ----------
EX = 600
M_PIEDRA_E = pbr('castle_brick_07', 3, tinte='#e0d8c8', respaldo='#bfb7a6')
edificio('embajada', (EX, 12, 0), 30, 16, 4, M_PIEDRA_E, M_VIDRIO, M_BLANCO, M_PIEDRA_E, 3.6, 3.75, m_luz=mat_luz('vent_e', '#ffcf8a', 1.5), p_luz=0.3, rnd=rnd)
caja('escalon', (EX, 3.4, 0), (6, 1.6, 0.4), M_HORM)
caja('marco_p', (EX, 3.95, 0.4), (3.2, 0.2, 4.4), M_BLANCO)
PUERTA = vacio('puerta', (EX - 1.3, 3.9, 0.4))
caja('hoja_p', (0.65, 0, 0), (1.3, 0.12, 3.9), M_PUERTA, padre=PUERTA); esfera('pomo', (1.15, -0.1, 1.9), 0.05, M_LATON, 2).parent = PUERTA
PUERTA2 = vacio('puerta2', (EX + 1.3, 3.9, 0.4))
caja('hoja_p2', (-0.65, 0, 0), (1.3, 0.12, 3.9), M_PUERTA, padre=PUERTA2)
caja('interior_luz', (EX, 5.0, 0.4), (2.6, 0.1, 3.9), mat_luz('interior', '#ffcf8a', 2.5))
caja('placa_e', (EX + 2.2, 3.92, 2.0), (0.7, 0.05, 0.5), M_LATON)
caja('acera_e', (EX, 0, 0), (40, 6, 0.15), M_HORM); caja('calle_e', (EX, -10, 0), (60, 14, 0.05), M_ADOQUIN)
for x in (-8, 8): modelo('street_lamp_01', (EX + x, 1.5, 0.15), (0, 0, 0), 1.0)
PJ = persona('pujol', (EX, -0.5, 0.15), mat('abrigo_pujol', '#3a3226', 0.9))

# ---------- la playa de Calais (x=-900): búnkeres, obstáculos y soldados esperando ----------
CX = -900
terreno('playa', 600, 120, lambda x, y: -2 + 0.06 * (y - 0) + 0.4 * noise.noise(Vector((x * 0.05, y * 0.05, 0))), M_ARENA, (CX, 0, 0))
bpy.ops.mesh.primitive_plane_add(size=1500, location=(CX, -700, -2.3)); bpy.context.object.data.materials.append(M_AGUA)
for k in range(5):
    b = vacio('bunker', (CX - 120 + k * 60, 40 + rnd.uniform(-4, 4), 0.4)); caja('b', (0, 0, 0), (12, 9, 4), M_HORM, padre=b)
    caja('tronera', (0, -4.52, 2.2), (6, 0.08, 0.6), M_NEGRO, padre=b); caja('techo_b', (0, 0, 4), (13, 10, 0.8), M_HORM, padre=b)
for k in range(60):   # erizos checos
    p = Vector((CX + rnd.uniform(-160, 160), rnd.uniform(-30, 10), 0)); p.z = -2 + 0.06 * p.y
    r = vacio('erizo', p, rnd.uniform(0, 3))
    for a in range(3):
        b_ = caja('viga', (0, 0, 0.0), (2.4, 0.25, 0.25), M_HIERRO, padre=r); b_.rotation_euler = (a * 1.05, 0.6, a * 2.09)
SOLDADOS = [persona(f'soldado{k}', (CX + rnd.uniform(-100, 100), 30 + rnd.uniform(-6, 6), 0.4), M_UNIF) for k in range(30)]
for s in SOLDADOS: s.rotation_euler.z = math.pi + rnd.uniform(-0.3, 0.3); s.location.z = -2 + 0.06 * s.location.y

# ---------- las dos medallas (sobre la mesa del despacho) ----------
MED = vacio('medallas', (-0.25, -0.15, 0.775))
def cruz(nombre, c, m, borde=None, r=0.06):
    o = vacio(nombre, c)
    for a in (0, 1):
        b = caja('brazo', (0, 0, 0), (r * 2, r * 0.7, 0.008), m, padre=o); b.rotation_euler.z = a * math.pi / 2
        for s in (-1, 1):   # extremos ensanchados
            e = caja('ext', (s * r * 0.85 if a == 0 else 0, s * r * 0.85 if a == 1 else 0, 0), (r * 0.35 if a == 0 else r, r if a == 0 else r * 0.35, 0.009), borde or m, padre=o)
    o.parent = MED; return o
cruz('cruz_hierro', (-0.09, 0, 0), M_NEGRO, M_PLATA); caja('cinta_h', (-0.09, 0.12, 0), (0.05, 0.12, 0.004), M_CINTA, padre=MED)
cruz('mbe', (0.11, 0, 0), M_PLATA); cilindro('centro_mbe', (0.11, 0, 0.0), 0.022, 0.012, M_LATON, 16, MED)
caja('cinta_m', (0.11, 0.12, 0), (0.05, 0.12, 0.004), M_CINTA2, padre=MED)


# ---------- detalles reales (Poly Haven CC0) ----------
modelo('vintage_grandfather_clock_01', (-4.55, -1.2, 0), (0, 0, -math.pi / 2), 1.0)
modelo('caged_hanging_light', (0, 0.3, 3.95), (0, 0, 0), 1.0)
modelo('stationery_supplies', (-0.55, 0.62, 0.77), (0, 0, 0.3), 1.0); modelo('vintage_stapler', (0.35, -0.2, 0.77), (0, 0, 0.8), 1.0)
modelo('office_notepads', (-0.45, -0.25, 0.77), (0, 0, -0.2), 1.0); modelo('vintage_flashlight', (0.62, -0.3, 0.77), (0, 0, 1.2), 1.0)
modelo('Lantern_01', (-4.5, 2.2, 1.85), (0, 0, 0), 1.0); modelo('cardboard_box_01', (-3.6, 3.2, 0), (0, 0, 0.4), 1.0)
for k in range(8): modelo('ammo_box', (CX - 40 + k * 9 + rnd.uniform(-2, 2), 36 + rnd.uniform(-3, 3), -2 + 0.06 * 36 + 0.4), (0, 0, rnd.uniform(0, 6)), 1.0)
for k in range(10): modelo('concrete_road_barrier', (CX - 90 + k * 18, 24, -2 + 0.06 * 24), (0, 0, rnd.uniform(-0.2, 0.2)), 1.0)
for k in range(6): modelo(rnd.choice(('rock_07', 'rock_09', 'boulder_01')), (CX + rnd.uniform(-120, 120), rnd.uniform(-20, 20), -2 + 0.06 * 0), (0, 0, rnd.uniform(0, 6)), rnd.uniform(0.8, 2))
for x in (-12, 12): modelo('street_lamp_01', (BX + x, -60, 0), (0, 0, 0), 1.0)

# ---------- planos ----------
PLANOS = {
    'gancho':   dict(dur=6.5, cam=lambda k, t: (V(-0.4, 0.2, 1.45).lerp(V(-0.9, 1.6, 1.6), k), V(-1.6, 3.85, 1.75), 26), mano=0.01, f=2.8),
    'barcelona': dict(dur=6.0, cam=lambda k, t: (V(BX + 5, -64, 1.6).lerp(V(BX + 5, -56, 1.6), k), V(BX - 6, -20, 7), 28), f=2.8, sol_rel=60),
    'embajada': dict(dur=6.0, cam=lambda k, t: (V(EX - 2.2, -5, 1.5).lerp(V(EX - 1.6, -3.4, 1.5), k), V(EX, 4, 2.2), 30), f=2.4, sol_rel=140),
    'lisboa':   dict(dur=6.5, cam=lambda k, t: (V(-1.8, -2.4, 1.7).lerp(V(-1.2, -1.6, 1.5), k), V(2.0, 0.6, 1.4), 24), mano=0.01, sol_rel=None, f=2.8),
    'telegrama': dict(dur=1.0, cam=lambda k, t: (V(0.95, -0.55, 1.15), V(0.55, 0.45, 0.85), 32), sol_rel=None, f=2.0),
    'tablero':  dict(dur=6.5, cam=lambda k, t: (V(-2.6, 2.6, 1.9).lerp(V(-0.6, 2.7, 1.8), k), V(-1.6 + 0.6 * (k - 0.5), 3.85, 1.85), 24), mano=0.01, f=2.8),
    'mapa':     dict(dur=7.0, cam=lambda k, t: (V(MX - 0.8, MY - 2.6, 2.6).lerp(V(MX + 0.2, MY - 1.6, 2.2), k), V(MX + 0.4, MY + 0.5, 0.86), 28), mano=0.01, f=2.4),
    'calais':   dict(dur=6.5, cam=lambda k, t: (V(CX - 22, 12, 1.6).lerp(V(CX - 14, 16, 1.7), k), V(CX + 40, 42, 2.0), 30), sol_rel=140, f=2.8, foco=60),
    'medallas': dict(f=2.0, dur=1.0, cam=lambda k, t: (V(-0.28, -0.42, 1.05), V(-0.0, -0.13, 0.78), 45)),
    'final':    dict(sol_rel=None, f=2.8, dur=5.0, cam=lambda k, t: (V(0.0, -0.75, 1.15).lerp(V(0.0, -0.5, 1.08), k), V(0.0, 0.3, 0.9), 30), mano=0.006),
}
def actualiza(t, k, PL):
    p = PLANO
    # fichas que se encienden una a una (gancho) / todas encendidas (tablero)
    n_on = int(27 * sm(0.3, 4.5, t)) if p == 'gancho' else (27 if p == 'tablero' else 0)
    for i, (fi, _) in enumerate(FICHAS): poner_mat(fi, M_FICHA_ON if i < n_on else M_PAPEL)
    LISBOA.location = (0, 0, 0) if p in ('lisboa', 'telegrama', 'final') else FUERA
    FOCO.data.energy = 120 * (1 - sm(2.5, 4.2, t)) if p == 'final' else 120
    LUZ_TECHO.data.energy = 60 * (1 - sm(2.0, 4.0, t)) if p == 'final' else (25 if p in ('gancho', 'tablero', 'medallas') else 60)
    MED.location = (-0.25, -0.15, 0.775) if p == 'medallas' else FUERA
    HOJA.scale.z = 0.4 + 0.6 * sm(0.5, 6, t) if p == 'lisboa' else 1
    TRANVIA.location = (BX, -40 + 5 * t, 0.1)
    a = sm(1.2, 3.6, t) if p == 'embajada' else 0   # las dos hojas se cierran
    PUERTA.rotation_euler.z = -math.radians(85) * (1 - a); PUERTA2.rotation_euler.z = math.radians(85) * (1 - a)
    PJ.location = (EX, -0.5 - 0.3 * sm(2.5, 6, t), 0.15)
    # mapa: la flecha de Normandía aparece; luego las falsas hacia Calais y las divisiones se quedan
    FLECHA_N.scale.x = max(0.01, sm(0.3, 1.6, t)) if p == 'mapa' else 1
    for j, f in enumerate([FLECHA_C] + FLECHAS_F): f.scale.x = max(0.01, sm(2.2 + j * 0.5, 3.4 + j * 0.5, t)) if p == 'mapa' else 1
    for j, d in enumerate(DIVS): d.scale = (1, 1, max(0.01, sm(4.0 + j * 0.15, 4.4 + j * 0.15, t))) if p == 'mapa' else (1, 1, 1)
# primer plano desenfocado en los exteriores (regla de escena: planos cerrados con algo delante)
if PLANO == 'barcelona': delante(PLANOS[PLANO], 'street_lamp_01', dist=4.0, lado=-0.5)
if PLANO == 'embajada': delante(PLANOS[PLANO], 'street_lamp_01', dist=2.2, lado=0.7)
if PLANO == 'calais': delante(PLANOS[PLANO], 'concrete_road_barrier', dist=3.0, lado=-0.4, escala=1.0)
renderizar(PLANOS, actualiza)
