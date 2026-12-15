# Vídeo 36 «Monowi: el pueblo con una sola vecina» — Blender cine, cámara documental.
# Llanura de Nebraska al atardecer: carretera de grava, cartel verde «MONOWI POP. 1», el bar (Monowi Tavern), la caseta de
# la biblioteca de Rudy, casas abandonadas, iglesia blanca, silo de grano y vía de tren. EPOCA (plano «antes»): años 30 con
# gente, casas vivas y un tren. Interiores: el bar (x=300) y la biblioteca (x=340).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

random.seed(1902); rnd = random.Random(1)
NOCHE = PLANO in ('censo',)
EPOCA = PLANO == 'antes'
INTERIOR = PLANO in ('bar', 'elecciones', 'licencia', 'biblioteca')
if NOCHE: hdri('dikhololo_night', 1.0, rot=1.0); niebla(0.004, '#1a2236')
elif INTERIOR: hdri('rural_evening_road', 0.25, rot=2.0, sol=(8, 250, 3.0, (1.0, 0.7, 0.45))); niebla(0.02, '#3a2c20', ancho=40)
elif EPOCA: hdri('countrytrax_midday', 0.9, rot=1.0, sol=(40, 150, 3.4, (1.0, 0.93, 0.82))); niebla(0.003, '#d8d0c0')
elif PLANO == 'vacio': hdri('rural_evening_road', 1.1, rot=2.0, sol=(14, 20, 4.0, (1.0, 0.75, 0.5))); niebla(0.0035, '#d8b894')   # sol de frente: no a contraluz
else: hdri('rural_evening_road', 0.8, rot=2.0, sol=(9, 250, 4.0, (1.0, 0.72, 0.46))); niebla(0.0035, '#d8b894')

M_HIERBA = pbr('sparse_grass', 4, respaldo='#8a8a50'); M_TIERRA = pbr('farm_soil', 4, respaldo='#6a5040')
M_GRAVA = pbr('gravel_road', 3, respaldo='#8a8070'); M_MADERA = pbr('brown_planks_05', 1.5, tinte='#a08060', respaldo='#7a5a3a')
M_TABLA = pbr('black_painted_planks', 1.5, tinte='#d8d4c8', respaldo='#c8c4b8')   # tablas pintadas de blanco (fachadas)
M_TABLA_V = pbr('black_painted_planks', 1.5, tinte='#9aa088', respaldo='#8a9078'); M_SUELO_I = pbr('old_wood_floor', 2, respaldo='#4a3424')
M_LADRILLO = pbr('brick_4', 2, respaldo='#8a4a3a'); M_METAL = mat('metal', '#8a8c8e', 0.35, 0.9); M_OXIDO = pbr('green_metal_rust', 2, respaldo='#5a4a3a')
M_VIDRIO = mat('vidrio', '#1a1e22', 0.08); M_TAPIA = pbr('brown_planks_05', 1.0, tinte='#6a5a48', respaldo='#5a4a38')
M_LUZ = mat_luz('ventana_luz', '#ffc070', 3.0); M_MARCO = mat('marco', '#e8e4dc', 0.6); M_TEJADO = pbr('green_metal_rust', 3, tinte='#7a6a5a', respaldo='#5a4a40')
M_VERDE = mat('cartel_verde', '#0f5a32', 0.4); M_BLANCO = mat('blanco', '#f2f2f2', 0.4); M_PAPEL = mat_ruido('papel', '#e8dfc8', '#f3ecda', 4, 0.9, 0.02)
M_ROJO = mat('rojo', '#a01622', 0.6); M_AZUL = mat('azul', '#1c2e6a', 0.6); M_RIEL = mat('riel', '#4a3a30', 0.5, 0.8)
M_ROPA_E = mat('ropa_elsie', '#6a3a4a', 0.85); M_ROPA_R = mat('ropa_rudy', '#3a4a5a', 0.85); M_PIEL = mat('piel', '#d8b090', 0.6)

def texto(t, c, tam, m, rz=0.0, padre=None, extr=0.02, alin='CENTER'):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = t; cu.size = tam; cu.extrude = extr; cu.align_x = alin; cu.align_y = 'CENTER'
    try: cu.font = bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf', check_existing=True)
    except Exception: pass
    o = bpy.data.objects.new('txt', cu); sc.collection.objects.link(o); o.location = c; o.rotation_euler = (math.pi / 2, 0, rz)
    o.data.materials.append(m)
    if padre: o.parent = padre
    return o

# ---------- llanura ----------
def alt(x, y): return 0.8 * noise.noise(Vector((x * 0.004, y * 0.004, 0))) + 0.15 * noise.noise(Vector((x * 0.05, y * 0.05, 2)))
suelo(terreno('llanura', 3000, 260, alt, M_HIERBA))
caja('carretera', (0, -18, 0.02), (6, 1400, 0.1), M_GRAVA, math.pi / 2)
caja('calle', (0, 0, 0.02), (5, 120, 0.1), M_GRAVA)
for k in range(260):   # hierba alta de verdad (modelos) cerca del pueblo
    x, y = rnd.uniform(-90, 90), rnd.uniform(-60, 70)
    if abs(y + 18) < 5 or abs(x) < 4: continue
    modelo(rnd.choice(('grass_medium_01', 'grass_medium_02')), (x, y, alt(x, y)), (0, 0, rnd.uniform(0, 6.3)), rnd.uniform(1.0, 2.2), lod=60000)
bosque(('tree_small_02', 'island_tree_02', 'jacaranda_tree'), ((-140, 140), (30, 140)), 14, alt, rnd, (0.8, 1.2), evita=lambda x, y: abs(x) < 50 and y < 60)

# cartel de carretera
CARTEL = vacio('cartel', (8, -21.5, 0))
for x in (-0.9, 0.9): cilindro('poste_c', (x, 0, 0), 0.04, 2.6, M_METAL, 8, CARTEL)
caja('placa', (0, 0.05, 1.5), (2.4, 0.05, 1.3), M_VERDE, padre=CARTEL)
caja('borde', (0, 0.02, 1.5), (2.3, 0.03, 1.2), M_BLANCO, padre=CARTEL); caja('fondo_placa', (0, 0.0, 1.5), (2.2, 0.04, 1.1), M_VERDE, padre=CARTEL)
POB = texto('MONOWI', (0, -0.03, 2.35), 0.42, M_BLANCO, padre=CARTEL)
POB2 = texto('POP. 1', (0, -0.03, 1.85), 0.34, M_BLANCO, padre=CARTEL)
POB3 = texto('POP. 150', (0, -0.03, 1.85), 0.34, M_BLANCO, padre=CARTEL)

# ---------- el pueblo ----------
def casa(nombre, c, an, fo, pl, rz=0.0, m=M_TABLA, viva=False, porche=False):
    E = edificio(nombre, c, an, fo, pl, m, M_VIDRIO if viva else M_TAPIA, M_MARCO, M_MARCO, 2.9, 2.6, rz=rz,
                 m_luz=M_LUZ if (viva and NOCHE) else None, p_luz=0.3, rnd=rnd, zocalo=M_LADRILLO)
    tejado_dos_aguas(nombre + '_tej', (0, 0, pl * 2.9 + 1.25), an + 0.8, fo + 0.8, 2.2, M_TEJADO, padre=E)
    if porche:
        caja('porche', (0, -fo / 2 - 1.3, 0), (an, 2.6, 0.35), M_MADERA, padre=E); caja('tejadillo', (0, -fo / 2 - 1.3, 2.7), (an + 0.3, 2.8, 0.15), M_TEJADO, padre=E)
        for x in (-an / 2 + 0.2, an / 2 - 0.2): cilindro('pilar', (x, -fo / 2 - 2.4, 0.35), 0.08, 2.4, M_MARCO, 8, E)
    return E
# el bar (Monowi Tavern): edificio de una planta con porche y letrero
BAR = casa('bar', (-9, 6, 0), 12, 9, 1, 0, M_TABLA_V, viva=True, porche=True)
texto('MONOWI TAVERN', (0, -4.6, 3.35), 0.55, mat('letrero', '#f0e0c0', 0.5), padre=BAR)
LUZ_BAR = [caja('ventana_bar', (x, -4.52, 1.5), (1.4, 0.04, 1.1), M_LUZ, padre=BAR) for x in (-3.5, 3.5)]
# la biblioteca de Rudy: caseta blanca
BIBLIO = casa('biblioteca_c', (9, 8, 0), 6, 5, 1, 0, M_TABLA, viva=True)
texto("RUDY'S LIBRARY", (0, -2.56, 3.1), 0.3, M_AZUL, padre=BIBLIO)
# casas abandonadas, iglesia y silo
CASAS = [casa(f'casa{k}', (x, y, 0), rnd.uniform(7, 10), rnd.uniform(7, 9), rnd.choice((1, 2)), rnd.uniform(-0.1, 0.1) + (math.pi if y > 20 else 0), viva=False, porche=rnd.random() < 0.5)
         for k, (x, y) in enumerate(((-24, 5), (22, 6), (-25, 32), (-9, 34), (10, 33), (26, 30)))]
IGLESIA = casa('iglesia', (40, 14, 0), 9, 16, 2, math.pi / 2)
TORRE_I = vacio('campanario', (40, 6.0, 0)); caja('torre_i', (0, 0, 0), (3, 3, 10), M_TABLA, padre=TORRE_I)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=2.4, radius2=0.02, depth=5)
me = bpy.data.meshes.new('aguja'); bm.to_mesh(me); bm.free(); me.materials.append(M_TEJADO); ag = obj('aguja', me, (0, 0, 12.5), math.pi / 4); ag.parent = TORRE_I
cilindro('cruz', (0, 0, 15), 0.05, 1.2, M_METAL, 6, TORRE_I); caja('cruz_h', (0, 0, 15.8), (0.7, 0.08, 0.08), M_METAL, padre=TORRE_I)
SILO = vacio('silo', (-45, 22, 0))
for k in range(3): cilindro('silo_c', (k * 7.5, 0, 0), 3.4, 22, M_OXIDO, 28, SILO); esfera('silo_t', (k * 7.5, 0, 22), 3.4, M_OXIDO, 3, (1, 1, 0.35)).parent = SILO
caja('elevador', (7.5, -5, 0), (4, 4, 30), M_TABLA_V, padre=SILO)
# vía del tren y el tren de los años 30 (solo en «antes»)
for dy in (-0.72, 0.72): caja('riel', (0, 48 + dy, 0.12), (1600, 0.08, 0.12), M_RIEL, math.pi / 2 * 0 + 0)
for k in range(300): caja('traviesa', (-700 + k * 4.7, 48, 0.05), (0.25, 2.6, 0.12), M_MADERA)
TREN = vacio('tren', (60, 48, 0.2))
M_NEGRO = mat('negro', '#151515', 0.4, 0.5)
cilindro('caldera', (0, 0, 2.2), 1.2, 7, M_NEGRO, 24, TREN).rotation_euler = (0, math.pi / 2, 0)
caja('cabina_t', (-4.5, 0, 1), (3, 3, 3.2), M_NEGRO, padre=TREN); cilindro('chimenea', (3, 0, 3.2), 0.4, 1.6, M_NEGRO, 12, TREN)
for k in range(4): caja('vagon', (-10 - k * 11, 0, 1), (10, 3, 3.2), mat(f'vagon{k}', ('#5a2a20', '#4a3a28', '#5a2a20', '#3a3a30')[k], 0.7), padre=TREN)
GENTE = [figura('vecino', (rnd.uniform(-20, 20), rnd.uniform(-8, 26), 0), rnd.uniform(0, 6.3),
                mat(f'ropa{k}', rnd.choice(('#3a3026', '#4a4a52', '#5a4030', '#2a2a2a', '#6a5a40')), 0.9), M_PIEL,
                rnd.choice(('sombrero', 'gorra', None)), mat('sombrero_g', '#2a2420', 0.6), rnd.choice((0, 1))) for k in range(26)]
# Elsie y Rudy en el porche del bar
SILLAS = [modelo('painted_wooden_chair_01', (-9 + x, 6 - 4.5 - 1.6, 0.35), (0, 0, math.pi), 1.0, asentar=False) for x in (-1.2, 1.2)]
ELSIE = figura('elsie', (-10.2, -0.3, 0.35), math.pi, M_ROPA_E, M_PIEL, None, pose=0, alto=1.62)
RUDY = figura('rudy', (-7.8, -0.3, 0.35), math.pi, M_ROPA_R, M_PIEL, 'gorra', mat('gorra_r', '#2a3a2a', 0.6), pose=0, alto=1.78)
for f in (ELSIE, RUDY): f['asentar'] = 0
# muebles de fuera
modelo('metal_trash_can', (-2.5, 1.0, 0), (0, 0, 0), 1.0);
modelo('old_tyre', (14, 1, 0), (0.3, 0, 1), 1.0); modelo('propane_tank', (-17, 9, 0), (0, 0, 0.5), 1.0); modelo('covered_car', (-16, -2, 0), (0, 0, 0.4), 1.0)

# ---------- interior del bar (x=300) y de la biblioteca (x=340) ----------
IX = 300
def sala(x0, an, fo, alto, m_pared):
    caja('suelo_i', (x0, 0, -0.1), (an, fo, 0.1), M_SUELO_I); caja('techo_i', (x0, 0, alto), (an, fo, 0.12), M_MADERA)
    for (dx, dy, sx, sy) in ((0, fo / 2, an, 0.2), (0, -fo / 2, an, 0.2), (an / 2, 0, 0.2, fo), (-an / 2, 0, 0.2, fo)):
        caja('pared_i', (x0 + dx, dy, 0), (sx, sy, alto), m_pared)
M_PARED_I = pbr('decrepit_wallpaper', 2, tinte='#b8a080', respaldo='#8a7050')
sala(IX, 10, 8, 3.2, M_PARED_I)
caja('barra', (IX, 1.2, 0), (6, 0.8, 1.1), M_MADERA); caja('barra_top', (IX, 1.2, 1.1), (6.3, 1.0, 0.06), pbr('wood_floor_worn', 1, respaldo='#5a3a22'))
modelo('steel_frame_shelves_01', (IX - 1.5, 3.6, 0), (0, 0, math.pi), 1.0); modelo('Shelf_01', (IX + 1.8, 3.7, 1.2), (0, 0, math.pi), 1.2)
for k in range(5): modelo('painted_wooden_chair_01', (IX - 2.2 + k * 1.1, 0.2, 0), (0, 0, rnd.uniform(-0.3, 0.3)), 1.0)
for k in range(14):   # botellas en la estantería
    b = cilindro('botella', (IX + 0.6 + (k % 7) * 0.32, 3.5, 1.32 + (k // 7) * 0.45), 0.04, 0.3, mat(f'bot{k % 3}', ('#2a4a20', '#5a3010', '#d8d0b0')[k % 3], 0.1), 10)
LAMPARAS = [modelo('hanging_industrial_lamp', (IX - 1.5 + k * 3, 1.2, 3.1), (0, 0, 0), 1.0, asentar=False) for k in range(2)]
for k in range(2):
    bpy.ops.object.light_add(type='POINT', location=(IX - 1.5 + k * 3, 1.2, 2.5)); l = bpy.context.object; l.data.energy = 200; l.data.color = (1, 0.75, 0.45); l.data.shadow_soft_size = 0.3
modelo('vintage_radio_transceiver', (IX - 2.6, 1.2, 1.16), (0, 0, 0.2), 1.0, asentar=False)
# cartel de elecciones y urna
CARTEL_E = vacio('cartel_e', (IX + 4.88, 0.6, 1.8)); CARTEL_E.rotation_euler.z = math.pi / 2
caja('papel_e', (0, 0, 0), (1.1, 0.02, 0.8), M_PAPEL, padre=CARTEL_E)
texto('ELECCIONES', (0, -0.02, 0.62), 0.12, M_ROJO, rz=0, padre=CARTEL_E, extr=0.002); texto('ALCALDE  2024', (0, -0.02, 0.4), 0.08, M_AZUL, padre=CARTEL_E, extr=0.002)
URNA = vacio('urna', (IX + 2.6, 1.2, 1.13))
for k in range(5): caja('urna_c', (0, 0, 0), (0.42, 0.32, 0.38), mat('urna_v', '#c8d8e0', 0.05), padre=URNA) if k == 0 else None
alpha(bpy.data.materials['urna_v'], 0.35); caja('ranura', (0, 0, 0.38), (0.44, 0.34, 0.02), M_NEGRO, padre=URNA)
PAPELETA = caja('papeleta', (IX + 2.6, 1.2, 1.3), (0.14, 0.01, 0.1), M_PAPEL)
# licencia sobre la barra
LIC = vacio('licencia', (IX - 0.4, 1.1, 1.162)); LIC['asentar'] = 0; LIC.scale = (1.4, 1.4, 1.4)   # sin asentar: se hundía en la barra
caja('lic', (0, 0, 0), (0.32, 0.42, 0.003), M_PAPEL, padre=LIC); texto('LIQUOR LICENSE', (0, 0.15, 0.004), 0.032, M_NEGRO, padre=LIC, extr=0.0005).rotation_euler = (0, 0, 0)
texto('Elsie Eiler', (0, -0.1, 0.004), 0.035, M_AZUL, padre=LIC, extr=0.0005).rotation_euler = (0, 0, 0)
for h in LIC.children_recursive: h['asentar'] = 0   # los hijos tampoco: asentar_todo los hundía 2 cm en la barra
modelo('vintage_stapler', (IX + 0.0, 1.0, 1.14), (0, 0, 0.6), 1.0, asentar=False); modelo('stationery_supplies', (IX - 1.0, 1.2, 1.14), (0, 0, 0.3), 1.0, asentar=False)
ELSIE_BAR = figura('elsie_bar', (IX + 0.5, 2.1, 0), math.pi, M_ROPA_E, M_PIEL, None, pose=2, alto=1.62)
BX2 = 340
sala(BX2, 6, 5, 2.9, pbr('clay_plaster', 2, tinte='#e8e0d0', respaldo='#d8d0c0'))
M_LIBROS = [mat(f'libro{k}', c, 0.7) for k, c in enumerate(('#6a1e1e', '#1e3a5a', '#2a4a2a', '#8a6a2a', '#4a2a4a', '#2a2a2a', '#9a8a6a'))]
for k in range(4):
    es = modelo('wooden_bookshelf_worn', (BX2 - 2.0 + k * 1.3, 2.25, 0), (0, 0, math.pi), 1.0)
    bpy.context.view_layer.update()
    zs = [(h.matrix_world @ Vector(v)) for h in [es] + list(es.children_recursive) if h.type == 'MESH' for v in h.bound_box]
    x0, x1 = min(v.x for v in zs) + 0.06, max(v.x for v in zs) - 0.06; z0, z1 = min(v.z for v in zs), max(v.z for v in zs)
    y1 = min(v.y for v in zs)
    for fila in range(5):   # estanterías llenas: libros de lomo variado (malla compartida por tamaño)
        z = z0 + 0.04 + (z1 - z0) * fila / 5.2; x = x0
        while x < x1 - 0.04:
            w = rnd.choice((0.03, 0.04, 0.05)); h = rnd.choice((0.22, 0.25, 0.28))
            caja('libro', (x + w / 2, y1 + 0.16, z), (w, 0.2, h), rnd.choice(M_LIBROS), rz=rnd.uniform(-0.03, 0.03)); x += w + 0.004
for k in range(3): modelo('book_encyclopedia_set_01', (BX2 - 1.5 + k * 1.4, -0.4, 0.78), (0, 0, rnd.uniform(-0.3, 0.3)), 1.0, asentar=False)
modelo('wooden_table_02', (BX2, -0.4, 0), (0, 0, 0), 1.0); modelo('vintage_oil_lamp', (BX2 + 0.6, -0.4, 0.78), (0, 0, 0), 1.0, asentar=False)
bpy.ops.object.light_add(type='AREA', location=(BX2, -1.5, 2.7)); l = bpy.context.object; l.data.energy = 90; l.data.size = 2; l.data.color = (1, 0.85, 0.65)

# ---------- planos ----------
PLANOS = {
    'gancho':     dict(dur=4.0, cam=lambda k, t: (V(12.5, -25.0, 1.5).lerp(V(11.2, -24.2, 1.6), k), V(8, -21.5, 1.6), 30), sol_rel=150, f=2.4, contorno=4.0),
    'pueblo':     dict(dur=3.0, cam=lambda k, t: (V(4, -32, 1.7).lerp(V(2, -29, 1.8), k), V(-4, 10, 3), 26), sol_rel=120, f=2.8),
    'antes':      dict(dur=6.0, cam=lambda k, t: (V(6, -12, 1.7).lerp(V(4, -8, 1.7), k), V(-4, 14, 2.5), 26), sol_rel=60, f=2.8),
    'vacio':      dict(dur=4.0, cam=lambda k, t: (V(16, 18, 1.6).lerp(V(14, 20, 1.6), k), V(-9, 34, 3), 30), sol_rel=130, f=2.4, fija=1),
    'dos':        dict(dur=4.0, cam=lambda k, t: (V(-6.5, -6.5, 1.3).lerp(V(-7.0, -5.6, 1.3), k), V(-9, -0.3, 1.1), 35), sol_rel=140, f=2.0),
    'silla':      dict(dur=2.5, cam=lambda k, t: (V(-6.0, -4.5, 1.0), V(-7.8, -1.6, 0.7), 40), sol_rel=160, f=1.8, fija=1),
    'bar':        dict(dur=6.0, cam=lambda k, t: (V(IX - 3.2, -2.6, 1.6).lerp(V(IX - 2.4, -2.0, 1.55), k), V(IX + 0.5, 2.1, 1.4), 28), sol_rel=None, f=2.4, mano=0.01),
    'elecciones': dict(dur=4.0, cam=lambda k, t: (V(IX + 1.2, -0.9, 1.45), V(IX + 4.6, 1.0, 1.55), 30), sol_rel=None, f=2.4, mano=0.01),
    'licencia':   dict(dur=3.0, cam=lambda k, t: (V(IX - 0.5, 0.45, 1.75), V(IX - 0.4, 1.1, 1.16), 45), sol_rel=None, f=1.8, fija=1),
    'biblioteca': dict(dur=5.0, cam=lambda k, t: (V(BX2 - 1.6, -2.0, 1.5).lerp(V(BX2 + 1.0, -2.0, 1.5), k), V(BX2 + 0.2 * k, 2.2, 1.3), 26), sol_rel=None, f=2.4, mano=0.01),
    'censo':      dict(dur=6.0, cam=lambda k, t: (V(14, -24, 1.6).lerp(V(12, -21, 1.6), k), V(-6, 8, 2), 28), sol_rel=60, f=2.8),
    'final':      dict(dur=3.0, cam=lambda k, t: (V(13, -24.5, 1.4), V(8, -21.5, 1.7), 28), sol_rel=170, f=2.4, fija=1),
}
def actualiza(t, k, PL):
    p = PLANO
    POB2.hide_render = EPOCA; POB3.hide_render = not EPOCA
    TREN.location = (60 - 9 * t, 48, 0.2) if EPOCA else FUERA
    for g in GENTE:
        if not EPOCA: g.location = FUERA
    for f in (ELSIE, RUDY): f.location.z = 0.35 if p == 'dos' else -9999
    if p == 'silla': ELSIE.location.z = -9999
    for o in LUZ_BAR: o.hide_render = not (NOCHE or p in ('dos', 'silla', 'gancho', 'pueblo', 'final'))
    PAPELETA.location.z = 1.62 - 0.32 * sm(1.0, 2.6, t) if p == 'elecciones' else 1.62
    for o in LAMPARAS: o.location.z = 3.1 if p != 'elecciones' else -9999
    ELSIE_BAR.location.z = 0 if p in ('bar', 'elecciones') else -9999
    if EPOCA:   # en los años 30 las casas no están tapiadas
        for o in sc.objects:
            if o.type == 'MESH' and o.material_slots and len(o.material_slots) > 1 and o.material_slots[1].material is M_TAPIA:
                o.material_slots[1].link = 'OBJECT'; o.material_slots[1].material = M_VIDRIO
if PLANO in ('pueblo', 'censo'): delante(PLANOS[PLANO], 'grass_medium_01', dist=2.2, lado=-0.5, escala=2.4)
if PLANO == 'dos': delante(PLANOS[PLANO], 'metal_trash_can', dist=1.4, lado=0.6)
renderizar(PLANOS, actualiza)
