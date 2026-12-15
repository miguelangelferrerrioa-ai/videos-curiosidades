# Vídeo 38 «Las 96 bolsas de caca que dejamos en la Luna» — Blender cine, cámara documental.
# Llanura lunar con cráteres y rocas reales (Poly Haven moon_rock CC0), el módulo lunar (etapa de descenso dorada con sus
# patas, etapa de ascenso que despega), el montón de bolsas blancas junto a una pata, un astronauta, la Tierra en el cielo
# negro, el globo lunar con los 6 alunizajes y una base lunar del futuro (x=400).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *

random.seed(1969); rnd = random.Random(96)
SOL = cielo('plano', 9, 250, 0.0, 9.0, (1.0, 0.97, 0.92), '#000000')   # sol duro y bajo, sin atmósfera: sombras negras
SOL.data.angle = math.radians(0.6)
niebla(0.0, '#000000')   # en la Luna no hay aire: niebla a cero (si no, la base pone una por defecto y el cielo sale gris)
bpy.ops.object.light_add(type='SUN'); REB = bpy.context.object; REB.rotation_euler = (math.radians(80), 0, math.radians(70)); REB.data.energy = 0.25; REB.data.color = (0.8, 0.85, 1.0)   # luz de rebote del suelo (muy débil)
REB.data.use_shadow = False

M_SUELO = pbr('aerial_sand', 6, tinte='#9a9a9a', respaldo='#808080')
M_ROCA = pbr('gray_rocks', 3, tinte='#8a8a8a', respaldo='#707070')
M_ORO = mat_ruido('lamina_oro', '#a8761e', '#e0b048', 8, 0.25, 0.9, metal=1.0)
M_PLATA = mat_ruido('lamina_plata', '#9a9a9c', '#c8c8cc', 6, 0.3, 0.5, metal=1.0)
M_GRIS = mat('gris', '#5a5a5e', 0.5, 0.3); M_NEGRO = mat('negro', '#0a0a0c', 0.3)
M_BOLSA = mat_ruido('bolsa', '#dcdad2', '#f2f0ea', 6, 0.7, 0.8)
M_TRAJE = mat_ruido('traje', '#d8d6cf', '#eeece6', 5, 0.85, 0.5)
M_VISOR = mat('visor', '#b8860b', 0.05, 1.0)
M_PANEL = mat_ruido('panel', '#14213a', '#1e3058', 30, 0.15, 0.1, metal=0.6)
M_BLANCO = mat_ruido('blanco_base', '#e4e4e0', '#f4f4f0', 2, 0.5, 0.1)
M_LUZ = mat_luz('luz_base', '#ffd9a0', 6)
M_MARCA = mat_luz('marca', '#ffd23f', 12)
M_ROJO = mat('rojo', '#b22234', 0.7); M_AZUL = mat('azul', '#3c3b6e', 0.7); M_TELA = mat('tela', '#f2f2f2', 0.7)

# ---------- suelo con cráteres ----------
CRAT = [(rnd.uniform(-300, 300), rnd.uniform(-300, 300), rnd.uniform(3, 30)) for _ in range(70)] + [(-35, 40, 14), (28, -45, 9), (60, 70, 22)]
def alt(x, y):
    z = 1.2 * noise.noise(Vector((x * 0.01, y * 0.01, 0))) + 0.3 * noise.noise(Vector((x * 0.08, y * 0.08, 1)))
    for cx, cy, r in CRAT:
        d = math.hypot(x - cx, y - cy) / r
        if d < 1.6: z += (-0.35 * r * 0.4 * (1 - d * d) if d < 1 else 0.12 * r * 0.4 * math.exp(-((d - 1.1) / 0.25) ** 2))
    return z
terreno('suelo', 1400, 420, alt, M_SUELO)
ROCAS = []
for k in range(70):
    x, y = rnd.uniform(-120, 120), rnd.uniform(-120, 160)
    if math.hypot(x, y) < 8: continue
    ROCAS.append(modelo(f'moon_rock_0{rnd.randint(1, 7)}', (x, y, alt(x, y) - 0.1), (0, 0, rnd.uniform(0, 6.3)), rnd.uniform(0.3, 2.2)))
for k in range(400):   # piedrecitas (malla compartida)
    x, y = rnd.uniform(-40, 40), rnd.uniform(-40, 60)
    esfera('piedra', (x, y, alt(x, y)), rnd.uniform(0.03, 0.15), M_ROCA, 1, (1, rnd.uniform(0.6, 1.2), 0.6), False)

# ---------- módulo lunar ----------
LM = vacio('lm', (0, 0, alt(0, 0) + 0.2))
DESC = vacio('descenso', (0, 0, 0)); DESC.parent = LM
cilindro('cuerpo_d', (0, 0, 1.4), 2.1, 1.7, M_ORO, 8, DESC).rotation_euler.z = math.pi / 8
for k in range(4):
    a = math.pi / 4 + k * math.pi / 2; d = Vector((math.cos(a), math.sin(a), 0))
    p0 = d * 1.9 + Vector((0, 0, 2.6)); p1 = d * 4.1 + Vector((0, 0, 0.25))
    L_ = (p1 - p0).length; c = cilindro('pata', (0, 0, 0), 0.09, L_, M_ORO, 10, DESC); c.location = (p0 + p1) / 2; c.rotation_euler = (p1 - p0).to_track_quat('Z', 'Y').to_euler()
    q0 = d * 1.9 + Vector((0, 0, 1.2)); L2 = (p1 - q0).length; c2 = cilindro('puntal', (0, 0, 0), 0.05, L2, M_PLATA, 8, DESC); c2.location = (q0 + p1) / 2; c2.rotation_euler = (p1 - q0).to_track_quat('Z', 'Y').to_euler()
    cilindro('pie', tuple(p1 - Vector((0, 0, 0.25))), 0.45, 0.12, M_PLATA, 16, DESC, r2=0.35)
caja('escalera', (2.0, -2.0, 0.6), (0.6, 0.08, 2.4), M_PLATA, math.pi / 4, padre=DESC)
ASC = vacio('ascenso', (0, 0, 3.1)); ASC.parent = LM
caja('cabina', (0, 0, 0), (2.8, 2.4, 2.0), M_PLATA, padre=ASC); caja('cabina2', (0, 0.4, 2.0), (2.2, 1.6, 0.9), M_GRIS, padre=ASC)
for x in (-0.6, 0.6): caja('ventana', (x, -1.22, 1.1), (0.5, 0.05, 0.45), M_NEGRO, padre=ASC)
cilindro('antena', (1.0, 0.6, 2.9), 0.03, 1.2, M_PLATA, 6, ASC); esfera('plato', (1.0, 0.6, 4.1), 0.35, M_PLATA, 2, (1, 1, 0.3)).parent = ASC
caja('tobera', (0, 0, -0.4), (0.6, 0.6, 0.4), M_NEGRO, padre=ASC)
# bandera
cilindro('mastil', (6, 3, alt(6, 3)), 0.03, 2.6, M_PLATA, 6)
BAND = vacio('bandera', (6, 3, alt(6, 3) + 1.5))
for k in range(7): caja('franja', (0.75, 0, 0.9 - k * 0.15), (1.5, 0.02, 0.075), M_ROJO if k % 2 == 0 else M_TELA, padre=BAND)
caja('canton', (0.35, -0.01, 0.55), (0.7, 0.03, 0.45), M_AZUL, padre=BAND)
# el montón de bolsas junto a una pata
BOLSAS = vacio('bolsas', (3.2, -3.3, alt(3.2, -3.3)))
for k in range(26):
    a, r = rnd.uniform(0, 6.3), rnd.uniform(0, 1.3); z = 0.18 + max(0, 0.6 - r) * 0.5 + rnd.uniform(0, 0.2)
    b = esfera('bolsa', (math.cos(a) * r, math.sin(a) * r, z), 0.22, M_BOLSA, 2, (1.3, 0.9, 0.6)); b.parent = BOLSAS; b.rotation_euler = (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(0, 6))
    for v in b.data.vertices: v.co *= 1 + 0.12 * noise.noise(v.co * 4 + Vector((k, 0, 0)))
# astronauta
def astronauta(c, rz=0.0):
    """Traje abultado con metabolas (forma orgánica de verdad), visor dorado, mochila PLSS y botas."""
    r = vacio('astronauta', c, rz)
    mb = bpy.data.metaballs.new('traje'); mb.resolution = 0.05; mb.render_resolution = 0.035; mb.threshold = 0.25
    def e(p, rad, s_=(1, 1, 1)):
        el = mb.elements.new(); el.type = 'ELLIPSOID'; el.co = p; el.radius = rad; el.size_x, el.size_y, el.size_z = s_
    e((0, 0, 1.15), 0.42, (0.9, 0.7, 1.2)); e((0, 0, 0.82), 0.36, (0.95, 0.75, 0.7))
    for s_ in (-1, 1):
        e((s_ * 0.16, 0, 0.5), 0.2, (0.9, 0.9, 1.5)); e((s_ * 0.17, 0, 0.18), 0.18, (0.9, 0.9, 1.4))
        for j in range(9):   # brazo continuo: hombro → codo → guante (cadena de bolas solapadas)
            u = j / 8; e((s_ * (0.26 + 0.18 * min(1, u * 2)), -0.02 - 0.18 * u, 1.36 - 0.6 * u), 0.15 - 0.04 * u)
        e((s_ * 0.26, 0, 1.36), 0.19)
    t = bpy.data.objects.new('traje', mb); sc.collection.objects.link(t)
    bpy.context.view_layer.objects.active = t
    for x in bpy.context.selected_objects: x.select_set(False)
    t.select_set(True); bpy.ops.object.convert(target='MESH'); t = bpy.context.object
    for v in t.data.vertices: v.co += v.normal * 0.012 * noise.noise(v.co * 14)   # arrugas de la tela
    suave(t); t.data.materials.append(M_TRAJE); t.parent = r
    esfera('casco', (0, 0.02, 1.72), 0.23, M_TRAJE, 3).parent = r; esfera('visera', (0, -0.07, 1.72), 0.205, M_VISOR, 3, (1, 0.92, 1)).parent = r
    caja('mochila', (0, 0.32, 0.95), (0.55, 0.3, 0.8), M_TRAJE, padre=r); caja('mochila_t', (0, 0.32, 1.75), (0.4, 0.26, 0.12), M_GRIS, padre=r)
    for s_ in (-1, 1): caja('bota', (s_ * 0.17, -0.04, 0), (0.22, 0.34, 0.14), M_GRIS, padre=r)
    return r
ASTRO = astronauta((-3.5, -4.5, alt(-3.5, -4.5)), 0.6)
RECOGE = [modelo(f'moon_rock_0{k + 1}', (-2.9 + k * 0.3, -5.2, alt(-3, -5.2) + 0.02), (0, 0, k), 0.15) for k in range(3)]
# la Tierra
TIERRA = esfera('tierra', (-600, 2500, 700), 90, mat_ruido('tierra_m', '#1d4f9a', '#e8eef4', 2.5, 0.6, 0, c3='#2f6fbf'), 4)
TIERRA.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.0

# ---------- globo lunar con los 6 alunizajes (x=-3000) ----------
GX = Vector((-3000, 0, 300))
GLOBO = esfera('globo', tuple(GX), 60, pbr('aerial_sand', 25, tinte='#9a9a9a', respaldo='#888888'), 5)
SITIOS = [(23.47, 0.67), (-23.42, -3.01), (-17.47, -3.65), (3.63, 26.13), (15.50, -8.97), (30.77, 20.19)]   # lon E, lat
MARCAS = []
for lon, lat in SITIOS:
    lo, la = math.radians(lon), math.radians(lat); d = Vector((math.cos(la) * math.sin(lo), -math.cos(la) * math.cos(lo), math.sin(la)))
    m_ = esfera('marca', tuple(GX + d * 60.5), 1.6, M_MARCA, 2); m_.parent = GLOBO; m_.location = d * 60.5; MARCAS.append(m_)
GLOBO.location = GX

# ---------- base lunar del futuro (x=400) ----------
BX = 400
for k in range(4):
    m_ = cilindro('modulo', (BX + k * 14, 30, alt(BX + k * 14, 30) + 2.6), 2.6, 11, M_BLANCO, 24); m_.rotation_euler = (0, math.pi / 2, 0)
    for j in range(5): caja('ventanilla', (BX + k * 14 - 3 + j * 1.5, 27.4, alt(BX + k * 14, 30) + 2.8), (0.6, 0.08, 0.4), M_LUZ)
esfera('cupula', (BX + 60, 30, alt(BX + 60, 30)), 7, M_BLANCO, 3, (1, 1, 0.7))
for k in range(10):
    x, y = BX - 10 + k * 7, 60; p = vacio('panel', (x, y, alt(x, y))); cilindro('poste_p', (0, 0, 0), 0.08, 2.5, M_PLATA, 6, p)
    pn = caja('panel_s', (0, 0, 2.5), (5, 2.6, 0.06), M_PANEL, padre=p); pn.rotation_euler.x = 0.8
ROVER = vacio('rover', (BX + 20, 15, alt(BX + 20, 15) + 0.5))
caja('chasis', (0, 0, 0.4), (4, 2.2, 0.9), M_BLANCO, padre=ROVER); caja('cabina_r', (0.6, 0, 1.3), (2.2, 2.0, 1.2), M_PLATA, padre=ROVER)
for xx in (-1.4, 1.4):
    for yy in (-1.25, 1.25): cilindro('rueda', (xx, yy, 0.45), 0.5, 0.4, M_GRIS, 16, ROVER).rotation_euler.x = math.pi / 2
for k in range(70):
    x, y = BX + rnd.uniform(-60, 100), rnd.uniform(-40, 100); modelo(f'moon_rock_0{rnd.randint(1, 7)}', (x, y, alt(x, y) - 0.1), (0, 0, rnd.uniform(0, 6)), rnd.uniform(0.3, 1.8))

# ---------- planos ----------
LMZ = alt(0, 0) + 0.2
PLANOS = {
    'gancho':  dict(dur=6.5, cam=lambda k, t: (V(9, -11, 1.3).lerp(V(7.0, -8.5, 1.0), k), V(2.5, -2.6, 0.6 + 1.5 * (1 - k)), 30), sol_rel=115, f=4.0),
    'apolo':   dict(dur=6.5, cam=lambda k, t: (V(9, -12, 1.4), V(0, 0, LMZ + 1.0 + 2.5 * (1 - sm(0, 6.0, t)) ** 1.6), 32), sol_rel=115, f=0),
    'despegue': dict(dur=6.0, cam=lambda k, t: (V(14, -16, 2.0), V(0, 0, 4 + 10 * sm(0.3, 1, k)), 30), sol_rel=110),
    'rocas':   dict(dur=6.5, cam=lambda k, t: (V(-1.0, -8.6, 1.2).lerp(V(-1.6, -7.8, 1.1), k), V(-3.3, -4.8, 1.0), 40), sol_rel=70, f=2.8),
    'mapa':    dict(dur=7.0, cam=lambda k, t: (GX + V(0, -260, 40), GX, 40), sol_rel=50, mano=0.0),
    'bolsas':  dict(dur=6.5, cam=lambda k, t: (V(5.2, -6.4, 0.7).lerp(V(4.4, -5.0, 0.55), k), V(3.2, -3.3, 0.35), 35), sol_rel=125, f=2.8),
    'microbio': dict(dur=1.0, cam=lambda k, t: (V(3.9, -4.4, 0.55), V(3.2, -3.4, 0.4), 70), sol_rel=125, f=1.8),
    'base':    dict(dur=7.0, cam=lambda k, t: (V(BX - 40, -40, 6).lerp(V(BX - 25, -48, 5), k), V(BX + 25, 30, 3), 30), sol_rel=60),
    'final':   dict(dur=1.0, cam=lambda k, t: (V(-14, -30, 1.4), V(-600, 2500, 700), 50), sol_rel=150, f=0),
}
def actualiza(t, k, PL):
    p = PLANO
    if p == 'apolo':   # baja el módulo entero con la tobera encendida
        u = sm(0, 6.0, t); LM.location = (0, 0, LMZ + 3.5 * (1 - u) ** 1.6)
    elif p == 'despegue':
        u = sm(1.0, 6.0, t); LM.location = (0, 0, LMZ); ASC.location = (0, 0, 3.1 + 40 * u ** 2)
    else: LM.location = (0, 0, LMZ); ASC.location = (0, 0, 3.1)
    if p in ('gancho', 'bolsas', 'microbio', 'final', 'base', 'mapa'): ASC.location = (0, 0, 3.1 + 2000)   # la etapa de ascenso ya se fue
    GLOBO.rotation_euler.z = -0.5 + 0.6 * k if p == 'mapa' else 0
    for i, m_ in enumerate(MARCAS): m_.scale = (1, 1, 1) if (p != 'mapa' or t > 1.0 + i * 0.6) else (1e-3,) * 3
    if p == 'rocas':
        for o in ASTRO.children:
            if o.name.startswith('brazo'): o.rotation_euler.x = 0.35 + 0.5 * math.sin(t * 1.3)
        ASTRO.rotation_euler.x = 0.25 * math.sin(t * 0.9) ** 2
    ROVER.location.x = BX + 20 + 2.5 * t if p == 'base' else BX + 20
# primer plano desenfocado: una roca lunar delante en los planos cercanos (en la Luna no hay niebla: no hay aire)
if PLANO in ('gancho', 'bolsas', 'rocas'): delante(PLANOS[PLANO], 'moon_rock_03', dist=1.6, lado=-0.5, escala=0.25)
renderizar(PLANOS, actualiza)
