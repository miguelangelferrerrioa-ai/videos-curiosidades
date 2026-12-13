# Prueba de 15 s «La explosión de Halifax» (6 dic 1917) en Blender, cámara documental (vista aérea desde fuera).
# 0–5 s: amanecer, el Mont-Blanc arde en el estrecho con una columna de humo; 5 s: destello; 5–9 s: onda de choque sobre el agua,
# las casas de Richmond caen a su paso; 9–15 s: el hongo sube a ~2 km y la cámara se aleja.
# Uso:  blender -b -P motor/blender_halifax.py -- <salida_dir> [fotogramas: "todos" | "1,5.3,10"] [escala 0.6667]
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else os.path.join(RAIZ, 'videos/_pruebas_halifax/blender')
QUE = args[1] if len(args) > 1 else 'todos'
ESC = float(args[2]) if len(args) > 2 else 0.6667
FPS = 30; TOTAL = 15.0; TB = 5.0   # momento de la explosión

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = int(TOTAL * FPS) - 1
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
for k, v in dict(taa_render_samples=24, use_shadows=True, use_volumetric_shadows=True, volumetric_tile_size='4', volumetric_samples=64,
                 volumetric_start=50, volumetric_end=9000, use_gtao=True, use_bloom=False).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass

def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

# cielo de amanecer en degradado (ventana del mundo) + bruma
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); cr = N.new('ShaderNodeValToRGB')
L.new(tc.outputs['Generated'], sep.inputs[0])  # en el mundo, Generated = dirección de la vista (Z de -1 a 1); L.new(sep.outputs['Z'], cr.inputs['Fac'])
cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (*hx('#d9a07a'), 1)
cr.color_ramp.elements[1].position = 0.22; cr.color_ramp.elements[1].color = (*hx('#3c4a63'), 1)
L.new(cr.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.0
CIELO = bg

def plano(nombre, color, rough=0.9, emis=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough
    if emis:
        bs.inputs['Emission Color'].default_value = (*hx(color), 1); bs.inputs['Emission Strength'].default_value = emis
    return m

# ---------- agua ----------
bpy.ops.mesh.primitive_plane_add(size=14000, location=(0, 0, 0)); agua = bpy.context.object
ma = bpy.data.materials.new('agua'); ma.use_nodes = True; nt = ma.node_tree; bs = nt.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value = (*hx('#1d2b36'), 1); bs.inputs['Roughness'].default_value = 0.12
nzw = nt.nodes.new('ShaderNodeTexNoise'); nzw.inputs['Scale'].default_value = 900; nzw.inputs['Detail'].default_value = 6
bp_ = nt.nodes.new('ShaderNodeBump'); bp_.inputs['Strength'].default_value = 0.15
nt.links.new(nzw.outputs['Fac'], bp_.inputs['Height']); nt.links.new(bp_.outputs['Normal'], bs.inputs['Normal'])
agua.data.materials.append(ma)

# ---------- tierra a los dos lados del estrecho (Halifax a la derecha, Dartmouth a la izquierda) ----------
random.seed(3)
def altura(x, y):
    d = abs(x) - 330 - 60 * math.sin(y / 700)
    if d < 0: return -5.0
    return min(70, d * 0.09) + 6 * math.sin(x / 210 + y / 330) + 4 * math.sin(y / 120)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=160, y_subdivisions=200, size=1, location=(0, 0, 0)); tierra = bpy.context.object
tierra.scale = (9000, 9000, 1); bpy.ops.object.transform_apply(scale=True)
for v in tierra.data.vertices: v.co.z = altura(v.co.x, v.co.y)
mt = bpy.data.materials.new('tierra'); mt.use_nodes = True; nt = mt.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = 0.95
nzt = nt.nodes.new('ShaderNodeTexNoise'); nzt.inputs['Scale'].default_value = 3; crt = nt.nodes.new('ShaderNodeValToRGB')
crt.color_ramp.elements[0].color = (*hx('#3e3a2e'), 1); crt.color_ramp.elements[1].color = (*hx('#6b6a55'), 1)
nt.links.new(nzt.outputs['Fac'], crt.inputs['Fac']); nt.links.new(crt.outputs['Color'], bs.inputs['Base Color'])
tierra.data.materials.append(mt); bpy.ops.object.shade_smooth()

# ---------- casas de madera (Richmond) y muelles ----------
def malla_casa():
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.z += 0.5
    top = [v for v in bm.verts if v.co.z > 0.9]
    r = bmesh.ops.extrude_face_region(bm, geom=[f for f in bm.faces if f.normal.z > 0.9])
    nv = [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]
    for v in nv:
        v.co.z += 0.55; v.co.x *= 0.05
    me = bpy.data.meshes.new('casa'); bm.to_mesh(me); return me
MC = malla_casa()
COLS = ['#8c4a3a', '#a39c88', '#6f7a6e', '#9a7d5a', '#5d5a57', '#b5ab95']
MATS = [plano(f'casa{k}', c, 0.85) for k, c in enumerate(COLS)]
CASAS = []
random.seed(8)
while len(CASAS) < 650:
    x = random.uniform(380, 2300); y = random.uniform(-2200, 2600)
    z = altura(x, y)
    if z < 2: continue
    o = bpy.data.objects.new('c', MC.copy() if len(CASAS) < 6 else CASAS[len(CASAS) % 6][0].data); sc.collection.objects.link(o)
    if len(CASAS) < 6: o.data.materials.append(MATS[len(CASAS)])
    s = random.uniform(7, 12); o.scale = (s * random.uniform(0.9, 1.5), s, s * random.uniform(0.8, 1.3))
    o.location = (x, y, z - 0.5); o.rotation_euler.z = random.choice([0, math.pi / 2]) + random.uniform(-0.08, 0.08)
    CASAS.append((o, Vector((x, y, z)), o.rotation_euler.z))
# Dartmouth, más disperso
for k in range(220):
    x = random.uniform(-2300, -380); y = random.uniform(-2200, 2600); z = altura(x, y)
    if z < 2: continue
    o = bpy.data.objects.new('d', CASAS[k % 6][0].data); sc.collection.objects.link(o)
    s = random.uniform(7, 11); o.scale = (s * 1.2, s, s); o.location = (x, y, z - 0.5); o.rotation_euler.z = random.uniform(0, 3)
    CASAS.append((o, Vector((x, y, z)), o.rotation_euler.z))
MM = plano('muelle', '#3a2e24', 0.9)
for k in range(7):
    bpy.ops.mesh.primitive_cube_add(location=(345, -900 + k * 380, 2)); m = bpy.context.object; m.scale = (60, 14, 3); m.data.materials.append(MM)

# ---------- el Mont-Blanc ardiendo ----------
MB = Vector((60, 120, 0))
casco = plano('casco', '#1b1b1d', 0.6); blanco = plano('super', '#c9c2b0', 0.7)
bpy.ops.mesh.primitive_cube_add(location=MB + Vector((0, 0, 5))); b = bpy.context.object; b.scale = (8, 50, 5); b.data.materials.append(casco)
bev = b.modifiers.new('b', 'BEVEL'); bev.width = 3; bev.segments = 3
bpy.ops.mesh.primitive_cube_add(location=MB + Vector((0, -8, 13))); b = bpy.context.object; b.scale = (6, 9, 4); b.data.materials.append(blanco)
bpy.ops.mesh.primitive_cylinder_add(radius=2.2, depth=12, location=MB + Vector((0, -10, 22))); bpy.context.object.data.materials.append(casco)
for yy in (30, -32):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=26, location=MB + Vector((0, yy, 20))); bpy.context.object.data.materials.append(casco)
BARCO = [o for o in bpy.data.objects if (o.location - MB).length < 60 and o.type == 'MESH' and o.name not in ('Plane', 'Grid')]
# fuego en la proa
MF = plano('fuego', '#ff7a1a', 1.0, 8)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=MB + Vector((0, 38, 12))); fuego = bpy.context.object; fuego.data.materials.append(MF)
bpy.ops.object.light_add(type='POINT', location=MB + Vector((0, 38, 25))); lfu = bpy.context.object; lfu.data.color = (1, 0.55, 0.2); lfu.data.shadow_soft_size = 10; lfu.data.specular_factor = 0.0

# ---------- volúmenes (humo, hongo, bóveda de condensación) ----------
def volumen(nombre, color, dens, emis_col='#ff8a33', escala_ruido=0.9):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (*hx(color), 1)
    pv.inputs['Emission Color'].default_value = (*hx(emis_col), 1)
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz_ = nt.nodes.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = escala_ruido * 3
    nz_.inputs['Detail'].default_value = 8; nz_.inputs['Roughness'].default_value = 0.6
    nt.links.new(tc.outputs['Object'], nz_.inputs['Vector'])
    # caída radial: densidad 0 en el borde de la esfera
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    rd = nt.nodes.new('ShaderNodeMapRange'); rd.inputs['From Min'].default_value = 0.55; rd.inputs['From Max'].default_value = 1.0
    rd.inputs['To Min'].default_value = 1; rd.inputs['To Max'].default_value = 0; nt.links.new(ln.outputs['Value'], rd.inputs['Value'])
    cr = nt.nodes.new('ShaderNodeMapRange'); cr.inputs['From Min'].default_value = 0.47; cr.inputs['From Max'].default_value = 0.62
    nt.links.new(nz_.outputs['Fac'], cr.inputs['Value'])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs['Result'], mu.inputs[0]); nt.links.new(rd.outputs['Result'], mu.inputs[1])
    mu2 = nt.nodes.new('ShaderNodeMath'); mu2.operation = 'MULTIPLY'; mu2.inputs[1].default_value = dens; nt.links.new(mu.outputs[0], mu2.inputs[0])
    nt.links.new(mu2.outputs[0], pv.inputs['Density'])
    nt.links.new(pv.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    em = nt.nodes.new('ShaderNodeMath'); em.operation = 'MULTIPLY'; em.inputs[1].default_value = 0.0   # emisión = densidad × factor (sigue la forma del humo)
    nt.links.new(mu2.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], pv.inputs['Emission Strength'])
    return m, em, mu2

def esfera_vol(nombre, mat):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=(0, 0, -9999)); o = bpy.context.object; o.name = nombre
    o.data.materials.append(mat); return o

M_HUMO, PV_HUMO, D_HUMO = volumen('humo', '#1e1b19', 0.06, '#ff7a1a', 2.0)
HUMOS = [esfera_vol(f'humo{k}', M_HUMO) for k in range(6)]
M_HON, PV_HON, D_HON = volumen('hongo', '#55504b', 0.02, '#ffb066', 1.8)
CAPA = esfera_vol('capa', M_HON); TALLO = esfera_vol('tallo', M_HON)
BOLAS = [esfera_vol(f'bola{k}', M_HON) for k in range(7)]
M_BOV, PV_BOV, D_BOV = volumen('boveda', '#f2f0ea', 0.02, '#ffffff', 0.5)
BOVEDA = esfera_vol('boveda', M_BOV)
# anillo de la onda sobre el agua
MO = plano('onda', '#e8e6df', 0.4, 0.0)
bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.05, major_segments=96, minor_segments=12, location=(MB.x, MB.y, 2)); ONDA = bpy.context.object
ONDA.data.materials.append(MO)
# el destello
MD = plano('destello', '#fff6e0', 1.0, 0.0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=MB + Vector((0, 20, 10))); DEST = bpy.context.object; DEST.data.materials.append(MD)
bpy.ops.object.light_add(type='POINT', location=MB + Vector((0, 20, 120))); lex = bpy.context.object; lex.data.color = (1, 0.8, 0.55); lex.data.shadow_soft_size = 80; lex.data.specular_factor = 0.0

# ---------- sol bajo de amanecer ----------
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(78), 0, math.radians(-120))); sol = bpy.context.object
sol.data.energy = 1.6; sol.data.color = (1, 0.82, 0.65); sol.data.angle = 0.05

# ---------- cámara documental: helicóptero lejano que se acerca y, tras el destello, se aleja ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 5; cam_d.clip_end = 30000

def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def mira(pos, obj, roll=0.0):
    d = (Vector(obj) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ Matrix((xc, yc, zc)).transposed().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')

def actualiza(frame):
    t = frame / FPS; e = t - TB
    sacude = max(0.0, 1 - max(0, e - 0.9) / 2.5) if e > 0.9 else 0.0   # la onda llega a la cámara ~0,9 s después
    # cámara
    ang = math.radians(-128 + 6 * t / TOTAL)
    dist = 1900 - 350 * sm(0, TB, t) + 1500 * sm(TB + 1, TOTAL, t)
    alt = 300 + 250 * sm(TB + 1, TOTAL, t)
    pos = MB + Vector((math.cos(ang) * dist, math.sin(ang) * dist, alt))
    obj = MB + Vector((0, 0, 60 + 900 * sm(TB + 0.5, TOTAL, t)))
    pos += Vector((ruido(t, 1.1, 1), ruido(t, 0.9, 2), ruido(t, 0.7, 3))) * 4 + Vector((ruido(t, 23, 4), 0, ruido(t, 19, 5))) * 14 * sacude
    mira(pos, obj, roll=ruido(t, 0.5, 6) * 0.01 + ruido(t, 17, 7) * 0.02 * sacude)
    cam_d.lens = 38 - 8 * sm(TB + 0.5, TOTAL, t)
    # fuego y columna de humo antes de la explosión
    pre = 1 - sm(TB, TB + 0.05, t)
    s = 4 + 1 * math.sin(t * 9) + 0.8 * math.sin(t * 23)
    fuego.scale = (s * pre + 1e-3,) * 3; lfu.data.energy = (2.5e5 + 6e4 * math.sin(t * 13)) * pre
    for k, h in enumerate(HUMOS):
        u = ((t * 0.12 + k / len(HUMOS)) % 1.0)
        r = 18 + 70 * u; h.location = MB + Vector((10 * u * k, 38 + 90 * u, 25 + 260 * u)); h.scale = (r, r, r * 1.3)
        if t >= TB: h.location.z = -9999
    PV_HUMO.inputs[1].default_value = 0.25 + 0.1 * math.sin(t * 7)
    # destello
    f = sm(TB, TB + 0.06, t) * (1 - sm(TB + 0.15, TB + 1.2, t))
    rr = 5 + 260 * sm(TB, TB + 0.8, t)
    DEST.scale = (rr, rr, rr * 0.8) if f > 0.001 else (1e-3,) * 3
    MD.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 400 * f
    MD.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*hx('#fff6e0'), 1)
    lex.data.energy = 3e9 * f + 1.5e6 * sm(TB, TB + 0.3, t) * (1 - 0.8 * sm(TB + 1, TOTAL, t))
    CIELO.inputs['Strength'].default_value = 1.0 + 3.0 * f
    # bóveda de condensación (nube de Wilson) que se hincha y se desvanece
    rb = 30 + 1500 * sm(TB, TB + 1.6, t) ** 0.6
    BOVEDA.location = MB + Vector((0, 0, 0)) if TB <= t < TB + 2.6 else Vector((0, 0, -9999)); BOVEDA.scale = (rb, rb, rb * 0.55)
    D_BOV.inputs[1].default_value = 0.0015 * sm(TB + 0.05, TB + 0.3, t) * (1 - sm(TB + 1.0, TB + 2.5, t))
    # onda sobre el agua: radio ~ 900 m/s al principio, más lenta después
    ro = 900 * e - 60 * e * e if e > 0 else 0
    ONDA.scale = (max(ro, 1), max(ro, 1), 30 * (1 - sm(TB, TB + 6, t)) + 1)
    ONDA.location.z = 2 if 0 < e < 6 else -9999
    MO.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*hx('#ffffff'), 1)
    MO.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3 * (1 - sm(TB, TB + 5, t))
    # casas que caen al paso de la onda
    for o, p, rz in CASAS:
        d = (p.xy - MB.xy).length
        k = sm(d / 900.0, d / 900.0 + 0.35, e) if e > 0 else 0
        k *= max(0.0, 1 - d / 2600)
        dirv = (p.xy - MB.xy).normalized()
        o.rotation_euler = (-dirv.y * 1.45 * k, dirv.x * 1.45 * k, rz)
    # el barco desaparece
    for o in BARCO: o.hide_render = t >= TB + 0.05
    # el hongo: tallo y capa que suben; brasas naranjas que se apagan a gris
    u = max(0.0, e)
    hc = 120 + 1700 * (1 - math.exp(-u / 4.0))
    rc = 120 + 480 * (1 - math.exp(-u / 3.0))
    vis = e > 0.1
    CAPA.location = MB + Vector((0, 0, hc)) if vis else Vector((0, 0, -9999)); CAPA.scale = (rc, rc, rc * 0.55)
    TALLO.location = MB + Vector((0, 0, hc * 0.5 + 10)) if vis else Vector((0, 0, -9999)); TALLO.scale = (rc * 0.3, rc * 0.3, hc * 0.5)
    for k, b in enumerate(BOLAS):
        a = k / len(BOLAS) * 2 * math.pi + u * 0.08
        b.location = MB + Vector((math.cos(a) * rc * 0.75, math.sin(a) * rc * 0.75, hc - rc * 0.1)) if vis else Vector((0, 0, -9999))
        rb_ = rc * 0.45; b.scale = (rb_, rb_, rb_ * 0.8)
    D_HON.inputs[1].default_value = 0.02 * sm(TB, TB + 0.4, t)
    PV_HON.inputs[1].default_value = (150 * math.exp(-u / 0.8) + 2.5 * math.exp(-u / 2.5)) if vis else 0

def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)

os.makedirs(SALIDA, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos' or QUE.startswith('desde'):
    if QUE.startswith('desde'): sc.frame_start = int(QUE.split(':')[1])
    sc.render.filepath = os.path.join(SALIDA, '')
    bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        sc.frame_set(int(round(s * FPS))); actualiza(int(round(s * FPS)))
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
