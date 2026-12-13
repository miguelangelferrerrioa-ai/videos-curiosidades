# Vídeo 30 «Centralia: el pueblo que arde bajo tierra» — escena de Blender, cámara documental.
# El pueblo minero de Pensilvania en un valle entre lomas de los Apalaches: calles en cuadrícula, ~800 casas de madera de
# dos aguas, árboles de otoño, la iglesia ucraniana de cúpulas en la loma del norte. Estados: 1962 (lleno), años de humo
# (grietas que brillan y columnas de humo en calles y jardines), 1981 (el socavón en un jardín), derribo, hoy (5 casas).
# Más una maqueta en corte (en un «museo» oscuro bajo el terreno) con las vetas de carbón ardiendo.
# Uso:  PLANO=<nombre> blender -b -P motor/blender_centralia.py -- <salida_dir> [todos | "0,2.5"] [escala]
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix, noise

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else 'C:/tmp/centralia'
QUE = args[1] if len(args) > 1 else '0'
ESC = float(args[2]) if len(args) > 2 else 0.5
BORRADOR = os.environ.get('CALIDAD', 'borrador') != 'final'
FPS = 12 if BORRADOR else 30
PLANO = os.environ.get('PLANO', 'gancho')

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)
def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = -0.2
for k, v in dict(taa_render_samples=64 if BORRADOR else 16, use_shadows=True, shadow_ray_count=1, shadow_step_count=8, use_volumetric_shadows=True,
                 volumetric_tile_size='4', volumetric_samples=32 if BORRADOR else 48, volumetric_start=1, volumetric_end=3000, volumetric_sample_distribution=0.9,
                 use_gtao=True, gtao_distance=3, use_raytracing=True, use_bloom=False).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass
random.seed(1962)

# ---------- luz: tarde de otoño, sol bajo del suroeste ----------
TARDE = PLANO in ('final', 'hoy')
ELEV = math.radians(9 if TARDE else 16); AZ = math.radians(235 if TARDE else 215)
SUNDIR = Vector((math.sin(AZ) * math.cos(ELEV), math.cos(AZ) * math.cos(ELEV), math.sin(ELEV)))
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
bg = N['Background']; sky = N.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_elevation = ELEV; sky.sun_rotation = math.atan2(SUNDIR.x, SUNDIR.y) * -1 + math.pi / 2; sky.altitude = 300; sky.air_density = 1.6
try: sky.sun_disc = False
except Exception: pass
L.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.06
bpy.ops.object.light_add(type='SUN'); sol = bpy.context.object
sol.rotation_euler = (-SUNDIR).to_track_quat('-Z', 'Y').to_euler(); sol.data.energy = 4.0; sol.data.color = (1.0, 0.78, 0.55) if TARDE else (1.0, 0.88, 0.72)
sol.data.angle = math.radians(0.8)
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 250)); bruma = bpy.context.object; bruma.scale = (3000, 3000, 250)
bruma.location.z = -99999   # la caja de bruma tapaba el humo (volúmenes superpuestos): sin bruma
mbr = bpy.data.materials.new('bruma'); mbr.use_nodes = True; mbr.node_tree.nodes.remove(mbr.node_tree.nodes['Principled BSDF'])
vsb = mbr.node_tree.nodes.new('ShaderNodeVolumeScatter'); vsb.inputs['Density'].default_value = 0.00025; vsb.inputs['Color'].default_value = (*hx('#d6cfc4'), 1)
vsb.inputs['Anisotropy'].default_value = 0.55; mbr.node_tree.links.new(vsb.outputs[0], mbr.node_tree.nodes['Material Output'].inputs['Volume']); bruma.data.materials.append(mbr)

# ---------- materiales ----------
def mat_base(nombre, color, rough=0.9):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough
    return m, m.node_tree, bs
def nodo_mm(Nn, Ll):
    def mm(op, a, b=None):
        n = Nn.new('ShaderNodeMath'); n.operation = op
        if isinstance(a, float): n.inputs[0].default_value = a
        else: Ll.new(a, n.inputs[0])
        if b is not None:
            if isinstance(b, float): n.inputs[1].default_value = b
            else: Ll.new(b, n.inputs[1])
        return n.outputs[0]
    return mm
def mat_pared(nombre, paleta, ventana='#151a20'):
    m, nt, bs = mat_base(nombre, paleta[0], 0.85); Nn, Ll = nt.nodes, nt.links; mm = nodo_mm(Nn, Ll)
    oi = Nn.new('ShaderNodeObjectInfo'); cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; els = cr.color_ramp.elements
    for k, c in enumerate(paleta):
        e = els[k] if k < 2 else els.new(0); e.position = k / len(paleta); e.color = (*hx(c), 1)
    Ll.new(oi.outputs['Random'], cr.inputs['Fac'])
    tc = Nn.new('ShaderNodeTexCoord'); sp = Nn.new('ShaderNodeSeparateXYZ'); Ll.new(tc.outputs['Object'], sp.inputs[0])
    u = mm('ADD', sp.outputs['X'], sp.outputs['Y'])
    fu = mm('FRACT', mm('DIVIDE', u, 3.0)); fv = mm('FRACT', mm('DIVIDE', sp.outputs['Z'], 3.0))
    win = mm('MULTIPLY', mm('MULTIPLY', mm('MULTIPLY', mm('GREATER_THAN', fu, 0.33), mm('LESS_THAN', fu, 0.67)),
                           mm('MULTIPLY', mm('GREATER_THAN', fv, 0.3), mm('LESS_THAN', fv, 0.8))), mm('GREATER_THAN', sp.outputs['Z'], 0.9))
    mx = Nn.new('ShaderNodeMix'); mx.data_type = 'RGBA'; Ll.new(win, mx.inputs['Factor']); Ll.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (*hx(ventana), 1)
    Ll.new(mx.outputs[2], bs.inputs['Base Color']); Ll.new(mm('ADD', 0.85, mm('MULTIPLY', win, -0.7)), bs.inputs['Roughness'])
    wvt = Nn.new('ShaderNodeTexWave'); wvt.bands_direction = 'Z'; wvt.inputs['Scale'].default_value = 1.0
    mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 5); Ll.new(tc.outputs['Object'], mp.inputs['Vector']); Ll.new(mp.outputs['Vector'], wvt.inputs['Vector'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; Ll.new(wvt.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m
def mat_ruido(nombre, c1, c2, escala=0.05, rough=0.95, bump=0.3, aleatorio=False):
    m, nt, bs = mat_base(nombre, c1, rough); Nn, Ll = nt.nodes, nt.links
    tc = Nn.new('ShaderNodeTexCoord'); nz_ = Nn.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = escala; nz_.inputs['Detail'].default_value = 8
    Ll.new(tc.outputs['Object'], nz_.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hx(c1), 1); cr.color_ramp.elements[1].color = (*hx(c2), 1)
    if aleatorio:   # color distinto por objeto (copas de árboles)
        oi = Nn.new('ShaderNodeObjectInfo'); mx = nodo_mm(Nn, Ll)('ADD', nodo_mm(Nn, Ll)('MULTIPLY', nz_.outputs['Fac'], 0.3), nodo_mm(Nn, Ll)('MULTIPLY', oi.outputs['Random'], 0.8))
        Ll.new(mx, cr.inputs['Fac'])
    else: Ll.new(nz_.outputs['Fac'], cr.inputs['Fac'])
    Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    if bump:
        bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; Ll.new(nz_.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m, cr
M_PARED = mat_pared('pared', ['#d8d2c2', '#b9ad92', '#8d8f86', '#a24b38', '#c8b98e', '#6f7d70', '#e6e1d6', '#9e9a90', '#7c5a44'])
M_TEJ = mat_ruido('tejado', '#26211f', '#3d3530', 0.8, 0.95, 0.2)[0]
M_TEJ2 = mat_ruido('tejado2', '#3a2a22', '#4d3a2e', 0.8, 0.95, 0.2)[0]
M_CHIM = mat_ruido('chimenea', '#5a2c22', '#7a4030', 2, 0.9, 0.1)[0]
M_TRONCO = mat_base('tronco', '#2e241d')[0]
M_COPA, CR_COPA = mat_ruido('copa', '#7a3a14', '#c98a2a', 0.6, 0.9, 0.3, aleatorio=True)
e3 = CR_COPA.color_ramp.elements.new(0.5); e3.color = (*hx('#a5541c'), 1); e4 = CR_COPA.color_ramp.elements.new(0.75); e4.color = (*hx('#4a4a28'), 1)

# calle: asfalto con grietas (Voronoi) que brillan naranja según CALOR
def mat_calle():
    m, nt, bs = mat_base('calle', '#3b3936', 0.9); Nn, Ll = nt.nodes, nt.links; mm = nodo_mm(Nn, Ll)
    tc = Nn.new('ShaderNodeTexCoord')
    vo = Nn.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 0.7; Ll.new(tc.outputs['Object'], vo.inputs['Vector'])
    n1 = Nn.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 0.08; n1.inputs['Detail'].default_value = 6; Ll.new(tc.outputs['Object'], n1.inputs['Vector'])
    n2 = Nn.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.5; Ll.new(tc.outputs['Object'], n2.inputs['Vector'])
    grieta = mm('LESS_THAN', mm('ADD', vo.outputs['Distance'], mm('MULTIPLY', n2.outputs['Fac'], 0.015)), 0.018)
    caliente = mm('MULTIPLY', grieta, mm('GREATER_THAN', n1.outputs['Fac'], 0.6))
    cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hx('#2f2d2a'), 1); cr.color_ramp.elements[1].color = (*hx('#55514b'), 1)
    Ll.new(n2.outputs['Fac'], cr.inputs['Fac'])
    mx = Nn.new('ShaderNodeMix'); mx.data_type = 'RGBA'; Ll.new(grieta, mx.inputs['Factor']); Ll.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (*hx('#0d0b0a'), 1)
    Ll.new(mx.outputs[2], bs.inputs['Base Color'])
    calor = Nn.new('ShaderNodeValue'); calor.name = 'CALOR'; calor.outputs[0].default_value = 0.0
    bs.inputs['Emission Color'].default_value = (*hx('#ff5a12'), 1)
    Ll.new(mm('MULTIPLY', mm('MULTIPLY', caliente, calor.outputs[0]), 5.0), bs.inputs['Emission Strength'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; bp.invert = True; Ll.new(grieta, bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m, calor
M_CALLE, CALOR = mat_calle()

def mat_tierra():
    m, nt, bs = mat_base('tierra', '#5b5a40', 0.97); Nn, Ll = nt.nodes, nt.links; mm = nodo_mm(Nn, Ll)
    tc = Nn.new('ShaderNodeTexCoord')
    n1 = Nn.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 0.006; n1.inputs['Detail'].default_value = 12; Ll.new(tc.outputs['Object'], n1.inputs['Vector'])
    n2 = Nn.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 0.12; n2.inputs['Detail'].default_value = 8; Ll.new(tc.outputs['Object'], n2.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.35; e[0].color = (*hx('#4f5230'), 1); e[1].position = 0.62; e[1].color = (*hx('#7b6f45'), 1)
    e3 = e.new(0.78); e3.color = (*hx('#6b4a2a'), 1)
    Ll.new(mm('MULTIPLY', mm('ADD', n1.outputs['Fac'], n2.outputs['Fac']), 0.5), cr.inputs['Fac'])
    # bosque de otoño en las lomas (más alto = más bosque)
    sp = Nn.new('ShaderNodeSeparateXYZ'); Ll.new(tc.outputs['Object'], sp.inputs[0])
    bos = Nn.new('ShaderNodeMapRange'); bos.inputs['From Min'].default_value = 18; bos.inputs['From Max'].default_value = 40; Ll.new(sp.outputs['Z'], bos.inputs['Value'])
    n3 = Nn.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 0.05; n3.inputs['Detail'].default_value = 10; Ll.new(tc.outputs['Object'], n3.inputs['Vector'])
    cb = Nn.new('ShaderNodeValToRGB'); b = cb.color_ramp.elements; b[0].position = 0.4; b[0].color = (*hx('#5c2c12'), 1); b[1].position = 0.65; b[1].color = (*hx('#9a6a24'), 1)
    bb = b.new(0.52); bb.color = (*hx('#3a3a22'), 1); Ll.new(n3.outputs['Fac'], cb.inputs['Fac'])
    mc = Nn.new('ShaderNodeMix'); mc.data_type = 'RGBA'; Ll.new(bos.outputs['Result'], mc.inputs['Factor']); Ll.new(cr.outputs['Color'], mc.inputs[6]); Ll.new(cb.outputs['Color'], mc.inputs[7])
    Ll.new(mc.outputs[2], bs.inputs['Base Color'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6; Ll.new(mm('ADD', n2.outputs['Fac'], mm('MULTIPLY', n3.outputs['Fac'], bos.outputs['Result'])), bp.inputs['Height'])
    Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

# ---------- terreno: valle E-O entre dos lomas ----------
def altura(x, y):
    n = noise.noise(Vector((x / 500, y / 500, 0.3))) * 6 + noise.noise(Vector((x / 120, y / 120, 1.7))) * 1.2
    lomas = 95 * sm(420, 1100, abs(y + 0.12 * x)) + 30 * sm(700, 1500, abs(x))
    return lomas + n * (0.4 + sm(300, 800, abs(y)))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=420, y_subdivisions=420, size=1); tierra = bpy.context.object
tierra.scale = (5200, 5200, 1); bpy.ops.object.transform_apply(scale=True)
for v in tierra.data.vertices: v.co.z = altura(v.co.x, v.co.y)
tierra.data.materials.append(mat_tierra()); bpy.ops.object.shade_smooth()

def obj(nombre, me, loc, rz=0.0, s=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; o.scale = s; return o

# ---------- calles en cuadrícula ----------
bm_c = bmesh.new()
def tira(pts, ancho):
    for k in range(len(pts) - 1):
        a, b = Vector(pts[k]), Vector(pts[k + 1]); d = (b - a).xy.normalized(); nr = Vector((-d.y, d.x)) * ancho / 2
        vs_ = [bm_c.verts.new((a.x + s_ * nr.x, a.y + s_ * nr.y, altura(a.x + s_ * nr.x, a.y + s_ * nr.y) + 0.12)) for s_ in (-1, 1)]
        ve_ = [bm_c.verts.new((b.x + s_ * nr.x, b.y + s_ * nr.y, altura(b.x + s_ * nr.x, b.y + s_ * nr.y) + 0.12)) for s_ in (-1, 1)]
        bm_c.faces.new((vs_[0], ve_[0], ve_[1], vs_[1]))
X0, X1 = -480, 480
CALLES_Y = [-225, -150, -75, 0, 75, 150, 225]
CALLES_X = list(range(-450, 451, 90))
for y in CALLES_Y: tira([(x, y, 0) for x in range(X0 - 400, X1 + 401, 8)], 11 if y == 0 else 8)
for x in CALLES_X: tira([(x, y, 0) for y in range(-260, 261, 8)], 8)
tira([(-30 + 0.0 * y, y, 0) for y in range(-1400, -259, 10)], 10); tira([(-30, y, 0) for y in range(260, 1400, 10)], 10)   # la carretera 61 que cruza
me_c = bpy.data.meshes.new('calles'); bm_c.to_mesh(me_c); me_c.materials.append(M_CALLE); obj('calles', me_c, (0, 0, 0))

# ---------- casas ----------
def malla_casa(nombre, w, d, h, pend=0.7, porche=True, tejado=M_TEJ):
    bm = bmesh.new(); r = w / 2 * pend
    P = [bm.verts.new(p) for p in [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0),
                                    (-w / 2, -d / 2, h), (w / 2, -d / 2, h), (w / 2, d / 2, h), (-w / 2, d / 2, h),
                                    (0, -d / 2 - 0.3, h + r), (0, d / 2 + 0.3, h + r)]]
    for f in [(P[0], P[1], P[5], P[8], P[4]), (P[2], P[3], P[7], P[9], P[6]), (P[1], P[2], P[6], P[5]), (P[3], P[0], P[4], P[7])]: bm.faces.new(f)
    for f in [(P[4], P[8], P[9], P[7]), (P[5], P[6], P[9], P[8])]: bm.faces.new(f).material_index = 1
    c = bmesh.ops.create_cube(bm, size=1.0)['verts']
    for v in c: v.co = Vector((v.co.x * 0.8 + w * 0.2, v.co.y * 0.8 + d * 0.15, v.co.z * 2.4 + h + r * 0.7))
    for f in {f for v in c for f in v.link_faces}: f.material_index = 2
    if porche:   # porche delantero con tejadillo (típico de las casas mineras)
        c2 = bmesh.ops.create_cube(bm, size=1.0)['verts']
        for v in c2: v.co = Vector((v.co.x * w * 0.95, v.co.y * 2.2 - d / 2 - 1.1, v.co.z * 0.25 + 3.0))
        for f in {f for v in c2 for f in v.link_faces}: f.material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(M_PARED); me.materials.append(tejado); me.materials.append(M_CHIM); return me
VAR = [malla_casa(f'casa{k}', w, d, h, p, k % 3 != 2, M_TEJ if k % 2 else M_TEJ2)
       for k, (w, d, h, p) in enumerate([(6.5, 10, 6.5, 0.8), (7, 11, 7.2, 0.7), (6, 9, 6.0, 0.9), (8, 12, 6.6, 0.6), (5.8, 12, 7.4, 0.85), (12, 10, 7, 0.5)])]
P_HOYO = Vector((33, 108, 0)); P_HOYO.z = altura(P_HOYO.x, P_HOYO.y)
CASAS = []
for y in CALLES_Y:
    for lado in (-1, 1):
        x = X0 + random.uniform(0, 6)
        while x < X1:
            if all(abs(x - cx) > 9 for cx in CALLES_X):
                p = Vector((x, y + lado * 15, 0)); p.z = altura(p.x, p.y)
                if (p.xy - P_HOYO.xy).length > 10 and abs(p.x + 30) > 9:
                    me = random.choice(VAR); o = obj('casa', me, p, (0 if lado < 0 else math.pi) + random.uniform(-0.03, 0.03))
                    if random.random() < 0.25: o.scale = (1.7, 1, 1)   # casas adosadas (rowhouses)
                    CASAS.append([o, p.copy(), random.random()])
            x += random.uniform(9.5, 12)
# las 5 casas que siguen en pie hoy
QUEDAN = sorted(CASAS, key=lambda c: (c[1].xy - Vector((60, -40))).length)[:1] + random.sample(CASAS, 4)
for c in QUEDAN: c[2] = -1
# la iglesia ucraniana en la loma del norte (cúpulas en forma de cebolla)
M_IGL = mat_base('iglesia', '#e8e3d8', 0.8)[0]; M_CUP = mat_base('cupula', '#2f5f52', 0.4)[0]
IG = Vector((-160, 520, 0)); IG.z = altura(IG.x, IG.y)
def cubo(nombre, c, s, mat):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2] + s[2] / 2))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(mat); return obj(nombre, me, c)
cubo('iglesia', IG, (12, 24, 11), M_IGL); cubo('torre', IG + Vector((0, -10, 0)), (7, 7, 17), M_IGL)
for dz, dy, r in ((17, -10, 3.2), (11, 3, 2.6), (11, 10, 2.2)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=IG + Vector((0, dy, dz + r * 0.9))); cp = bpy.context.object; cp.scale.z = 1.35; cp.data.materials.append(M_CUP)
    bpy.ops.mesh.primitive_cone_add(radius1=0.4, depth=3, location=IG + Vector((0, dy, dz + r * 2.4))); bpy.context.object.data.materials.append(M_CUP)

# ---------- árboles de otoño ----------
def malla_arbol(nombre, h, r):
    bm = bmesh.new()
    t = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=0.35, radius2=0.2, depth=h * 0.5)['verts']
    for v in t: v.co.z += h * 0.25
    c = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)['verts']
    for v in c:
        v.co = Vector((v.co.x * (1 + 0.15 * noise.noise(v.co * 2)), v.co.y, v.co.z * 1.2 + h * 0.62))
    for f in {f for v in c for f in v.link_faces}: f.material_index = 1
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(M_TRONCO); me.materials.append(M_COPA); return me
ARB = [malla_arbol(f'arbol{k}', h, r) for k, (h, r) in enumerate([(12, 4.0), (15, 5.0), (10, 3.4), (18, 5.5)])]
ARBOLES = []
for k in range(3200):
    x, y = random.uniform(-1600, 1600), random.uniform(-1400, 1400)
    en_pueblo = X0 - 20 < x < X1 + 20 and -250 < y < 250
    if en_pueblo and random.random() < 0.8: continue
    if abs(y + 0.12 * x) < 380 and not en_pueblo and random.random() < 0.6: continue
    z = altura(x, y)
    if any(abs(y - cy) < 7 for cy in CALLES_Y) or any(abs(x - cx) < 7 for cx in CALLES_X): continue
    s = random.uniform(0.8, 1.3); ARBOLES.append(obj('arbol', random.choice(ARB), (x, y, z - 0.3), random.uniform(0, 6), (s, s, s)))

# ---------- humo (volúmenes) ----------
def volumen(nombre, color, dens, escala=1.6):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (*hx(color), 1); pv.inputs['Anisotropy'].default_value = 0.35
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.name = 'MP'; nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nz_ = nt.nodes.new('ShaderNodeTexNoise'); nz_.noise_dimensions = '4D'; nz_.name = 'NZ'; nz_.inputs['Scale'].default_value = escala * 2
    nz_.inputs['Detail'].default_value = 10; nz_.inputs['Roughness'].default_value = 0.62; nt.links.new(mp.outputs['Vector'], nz_.inputs['Vector'])
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    rd = nt.nodes.new('ShaderNodeMapRange'); rd.inputs['From Min'].default_value = 0.3; rd.inputs['From Max'].default_value = 1.0
    rd.inputs['To Min'].default_value = 1; rd.inputs['To Max'].default_value = 0; nt.links.new(ln.outputs['Value'], rd.inputs['Value'])
    cr = nt.nodes.new('ShaderNodeMapRange'); cr.inputs['From Min'].default_value = 0.47; cr.inputs['From Max'].default_value = 0.68; nt.links.new(nz_.outputs['Fac'], cr.inputs['Value'])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs['Result'], mu.inputs[0]); nt.links.new(rd.outputs['Result'], mu.inputs[1])
    d = nt.nodes.new('ShaderNodeMath'); d.operation = 'MULTIPLY'; d.name = 'DENS'; d.inputs[1].default_value = dens; nt.links.new(mu.outputs[0], d.inputs[0])
    nt.links.new(d.outputs[0], pv.inputs['Density']); nt.links.new(pv.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    return m, d, nz_, mp
M_HUMO, D_HUMO, N_HUMO, MP_HUMO = volumen('humo', '#cfc8bf', float(os.environ.get('D0', 0.5)))
HUMO_D0 = 0.5
FUERA = Vector((0, 0, -99999))
# humo de bocanadas: esferas semitransparentes que suben, crecen y se desvanecen (transparencia por objeto: o.color[3])
M_PUFF = bpy.data.materials.new('bocanada'); M_PUFF.use_nodes = True; ntp = M_PUFF.node_tree; bpf = ntp.nodes['Principled BSDF']
bpf.inputs['Base Color'].default_value = (*hx('#d4cfc8'), 1); bpf.inputs['Roughness'].default_value = 1.0
oip = ntp.nodes.new('ShaderNodeObjectInfo'); tcp = ntp.nodes.new('ShaderNodeTexCoord'); nzp = ntp.nodes.new('ShaderNodeTexNoise'); nzp.inputs['Scale'].default_value = 2.5
nzp.inputs['Detail'].default_value = 6; ntp.links.new(tcp.outputs['Object'], nzp.inputs['Vector'])
mmp = nodo_mm(ntp.nodes, ntp.links)
fres = ntp.nodes.new('ShaderNodeLayerWeight'); fres.inputs['Blend'].default_value = 0.6     # bordes más finos (borde = facing alto)
alfa = mmp('MULTIPLY', mmp('MULTIPLY', oip.outputs['Alpha'], mmp('ADD', 0.35, nzp.outputs['Fac'])), mmp('SUBTRACT', 1.0, fres.outputs['Facing']))
ntp.links.new(alfa, bpf.inputs['Alpha'])
try: M_PUFF.surface_render_method = 'BLENDED'
except Exception: M_PUFF.blend_method = 'BLEND'
try: M_PUFF.use_transparent_shadow = True
except Exception: pass
bmp = bmesh.new(); bmesh.ops.create_icosphere(bmp, subdivisions=3, radius=1.0)
for v in bmp.verts: v.co *= 1 + 0.18 * noise.noise(v.co * 1.7)
ME_PUFF = bpy.data.meshes.new('bocanada'); bmp.to_mesh(ME_PUFF); ME_PUFF.materials.append(M_PUFF)
NPUF = 14
def columna(p, r, h):
    return [[obj('bocanada', ME_PUFF, FUERA), random.uniform(0, 1), random.uniform(0, 6)] for _ in range(NPUF)] + [r, h]
HUMOS = []   # [columna, posición, tipo]: 'calle' (grietas del asfalto) o 'jardin'
for k in range(26):
    if k < 12: p = Vector((random.uniform(-300, 300), random.choice(CALLES_Y) + random.uniform(-3, 3), 0))
    else: p = Vector((random.uniform(-350, 350), random.choice(CALLES_Y) + random.choice([-1, 1]) * random.uniform(24, 34), 0))
    p.z = altura(p.x, p.y); HUMOS.append([columna(p, random.uniform(4, 8), random.uniform(25, 50)), p, 'calle' if k < 12 else 'jardin'])
for dx, dy in ((-14, 1.5), (6, -2), (26, 2.5), (40, -1)):   # junto a la cámara del gancho, en la calle principal
    p = Vector((dx, dy, 0)); p.z = altura(p.x, p.y); HUMOS.append([columna(p, 1.8, 14), p, 'calle'])
for dx in (-40, -10, 25):   # en la calle del plano «humo»
    p = Vector((dx, 73, 0)); p.z = altura(p.x, p.y); HUMOS.append([columna(p, 1.6, 12), p, 'calle'])

# ---------- el socavón de 1981 en un jardín ----------
M_NEGRO = mat_base('hoyo', '#000000', 1.0)[0]
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1, depth=0.1, location=P_HOYO + Vector((0, 0, 0.04))); HOYO = bpy.context.object; HOYO.data.materials.append(M_NEGRO)
bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.12, major_segments=24, minor_segments=6, location=P_HOYO + Vector((0, 0, 0.05))); BORDE = bpy.context.object
BORDE.data.materials.append(mat_ruido('borde', '#3a2a1c', '#5a4430', 3, 1, 0.5)[0])
HOYO_COL = columna(P_HOYO, 0.9, 9)
M_HH, D_HH, N_HH, MP_HH = volumen('humo_hoyo', '#bdb6ad', float(os.environ.get('D0', 0.9)), 2.2)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=FUERA); HUMO_HOYO = bpy.context.object; HUMO_HOYO.data.materials.append(M_HH)
bpy.ops.object.light_add(type='POINT', location=P_HOYO + Vector((0, 0, -0.5))); LUZ_HOYO = bpy.context.object; LUZ_HOYO.data.color = (1, 0.45, 0.15); LUZ_HOYO.data.shadow_soft_size = 0.5
# una bici tirada en el césped (para la escala; el niño no se ve)
M_BICI = mat_base('bici', '#8a1f1a', 0.4)[0]
for dx in (-0.55, 0.55):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.33, minor_radius=0.025, location=P_HOYO + Vector((2.6 + dx, -1.4, 0.03))); bpy.context.object.data.materials.append(M_BICI)
bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=1.2, location=P_HOYO + Vector((2.6, -1.4, 0.05)), rotation=(0, math.pi / 2, 0)); bpy.context.object.data.materials.append(M_BICI)

# ---------- maqueta en corte (museo oscuro bajo el terreno) ----------
MQ = Vector((0, 0, -3000)); ANCHO, FONDO, ALTO = 300, 90, 150
def mat_corte():
    m, nt, bs = mat_base('corte', '#4a3a2c', 0.95); Nn, Ll = nt.nodes, nt.links; mm = nodo_mm(Nn, Ll)
    tc = Nn.new('ShaderNodeTexCoord'); sp = Nn.new('ShaderNodeSeparateXYZ'); Ll.new(tc.outputs['Object'], sp.inputs[0])
    nz_ = Nn.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = 0.08; nz_.inputs['Detail'].default_value = 8; Ll.new(tc.outputs['Object'], nz_.inputs['Vector'])
    z = mm('ADD', sp.outputs['Z'], mm('MULTIPLY', mm('SUBTRACT', nz_.outputs['Fac'], 0.5), 8.0))
    z = mm('ADD', z, mm('MULTIPLY', sp.outputs['X'], 0.08))   # las vetas buzan (bajan hacia la derecha)
    cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; e = cr.color_ramp.elements
    capas = [(0.0, '#2b2622'), (0.25, '#0b0a0a'), (0.33, '#5b554d'), (0.55, '#0b0a0a'), (0.61, '#6d665c'), (0.86, '#7a5a3a'), (0.95, '#4a3f2a')]
    for k, (pos, c) in enumerate(capas):
        el = e[k] if k < 2 else e.new(pos); el.position = pos; el.color = (*hx(c), 1)
    zn = mm('DIVIDE', mm('ADD', z, float(ALTO)), float(ALTO))   # 0 abajo, 1 arriba
    Ll.new(zn, cr.inputs['Fac']); Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    veta = mm('ADD', mm('MULTIPLY', mm('GREATER_THAN', zn, 0.25), mm('LESS_THAN', zn, 0.33)), mm('MULTIPLY', mm('GREATER_THAN', zn, 0.55), mm('LESS_THAN', zn, 0.61)))
    frente = Nn.new('ShaderNodeValue'); frente.name = 'FRENTE'; frente.outputs[0].default_value = -200
    n2 = Nn.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 0.3; Ll.new(tc.outputs['Object'], n2.inputs['Vector'])
    dentro = mm('LESS_THAN', mm('ADD', sp.outputs['X'], mm('MULTIPLY', n2.outputs['Fac'], 30.0)), frente.outputs[0])
    brasa = mm('MULTIPLY', mm('MULTIPLY', veta, dentro), mm('ADD', 0.3, n2.outputs['Fac']))
    bs.inputs['Emission Color'].default_value = (*hx('#ff3a08'), 1); Ll.new(mm('MULTIPLY', brasa, 6.0), bs.inputs['Emission Strength'])
    return m, frente
M_CORTE, FRENTE = mat_corte()
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
for v in bm.verts: v.co = Vector((v.co.x * ANCHO, v.co.y * FONDO, (v.co.z - 0.5) * ALTO))
me = bpy.data.meshes.new('maqueta'); bm.to_mesh(me); me.materials.append(M_CORTE); MAQ = obj('maqueta', me, MQ)
# superficie de la maqueta: hierba, calle y casas pequeñas; el vertedero a la izquierda
M_HIERBA = mat_ruido('hierba', '#4f5230', '#6b6440', 0.2, 0.95, 0.2)[0]
cubo('suelo_mq', MQ + Vector((0, 0, -0.5)), (ANCHO, FONDO, 1.2), M_HIERBA)
cubo('calle_mq', MQ + Vector((30, 0, 0.7)), (200, 8, 0.2), mat_base('calle_mq', '#3b3936')[0])
for k in range(26):
    x = -60 + k * 8.5 + random.uniform(-1, 1)
    for yy in (-14, 14):
        if random.random() < 0.85: obj('casa_mq', random.choice(VAR), MQ + Vector((x, yy, 0.6)), 0 if yy < 0 else math.pi, (0.55, 0.55, 0.55))
for k in range(14):
    obj('arbol_mq', random.choice(ARB), MQ + Vector((random.uniform(-140, 140), random.choice([-1, 1]) * random.uniform(24, 42), 0.6)), random.uniform(0, 6), (0.4, 0.4, 0.4))
M_BASURA = mat_ruido('basura', '#2a2420', '#5a4a3a', 1.5, 0.9, 0.6)[0]
for k in range(40):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(1.5, 4), location=MQ + Vector((random.uniform(-140, -95), random.uniform(-30, 30), 0.6)))
    bpy.context.object.data.materials.append(M_BASURA)
MF = bpy.data.materials.new('llama'); MF.use_nodes = True; bf = MF.node_tree.nodes['Principled BSDF']
bf.inputs['Base Color'].default_value = (*hx('#ff7a1a'), 1); bf.inputs['Emission Color'].default_value = (*hx('#ff8a2a'), 1); bf.inputs['Emission Strength'].default_value = 30
LLAMAS = []
for k in range(12):
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=2.2, depth=7, location=MQ + Vector((random.uniform(-135, -100), random.uniform(-22, 22), 3.5)))
    o = bpy.context.object; o.data.materials.append(MF); LLAMAS.append([o, o.location.copy(), random.uniform(0, 6)])
bpy.ops.object.light_add(type='POINT', location=MQ + Vector((-118, 0, 14))); LUZ_VERT = bpy.context.object; LUZ_VERT.data.color = (1, 0.5, 0.2); LUZ_VERT.data.shadow_soft_size = 6
bpy.ops.object.light_add(type='AREA', location=MQ + Vector((40, -220, 160))); amq = bpy.context.object; amq.data.size = 200; amq.data.energy = 2.2e6
amq.rotation_euler = (Vector((0, 0, 0)) - Vector((40, -220, 160))).to_track_quat('-Z', 'Y').to_euler(); amq.data.color = (0.85, 0.9, 1.0)
# sala oscura alrededor (tapa el cielo)
M_SALA = mat_base('sala', '#07080a', 1.0)[0]
bpy.ops.mesh.primitive_cube_add(location=MQ + Vector((0, 0, 100))); sala = bpy.context.object; sala.scale = (1400, 1400, 700); sala.data.materials.append(M_SALA)
FUEGO_MQ = MQ + Vector((-118, 0, 8))

# ---------- cámara ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 0.3; cam_d.clip_end = 20000
def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def mira(pos, objv):
    d = (Vector(objv) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ Matrix((xc, yc, zc)).transposed().to_4x4()
def suelo(x, y, h): return Vector((x, y, altura(x, y) + h))

# plano: duración, estado (casas visibles, humo, calor de las grietas) y cámara(k, tc) → (pos, objetivo, lente)
PLANOS = {
    'gancho':  dict(dur=7.5, casas=0.0, humo=1.0, calor=1.0, cam=lambda k, t: (suelo(-60 + 22 * k, -4, 1.6), suelo(30 + 22 * k, 4, 6 + 3 * k), 26)),
    'pueblo':  dict(dur=5.5, casas=1.0, humo=0.0, calor=0.0, cam=lambda k, t: (Vector((-700 + 350 * k, -650, 190 - 30 * k)), Vector((-100 + 150 * k, 60, 0)), 30)),
    'corte':   dict(dur=7.5, corte=(-150, -50), cam=lambda k, t: (MQ + Vector((-60 - 40 * k, -330 + 40 * k, 60)), MQ + Vector((-90 + 20 * k, 0, -30)), 30)),
    'arder':   dict(dur=4.5, corte=(-50, 170), cam=lambda k, t: (MQ + Vector((40 * k - 20, -380, 70 - 20 * k)), MQ + Vector((20, 0, -40)), 28)),
    'humo':    dict(dur=1.0, casas=1.0, humo=1.0, calor=0.35, cam=lambda k, t: (suelo(-75, 72, 2.2), suelo(60, 80, 7), 28)),
    'socavon': dict(dur=10.0, casas=1.0, humo=0.6, calor=0.3, hoyo=2.0, cam=lambda k, t: (P_HOYO + Vector((-9 + 2 * k, -8 + 1.5 * k, 2.2 + 1.2 * k)), P_HOYO + Vector((0, 0, 0.6 + 1.5 * k)), 30)),
    'derribo': dict(dur=5.5, casas=(1.0, 0.0), humo=0.7, calor=0.0, cam=lambda k, t: (Vector((520, -560, 210)), Vector((-20, 20, 0)), 30)),
    'hoy':     dict(dur=7.0, casas=0.0, humo=1.0, calor=0.12, cam=lambda k, t: (Vector((-500 + 200 * k, -520 + 80 * k, 120)), Vector((0, 40, 0)), 28)),
    'final':   dict(dur=1.0, casas=0.0, humo=1.0, calor=0.12, cam=lambda k, t: (Vector((-900, -1100, 260)), Vector((0, 80, 30)), 32)),
}
PL = PLANOS[PLANO]
sc.frame_start = 0; sc.frame_end = int(round(PL['dur'] * FPS)) - 1
CERCA_ = PLANO in ('gancho', 'socavon', 'humo')
for k_, v_ in dict(volumetric_start=0.5 if CERCA_ else 20, volumetric_end=220 if CERCA_ else 2200, volumetric_tile_size='2' if CERCA_ else '4',
                  volumetric_samples=64 if CERCA_ else 128, volumetric_sample_distribution=0.8 if CERCA_ else 0.5).items():
    try: setattr(sc.eevee, k_, v_)
    except Exception: pass
DMAX = float(os.environ.get('DMAX', 0)) or 30.0 if PLANO in ('gancho', 'socavon', 'humo') else 18.0   # humo más denso de cerca

VIENTO = Vector((0.35, 0.15, 0))
def anima_columna(col, p, tc, fuerza, vel=None):
    """cada bocanada nace en el suelo, sube (h en ~6 s), crece y se desvanece; el viento la inclina"""
    r, h = col[-2], col[-1]
    for o, ph, gir in col[:-2]:
        u = (tc / 6.0 + ph) % 1.0
        if fuerza <= 0: o.location = FUERA; continue
        o.location = p + Vector((0, 0, h * u)) + VIENTO * h * u * u + Vector((math.sin(gir + tc * 0.5), math.cos(gir * 1.3 + tc * 0.4), 0)) * r * 0.3 * u
        s_ = r * (0.45 + 1.1 * u); o.scale = (s_, s_, s_ * 0.85); o.rotation_euler = (gir, gir * 0.7, tc * 0.1 + gir)
        o.color = (1, 1, 1, fuerza * 0.42 * math.sin(math.pi * min(1, u * 1.15)) ** 0.8)
def actualiza(frame):
    tc = frame / FPS; k = sm(0, PL['dur'], tc)
    pos, objv, lente = PL['cam'](k, tc)
    pos = pos + Vector((ruido(tc, 1.1, 1), ruido(tc, 0.9, 2), ruido(tc, 0.7, 3))) * (0.06 if PLANO in ('gancho', 'socavon') else 1.2)
    mira(pos, objv); cam_d.lens = lente
    # casas: las de «orden» mayor que la fracción visible desaparecen (en el derribo, una a una)
    cas = PL.get('casas', 1.0)
    if isinstance(cas, tuple): cas = cas[0] + (cas[1] - cas[0]) * sm(0.6, PL['dur'] - 0.6, tc)
    for o, p, orden in CASAS:
        if orden < 0 or orden < cas: o.location = p
        elif isinstance(PL.get('casas'), tuple) and orden < cas + 0.06: o.location = p - Vector((0, 0, 9 * (orden - cas) / 0.06))   # se hunden al derribarlas
        else: o.location = FUERA
    CALOR.outputs[0].default_value = PL.get('calor', 0) * (0.75 + 0.25 * math.sin(tc * 3.1))
    # humo: sube (mapeo) y se agita (ruido 4D)
    hm = PL.get('humo', 0)
    D_HUMO.inputs[1].default_value = 0
    N_HUMO.inputs['W'].default_value = tc * 0.25; MP_HUMO.inputs['Location'].default_value = (0, 0, -tc * 0.22)
    for col, p, tipo in HUMOS: anima_columna(col, p, tc, hm)
    # el socavón
    if 'hoyo' in PL:
        a = sm(PL['hoyo'], PL['hoyo'] + 0.5, tc); r = 0.05 + 0.6 * a
        HOYO.scale = (r, r, 1); BORDE.scale = (r + 0.08, r + 0.08, 1 + 2 * a)
        sh = sm(PL['hoyo'] + 0.2, PL['hoyo'] + 3, tc); HUMO_HOYO.location = P_HOYO + Vector((0, 0, 0.5 + 4 * sh)); HUMO_HOYO.scale = (0.8 + 1.8 * sh, 0.8 + 1.8 * sh, 1 + 4 * sh)
        anima_columna(HOYO_COL, P_HOYO, tc, sh); D_HH.inputs[1].default_value = 0; N_HH.inputs['W'].default_value = tc * 0.4; MP_HH.inputs['Location'].default_value = (0, 0, -tc * 0.35)
        LUZ_HOYO.data.energy = 300 * a * (0.8 + 0.2 * math.sin(tc * 11))
        if os.environ.get('DBG'): print('HOYO', HUMO_HOYO.location[:], HUMO_HOYO.scale[:], D_HH.inputs[1].default_value)
    else:
        HOYO.location = BORDE.location = HUMO_HOYO.location = FUERA; LUZ_HOYO.data.energy = 0; anima_columna(HOYO_COL, P_HOYO, tc, 0)
    # maqueta: el frente de fuego avanza por las vetas
    if 'corte' in PL:
        a, b = PL['corte']; FRENTE.outputs[0].default_value = a + (b - a) * sm(0.3, PL['dur'], tc)
        for o, p, ph in LLAMAS:
            s = 0.8 + 0.3 * math.sin(tc * 7 + ph); o.location = p; o.scale = (s, s, s * (1 + 0.3 * math.sin(tc * 11 + ph)))
        LUZ_VERT.data.energy = 6e4 * (0.8 + 0.2 * math.sin(tc * 9))
def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)

print('OBJETOS', len(bpy.data.objects), 'CASAS', len(CASAS), 'ARBOLES', len(ARBOLES))

os.makedirs(SALIDA, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos':
    sc.render.filepath = os.path.join(SALIDA, ''); bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        f = int(round(s * FPS)); sc.frame_set(f); actualiza(f)
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
