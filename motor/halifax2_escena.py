# Construcción de la escena de Halifax (la ejecuta motor/blender_halifax2.py y guarda el resultado en un .blend para no repetirla).
# Variables que espera: RAIZ, BORRADOR, FPS, TOTAL, TB, ESC, sm, hx. Todo lo que anima actualiza() se etiqueta en etiquetar() de blender_halifax2.py.
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, noise
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = int(TOTAL * FPS) - 1
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = -0.3
for k, v in dict(taa_render_samples=8 if BORRADOR else 16, use_shadows=True, shadow_ray_count=1, shadow_step_count=8, use_volumetric_shadows=True,
                 volumetric_tile_size='4', volumetric_samples=24 if BORRADOR else 40, volumetric_start=20, volumetric_end=12000, use_gtao=True,
                 gtao_distance=4, use_raytracing=True, use_bloom=False).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass

# ---------- sol de las 9 de la mañana de diciembre: sureste, ~13° de altura ----------
ELEV, AZ = math.radians(13), math.radians(140)    # azimut desde el norte, hacia el este
SUNDIR = Vector((math.sin(AZ) * math.cos(ELEV), math.cos(AZ) * math.cos(ELEV), math.sin(ELEV)))   # hacia el sol (x este, y norte)

w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
bg = N['Background']; sky = N.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_elevation = ELEV; sky.sun_rotation = math.atan2(SUNDIR.x, SUNDIR.y) * -1 + math.pi / 2; sky.altitude = 100; sky.air_density = 1.4
try: sky.sun_disc = False
except Exception: pass
L.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.05
CIELO = bg
# bruma en todo el mundo (perspectiva aérea)
vs = N.new('ShaderNodeVolumeScatter'); vs.inputs['Density'].default_value = 0.00022; vs.inputs['Color'].default_value = (*hx('#c9d3de'), 1)
vs.inputs['Anisotropy'].default_value = 0.55
N.remove(vs)
# (un volumen en el mundo es infinito y apaga el sol: la bruma va en una caja grande, más abajo)

bpy.ops.mesh.primitive_cube_add(location=(0, 0, 900)); bruma = bpy.context.object; bruma.scale = (9000, 11000, 900)
mbr = bpy.data.materials.new('bruma'); mbr.use_nodes = True; mbr.node_tree.nodes.remove(mbr.node_tree.nodes['Principled BSDF'])
vsb = mbr.node_tree.nodes.new('ShaderNodeVolumeScatter'); vsb.inputs['Density'].default_value = 0.00007; vsb.inputs['Color'].default_value = (*hx('#c9d3de'), 1)
vsb.inputs['Anisotropy'].default_value = 0.5; mbr.node_tree.links.new(vsb.outputs[0], mbr.node_tree.nodes['Material Output'].inputs['Volume']); bruma.data.materials.append(mbr)
bpy.ops.object.light_add(type='SUN'); sol = bpy.context.object
sol.rotation_euler = (-SUNDIR).to_track_quat('-Z', 'Y').to_euler(); sol.data.energy = 4.5; sol.data.color = (1.0, 0.86, 0.7); sol.data.angle = math.radians(0.6)
try: sol.data.shadow_cascade_max_distance = 6000
except Exception: pass

# ---------- materiales ----------
def mat_base(nombre, color, rough=0.9):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough
    return m, m.node_tree, bs

def mat_pared(nombre, paleta, ventana='#141820', tablas=True, piso=3.0, paso=3.2):
    """fachada con ventanas (rectángulos oscuros en cuadrícula), color aleatorio por casa y relieve de tablas de madera"""
    m, nt, bs = mat_base(nombre, paleta[0], 0.85); Nn, Ll = nt.nodes, nt.links
    oi = Nn.new('ShaderNodeObjectInfo'); cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
    els = cr.color_ramp.elements
    for k, c in enumerate(paleta):
        e = els[k] if k < 2 else els.new(0); e.position = k / len(paleta); e.color = (*hx(c), 1)
    Ll.new(oi.outputs['Random'], cr.inputs['Fac'])
    tc = Nn.new('ShaderNodeTexCoord'); sp = Nn.new('ShaderNodeSeparateXYZ'); Ll.new(tc.outputs['Object'], sp.inputs[0])
    def mm(op, a, b=None, v=None):
        n = Nn.new('ShaderNodeMath'); n.operation = op
        if isinstance(a, float): n.inputs[0].default_value = a
        else: Ll.new(a, n.inputs[0])
        if b is not None:
            if isinstance(b, float): n.inputs[1].default_value = b
            else: Ll.new(b, n.inputs[1])
        return n.outputs[0]
    u = mm('ADD', sp.outputs['X'], sp.outputs['Y'])
    fu = mm('FRACT', mm('DIVIDE', u, paso)); fv = mm('FRACT', mm('DIVIDE', sp.outputs['Z'], piso))
    wu = mm('MULTIPLY', mm('GREATER_THAN', fu, 0.32), mm('LESS_THAN', fu, 0.68))
    wv = mm('MULTIPLY', mm('GREATER_THAN', fv, 0.3), mm('LESS_THAN', fv, 0.78))
    win = mm('MULTIPLY', mm('MULTIPLY', wu, wv), mm('GREATER_THAN', sp.outputs['Z'], 0.9))
    mx = Nn.new('ShaderNodeMix'); mx.data_type = 'RGBA'; Ll.new(win, mx.inputs['Factor'])
    Ll.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (*hx(ventana), 1)
    Ll.new(mx.outputs[2], bs.inputs['Base Color'])
    rg = mm('ADD', 0.85, mm('MULTIPLY', win, -0.75)); Ll.new(rg, bs.inputs['Roughness'])
    if tablas:
        wvt = Nn.new('ShaderNodeTexWave'); wvt.bands_direction = 'Z'; wvt.inputs['Scale'].default_value = 1.0
        mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 4.5); Ll.new(tc.outputs['Object'], mp.inputs['Vector'])
        Ll.new(mp.outputs['Vector'], wvt.inputs['Vector'])
        bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.4; Ll.new(wvt.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

def mat_ruido(nombre, c1, c2, escala=0.05, rough=0.95, bump=0.3):
    m, nt, bs = mat_base(nombre, c1, rough); Nn, Ll = nt.nodes, nt.links
    tc = Nn.new('ShaderNodeTexCoord'); nz_ = Nn.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = escala; nz_.inputs['Detail'].default_value = 10
    Ll.new(tc.outputs['Object'], nz_.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hx(c1), 1); cr.color_ramp.elements[1].color = (*hx(c2), 1)
    Ll.new(nz_.outputs['Fac'], cr.inputs['Fac']); Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    if bump:
        bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; Ll.new(nz_.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

M_PARED = mat_pared('pared', ['#c9bfa8', '#8e7f68', '#6d7469', '#7a3b2e', '#a8874f', '#4f5d52', '#5b4a3c', '#9a9488', '#b7b2a6', '#6b3a30'])
M_LADRILLO = mat_pared('ladrillo', ['#7a3a2a', '#86442f', '#6e3426'], tablas=False, piso=4.2, paso=4.0)
M_TEJADO = mat_ruido('tejado', '#1f1e1e', '#363230', 0.8, 0.95, 0.2)
M_TEJ2 = mat_ruido('tejado2', '#2e211b', '#45362a', 0.8, 0.95, 0.2)
M_CHIM = mat_ruido('chimenea', '#5a2c22', '#7a4030', 2, 0.9, 0.1)
M_CALLE = mat_ruido('calle', '#6f6658', '#8c8270', 0.3, 0.95, 0.1)
M_VIA = mat_ruido('via', '#2e2a26', '#4a433a', 0.5, 0.95, 0.2)
M_MADERA = mat_ruido('muelle', '#3d3127', '#5a4a3a', 0.6, 0.9, 0.2)
M_VAGON = mat_ruido('vagon', '#5c2a1e', '#73392a', 1.0, 0.8, 0.0)
M_PINO = mat_ruido('pino', '#1d2b1e', '#2c3d27', 0.4, 0.95, 0.3)
M_TRONCO = mat_base('tronco', '#3a2c22')[0]

# tierra: hierba seca de invierno, tierra y escarcha
def mat_tierra():
    m, nt, bs = mat_base('tierra', '#5b5a40', 0.97); Nn, Ll = nt.nodes, nt.links
    tc = Nn.new('ShaderNodeTexCoord')
    n1 = Nn.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 0.004; n1.inputs['Detail'].default_value = 12; Ll.new(tc.outputs['Object'], n1.inputs['Vector'])
    n2 = Nn.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 0.05; n2.inputs['Detail'].default_value = 8; Ll.new(tc.outputs['Object'], n2.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.35; e[0].color = (*hx('#4c4a33'), 1); e[1].position = 0.6; e[1].color = (*hx('#7d7454'), 1)
    e3 = e.new(0.75); e3.color = (*hx('#8f8a7a'), 1); e4 = e.new(0.82); e4.color = (*hx('#c8c8c2'), 1)   # escarcha a ratos
    mx = Nn.new('ShaderNodeMath'); mx.operation = 'ADD'; Ll.new(n1.outputs['Fac'], mx.inputs[0]); Ll.new(n2.outputs['Fac'], mx.inputs[1])
    mv = Nn.new('ShaderNodeMath'); mv.operation = 'MULTIPLY'; mv.inputs[1].default_value = 0.5; Ll.new(mx.outputs[0], mv.inputs[0])
    Ll.new(mv.outputs[0], cr.inputs['Fac']); Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; Ll.new(n2.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    # roca gris en la orilla (pendiente fuerte)
    geo = Nn.new('ShaderNodeNewGeometry'); sp = Nn.new('ShaderNodeSeparateXYZ'); Ll.new(geo.outputs['Normal'], sp.inputs[0])
    rr = Nn.new('ShaderNodeMapRange'); rr.inputs['From Min'].default_value = 0.93; rr.inputs['From Max'].default_value = 0.8; Ll.new(sp.outputs['Z'], rr.inputs['Value'])
    mc = Nn.new('ShaderNodeMix'); mc.data_type = 'RGBA'; Ll.new(rr.outputs['Result'], mc.inputs['Factor']); Ll.new(cr.outputs['Color'], mc.inputs[6])
    mc.inputs[7].default_value = (*hx('#55524c'), 1); Ll.new(mc.outputs[2], bs.inputs['Base Color'])
    return m

# agua del puerto: verde oscuro, reflejos y oleaje animado
def mat_agua():
    m, nt, bs = mat_base('agua', '#0a1d22', 0.14); Nn, Ll = nt.nodes, nt.links
    bs.inputs['IOR'].default_value = 1.333
    tc = Nn.new('ShaderNodeTexCoord'); mp = Nn.new('ShaderNodeMapping'); Ll.new(tc.outputs['Object'], mp.inputs['Vector'])
    n1 = Nn.new('ShaderNodeTexNoise'); n1.noise_dimensions = '4D'; n1.inputs['Scale'].default_value = 0.05; n1.inputs['Detail'].default_value = 12
    n1.inputs['Roughness'].default_value = 0.6; Ll.new(mp.outputs['Vector'], n1.inputs['Vector'])
    wv = Nn.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 0.015; wv.inputs['Distortion'].default_value = 6; wv.inputs['Detail'].default_value = 6
    Ll.new(mp.outputs['Vector'], wv.inputs['Vector'])
    ad = Nn.new('ShaderNodeMath'); ad.operation = 'ADD'; Ll.new(n1.outputs['Fac'], ad.inputs[0]); Ll.new(wv.outputs['Fac'], ad.inputs[1])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; Ll.new(ad.outputs[0], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    n1.name = 'AGUA_N'; mp.name = 'AGUA_MP'
    return m, n1, mp
M_AGUA, AGUA_N, AGUA_MP = mat_agua()

# ---------- geografía (x = este, y = norte; metros). Halifax al oeste del estrecho, Dartmouth al este ----------
def orilla_o(y): return -260 + 45 * math.sin(y / 650) + 20 * math.sin(y / 230)
def orilla_e(y): return 300 + 60 * math.sin(y / 800 + 1) + 25 * math.sin(y / 260)
FN = Vector((-950, 350))   # Fort Needham
def altura(x, y):
    n = noise.noise(Vector((x / 700, y / 700, 0.3))) * 6 + noise.noise(Vector((x / 160, y / 160, 1.7))) * 1.5
    if x < orilla_o(y):
        d = orilla_o(y) - x
        h = min(4.5, d * 0.25) + max(0, d - 18) * 0.045 + 34 * math.exp(-((x - FN.x) ** 2 + (y - FN.y) ** 2) / 330 ** 2)
        return h + n * min(1, d / 80)
    if x > orilla_e(y):
        d = x - orilla_e(y)
        return min(3.5, d * 0.2) + max(0, d - 18) * 0.035 + n * min(1, d / 80) + 8 * math.sin(y / 900)
    return -12.0

bpy.ops.mesh.primitive_grid_add(x_subdivisions=520, y_subdivisions=640, size=1, location=(0, 0, 0)); tierra = bpy.context.object
tierra.scale = (12000, 15000, 1); bpy.ops.object.transform_apply(scale=True)
for v in tierra.data.vertices: v.co.z = altura(v.co.x, v.co.y)
tierra.data.materials.append(mat_tierra()); bpy.ops.object.shade_smooth()

bpy.ops.mesh.primitive_plane_add(size=30000, location=(0, 0, 0)); agua = bpy.context.object; agua.data.materials.append(M_AGUA)

# ---------- utilidades de malla ----------
def malla_casa(nombre, w, d, h, pend=0.6, chim=True, tejado=M_TEJADO, pared=M_PARED):
    """casa de madera de dos aguas: w de fachada (eje X), d de fondo (eje Y), h hasta el alero"""
    bm = bmesh.new(); r = w / 2 * pend
    P = [bm.verts.new(p) for p in [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0),
                                    (-w / 2, -d / 2, h), (w / 2, -d / 2, h), (w / 2, d / 2, h), (-w / 2, d / 2, h),
                                    (0, -d / 2 - 0.4, h + r), (0, d / 2 + 0.4, h + r)]]
    paredes = [bm.faces.new((P[0], P[1], P[5], P[8], P[4])), bm.faces.new((P[2], P[3], P[7], P[9], P[6])),
               bm.faces.new((P[1], P[2], P[6], P[5])), bm.faces.new((P[3], P[0], P[4], P[7]))]
    tej = [bm.faces.new((P[4], P[8], P[9], P[7])), bm.faces.new((P[5], P[6], P[9], P[8]))]
    for f in tej: f.material_index = 1
    if chim:
        c = bmesh.ops.create_cube(bm, size=1.0)['verts']
        for v in c: v.co = Vector((v.co.x * 0.9 + w * 0.22, v.co.y * 0.9 + d * 0.2, v.co.z * 2.6 + h + r * 0.75))
        for f in {f for v in c for f in v.link_faces}: f.material_index = 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(pared); me.materials.append(tejado); me.materials.append(M_CHIM)
    return me

VARIANTES = [malla_casa(f'casa{k}', w, d, h, p, tejado=random.choice([M_TEJADO, M_TEJ2]))
             for k, (w, d, h, p) in enumerate([(7, 10, 6.2, 0.7), (8, 11, 7.0, 0.6), (6.5, 9, 5.6, 0.8), (9, 12, 6.5, 0.55),
                                                 (7.5, 14, 6.8, 0.65), (12, 10, 6.4, 0.5), (6, 9, 9.0, 0.7), (8, 9, 4.0, 0.9)])]

def obj(nombre, me, loc, rz=0.0, s=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; o.scale = s; return o

def caja(nombre, c, s, mat, rz=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2] + s[2] / 2))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(mat)
    return obj(nombre, me, c, rz)

# ---------- calles en cuadrícula y casas (Richmond, en la ladera; y algo de Dartmouth) ----------
random.seed(1917)
CASAS = []
bm_c = bmesh.new()
def tira(pts, ancho):
    prev = None
    for k in range(len(pts) - 1):
        a, b = Vector(pts[k]), Vector(pts[k + 1]); dirv = (b - a).xy.normalized(); nrm = Vector((-dirv.y, dirv.x)) * ancho / 2
        vs_ = [bm_c.verts.new((a.x + s_ * nrm.x, a.y + s_ * nrm.y, altura(a.x + s_ * nrm.x, a.y + s_ * nrm.y) + 0.35)) for s_ in (-1, 1)]
        ve_ = [bm_c.verts.new((b.x + s_ * nrm.x, b.y + s_ * nrm.y, altura(b.x + s_ * nrm.x, b.y + s_ * nrm.y) + 0.35)) for s_ in (-1, 1)]
        bm_c.faces.new((vs_[0], ve_[0], ve_[1], vs_[1]))

Y0, Y1 = -2300, 2600
PARALELAS = [60 + 95 * k for k in range(14)]          # distancia a la orilla de cada calle paralela (Barrington, Gottingen…)
CRUCES = list(range(Y0, Y1, 125))
for off in PARALELAS:
    tira([(orilla_o(y) - off, y, 0) for y in range(Y0, Y1, 25)], 9)
for y in CRUCES:
    tira([(orilla_o(y) - off, y, 0) for off in range(60, PARALELAS[-1] + 1, 20)], 8)
def ocupado_fn(x, y): return (x - FN.x) ** 2 + (y - FN.y) ** 2 < 170 ** 2   # el parque de Fort Needham (cumbre sin casas)
for off in PARALELAS[:-1]:
    for lado in (-1, 1):
        y = Y0 + random.uniform(0, 10)
        while y < Y1:
            ancho = random.uniform(8, 14); y += ancho
            if min(abs(y - c) for c in CRUCES) < 12: continue
            x = orilla_o(y) - off + lado * random.uniform(12, 15)
            if ocupado_fn(x, y) or random.random() < 0.06: continue
            me = random.choice(VARIANTES); z = altura(x, y)
            if z < 1.5: continue
            o = obj('casa', me, (x, y, z - 0.3), rz=(math.pi / 2 if lado > 0 else -math.pi / 2) + random.uniform(-0.04, 0.04))
            CASAS.append((o, Vector((x, y, z)), o.rotation_euler.z))
            if random.random() < 0.35:   # casa de atrás en el mismo solar
                x2 = x + lado * random.uniform(16, 22)
                if not ocupado_fn(x2, y):
                    o2 = obj('casa', random.choice(VARIANTES), (x2, y, altura(x2, y) - 0.3), rz=o.rotation_euler.z)
                    CASAS.append((o2, Vector((x2, y, altura(x2, y))), o2.rotation_euler.z))
# Dartmouth: calles más sueltas
for k in range(6):
    off = 70 + 110 * k
    tira([(orilla_e(y) + off, y, 0) for y in range(Y0, Y1, 30)], 8)
    y = Y0
    while y < Y1:
        y += random.uniform(14, 40)
        for lado in (-1, 1):
            if random.random() < 0.45: continue
            x = orilla_e(y) + off + lado * 14
            if altura(x, y) < 1.5: continue
            o = obj('casa_d', random.choice(VARIANTES), (x, y, altura(x, y) - 0.3), rz=math.pi / 2 * lado + random.uniform(-0.1, 0.1))
            CASAS.append((o, Vector((x, y, altura(x, y))), o.rotation_euler.z))
me_c = bpy.data.meshes.new('calles'); bm_c.to_mesh(me_c); me_c.materials.append(M_CALLE); obj('calles', me_c, (0, 0, 0))

# ---------- frente marítimo de Richmond: vía del tren, vagones, muelles con almacenes, refinería, iglesia ----------
bm_c = bmesh.new(); tira([(orilla_o(y) - 28, y, 0) for y in range(Y0, Y1, 20)], 16)
me_v = bpy.data.meshes.new('via'); bm_c.to_mesh(me_v); me_v.materials.append(M_VIA); obj('via', me_v, (0, 0, 0))
bmv = bmesh.new(); bmesh.ops.create_cube(bmv, size=1.0)
for v in bmv.verts: v.co = Vector((v.co.x * 3.0, v.co.y * 12.0, v.co.z * 3.6 + 2.2))
ME_VAGON = bpy.data.meshes.new('vagon'); bmv.to_mesh(ME_VAGON); ME_VAGON.materials.append(M_VAGON)
VAGONES = []
for carril in (-24, -32):
    y = Y0 + random.uniform(0, 40)
    while y < Y1:
        tren = random.randint(4, 14)
        for _ in range(tren):
            x = orilla_o(y) + carril
            VAGONES.append((obj('vagon', ME_VAGON, (x, y, altura(x, y) + 0.4), rz=math.atan2(orilla_o(y + 1) - orilla_o(y), 1) * -1), Vector((x, y, 0))))
            y += 13
        y += random.uniform(60, 220)
MUELLES = []
for k, y in enumerate(range(-1500, 1700, 230)):
    x0 = orilla_o(y)
    MUELLES.append(caja(f'muelle{k}', (x0 + 55, y, 0), (130, 26, 2.6), M_MADERA))
    MUELLES.append(caja(f'almacen{k}', (x0 + 48, y, 2.6), (100, 19, 9), M_PARED))
    caja(f'tejalm{k}', (x0 + 48, y, 11.6), (102, 20, 1.2), M_TEJADO)
MUELLE6 = Vector((orilla_o(0) + 55, 0, 0))
# refinería de azúcar Acadia (el edificio más alto del barrio) y su chimenea
REF = Vector((orilla_o(260) - 55, 260, altura(orilla_o(260) - 55, 260)))
refi = [caja('refineria', REF, (34, 58, 42), M_LADRILLO), caja('refineria2', REF + Vector((-30, -10, 0)), (26, 30, 24), M_LADRILLO),
        caja('ref_tejado', REF + Vector((0, 0, 42)), (36, 60, 1.5), M_TEJADO)]
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=2.6, depth=62, location=REF + Vector((-22, 22, 31))); ch = bpy.context.object; ch.data.materials.append(M_CHIM); refi.append(ch)
# iglesia de madera con campanario
IG = Vector((orilla_o(-150) - 330, -150, altura(orilla_o(-150) - 330, -150)))
igl = [obj('iglesia', malla_casa('iglesia', 14, 30, 11, 0.9, chim=False, tejado=M_TEJADO), IG, rz=math.pi / 2), caja('torre', IG + Vector((0, -17, 0)), (6, 6, 24), M_PARED)]
bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=4.6, depth=14, location=IG + Vector((0, -17, 31))); igl.append(bpy.context.object); igl[-1].data.materials.append(M_TEJADO)

# ---------- árboles (pinos) en Dartmouth, en las afueras y en Fort Needham ----------
bmp = bmesh.new()
bmesh.ops.create_cone(bmp, cap_ends=True, segments=7, radius1=3.2, radius2=0.0, depth=11, matrix=Matrix.Translation((0, 0, 8.5)))
bmesh.ops.create_cone(bmp, cap_ends=True, segments=7, radius1=3.8, radius2=0.8, depth=7, matrix=Matrix.Translation((0, 0, 5.0)))
ME_PINO = bpy.data.meshes.new('pino'); bmp.to_mesh(ME_PINO); ME_PINO.materials.append(M_PINO)
ARBOLES = []
n = 0
while n < 2600:
    x = random.uniform(-3200, 3200); y = random.uniform(-3800, 4200)
    zz = altura(x, y)
    if zz < 1.5: continue
    dentro = orilla_o(y) - PARALELAS[-1] - 40 < x < orilla_o(y) - 40 and Y0 < y < Y1
    if dentro and not ocupado_fn(x, y) and random.random() < 0.97: continue
    if orilla_e(y) + 40 < x < orilla_e(y) + 700 and Y0 < y < Y1 and random.random() < 0.6: continue
    s = random.uniform(0.7, 1.5)
    for j in range(random.randint(1, 5)):
        xj, yj = x + random.uniform(-14, 14), y + random.uniform(-14, 14)
        ARBOLES.append((obj('pino', ME_PINO, (xj, yj, altura(xj, yj) - 0.5), rz=random.uniform(0, 6), s=(s, s, s * random.uniform(0.85, 1.2))), Vector((xj, yj, 0)))); n += 1

# ---------- barcos ----------
def barco(nombre, largo, manga, color_casco, color_sup, carga=False):
    partes = []
    bm = bmesh.new(); seg = 12
    for k in range(seg + 1):   # casco con proa afilada y popa redondeada, borda que sube hacia la proa
        u = k / seg; y = (u - 0.5) * largo
        a = manga / 2 * (math.sin(math.pi * min(1, u * 1.25)) ** 0.5 if u > 0.15 else 0.75 + 0.25 * u / 0.15) * (1 if u < 0.85 else max(0.05, (1 - u) / 0.15))
        zt = 7 + 2.5 * max(0, u - 0.7) / 0.3
        for x, z in ((-a, zt), (-a * 0.85, -3), (a * 0.85, -3), (a, zt)): bm.verts.new((x, y, z))
    bm.verts.ensure_lookup_table(); V = bm.verts
    for k in range(seg):
        for j in range(3): bm.faces.new((V[k * 4 + j], V[k * 4 + j + 1], V[k * 4 + 4 + j + 1], V[k * 4 + 4 + j]))
        bm.faces.new((V[k * 4 + 3], V[k * 4], V[k * 4 + 4], V[k * 4 + 7]))   # cubierta
    bm.faces.new([V[0], V[1], V[2], V[3]][::-1]); bm.faces.new([V[seg * 4 + j] for j in range(4)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(mat_ruido(nombre + 'c', color_casco, color_casco, 1, 0.6, 0.05))
    partes.append(obj(nombre, me, (0, 0, 0)))
    ms, mc = mat_ruido(nombre + 's', color_sup, color_sup, 1, 0.7, 0), mat_ruido(nombre + 'n', '#151515', '#222222', 1, 0.6, 0)
    partes.append(caja(nombre + 'p', (0, -largo * 0.08, 7), (manga * 0.6, largo * 0.16, 6), ms))
    partes.append(caja(nombre + 'p2', (0, -largo * 0.08, 13), (manga * 0.45, largo * 0.08, 3), ms))
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=manga * 0.13, depth=12, location=(0, -largo * 0.12, 20)); partes.append(bpy.context.object); partes[-1].data.materials.append(mc)
    for yy in (largo * 0.3, -largo * 0.33):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.35, depth=26, location=(0, yy, 19)); partes.append(bpy.context.object); partes[-1].data.materials.append(mc)
        partes.append(caja(nombre + 'b', (0, yy, 15), (manga * 0.5, 0.4, 0.4), mc))
    if carga:   # bidones de benzol en cubierta
        md = mat_ruido('bidon', '#4a4f55', '#626a70', 2, 0.5, 0)
        for k in range(60):
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.35, depth=0.9, location=(random.uniform(-manga * 0.35, manga * 0.35), random.choice([random.uniform(largo * 0.12, largo * 0.38), random.uniform(-largo * 0.42, -largo * 0.25)]), 7.45))
            partes.append(bpy.context.object); partes[-1].data.materials.append(md)
    raiz = bpy.data.objects.new(nombre + '_raiz', None); sc.collection.objects.link(raiz)
    for p in partes: p.parent = raiz
    return raiz, partes
MB_POS = MUELLE6 + Vector((60, 25, 0))
MB, MB_PARTES = barco('montblanc', 98, 13.5, '#161617', '#b8b09c', carga=True); MB.location = MB_POS; MB.rotation_euler.z = math.radians(-35)
IMO, IMO_P = barco('imo', 130, 15, '#55585b', '#c9c3b2'); IMO.location = Vector((orilla_e(500) - 110, 500, 0)); IMO.rotation_euler.z = math.radians(160)
OTROS = []
for k, y in enumerate((-1040, -580, 880, 1340)):
    b, p = barco(f'barco{k}', random.uniform(80, 120), 13, random.choice(['#1d1d1f', '#3c3f44', '#4a2b23']), '#bdb6a3')
    b.location = Vector((orilla_o(y) + 55 + 30 * (k % 2 * 2 - 1), y + 26, 0)); b.rotation_euler.z = math.pi / 2 * random.choice([1, -1]) + random.uniform(-0.05, 0.05); OTROS.append(b)
CERCA = Vector((MB_POS.x, MB_POS.y, 0))
SIMPLE = {me.name: malla_casa(me.name + '_s', 8, 10, 6, 0.6, chim=False) for me in VARIANTES}
for o, p, rz in CASAS:
    if (p.xy - CERCA.xy).length > 1800: o.data = SIMPLE[o.data.name]

# ---------- fuego, humo y explosión (volúmenes cuya emisión sigue a la densidad) ----------
def volumen(nombre, color, dens, emis_col='#ff8a33', escala_ruido=1.8, aniso=0.3):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (*hx(color), 1); pv.inputs['Anisotropy'].default_value = aniso
    pv.inputs['Emission Color'].default_value = (*hx(emis_col), 1)
    tc = nt.nodes.new('ShaderNodeTexCoord'); mpn = nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'], mpn.inputs['Vector'])
    nz_ = nt.nodes.new('ShaderNodeTexNoise'); nz_.noise_dimensions = '4D'; nz_.inputs['Scale'].default_value = escala_ruido * 3
    nz_.inputs['Detail'].default_value = 10; nz_.inputs['Roughness'].default_value = 0.62; nt.links.new(mpn.outputs['Vector'], nz_.inputs['Vector'])
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    rd = nt.nodes.new('ShaderNodeMapRange'); rd.inputs['From Min'].default_value = 0.45; rd.inputs['From Max'].default_value = 1.0
    rd.inputs['To Min'].default_value = 1; rd.inputs['To Max'].default_value = 0; nt.links.new(ln.outputs['Value'], rd.inputs['Value'])
    cr = nt.nodes.new('ShaderNodeMapRange'); cr.inputs['From Min'].default_value = 0.46; cr.inputs['From Max'].default_value = 0.64
    nt.links.new(nz_.outputs['Fac'], cr.inputs['Value'])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs['Result'], mu.inputs[0]); nt.links.new(rd.outputs['Result'], mu.inputs[1])
    mu2 = nt.nodes.new('ShaderNodeMath'); mu2.operation = 'MULTIPLY'; mu2.inputs[1].default_value = dens; nt.links.new(mu.outputs[0], mu2.inputs[0])
    nt.links.new(mu2.outputs[0], pv.inputs['Density'])
    em = nt.nodes.new('ShaderNodeMath'); em.operation = 'MULTIPLY'; em.inputs[1].default_value = 0.0
    em.name = 'EM'; mu2.name = 'DENS'; nz_.name = 'NZ'
    nt.links.new(mu2.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], pv.inputs['Emission Strength'])
    nt.links.new(pv.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    return m, em, mu2, nz_
def esfera_vol(nombre, mat, sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1, location=(0, 0, -99999)); o = bpy.context.object; o.name = nombre
    o.data.materials.append(mat); return o
FUERA = Vector((0, 0, -99999))

M_HUMO, E_HUMO, D_HUMO, N_HUMO = volumen('humo', '#0e0c0b', 0.9, '#ff6a10', 0.12, 0.2)
HUMOS = [esfera_vol(f'humo{k}', M_HUMO) for k in range(14)]
MF = bpy.data.materials.new('fuego'); MF.use_nodes = True; bsf = MF.node_tree.nodes['Principled BSDF']
bsf.inputs['Base Color'].default_value = (*hx('#ff7a1a'), 1); bsf.inputs['Emission Color'].default_value = (*hx('#ff8a2a'), 1); bsf.inputs['Emission Strength'].default_value = 25
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0, 0, 0)); fuego = bpy.context.object; fuego.data.materials.append(MF); fuego.parent = MB; fuego.location = (0, 30, 9)
bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); lfu = bpy.context.object; lfu.parent = MB; lfu.location = (0, 30, 16)
lfu.data.color = (1, 0.5, 0.18); lfu.data.shadow_soft_size = 6; lfu.data.specular_factor = 0.2

M_BOLA, E_BOLA, D_BOLA, N_BOLA = volumen('bola', '#3a3029', 0.05, '#ffb35c', 1.6, 0.3)
BOLA = esfera_vol('bola_fuego', M_BOLA, 4)
M_HON, E_HON, D_HON, N_HON = volumen('hongo', '#6a625b', 0.04, '#ff9a4a', 1.9, 0.35)
CAPA = esfera_vol('capa', M_HON, 4); TALLO = esfera_vol('tallo', M_HON, 4)
BOLAS = [esfera_vol(f'lobulo{k}', M_HON) for k in range(9)]
M_BOV, E_BOV, D_BOV, N_BOV = volumen('boveda', '#f2f0ea', 0.002, '#ffffff', 0.6, 0.6)
BOVEDA = esfera_vol('boveda', M_BOV, 4)
M_SUR, E_SUR, D_SUR, N_SUR = volumen('oleada', '#6d655a', 0.02, '#ff9a4a', 2.5, 0.3)
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.3, major_segments=96, minor_segments=16, location=FUERA); SURGE = bpy.context.object; SURGE.data.materials.append(M_SUR)
M_ESP, E_ESP, D_ESP, N_ESP = volumen('espuma', '#e8eef0', 0.03, '#ffffff', 3.0, 0.5)
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.25, major_segments=96, minor_segments=16, location=FUERA); OLA = bpy.context.object; OLA.data.materials.append(M_ESP)
# anillo de la onda de choque sobre el agua (oscurece y riza la superficie)
MO = bpy.data.materials.new('onda'); MO.use_nodes = True; bso = MO.node_tree.nodes['Principled BSDF']
bso.inputs['Base Color'].default_value = (*hx('#dfe6e8'), 1); bso.inputs['Roughness'].default_value = 0.35
bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.04, major_segments=128, minor_segments=12, location=FUERA); ONDA = bpy.context.object; ONDA.data.materials.append(MO)
# destello y su luz
MD = bpy.data.materials.new('destello'); MD.use_nodes = True; bsd = MD.node_tree.nodes['Principled BSDF']
bsd.inputs['Emission Color'].default_value = (*hx('#fff4dc'), 1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=FUERA); DEST = bpy.context.object; DEST.data.materials.append(MD)
bpy.ops.object.light_add(type='POINT', location=CERCA + Vector((0, 0, 150))); lex = bpy.context.object; lex.data.color = (1, 0.8, 0.55)
lex.data.shadow_soft_size = 60; lex.data.specular_factor = 0.0
# escombros incandescentes
bmx = bmesh.new(); bmesh.ops.create_icosphere(bmx, subdivisions=1, radius=1.0)
ME_ESC = bpy.data.meshes.new('escombro'); bmx.to_mesh(ME_ESC)
M_ESC = bpy.data.materials.new('escombro'); M_ESC.use_nodes = True; bse = M_ESC.node_tree.nodes['Principled BSDF']
bse.inputs['Base Color'].default_value = (*hx('#1a1410'), 1); bse.inputs['Emission Color'].default_value = (*hx('#ff8a30'), 1); ME_ESC.materials.append(M_ESC)
ESC_ = []
for k in range(260):
    th = random.uniform(0, 2 * math.pi); ph = random.uniform(0.2, 1.35); v = random.uniform(80, 330)
    vel = Vector((math.cos(th) * math.cos(ph), math.sin(th) * math.cos(ph), math.sin(ph))) * v
    s = random.uniform(0.8, 2.6); o = obj('esc', ME_ESC, FUERA, s=(s, s * 0.6, s * 0.8)); ESC_.append((o, vel, random.uniform(0, 6)))
# incendios en la ciudad tras la onda
FUEGOS = []
cand = [c for c in CASAS if (c[1].xy - CERCA.xy).length < 1100 and c[1].x < 0]
random.shuffle(cand)
for o_, p, _ in cand[:90]:
    f_ = obj('incendio', fuego.data, FUERA, s=(4, 4, 6)); FUEGOS.append((f_, p, random.uniform(0, 10)))
LUCES_F = []
for o_, p, _ in cand[:8]:
    bpy.ops.object.light_add(type='POINT', location=FUERA); l = bpy.context.object; l.data.color = (1, 0.5, 0.2); l.data.shadow_soft_size = 8
    l.data.specular_factor = 0.0; LUCES_F.append((l, p))
M_HC, E_HC, D_HC, N_HC = volumen('humo_ciudad', '#1d1a18', 0.08, '#ff6a10', 2.0, 0.2)
HUMO_C = [esfera_vol(f'hc{k}', M_HC) for k in range(10)]

# ---------- cámara documental: dron sobre el puerto, al sureste, mirando a Richmond y Fort Needham ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 2; cam_d.clip_end = 40000
