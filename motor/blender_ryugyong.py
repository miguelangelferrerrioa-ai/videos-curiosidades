# Vídeo 49 «Hotel Ryugyong: 105 plantas y ningún huésped» — Blender cine, cámara documental.
# Pionyang: la pirámide de 330 m con tres alas de planta en «Y» que se escalonan hasta la cúspide, bloques de viviendas, avenida y río.
# Estados: hormigón gris con grúas (obra/esqueleto), cristal (cristal), fachada de luces animada (luces). Interior vacío (x=900).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *

random.seed(49); rnd = random.Random(49)
NOCHE = PLANO in ('luces', 'final')
GRIS = PLANO in ('obra', 'esqueleto', 'portada')
if PLANO == 'portada':   # noche profunda, niebla azul oscura, contraluz ámbar y una luz cálida abajo
    hdri('lakeside_night', 0.35, rot=0.6, fondo='#1c2c50', fondo_fuerza=1.6); niebla(0.003, '#2a3c60')
    sol_recorte((1.0, 0.55, 0.22), AMBAR, 9.0); sol_recorte((-0.8, -0.6, 0.5), '#9fc4ff', 1.8); luz_area((60, 120, 260), (0, 60, 160), AMBAR, 4.0e7, 120)
elif PLANO == 'pasillo': hdri('abandoned_workshop', 0.5, rot=1.0); niebla(0.03, '#3a3a3a', ancho=60)
elif PLANO == 'revista': hdri('cabin', 0.5, rot=1.0); niebla(0.02, '#2a2620', ancho=40)
elif NOCHE: hdri('lakeside_night', 1.4, rot=0.6); niebla(0.004, '#1a2030')
elif GRIS: hdri('misty_farm_road', 1.0, rot=0.3, sol=(25, 150, 1.4, (0.95, 0.95, 1.0))); niebla(0.0012, '#a8acb0')
else: hdri('cambridge', 1.0, rot=0.9, sol=(35, 150, 3.2, (1.0, 0.94, 0.84))); niebla(0.0025, '#b8c4d0')

M_HORM = pbr('concrete_wall_006', 6, respaldo='#8a8a88'); M_VIDRIO = mat('cristal_t', '#5a7088', 0.06, 0.85)
M_ASF = pbr('asphalt_02', 8, respaldo='#3a3a3a'); M_HIERBA = pbr('sparse_grass', 6, respaldo='#6a7a50'); M_AGUA = mat_liquido('rio', '#2a3a44', 0.05)
M_BLOQ = pbr('concrete_tile_facade', 3, tinte='#d8d0c0', respaldo='#c8c0b0'); M_VID = mat('vid', '#14181c', 0.1); M_MARCO = mat('marco', '#8a8a88', 0.6)
M_LUZV = mat_luz('vent', '#ffe8b8', 2.0); M_GRUA = mat('grua', '#b88a20', 0.6, 0.3); M_OXIDO = pbr('green_metal_rust', 2, respaldo='#5a4030')
M_PAPEL = mat_ruido('papel', '#e8e0cc', '#f2ecdc', 4, 0.9, 0.02); M_TINTA = mat('tinta', '#151515', 0.7)

def mat_led():
    m = bpy.data.materials.new('led'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    out = N['Material Output']; N.remove(N['Principled BSDF'])
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 0.008
    wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'; L.new(tc.outputs['Object'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], wv.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.9, 0.05, 0.05, 1); cr.color_ramp.elements[1].color = (0.1, 0.35, 1.0, 1)
    cr.color_ramp.elements.new(0.5).color = (1.0, 0.85, 0.3, 1); L.new(wv.outputs['Fac'], cr.inputs['Fac'])
    em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.3; L.new(cr.outputs['Color'], em.inputs['Color'])
    gl = N.new('ShaderNodeBsdfPrincipled'); gl.inputs['Base Color'].default_value = (0.05, 0.06, 0.08, 1); gl.inputs['Roughness'].default_value = 0.1
    mx = N.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value = 0.75; L.new(gl.outputs['BSDF'], mx.inputs[1]); L.new(em.outputs['Emission'], mx.inputs[2])
    L.new(mx.outputs['Shader'], out.inputs['Surface']); return m, mp
M_LED, MAP_LED = mat_led()
FACHADA = M_HORM if GRIS else M_LED if PLANO == 'luces' else M_VIDRIO

# ---------- ciudad ----------
suelo(terreno('suelo', 3000, 40, lambda x, y: 0, M_HIERBA))
caja('avenida', (0, -150, 0.01), (40, 1200, 0.08), M_ASF, math.pi / 2); caja('avenida2', (-120, 0, 0.01), (30, 1200, 0.08), M_ASF)
caja('rio', (0, -420, -0.3), (3000, 160, 0.2), M_AGUA)
for i in range(-9, 10):
    for j in range(-6, 6):
        x, y = i * 70 + rnd.uniform(-8, 8), j * 70 + rnd.uniform(-8, 8)
        if math.hypot(x, y) < 140 or abs(y + 150) < 40 or abs(x + 120) < 30 or y < -330: continue
        pl = rnd.choice((6, 8, 12, 15, 20, 25))
        edificio(f'b{i}_{j}', (x, y, 0), rnd.choice((40, 50, 60)), 16, pl, M_BLOQ, M_VID, M_MARCO, alto_planta=3.0, m_luz=M_LUZV if NOCHE else None, p_luz=0.4, rnd=rnd, rz=rnd.choice((0, math.pi / 2)))
bosque(('tree_small_02', 'island_tree_02'), ((-300, 300), (-300, 300)), 60, lambda x, y: 0, rnd, (0.9, 1.3), evita=lambda x, y: math.hypot(x, y) < 140 or abs(y + 150) < 30)

# ---------- la pirámide: 3 alas a 120° que se escalonan ----------
TORRE = vacio('ryugyong', (0, 60, 0)); TORRE['asentar'] = 1
H = 300.0; n = 26
for ala in range(3):
    a = ala * 2 * math.pi / 3 + math.pi / 2
    for s in range(n):
        z0 = s * H / n; f = 1 - s / n
        largo = 95 * f + 6; ancho = 34 * (0.55 + 0.45 * f)
        cx, cy = math.cos(a) * largo / 2, math.sin(a) * largo / 2
        o = caja('ala', (cx, cy, z0), (largo, ancho, H / n + 0.05), FACHADA, rz=a, padre=TORRE)
cilindro('cono', (0, 0, H), 12, 22, FACHADA, 32, TORRE, r2=3)
for k in range(5): cilindro('anillo', (0, 0, H - 30 + k * 5.5), 16 - k * 1.6, 2.2, M_HORM if GRIS else M_VIDRIO, 32, TORRE)
cilindro('mastil', (0, 0, H + 22), 1.2, 10, M_HORM, 12, TORRE)
GRUAS = []
for k, (x, y, h) in enumerate(((30, -10, 230), (-40, 20, 180), (10, 60, 260))):
    G = vacio('grua', (x, 60 + y, 0)); G['asentar'] = 1
    caja('torre_g', (0, 0, 0), (3, 3, h), M_OXIDO if PLANO == 'esqueleto' else M_GRUA, padre=G)
    caja('pluma', (-18, 0, h), (60, 2.2, 2.2), M_OXIDO if PLANO == 'esqueleto' else M_GRUA, rz=k * 1.3, padre=G); GRUAS.append(G)
if PLANO == 'obra':   # en obra: solo la mitad de abajo
    for h in TORRE.children:
        if h.location.z > 150: h.hide_render = True
# ---------- interior vacío (x = 900) y revista (x = 950) ----------
PX = 900
sala(PX, 8, 40, 3.4, pbr('concrete_floor_worn_001', 3, respaldo='#5a5a58'), M_HORM, luz=(1200, (0.9, 0.95, 1.0)))
for k in range(8): cilindro('pilar', (PX + (-2.5 if k % 2 else 2.5), -16 + k * 4.5, 0), 0.4, 3.4, M_HORM, 16)
for k in range(5):
    caja('hueco', (PX - 4.02, -14 + k * 7, 0.9), (0.1, 3.0, 2.0), mat_luz('luz_hueco', '#c8d8e8', 1.6))
bpy.ops.object.light_add(type='AREA', location=(PX - 3.6, 0, 2.0)); l = bpy.context.object; l.data.energy = 2500; l.data.size = 3; l.rotation_euler = (0, -math.pi / 2, 0)
modelo('cardboard_box_01', (PX + 1.5, -6, 0), (0, 0, 0.4), 1.0); modelo('portable_generator', (PX - 2, 6, 0), (0, 0, 1.2), 1.0)
RX = 950
suelo(caja('mesa_r', (RX, 0, -0.05), (4, 4, 0.05), pbr('fine_grained_wood', 1.5, respaldo='#5a3a22')))
REV = vacio('revista', (RX, 0, 0.002)); REV['asentar'] = 0; REV.rotation_euler.z = 0.15
caja('pag', (0, 0, 0), (0.21, 0.28, 0.006), M_PAPEL, padre=REV)
texto('THE WORST', (0, 0.1, 0.007), 0.026, M_TINTA, padre=REV, extr=0.0004, rx=0)
texto('BUILDING IN', (0, 0.07, 0.007), 0.026, M_TINTA, padre=REV, extr=0.0004, rx=0)
texto('THE HISTORY', (0, 0.04, 0.007), 0.026, M_TINTA, padre=REV, extr=0.0004, rx=0)
texto('OF MANKIND', (0, 0.01, 0.007), 0.026, M_TINTA, padre=REV, extr=0.0004, rx=0)
caja('foto', (0, -0.07, 0.007), (0.17, 0.1, 0.0005), mat('foto', '#7a8088', 0.6), padre=REV)
for h in REV.children_recursive: h['asentar'] = 0
bpy.ops.object.light_add(type='SPOT', location=(RX + 0.4, -0.5, 0.9)); l = bpy.context.object; l.data.energy = 90; l.data.spot_size = 0.8; l.rotation_euler = (0.6, 0, 0.6)

PLANOS = {
    'gancho':    dict(dur=5.0, cam=lambda k, t: (V(40, -130, 1.7), V(0, 60, 40 + 220 * sm(0, 1, k)), 26), sol_rel=120, f=0),
    'pionyang':  dict(dur=5.0, cam=lambda k, t: (V(-320, -380, 30), V(0, 60, 130), 30), sol_rel=80, f=0, fija=1),
    'obra':      dict(dur=4.0, cam=lambda k, t: (V(40, -180, 1.7), V(0, 60, 90), 26), sol_rel=70, f=0, fija=1),
    'esqueleto': dict(dur=5.0, cam=lambda k, t: (V(-60, -110, 1.7), V(0, 60, 140), 28), sol_rel=100, f=0, fija=1),
    'revista':   dict(dur=4.0, cam=lambda k, t: (V(RX + 0.12, -0.28, 0.36), V(RX, 0.02, 0.0), 38), sol_rel=None, f=1.8, fija=1),
    'cristal':   dict(dur=4.0, cam=lambda k, t: (V(90, -100, 1.7), V(0, 60, 180), 26), sol_rel=140, f=0, fija=1),
    'luces':     dict(dur=5.0, cam=lambda k, t: (V(-80, -180, 1.7).lerp(V(-60, -160, 1.7), k), V(0, 60, 150), 28), sol_rel=None, f=0),
    'pasillo':   dict(dur=4.0, cam=lambda k, t: (V(PX, -18, 1.6), V(PX, 10, 1.4), 24), sol_rel=None, f=2.4, fija=1),
    'final':     dict(dur=4.0, cam=lambda k, t: (V(150, -330, 8), V(0, 60, 150), 30), sol_rel=None, f=0, fija=1),
    'portada':   dict(dur=1.0, cam=lambda k, t: (V(-38, -42, 1.2), V(0, 60, 118), 17), sol_rel=None, f=0, fija=1, bloom=0.9),
}
def actualiza(t, k, PL):
    p = PLANO
    for G in GRUAS: G.location.z = 0 if p in ('obra', 'esqueleto', 'portada') else -9999
    if p == 'luces': MAP_LED.inputs['Location'].default_value[2] = -t * 1.5  # lento y suave: sin parpadeos (fotosensibilidad)
if PLANO in ('gancho', 'obra', 'cristal'): delante(PLANOS[PLANO], 'street_lamp_02', dist=3.0, lado=-0.45)
if PLANO == 'esqueleto': delante(PLANOS[PLANO], 'dead_tree_trunk', dist=4.0, lado=0.5)
if PLANO == 'portada':   # farola encendida en primer término: el único punto cálido en la oscuridad
    FAR = delante(PLANOS[PLANO], 'street_lamp_02', dist=7.0, lado=0.28); bpy.context.view_layer.update()
    luz_punto((FAR.location.x, FAR.location.y, tope(FAR) - 0.35), '#ffb060', 3500, 0.12)
    P_, N_ = en_superficie((-38, -42, 1.2), (9, 55, 92))   # el ojo proyectado en luz cian sobre la fachada
    if P_ is not None: calco_ojo(P_ + N_ * 0.6, 52, N_, mat_ojo('ojo_fachada', CIAN, emision=6.0))
renderizar(PLANOS, actualiza)
