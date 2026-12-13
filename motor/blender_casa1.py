# Vídeo 33 «Alguien vive en tu casa · Parte 1» (serie POV). Tu piso en Blender: dormitorio (armario con altillo, cama, ventana),
# cocina (nevera con luz) y baño (ducha mojada), cada uno en su sitio (x = 0, 20, 40). Planos POV (tus ojos) y de la cámara de
# seguridad (Remotion le pone blanco y negro, hora y REC). Mismas prisas que los otros: borrador 0.5 + 12 fps + minterpolate.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_casa1.py -- <salida_dir> [todos | "0,2.5"] [escala]
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]); QUE = args[1] if len(args) > 1 else 'todos'; ESC = float(args[2]) if len(args) > 2 else 0.5
FPS = 12; PLANO = os.environ.get('PLANO', 'nevera')

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)
def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(round(100 * ESC)); sc.render.fps = 30
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
for k, v in dict(taa_render_samples=16, use_shadows=True, use_gtao=True, gtao_distance=0.3, use_raytracing=True).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']

def plano(nombre, color, rough=0.8, emis=0.0, metal=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal
    if emis: bs.inputs['Emission Color'].default_value = (*hx(color), 1); bs.inputs['Emission Strength'].default_value = emis
    return m
def madera(nombre, claro, oscuro, escala=6, dir_='X'):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; bs = N['Principled BSDF']
    bs.inputs['Roughness'].default_value = 0.55
    tc = N.new('ShaderNodeTexCoord'); wv = N.new('ShaderNodeTexWave'); wv.bands_direction = dir_; wv.inputs['Scale'].default_value = escala
    wv.inputs['Distortion'].default_value = 6; wv.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], wv.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hx(oscuro), 1); cr.color_ramp.elements[1].color = (*hx(claro), 1)
    L.new(wv.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], bs.inputs['Base Color']); return m
def azulejo(nombre, color, junta='#9aa0a3', escala=8, rough=0.15):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; bs = N['Principled BSDF']
    bs.inputs['Roughness'].default_value = rough
    tc = N.new('ShaderNodeTexCoord'); br = N.new('ShaderNodeTexBrick'); br.offset = 0.0; br.inputs['Scale'].default_value = escala
    br.inputs['Mortar Size'].default_value = 0.01; br.inputs['Brick Width'].default_value = 0.5; br.inputs['Row Height'].default_value = 0.5
    br.inputs['Color1'].default_value = (*hx(color), 1); br.inputs['Color2'].default_value = (*hx(color), 1); br.inputs['Mortar'].default_value = (*hx(junta), 1)
    L.new(tc.outputs['Object'], br.inputs['Vector']); L.new(br.outputs['Color'], bs.inputs['Base Color']); return m
def caja(nombre, c, s, mat, bisel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=c); o = bpy.context.object; o.name = nombre
    o.scale = (s[0] / 2, s[1] / 2, s[2] / 2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 2
    o.data.materials.append(mat); return o
def cil(c, r, h, mat, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=c, rotation=rot); o = bpy.context.object; o.data.materials.append(mat); return o
def esfera(c, s, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=c); o = bpy.context.object; o.scale = s; o.data.materials.append(mat); return o
def hijo(o, padre): o.parent = padre; return o

M_PARED = plano('pared', '#d9d3c7', 0.9); M_TECHO = plano('techo', '#e6e2da', 0.95)
M_SUELO = madera('parquet', '#a77b52', '#6b4a2e', 14, 'X')
M_ARM = madera('armario', '#c9b394', '#b39d7c', 9, 'Z'); M_POMO = plano('pomo', '#8a8a8a', 0.3, metal=1)
M_SABANA = plano('sabana', '#e9e6e0', 0.9); M_MANTA = plano('manta', '#3e5568', 0.95); M_CAB = madera('cabecero', '#6e5038', '#4a3424', 4, 'Z')
M_INT = plano('interior_armario', '#3a2f26', 0.9)

# ================= DORMITORIO (origen): 4 × 4 m, 2.6 de alto =================
caja('suelo', (0, 0, -0.01), (4, 4, 0.02), M_SUELO); caja('techo', (0, 0, 2.61), (4, 4, 0.02), M_TECHO)
caja('pared_fondo', (0, 2.01, 1.3), (4, 0.02, 2.6), M_PARED); caja('pared_izq', (-2.01, 0, 1.3), (0.02, 4, 2.6), M_PARED)
# pared derecha con ventana (hueco y = 0.0…1.0, z = 0.9…2.1)
for c, s in (((2.01, -1.0, 1.3), (0.02, 2.0, 2.6)), ((2.01, 1.5, 1.3), (0.02, 1.0, 2.6)), ((2.01, 0.5, 0.45), (0.02, 1.0, 0.9)), ((2.01, 0.5, 2.35), (0.02, 1.0, 0.5))):
    caja('pared_der', c, s, M_PARED)
caja('alfeizar', (1.97, 0.5, 0.89), (0.12, 1.08, 0.03), plano('blanco', '#f0efe9', 0.5))
for z in (0.9, 2.1): caja('marco', (2.0, 0.5, z), (0.06, 1.0, 0.04), plano('marco', '#f4f4f0', 0.4))
caja('cristal', (2.0, 0.5, 1.5), (0.01, 1.0, 1.2), plano('cielo_v', '#8fa6c4', 0.2, 1.2))
CRISTAL = bpy.data.materials['cielo_v']
# pared de la puerta (y = -2) con hueco x = 0.6…1.5
for c, s in (((-0.7, -2.01, 1.3), (2.6, 0.02, 2.6)), ((1.75, -2.01, 1.3), (0.5, 0.02, 2.6)), ((1.05, -2.01, 2.35), (0.9, 0.02, 0.5))):
    caja('pared_puerta', c, s, M_PARED)
caja('pasillo', (1.05, -3.5, 1.3), (2.5, 0.02, 2.6), M_PARED); caja('pasillo_suelo', (1.05, -2.8, -0.01), (1.2, 1.6, 0.02), M_SUELO)
caja('rodapie', (0, 1.995, 0.05), (4, 0.012, 0.1), plano('rodapie', '#f2f0ea', 0.5))
# --- el armario: x = -1.95…-0.45, y = 1.4…2.0; cuerpo hasta 1.95 y altillo 1.97…2.55 ---
AX0, AX1, AY0, AY1 = -1.95, -0.45, 1.4, 2.0
caja('arm_fondo', ((AX0 + AX1) / 2, AY1 - 0.01, 1.27), (AX1 - AX0, 0.02, 2.55), M_INT)
for x in (AX0 + 0.01, AX1 - 0.01): caja('arm_lado', (x, (AY0 + AY1) / 2, 1.27), (0.02, 0.6, 2.55), M_ARM)
for z in (0.02, 1.96, 2.54): caja('arm_tabla', ((AX0 + AX1) / 2, (AY0 + AY1) / 2, z), (AX1 - AX0, 0.6, 0.02), M_ARM)
caja('barra', ((AX0 + AX1) / 2, 1.7, 1.75), (1.4, 0.02, 0.02), M_POMO)
random.seed(3)
for k in range(9):   # ropa colgada
    x = AX0 + 0.15 + k * 0.14 + random.uniform(-0.02, 0.02)
    caja('ropa', (x, 1.7, 1.35), (0.04, 0.42, random.uniform(0.6, 0.85)), plano(f'ropa{k}', random.choice(['#2f3a4a', '#6b6b6b', '#9a4b3c', '#d8d2c4', '#202020']), 0.95)).location.z = 1.72 - random.uniform(0.3, 0.42)
# el altillo por dentro: colchón fino, manta, almohada, linterna de camping y una botella (se ven en «altillo»)
caja('colchon', ((AX0 + AX1) / 2, 1.7, 2.02), (1.4, 0.56, 0.08), plano('colchon', '#c8c2b4', 0.95), 0.02)
caja('manta_alt', ((AX0 + AX1) / 2 + 0.15, 1.68, 2.08), (1.0, 0.5, 0.05), plano('manta_alt', '#6a4a3a', 0.95), 0.02)
esfera((AX0 + 0.25, 1.72, 2.1), (0.18, 0.13, 0.06), plano('almohada', '#e6e0d4', 0.9))
cil((AX1 - 0.2, 1.65, 2.15), 0.05, 0.16, plano('farolillo', '#ffd9a0', 0.3, 6.0)); cil((AX1 - 0.35, 1.65, 2.17), 0.035, 0.2, plano('botella', '#6fa0b8', 0.1))
bpy.ops.object.light_add(type='POINT', location=(AX1 - 0.2, 1.62, 2.3)); LUZ_ALT = bpy.context.object; LUZ_ALT.data.energy = 0; LUZ_ALT.data.color = (1.0, 0.75, 0.45); LUZ_ALT.data.shadow_soft_size = 0.05
# puertas: dos de cuerpo (bisagras en los extremos) y dos del altillo
def puerta(nombre, xb, ancho, z0, alto, signo):
    piv = bpy.data.objects.new(nombre, None); sc.collection.objects.link(piv); piv.location = (xb, AY0 - 0.01, z0)
    hijo(caja(nombre + '_hoja', (xb + signo * ancho / 2, AY0 - 0.01, z0 + alto / 2), (ancho - 0.005, 0.02, alto - 0.005), M_ARM, 0.003), piv).location = (signo * ancho / 2, 0, alto / 2)
    hijo(cil((xb + signo * (ancho - 0.06), AY0 - 0.03, z0 + alto / 2), 0.012, 0.12, M_POMO), piv).location = (signo * (ancho - 0.06), -0.02, alto * 0.5)
    return piv
P_IZQ = puerta('p_izq', AX0, 0.75, 0.03, 1.92, 1); P_DER = puerta('p_der', AX1, 0.75, 0.03, 1.92, -1)
A_IZQ = puerta('a_izq', AX0, 0.75, 1.97, 0.57, 1); A_DER = puerta('a_der', AX1, 0.75, 1.97, 0.57, -1)
# la cama (cabecero contra el fondo), mesilla y lámpara
caja('cama_base', (0.8, 1.0, 0.2), (1.4, 2.0, 0.3), M_CAB); caja('colchon_c', (0.8, 1.0, 0.45), (1.36, 1.96, 0.2), M_SABANA, 0.04)
caja('nordico', (0.8, 0.75, 0.57), (1.42, 1.5, 0.08), M_MANTA, 0.04); caja('cabecero', (0.8, 1.99, 0.7), (1.45, 0.05, 0.9), M_CAB, 0.01)
for x in (0.5, 1.1): esfera((x, 1.75, 0.6), (0.26, 0.15, 0.07), M_SABANA)
caja('mesilla', (1.75, 1.75, 0.27), (0.4, 0.4, 0.54), M_CAB, 0.01)
cil((1.75, 1.78, 0.6), 0.03, 0.12, plano('pie_lampara', '#d0c8b8', 0.5)); cil((1.75, 1.78, 0.75), 0.11, 0.18, plano('pantalla_l', '#f3e7cf', 0.9, 0.0), v=24)
caja('alfombra', (0.6, 0.0, 0.003), (1.6, 1.0, 0.006), plano('alfombra', '#7b6a58', 1.0))
caja('cuadro', (-2.0, 0.0, 1.55), (0.02, 0.7, 0.5), plano('cuadro', '#56707f', 0.6))
caja('estante', (-1.98, -1.75, 2.2), (0.06, 0.4, 0.02), M_ARM)
# la cámara de seguridad (en la estantería de la esquina) con su luz roja
cam_seg = caja('camseg', (-1.9, -1.75, 2.27), (0.07, 0.07, 0.1), plano('camseg', '#f2f2f2', 0.3), 0.02)
cil((-1.86, -1.72, 2.3), 0.025, 0.03, plano('lente', '#111111', 0.1), rot=(0, math.pi / 2, 0.6))
LED = cil((-1.86, -1.7, 2.26), 0.004, 0.005, plano('led', '#ff2020', 0.3, 20.0), rot=(0, math.pi / 2, 0.6))
# la figura (sale del armario): silueta sencilla, ropa oscura, pelo largo
FIG = bpy.data.objects.new('figura', None); sc.collection.objects.link(FIG); FIG.location = (-1.2, 1.7, 0)
M_FIG = plano('fig_ropa', '#26262a', 0.95); M_PIEL = plano('fig_piel', '#b89a84', 0.7); M_PELO = plano('fig_pelo', '#141210', 0.8)
hijo(cil((0, 0, 1.15), 0.17, 0.62, M_FIG), FIG).location = (0, 0, 1.15)
for o, loc in ((esfera((0, 0, 0), (0.1, 0.11, 0.13), M_PIEL), (0, 0, 1.6)), (esfera((0, 0, 0), (0.115, 0.12, 0.2), M_PELO), (0, 0.03, 1.56))): hijo(o, FIG).location = loc
PIERNAS = []
for s_ in (-1, 1):
    p = hijo(cil((0, 0, 0), 0.07, 0.85, M_FIG), FIG); p.location = (s_ * 0.08, 0, 0.43); PIERNAS.append(p)
    b = hijo(cil((0, 0, 0), 0.05, 0.6, M_FIG), FIG); b.location = (s_ * 0.21, 0, 1.12)
# luces del dormitorio: sol por la ventana (día) / luna (noche), y un relleno suave
bpy.ops.object.light_add(type='SUN'); SOL = bpy.context.object; SOL.rotation_euler = (math.radians(55), 0, math.radians(-100)); SOL.data.angle = 0.05
bpy.ops.object.light_add(type='AREA', location=(1.9, 0.5, 1.5), rotation=(0, -math.pi / 2, 0)); VENT = bpy.context.object; VENT.data.size = 1.0; VENT.data.size_y = 1.2; VENT.data.shape = 'RECTANGLE'
bpy.ops.object.light_add(type='AREA', location=(0, 0, 2.55)); TECHO = bpy.context.object; TECHO.data.size = 2.5
# ================= COCINA (x = 20) =================
K = Vector((20, 0, 0))
caja('k_suelo', K + Vector((0, 0, -0.01)), (4, 4, 0.02), azulejo('k_baldosa', '#bdb6aa', '#8a847a', 3, 0.4)); caja('k_pared', K + Vector((0, 1.0, 1.3)), (4, 0.02, 2.6), azulejo('k_az', '#eeeeea', '#c9c9c4', 12, 0.2))
caja('k_pared2', K + Vector((-1.0, 0, 1.3)), (0.02, 4, 2.6), M_PARED); caja('k_techo', K + Vector((0, 0, 2.61)), (4, 4, 0.02), M_TECHO)
M_INOX = plano('inox', '#c9cbcc', 0.35, metal=0.9); M_BLANCO = plano('nevera_int', '#f4f6f8', 0.4)
NX0 = K.x - 0.35   # nevera: x = -0.35…0.35, y = 0.35…1.0, z = 0…1.85; puerta con bisagra a la izquierda
for c, s in (((0, 0.97, 0.925), (0.7, 0.04, 1.85)), ((-0.33, 0.675, 0.925), (0.04, 0.65, 1.85)), ((0.33, 0.675, 0.925), (0.04, 0.65, 1.85)), ((0, 0.675, 0.02), (0.7, 0.65, 0.04)), ((0, 0.675, 1.83), (0.7, 0.65, 0.04))):
    caja('nev', K + Vector(c), s, M_INOX)
caja('nev_int', K + Vector((0, 0.94, 0.925)), (0.62, 0.02, 1.8), M_BLANCO)
for z in (0.45, 0.85, 1.25, 1.6): caja('balda', K + Vector((0, 0.66, z)), (0.62, 0.56, 0.012), plano('cristal_balda', '#e8f2f6', 0.05))
random.seed(5)
COLS = ['#f2efe6', '#d8483c', '#f0c23c', '#5aa05a', '#e9e2d0', '#7a4b2a']
for z in (0.46, 0.86, 1.26, 1.61):
    x = -0.27
    while x < 0.27:
        if random.random() < 0.3: x += 0.12; continue   # huecos: falta comida
        t_ = random.random()
        if t_ < 0.45: o = cil(K + Vector((x, 0.62 + random.uniform(-0.1, 0.1), z + 0.04)), 0.03, 0.08, plano('yogur', random.choice(COLS[:3]), 0.4), v=16); x += 0.075
        elif t_ < 0.75: o = cil(K + Vector((x, 0.7, z + 0.1)), 0.04, 0.2, plano('botella_n', random.choice(['#3d7a46', '#d9e6ef', '#c0392b']), 0.15), v=16); x += 0.1
        else: caja('tupper', K + Vector((x + 0.04, 0.65, z + 0.04)), (0.13, 0.15, 0.07), plano('tupper', '#dfe8ea', 0.3), 0.01); x += 0.16
caja('pan_medio', K + Vector((0.05, 0.6, 1.29)), (0.26, 0.08, 0.06), plano('pan', '#c58a45', 0.8), 0.02)
bpy.ops.object.light_add(type='AREA', location=K + Vector((0, 0.65, 1.78)), rotation=(0, 0, 0)); bpy.context.object.rotation_euler = (math.pi, 0, 0)
NEV_LUZ = bpy.context.object; NEV_LUZ.data.size = 0.5; NEV_LUZ.data.color = (0.92, 0.96, 1.0)
NEV_P = bpy.data.objects.new('nev_puerta', None); sc.collection.objects.link(NEV_P); NEV_P.location = K + Vector((-0.35, 0.33, 0))
hijo(caja('nev_hoja', (0, 0, 0), (0.7, 0.06, 1.85), M_INOX, 0.01), NEV_P).location = (0.35, -0.03, 0.925)
hijo(caja('nev_hoja_int', (0, 0, 0), (0.6, 0.02, 1.7), M_BLANCO), NEV_P).location = (0.35, 0.01, 0.925)
hijo(caja('tirador', (0, 0, 0), (0.03, 0.04, 0.5), M_INOX), NEV_P).location = (0.63, -0.08, 1.1)
caja('encimera', K + Vector((1.05, 0.7, 0.9)), (1.4, 0.6, 0.04), plano('encimera', '#3b3b3b', 0.3)); caja('mueble', K + Vector((1.05, 0.7, 0.44)), (1.4, 0.58, 0.88), plano('mueble_k', '#e6e1d6', 0.6))
bpy.ops.object.light_add(type='AREA', location=K + Vector((0.5, -1.0, 2.5))); K_LUZ = bpy.context.object; K_LUZ.data.size = 2
# ================= BAÑO (x = 40) =================
B = Vector((40, 0, 0))
M_AZB = azulejo('b_az', '#e8eef0', '#b9c3c6', 10, 0.05); M_PLATO = plano('plato', '#f5f5f3', 0.08)
caja('b_suelo', B + Vector((0, 0, -0.01)), (3, 3, 0.02), azulejo('b_suelo_a', '#8f9aa0', '#6b757a', 4, 0.08))
caja('b_pared', B + Vector((0, 1.0, 1.3)), (3, 0.02, 2.6), M_AZB); caja('b_pared2', B + Vector((-0.9, 0, 1.3)), (0.02, 3, 2.6), M_AZB)
caja('plato', B + Vector((-0.45, 0.55, 0.04)), (0.9, 0.9, 0.08), M_PLATO, 0.01); cil(B + Vector((-0.45, 0.55, 0.081)), 0.04, 0.003, M_POMO)
M_VIDRIO = plano('vidrio', '#dfe9ec', 0.02); M_VIDRIO.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1.0
caja('mampara', B + Vector((0.0, 0.55, 1.0)), (0.01, 0.9, 1.9), M_VIDRIO)
cil(B + Vector((-0.45, 0.95, 1.95)), 0.11, 0.02, M_POMO, rot=(0.5, 0, 0)); cil(B + Vector((-0.45, 0.98, 1.4)), 0.012, 1.1, M_POMO)
M_GOTA = plano('gota', '#ffffff', 0.0); M_GOTA.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1.0
random.seed(9)
for k in range(260):   # gotas en los azulejos y el cristal
    if k < 170: c = B + Vector((random.uniform(-0.85, -0.05), 0.985, random.uniform(0.3, 1.9)))
    else: c = B + Vector((-0.005, random.uniform(0.15, 0.95), random.uniform(0.2, 1.9)))
    s_ = random.uniform(0.003, 0.009); esfera(c, (s_, s_ * 0.6, s_ * 1.3), M_GOTA)
caja('charco', B + Vector((0.3, 0.2, 0.001)), (0.7, 0.5, 0.002), plano('charco', '#9ab0b8', 0.0))
caja('toalla', B + Vector((0.8, 0.98, 1.2)), (0.5, 0.04, 0.7), plano('toalla', '#7d9a8a', 1.0), 0.02)
bpy.ops.object.light_add(type='AREA', location=B + Vector((0.2, -0.3, 2.5))); B_LUZ = bpy.context.object; B_LUZ.data.size = 0.6; B_LUZ.data.energy = 35

# ================= cámara =================
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 0.02; cam_d.clip_end = 200
def mira(pos, obj, roll=0.0):
    d = (Vector(obj) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ Matrix((xc, yc, zc)).transposed().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')
V = lambda *a: Vector(a)
PLANOS = dict(nevera=9.0, ducha=1.0, camara=1.0, cctv=5.0, altillo=7.0, noche=5.0, cama=9.0)
DUR = PLANOS[PLANO]; sc.frame_start = 0; sc.frame_end = max(0, int(round(DUR * FPS)) - 1)
DIA = PLANO in ('ducha', 'camara', 'cctv', 'nevera', 'altillo')
def luces(t):
    if DIA:
        SOL.data.energy = 4.0; SOL.data.color = (1.0, 0.95, 0.86); VENT.data.energy = 60; VENT.data.color = (0.95, 0.97, 1.0); TECHO.data.energy = 30
        BG.inputs['Color'].default_value = (*hx('#9fb2c8'), 1); BG.inputs['Strength'].default_value = 0.5
        CRISTAL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.5
    else:   # noche: solo la luna por la ventana
        SOL.data.energy = 0.8; SOL.data.color = (0.55, 0.68, 1.0); VENT.data.energy = 90; VENT.data.color = (0.5, 0.62, 1.0); TECHO.data.energy = 0
        BG.inputs['Color'].default_value = (*hx('#1a2440'), 1); BG.inputs['Strength'].default_value = 0.6
        CRISTAL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*hx('#1d2a48'), 1)
        CRISTAL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.6
    LED.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 20.0 * (0.5 + 0.5 * (math.sin(t * 6) > 0))

def actualiza(frame):
    t = frame / FPS; k = sm(0, DUR, t); luces(t)
    respira = V(ruido(t, 0.8, 1), ruido(t, 0.7, 2), ruido(t, 0.9, 3) * 0.5)
    P_DER.rotation_euler.z = 0; P_IZQ.rotation_euler.z = 0; A_IZQ.rotation_euler.z = 0; A_DER.rotation_euler.z = 0; LUZ_ALT.data.energy = 0
    FIG.location = (50, 50, 0)
    if PLANO == 'nevera':   # abres la nevera: la luz te da en la cara; miras las baldas con huecos
        NEV_P.rotation_euler.z = -math.radians(105) * sm(0.6, 2.2, t)
        NEV_LUZ.data.energy = 40 * sm(0.7, 1.0, t); K_LUZ.data.energy = 18
        pos = K + V(0.05, -0.75, 1.62) + V(0, 0.25 * sm(2.0, 6.0, t), -0.12 * sm(2.0, 6.0, t)) + respira * 0.01
        obj = K + V(0.0, 0.7, 1.3).lerp(V(0.05, 0.7, 0.95), sm(3.0, 8.5, t)); mira(pos, obj); cam_d.lens = 13
    elif PLANO == 'ducha':
        pos = B + V(-0.35, -0.7, 1.55); mira(pos, B + V(-0.45, 0.95, 1.0)); cam_d.lens = 15
    elif PLANO == 'camara':   # la cámara nueva en la estantería, mirando al armario y a la cama
        pos = V(-1.2, -1.2, 1.9); mira(pos, V(-1.88, -1.73, 2.27)); cam_d.lens = 30; cam_d.dof.use_dof = True; cam_d.dof.focus_distance = 1.05; cam_d.dof.aperture_fstop = 2.0
    elif PLANO == 'cctv':   # la cámara de seguridad: el armario se abre desde dentro y sale alguien
        P_DER.rotation_euler.z = math.radians(75) * sm(0.4, 2.4, t) + math.radians(2) * sm(0.2, 0.4, t)
        a = sm(1.8, 4.6, t)
        FIG.location = V(-0.85, 1.72, 0).lerp(V(-0.5, 0.6, 0), a); FIG.rotation_euler.z = math.radians(-30) * a
        for s_, p in zip((-1, 1), PIERNAS): p.rotation_euler.x = 0.35 * math.sin(t * 7 + s_ * 1.5) * a * (1 - a) * 4
        pos = V(-1.86, -1.7, 2.3); mira(pos, V(-0.4, 1.2, 0.8)); cam_d.lens = 9
    elif PLANO == 'altillo':   # el altillo abierto: colchón, manta, farolillo
        A_IZQ.rotation_euler.z = math.radians(100); A_DER.rotation_euler.z = -math.radians(100); LUZ_ALT.data.energy = 25 * (1 + 0.06 * math.sin(t * 9))
        SOL.data.energy = 1.2; VENT.data.energy = 15; TECHO.data.energy = 4
        pos = V(-1.2, 0.3, 2.35).lerp(V(-1.2, 0.85, 2.3), k) + respira * 0.01; mira(pos, V(-1.2, 1.75, 2.05)); cam_d.lens = 14
    elif PLANO == 'noche':   # entras a oscuras y vas hacia la cama mirando el armario
        a = sm(0, DUR, t); pos = V(1.05, -2.6, 1.62).lerp(V(0.4, -0.4, 1.55), a) + V(0, 0, 0.02 * math.sin(t * 7)) + respira * 0.01
        mira(pos, V(-0.5, 1.6, 1.0).lerp(V(-1.2, 1.5, 1.1), a)); cam_d.lens = 12
        P_DER.rotation_euler.z = math.radians(1.5)
    elif PLANO == 'cama':   # tumbado: miras al techo, giras la cabeza al armario; la puerta está entreabierta
        P_DER.rotation_euler.z = math.radians(12) + math.radians(5) * sm(5.5, 8.0, t)
        pos = V(0.35, 0.45, 0.8) + respira * 0.006 + V(0, 0, 0.004 * math.sin(t * 1.6))
        gira = sm(0.3, 3.0, t); obj = V(0.35, 0.8, 2.6).lerp(V(-1.2, 1.38, 1.1), gira); mira(pos, obj, roll=0.15 * gira)
        cam_d.lens = 12 + 7 * sm(3.5, DUR, t)

def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)
os.makedirs(SALIDA, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos':
    sc.render.filepath = os.path.join(SALIDA, ''); bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        f = int(round(s * FPS)); sc.frame_set(f); actualiza(f)
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
