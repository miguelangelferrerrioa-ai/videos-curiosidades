# Base común de las escenas «Blender cine, cámara documental» (vídeos 35+): ajustes de render, cielo, materiales,
# primitivas, árboles sencillos, agua animada, cámara con temblor de mano y bucle de render por plano.
# Uso en una escena:  import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from blender_base import *
#   PLANO=<nombre> blender -b -P motor/blender_<escena>.py -- <salida_dir> [todos | "0,2.5"] [escala]
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix, noise

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else 'C:/tmp/escena'
QUE = args[1] if len(args) > 1 else '0'
ESC = float(args[2]) if len(args) > 2 else 0.5
BORRADOR = os.environ.get('CALIDAD', 'borrador') != 'final'
FPS = 12 if BORRADOR else 30
PLANO = os.environ.get('PLANO', 'gancho')
V = lambda *a: Vector(a)
FUERA = Vector((0, 0, -9999))

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)
def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(round(100 * ESC)); sc.render.fps = FPS
_eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in _eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = -0.1
for k, v in dict(taa_render_samples=8 if BORRADOR else 16, use_shadows=True, shadow_ray_count=1, shadow_step_count=8,
                 use_gtao=True, gtao_distance=2, use_raytracing=True, use_bloom=False).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass

SOL = None
def cielo(modo='dia', elev=30, az=160, fuerza=None, sol=4.2, color_sol=(1.0, 0.93, 0.82), fondo='#141c2a', densidad=1.3):
    """modo: dia (cielo físico) | plano (color liso, nublado o noche)."""
    global SOL
    E = math.radians(elev); A = math.radians(az)
    d = Vector((math.sin(A) * math.cos(E), math.cos(A) * math.cos(E), math.sin(E)))
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links; bg = N['Background']
    if modo == 'dia':
        s = N.new('ShaderNodeTexSky'); s.sky_type = 'MULTIPLE_SCATTERING'; s.sun_elevation = E
        s.sun_rotation = math.atan2(d.x, d.y) * -1 + math.pi / 2; s.altitude = 200; s.air_density = densidad
        try: s.sun_disc = False
        except Exception: pass
        L.new(s.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.07 if fuerza is None else fuerza
    else:
        bg.inputs['Color'].default_value = (*hx(fondo), 1); bg.inputs['Strength'].default_value = 1.0 if fuerza is None else fuerza
    bpy.ops.object.light_add(type='SUN'); SOL = bpy.context.object
    SOL.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); SOL.data.angle = math.radians(1.5 if modo == 'dia' else 8)
    SOL.data.energy = sol; SOL.data.color = color_sol
    return SOL

def niebla(densidad=0.004, color='#9aa4ad', ancho=1500):
    """Volumen de niebla suave en una caja grande (da profundidad a los planos generales)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 60)); o = bpy.context.object; o.scale = (ancho, ancho, 120); o.name = 'niebla'
    m = bpy.data.materials.new('niebla'); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    vol = nt.nodes.new('ShaderNodeVolumePrincipled'); vol.inputs['Density'].default_value = densidad; vol.inputs['Color'].default_value = (*hx(color), 1)
    nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume']); o.data.materials.append(m); return o

# ---------- materiales ----------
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
def mat_base(nombre, color, rough=0.9, metal=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*hx(color), 1); bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal
    return m, m.node_tree, bs
def mat(nombre, color, rough=0.9, metal=0.0): return mat_base(nombre, color, rough, metal)[0]
def mat_luz(nombre, color, fuerza=4.0):
    m, nt, bs = mat_base(nombre, color, 0.5); bs.inputs['Emission Color'].default_value = (*hx(color), 1); bs.inputs['Emission Strength'].default_value = fuerza
    return m
def mat_ruido(nombre, c1, c2, escala=0.5, rough=0.95, bump=0.3, aleatorio=False, estirar=None, c3=None, metal=0.0):
    m, nt, bs = mat_base(nombre, c1, rough, metal); Nn, Ll = nt.nodes, nt.links; mm = nodo_mm(Nn, Ll)
    tc = Nn.new('ShaderNodeTexCoord'); src = tc.outputs['Object']
    if estirar:
        mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = estirar; Ll.new(src, mp.inputs['Vector']); src = mp.outputs['Vector']
    nz_ = Nn.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = escala; nz_.inputs['Detail'].default_value = 10; Ll.new(src, nz_.inputs['Vector'])
    cr = Nn.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (*hx(c1), 1); e[1].color = (*hx(c2), 1)
    if c3: e3 = e.new(0.5); e3.color = (*hx(c3), 1)
    if aleatorio:
        oi = Nn.new('ShaderNodeObjectInfo'); Ll.new(mm('ADD', mm('MULTIPLY', nz_.outputs['Fac'], 0.6), mm('MULTIPLY', oi.outputs['Random'], 0.5)), cr.inputs['Fac'])
    else: Ll.new(nz_.outputs['Fac'], cr.inputs['Fac'])
    Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    if bump:
        bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; Ll.new(nz_.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m
ANIMADOS = []   # nodos de ruido 4D cuyo W avanza con el tiempo (agua, melaza)
def mat_liquido(nombre, color, rough=0.08, escala=0.25, bump=0.35, vel=0.3, c2=None, metal=0.0, transm=0.0):
    """Superficie líquida brillante con ondas que se mueven (ruido 4D animado)."""
    m, nt, bs = mat_base(nombre, color, rough, metal); Nn, Ll = nt.nodes, nt.links
    try: bs.inputs['Transmission Weight'].default_value = transm
    except Exception: pass
    tc = Nn.new('ShaderNodeTexCoord'); nz_ = Nn.new('ShaderNodeTexNoise'); nz_.noise_dimensions = '4D'
    nz_.inputs['Scale'].default_value = escala; nz_.inputs['Detail'].default_value = 6; Ll.new(tc.outputs['Object'], nz_.inputs['Vector'])
    bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; Ll.new(nz_.outputs['Fac'], bp.inputs['Height']); Ll.new(bp.outputs['Normal'], bs.inputs['Normal'])
    if c2:
        cr = Nn.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (*hx(color), 1); e[1].color = (*hx(c2), 1)
        Ll.new(nz_.outputs['Fac'], cr.inputs['Fac']); Ll.new(cr.outputs['Color'], bs.inputs['Base Color'])
    ANIMADOS.append((nz_, vel)); return m
def alpha(m, a):
    m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = a
    try: m.surface_render_method = 'BLENDED'
    except Exception: m.blend_method = 'BLEND'
    return m

# ---------- primitivas ----------
def obj(nombre, me, loc=(0, 0, 0), rz=0.0, s=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; o.scale = s; return o
def vacio(nombre, loc=(0, 0, 0), rz=0.0):
    o = bpy.data.objects.new(nombre, None); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; return o
def caja(nombre, c, s, m, rz=0.0, padre=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2] + s[2] / 2))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(m); o = obj(nombre, me, c, rz)
    if padre: o.parent = padre
    return o
def cilindro(nombre, c, r, h, m, v=16, padre=None, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=(c[0], c[1], c[2] + h / 2))
    else: bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2, depth=h, location=(c[0], c[1], c[2] + h / 2))
    o = bpy.context.object; o.name = nombre; o.data.materials.append(m)
    if padre: o.parent = padre
    return o
def esfera(nombre, c, r, m, sub=3, s=(1, 1, 1), suave=True):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=c); o = bpy.context.object; o.name = nombre; o.scale = s; o.data.materials.append(m)
    if suave: o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    return o
def suave(o):
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
def tejado_dos_aguas(nombre, c, ancho, fondo, alto, m, rz=0.0, vuelo=0.4, padre=None):
    bm = bmesh.new(); hw, hd = ancho / 2 + vuelo, fondo / 2 + vuelo
    P = [bm.verts.new(p) for p in [(-hw, -hd, 0), (hw, -hd, 0), (hw, hd, 0), (-hw, hd, 0), (-hw, 0, alto), (hw, 0, alto)]]
    for f in [(P[0], P[1], P[5], P[4]), (P[2], P[3], P[4], P[5]), (P[1], P[2], P[5]), (P[3], P[0], P[4])]: bm.faces.new(f)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(m); o = obj(nombre, me, c, rz)
    if padre: o.parent = padre
    return o
def terreno(nombre, tam, subdiv, altura_fn, m, loc=(0, 0, 0)):
    """Malla de rejilla con altura z = altura_fn(x, y) (coordenadas del mundo)."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=subdiv, y_subdivisions=subdiv, size=tam, location=loc); o = bpy.context.object; o.name = nombre
    for v in o.data.vertices:
        x, y = v.co.x + loc[0], v.co.y + loc[1]; v.co.z = altura_fn(x, y)
    o.data.materials.append(m); suave(o); return o
def ventanas(padre, ancho, alto, cara_y, filas, cols, m_marco, m_vidrio, m_luz=None, p_luz=0.0, z0=1.0, paso_z=3.0, w=1.0, h=1.4, rnd=None, eje='y', x0=0.0):
    """Rejilla de ventanas en una fachada (plano y = cara_y, o x = cara_y si eje='x')."""
    rnd = rnd or random
    for f in range(filas):
        for c in range(cols):
            u = (c + 0.5) / cols * ancho - ancho / 2 + x0; z = z0 + f * paso_z
            vid = m_luz if (m_luz and rnd.random() < p_luz) else m_vidrio
            if eje == 'y': caja('vent', (u, cara_y, z), (w, 0.08, h), vid, padre=padre)
            else: caja('vent', (cara_y, u, z), (0.08, w, h), vid, padre=padre)

def arbol_simple(nombre, c, alto, m_tronco, m_copa, rnd=None, forma='redondo'):
    """Árbol barato: tronco cónico + 3–5 grumos de copa (redondo) o un huso (chopo)."""
    rnd = rnd or random; raiz = vacio(nombre, c)
    cilindro('tronco', (0, 0, 0), alto * 0.035, alto * 0.55, m_tronco, 8, raiz, r2=alto * 0.02)
    if forma == 'chopo':
        o = esfera('copa', (0, 0, alto * 0.6), alto * 0.16, m_copa, 2, (1, 1, 2.6)); o.parent = raiz
    else:
        for k in range(rnd.randint(3, 5)):
            r = alto * rnd.uniform(0.18, 0.26)
            o = esfera('copa', (rnd.uniform(-1, 1) * alto * 0.12, rnd.uniform(-1, 1) * alto * 0.12, alto * rnd.uniform(0.55, 0.8)), r, m_copa, 2, (1, 1, 0.8)); o.parent = raiz
            for v in o.data.vertices: v.co *= 1 + 0.25 * noise.noise(v.co * 2.1 + Vector((k, 0, 0)))
    return raiz

# ---------- cámara ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 0.1; cam_d.clip_end = 5000
def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def mira(pos, objv, giro=0.0):
    d = (Vector(objv) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    M = Matrix((xc, yc, zc)).transposed().to_4x4()
    if giro: M = M @ Matrix.Rotation(giro, 4, 'Z')
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ M

def renderizar(PLANOS, actualiza, mano=0.05):
    """PLANOS[nombre] = dict(dur=s, cam=lambda k, t: (pos, objetivo, lente[, giro])). actualiza(t, k, PL) mueve la escena."""
    PL = PLANOS[PLANO]
    sc.frame_start = 0; sc.frame_end = max(0, int(round(PL['dur'] * FPS)) - 1)
    def paso(frame):
        tc = frame / FPS; k = sm(0, PL['dur'], tc)
        r = PL['cam'](k, tc); pos, objv, lente = r[0], r[1], r[2]; giro = r[3] if len(r) > 3 else 0.0
        m = PL.get('mano', mano)
        pos = Vector(pos) + V(ruido(tc, 1.1, 1), ruido(tc, 0.9, 2), ruido(tc, 0.7, 3)) * m
        mira(pos, objv, giro); cam_d.lens = lente
        for nz_, vel in ANIMADOS: nz_.inputs['W'].default_value = tc * vel
        actualiza(tc, k, PL)
    bpy.app.handlers.frame_change_pre.append(lambda scene, *a: paso(scene.frame_current))
    print('OBJETOS', len(bpy.data.objects), 'PLANO', PLANO)
    os.makedirs(SALIDA, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
    if QUE == 'todos':
        sc.render.filepath = os.path.join(SALIDA, ''); bpy.ops.render.render(animation=True)
    else:
        for s in [float(x) for x in QUE.split(',')]:
            f = int(round(s * FPS)); sc.frame_set(f); paso(f)
            sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
