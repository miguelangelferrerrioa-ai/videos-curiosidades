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
FPS = 24   # base del canal desde el 2026-12-14 (antes 30). Los planos con movimiento se renderizan con frame_step 2 (12 reales)
           # y motor/montar_planos.py los interpola a 24; los estáticos, un fotograma (ver clasificar()). Borrador = escala 0,5.
PLANO = os.environ.get('PLANO', 'gancho')
V = lambda *a: Vector(a)
FUERA = Vector((0, 0, -9999))

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)
def hx(h):
    h = h.lstrip('#'); h = ''.join(ch * 2 for ch in h) if len(h) == 3 else h; c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = {'h': (1920, 1080), 'h2k': (2560, 1440), 'v2k': (1440, 2560)}.get(os.environ.get('FORMATO'), (1080, 1920));  # FORMATO=h|h2k|v2k (con escala 1)  # FORMATO=h: portada/vídeo largo 16:9
sc.render.resolution_percentage = int(round(100 * ESC)); sc.render.fps = FPS
_eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in _eng else 'BLENDER_EEVEE'
if os.environ.get('LOOK', 'agx') == 'agx':
    sc.view_settings.view_transform = 'AgX'
    for lk in ('AgX - Punchy', 'Punchy', 'AgX - High Contrast', 'None'):
        try: sc.view_settings.look = lk; break
        except Exception: pass
    sc.view_settings.exposure = 0.3
else:
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -0.1
    try: sc.view_settings.look = 'Medium High Contrast'
    except Exception: sc.view_settings.look = 'None'
# Calidad «cine» barata en EEVEE: más muestras, trazado de rayos en pantalla con iluminación indirecta rápida (fast GI),
# oclusión ambiental, sombras suaves y volumen con algo más de detalle. Sube el tiempo poco (≈ +30–40 %).
for k, v in dict(taa_render_samples=16 if BORRADOR else 32, use_shadows=True, shadow_ray_count=2, shadow_step_count=10,
                 shadow_resolution_scale=1.0, use_gtao=True, gtao_distance=1.5, gtao_quality=0.5, use_raytracing=True,
                 ray_tracing_method='SCREEN', fast_gi_method='GLOBAL_ILLUMINATION', fast_gi_resolution='2', fast_gi_step_count=8,
                 fast_gi_distance=12.0, use_fast_gi=True, use_bloom=False, volumetric_tile_size='8', volumetric_samples=48,
                 volumetric_light_clamp=0.0, use_volumetric_shadows=True, clamp_surface_indirect=10.0).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass
try:
    o = sc.eevee.ray_tracing_options; o.resolution_scale = '2'; o.use_denoise = True; o.screen_trace_quality = 0.4; o.trace_max_roughness = 0.6
except Exception: pass
# RAPIDO=1: preajuste que se ve casi igual y tarda menos (menos muestras de suavizado, GI y volumen a menos resolución,
# 1 rayo de sombra, datos persistentes entre fotogramas para no reconstruir la escena). Se comprueba con comparar_render.py.
if os.environ.get('RAPIDO', '0') == '1':
    for k, v in dict(taa_render_samples=8, shadow_ray_count=1, shadow_step_count=6, fast_gi_resolution='4', fast_gi_step_count=4,
                     volumetric_tile_size='16', volumetric_samples=24).items():
        try: setattr(sc.eevee, k, v)
        except Exception as e: print('AJUSTE', k, e)
    try: sc.eevee.ray_tracing_options.resolution_scale = '4'
    except Exception: pass
sc.render.use_persistent_data = os.environ.get('PERSISTENTE', '1') == '1'   # siempre (PERSISTENTE=0 solo para medir): no recarga la escena en cada fotograma
sc.render.film_transparent = False
try: sc.render.filter_size = 1.2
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
    SOL.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); SOL.data.angle = math.radians(3.0 if modo == 'dia' else 10)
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
    variar(m, 4.0, 0.08, 0.12, 0.3)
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
_CAJAS = {}
def caja(nombre, c, s, m, rz=0.0, padre=None):
    # mallas compartidas: todas las cajas del mismo tamaño y material usan UNA malla (instancias enlazadas)
    clave = (round(s[0], 3), round(s[1], 3), round(s[2], 3), m.name)
    me = _CAJAS.get(clave)
    if me is None:
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2] + s[2] / 2))
        w = min(0.06, min(s) * 0.08)   # bisel hecho en la malla compartida: no hay un modificador por objeto que evaluar
        if w >= 0.003: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=w, segments=2, affect='EDGES', profile=0.5)
        me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m); _suavizar(me, 40); _CAJAS[clave] = me
    o = obj(nombre, me, c, rz)
    if padre: o.parent = padre
    return o
def poner_mat(o, m):
    """Cambia el material de un objeto sin tocar la malla compartida (enlace al objeto)."""
    if o.material_slots and o.material_slots[0].link != 'OBJECT': o.material_slots[0].link = 'OBJECT'
    o.material_slots[0].material = m
def bisel(o, tam):
    w = min(0.06, tam * 0.08)
    if w < 0.003: return
    b = o.modifiers.new('bisel', 'BEVEL'); b.width = w; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40)
    try: b.harden_normals = True
    except Exception: pass
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
def _suavizar(me, ang):
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    try: me.set_sharp_from_angle(angle=math.radians(ang))   # tapas planas, laterales redondos (Blender 4.1+)
    except Exception: pass
_PRIMS = {}
def cilindro(nombre, c, r, h, m, v=16, padre=None, r2=None):
    """Cilindro (o cono con r2) con bmesh y malla compartida: sin bpy.ops, que se vuelve lento con muchos objetos."""
    clave = ('cil', round(r, 4), round(h, 4), v, None if r2 is None else round(r2, 4), m.name)
    me = _PRIMS.get(clave)
    if me is None:
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=h)
        me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m)
        if v >= 10: _suavizar(me, 35)
        _PRIMS[clave] = me
    o = obj(nombre, me, (c[0], c[1], c[2] + h / 2))
    if padre: o.parent = padre
    return o
def esfera(nombre, c, r, m, sub=3, s=(1, 1, 1), suave=True):
    clave = ('esf', round(r, 4), sub, suave, m.name)
    me = _PRIMS.get(clave)
    if me is None:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
        me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m)
        if suave: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        _PRIMS[clave] = me
    o = obj(nombre, me, c); o.scale = s; return o
def suave(o):
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
def tejado_dos_aguas(nombre, c, ancho, fondo, alto, m, rz=0.0, vuelo=0.4, padre=None):
    bm = bmesh.new(); hw, hd = ancho / 2 + vuelo, fondo / 2 + vuelo
    P = [bm.verts.new(p) for p in [(-hw, -hd, 0), (hw, -hd, 0), (hw, hd, 0), (-hw, hd, 0), (-hw, 0, alto), (hw, 0, alto)]]
    for f in [(P[0], P[1], P[5], P[4]), (P[2], P[3], P[4], P[5]), (P[1], P[2], P[5]), (P[3], P[0], P[4])]: bm.faces.new(f)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); me.materials.append(m); o = obj(nombre, me, c, rz)
    if padre: o.parent = padre
    return o
SUELOS = []   # superficies sobre las que se asientan los objetos (terreno(), suelo())
def suelo(o): SUELOS.append(o); return o
def terreno(nombre, tam, subdiv, altura_fn, m, loc=(0, 0, 0)):
    """Malla de rejilla con altura z = altura_fn(x, y) (coordenadas del mundo)."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=subdiv, y_subdivisions=subdiv, size=tam, location=loc); o = bpy.context.object; o.name = nombre
    for v in o.data.vertices:
        x, y = v.co.x + loc[0], v.co.y + loc[1]; v.co.z = altura_fn(x, y)
    o.data.materials.append(m); suave(o); SUELOS.append(o); return o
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

# ---------- arquitectura con detalle (regla del 2026-12-14: nada de edificios-caja) ----------
_MODULOS = {}
def modulo_ventana(w, h, vw, vh, fondo, m_muro, m_vidrio, m_marco, z_vent=None):
    """Malla de un módulo de fachada w x h (plano XZ, mira a -Y) con un hueco de ventana vw x vh HUNDIDO `fondo` m
    (jambas, dintel y alféizar con su grosor) y un marco que sobresale. Una malla por tamaño: se instancia miles de veces."""
    clave = (w, h, vw, vh, fondo, m_muro.name, m_vidrio.name, m_marco.name, z_vent)
    if clave in _MODULOS: return _MODULOS[clave]
    bm = bmesh.new(); zv = (h - vh) / 2 + 0.15 if z_vent is None else z_vent
    x0, x1, z0, z1 = -vw / 2, vw / 2, zv, zv + vh
    def quad(p, mi):
        f = bm.faces.new([bm.verts.new(v) for v in p]); f.material_index = mi; f.smooth = False
    W2 = w / 2
    # muro alrededor del hueco (4 piezas) en y = 0
    quad([(-W2, 0, 0), (W2, 0, 0), (W2, 0, z0), (-W2, 0, z0)], 0); quad([(-W2, 0, z1), (W2, 0, z1), (W2, 0, h), (-W2, 0, h)], 0)
    quad([(-W2, 0, z0), (x0, 0, z0), (x0, 0, z1), (-W2, 0, z1)], 0); quad([(x1, 0, z0), (W2, 0, z0), (W2, 0, z1), (x1, 0, z1)], 0)
    # mochetas (el grosor del hueco hacia dentro)
    quad([(x0, 0, z0), (x0, fondo, z0), (x0, fondo, z1), (x0, 0, z1)], 0); quad([(x1, fondo, z0), (x1, 0, z0), (x1, 0, z1), (x1, fondo, z1)], 0)
    quad([(x0, 0, z1), (x0, fondo, z1), (x1, fondo, z1), (x1, 0, z1)], 0); quad([(x1, 0, z0), (x1, fondo, z0), (x0, fondo, z0), (x0, 0, z0)], 0)
    # vidrio al fondo, con travesaño y parteluz del marco
    quad([(x0, fondo, z0), (x1, fondo, z0), (x1, fondo, z1), (x0, fondo, z1)], 1)
    def barra(cx, cz, sx, sz, sy, y):
        r = bmesh.ops.create_cube(bm, size=1.0)['verts']
        for v in r: v.co = Vector((cx + v.co.x * sx, y + v.co.y * sy, cz + v.co.z * sz))
        for f in {f for v in r for f in v.link_faces}: f.material_index = 2
    t_ = 0.06
    barra(0, (z0 + z1) / 2, t_, vh, 0.06, fondo - 0.04); barra(0, z0 + vh * 0.62, vw, t_, 0.06, fondo - 0.04)
    barra(0, z0 - 0.04, vw + 0.24, 0.08, fondo + 0.18, fondo / 2 - 0.08)   # alféizar que vuela hacia fuera
    me = bpy.data.meshes.new('modulo'); bm.to_mesh(me); bm.free()
    for m in (m_muro, m_vidrio, m_marco): me.materials.append(m)
    _MODULOS[clave] = me; return me

def edificio(nombre, c, ancho, fondo, plantas, m_muro, m_vidrio, m_marco, m_cornisa=None, alto_planta=3.0, modulo=3.0,
             rz=0.0, m_luz=None, p_luz=0.0, rnd=None, zocalo=None, padre=None):
    """Edificio de verdad: fachadas de módulos con ventanas hundidas en las 4 caras, cornisa en cada 4 plantas y arriba,
    zócalo en planta baja, alféizares y marcos. m_luz/p_luz: ventanas encendidas al azar (noche)."""
    rnd = rnd or random.Random(len(nombre)); m_cornisa = m_cornisa or m_marco
    E = vacio(nombre, c, rz)
    if padre: E.parent = padre
    else: E['asentar'] = 1
    caja(nombre + '_nucleo', (0, 0, 0), (ancho - 1.4, fondo - 1.4, plantas * alto_planta), m_muro, padre=E)   # interior oscuro
    for cara, (lx, ly, rot, largo) in enumerate(((0, -fondo / 2, 0, ancho), (0, fondo / 2, math.pi, ancho),
                                                   (ancho / 2, 0, math.pi / 2, fondo), (-ancho / 2, 0, -math.pi / 2, fondo))):
        n = max(1, round(largo / modulo)); mw = largo / n
        for p in range(plantas):
            z = p * alto_planta
            for k in range(n):
                u = -largo / 2 + (k + 0.5) * mw
                vid = m_luz if (m_luz and rnd.random() < p_luz) else m_vidrio
                me = modulo_ventana(round(mw, 3), alto_planta, round(min(1.7, mw * 0.55), 3), 1.45, 0.28, m_muro, vid, m_marco)
                o = obj(nombre + '_mod', me, (0, 0, 0)); o.parent = E
                d = Matrix.Rotation(rot, 4, 'Z'); o.matrix_parent_inverse = Matrix()
                o.location = d @ Vector((u, 0, z)) + Vector((lx, ly, 0)); o.rotation_euler.z = rot
        for p in range(4, plantas, 4):   # impostas cada 4 plantas (vuelan 12 cm)
            q = Matrix.Rotation(rot, 4, 'Z') @ Vector((0, -0.12, p * alto_planta - 0.12)) + Vector((lx, ly, 0))
            caja(nombre + '_imposta', tuple(q), (largo + 0.3, 0.3, 0.24), m_cornisa, rz=rot, padre=E)
    caja(nombre + '_cornisa', (0, 0, plantas * alto_planta), (ancho + 0.9, fondo + 0.9, 0.55), m_cornisa, padre=E)
    caja(nombre + '_peto', (0, 0, plantas * alto_planta + 0.55), (ancho + 0.3, fondo + 0.3, 0.7), m_muro, padre=E)
    caja(nombre + '_zocalo', (0, 0, -0.6), (ancho + 0.4, fondo + 0.4, 1.4), zocalo or m_cornisa, padre=E)
    return E

_FIGURAS = {}
def figura(nombre, c, rz=0.0, m_ropa=None, m_piel=None, gorro='casco', m_gorro=None, pose=0, alto=1.75, padre=None):
    """Persona de cuerpo orgánico (metabolas → malla, sin cilindros ni cajas): piernas, cadera, torso, hombros, brazos,
    cuello, cabeza y gorro ('casco' militar, 'sombrero' de ala, 'gorra' o None). pose 0 = de pie, 1 = andando,
    2 = brazos delante (carga). La malla del cuerpo se hace UNA vez por pose y se comparte (miles de figuras baratas)."""
    m_ropa = m_ropa or mat('ropa_fig', '#4c4f3a', 0.9); m_piel = m_piel or mat('piel_fig', '#c49a78', 0.6)
    m_gorro = m_gorro or mat('gorro_fig', '#3d4234', 0.5, 0.15)
    clave = ('cuerpo', pose)
    if clave not in _FIGURAS:
        mb = bpy.data.metaballs.new('fig'); mb.resolution = 0.03; mb.render_resolution = 0.02; mb.threshold = 0.3
        def e(p, r, s_=(1, 1, 1)):
            el = mb.elements.new(); el.type = 'ELLIPSOID'; el.co = p; el.radius = r; el.size_x, el.size_y, el.size_z = s_
        def cadena(a, b, r0, r1, n=7):
            for j in range(n):
                u = j / (n - 1); e(tuple(a[i] + (b[i] - a[i]) * u for i in range(3)), r0 + (r1 - r0) * u)
        pa = 0.16 if pose == 1 else 0.0; br = (0.0, -0.3, 1.0) if pose == 2 else None
        e((0, 0, 0.98), 0.245, (1, 0.75, 0.7)); e((0, 0, 1.12), 0.24, (1, 0.72, 0.8)); e((0, 0, 1.26), 0.26, (1.02, 0.7, 0.8)); e((0, 0, 1.38), 0.27, (1.1, 0.7, 0.7))   # cadera, vientre, pecho
        e((0, 0, 1.55), 0.105); e((0, 0, 1.61), 0.092)   # cuello
        for s_ in (-1, 1):
            cadena((s_ * 0.1, 0, 0.92), (s_ * 0.11, s_ * pa, 0.1), 0.15, 0.1, 18)                 # pierna
            e((s_ * 0.2, 0, 1.43), 0.125, (1.1, 0.9, 0.8))                                                               # hombro
            fin = (s_ * 0.17, br[1], br[2]) if br else (s_ * 0.27, -s_ * pa * 0.8, 0.86)
            cadena((s_ * 0.22, 0, 1.43), fin, 0.095, 0.07, 18)                                          # brazo
        t = bpy.data.objects.new('fig_tmp', mb); sc.collection.objects.link(t)
        for x in bpy.context.selected_objects: x.select_set(False)
        bpy.context.view_layer.objects.active = t; t.select_set(True); bpy.ops.object.convert(target='MESH'); t = bpy.context.object
        bm = bmesh.new(); bm.from_mesh(t.data)
        for _ in range(3): bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)   # quita los bultos de las bolas
        bm.to_mesh(t.data); bm.free()
        for v in t.data.vertices: v.co += v.normal * 0.004 * noise.noise(v.co * 18)   # pliegues de la ropa
        for f in t.data.polygons: f.use_smooth = True
        me = t.data; bpy.data.objects.remove(t); _FIGURAS[clave] = me
        bm = bmesh.new()
        for s_ in (-1, 1):
            r_ = bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.07)['verts']
            for v in r_: v.co = Vector((v.co.x * 1.0 + s_ * 0.11, v.co.y * 1.9 + s_ * pa - 0.05, max(0.0, v.co.z * 0.9) + 0.0))
            r_ = bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.085, radius2=0.09, depth=0.22)['verts']
            for v in r_: v.co = Vector((v.co.x + s_ * 0.11, v.co.y + s_ * pa, v.co.z + 0.13))
        bo = bpy.data.meshes.new('botas_fig'); bm.to_mesh(bo); bm.free()
        for f in bo.polygons: f.use_smooth = True
        _FIGURAS[('botas', pose)] = bo
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=0.118)
        for v in bm.verts: v.co.y *= 1.1; v.co.z *= 1.18
        cab = bpy.data.meshes.new('cabeza_fig'); bm.to_mesh(cab); bm.free()
        for f in cab.polygons: f.use_smooth = True
        _FIGURAS['cabeza'] = cab
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=0.135)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.01], context='VERTS')
        for v in bm.verts: v.co.z *= 0.75
        r = bmesh.ops.create_circle(bm, cap_ends=True, segments=20, radius=0.17)['verts']
        for v in r: v.co.z = 0.0
        cas = bpy.data.meshes.new('casco_fig'); bm.to_mesh(cas); bm.free()
        for f in cas.polygons: f.use_smooth = True
        _FIGURAS['casco'] = cas
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.2, radius2=0.2, depth=0.012)
        r = bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.11, radius2=0.1, depth=0.12)['verts']
        for v in r: v.co.z += 0.06
        som = bpy.data.meshes.new('sombrero_fig'); bm.to_mesh(som); bm.free(); _FIGURAS['sombrero'] = som
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.115, radius2=0.12, depth=0.07)
        for v in bm.verts:
            if v.co.y < -0.08: v.co.z -= 0.0
        gor = bpy.data.meshes.new('gorra_fig'); bm.to_mesh(gor); bm.free(); _FIGURAS['gorra'] = gor
    if 'cinto' not in _FIGURAS:
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.225, radius2=0.225, depth=0.06)
        cin = bpy.data.meshes.new('cinto_fig'); bm.to_mesh(cin); bm.free()
        for v in cin.vertices: v.co.y *= 0.76
        _FIGURAS['cinto'] = cin
    R = vacio(nombre, c, rz); R['asentar'] = 0 if padre else 1
    if padre: R.parent = padre
    def pieza(me, m, loc=(0, 0, 0)):
        o = bpy.data.objects.new(nombre + '_p', me); sc.collection.objects.link(o); o.parent = R; o.location = loc
        if not me.materials: me.materials.append(m)
        poner_mat(o, m); return o
    m_cuero = mat('cuero_fig', '#1e1712', 0.5)
    pieza(_FIGURAS[clave], m_ropa); pieza(_FIGURAS[('botas', pose)], m_cuero); pieza(_FIGURAS['cinto'], m_cuero, (0, 0, 1.0)); pieza(_FIGURAS['cabeza'], m_piel, (0, -0.01, 1.68))
    if gorro: pieza(_FIGURAS[gorro], m_gorro, (0, 0, 1.73 if gorro == 'casco' else 1.77))
    R.scale = (alto / 1.75,) * 3
    return R

def bosque(ids, zona, n, altura_fn, rnd, escala=(0.8, 1.3), evita=None, max_alt=1e9, lod=120000):
    """Árboles REALES (modelos), nunca conos: cada uno es una copia con la malla compartida (barato en memoria y render)."""
    (x0, x1), (y0, y1) = zona; hechos = 0; tries = 0
    while hechos < n and tries < n * 20:
        tries += 1; x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if evita and evita(x, y): continue
        z = altura_fn(x, y)
        if z > max_alt: continue
        modelo(rnd.choice(ids), (x, y, z), (0, 0, rnd.uniform(0, 6.28)), rnd.uniform(*escala), lod=lod); hechos += 1

def asentar_todo():
    """Ningún objeto flota: ray_cast hacia abajo desde encima de cada objeto marcado ('asentar') contra SUELOS y se baja
    (o sube) hasta que su punto más bajo toque la superficie (+ se hunde 2 cm para no dejar rendija de luz)."""
    if not SUELOS: return
    dg = bpy.context.evaluated_depsgraph_get(); n = 0
    for e in [o for o in sc.objects if o.get('asentar') and o.location.z > -999]:
        hijos = [e] + [h for h in e.children_recursive]
        zs = [(h.matrix_world @ Vector(v)).z for h in hijos if h.type == 'MESH' for v in h.bound_box]
        if not zs: continue
        zmin = min(zs); x, y = e.matrix_world.translation.x, e.matrix_world.translation.y; mejor = None
        for s in SUELOS:
            inv = s.matrix_world.inverted(); o_ = inv @ Vector((x, y, 10000)); d_ = (inv.to_3x3() @ Vector((0, 0, -1))).normalized()
            ok, loc, *_ = s.ray_cast(o_, d_)
            if ok:
                z = (s.matrix_world @ loc).z; mejor = z if mejor is None else max(mejor, z)
        if mejor is not None and abs(zmin - mejor) > 0.01:
            e.location.z += mejor - zmin - 0.02; n += 1
    print('ASENTADOS', n)

def delante(PL, i, dist=3.0, lado=0.4, baja=0.0, escala=1.0, rz=None, lod=500000):
    """Elemento en PRIMER PLANO (rama, valla, farola…) a `dist` m de la cámara del inicio del plano, desplazado `lado`
    (fracción a la derecha, negativo = izquierda): con el desenfoque da profundidad. Devuelve el objeto."""
    r = PL['cam'](0.0, 0.0); c, o = Vector(r[0]), Vector(r[1]); d = (o - c); d.z = 0; d.normalize()
    der = Vector((d.y, -d.x, 0)); p = c + d * dist + der * dist * lado
    z = p.z - 1.6 - baja
    if SUELOS:
        s = SUELOS[0]; ok, loc, *_ = s.ray_cast(s.matrix_world.inverted() @ Vector((p.x, p.y, 10000)), Vector((0, 0, -1)))
        if ok: z = (s.matrix_world @ loc).z - baja
    return modelo(i, (p.x, p.y, z), (0, 0, rz if rz is not None else math.atan2(d.y, d.x)), escala, asentar=False, lod=lod)

# ---------- cámara ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 0.1; cam_d.clip_end = 5000
def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def mira(pos, objv, giro=0.0):
    d = (Vector(objv) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    M = Matrix((xc, yc, zc)).transposed().to_4x4()
    if giro: M = M @ Matrix.Rotation(giro, 4, 'Z')
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ M

def composicion(bloom=0.6):
    """Compositor: bloom suave en las luces (ventanas, farolas, sol en el agua). Si la API cambia, se salta sin romper."""
    if bloom <= 0: return
    try:
        if hasattr(sc, 'compositing_node_group'):
            t = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = t
            rl = t.nodes.new('CompositorNodeRLayers'); out = t.nodes.new('NodeGroupOutput'); t.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        else:
            sc.use_nodes = True; t = sc.node_tree; t.nodes.clear(); rl = t.nodes.new('CompositorNodeRLayers'); out = t.nodes.new('CompositorNodeComposite')
        g = t.nodes.new('CompositorNodeGlare')
        for k, v in (('glare_type', 'BLOOM'), ('quality', 'MEDIUM'), ('mix', -1 + bloom * 0.5), ('threshold', 1.0), ('size', 7)):
            try: setattr(g, k, v)
            except Exception: pass
        for nm, v in (('Type', 'Bloom'), ('Strength', bloom * 0.5), ('Threshold', 1.0), ('Size', 0.6)):
            if nm in g.inputs:
                try: g.inputs[nm].default_value = v
                except Exception: pass
        t.links.new(rl.outputs['Image'], g.inputs['Image']); t.links.new(g.outputs['Image'], out.inputs[0])
    except Exception as e: print('COMPOSITOR omitido:', e)

def optimizar(PL, paso, muestras=7, margen=0.15, px_sombra=4.0, px_fuera=1.0, grande=8.0, alcance=25.0):
    """Optimiza la escena para ESTE plano sin cambiar lo que se ve:
    - recorre el plano en `muestras` instantes (después de mover la escena) y proyecta la caja de cada objeto en la cámara;
    - fuera del encuadre en todos los instantes: si es pequeño y está lejos del encuadre, se oculta del render; si es grande
      (puede dar sombra dentro), se queda solo como sombra (sin cámara, reflejos ni luz indirecta);
    - dentro pero diminuto (< px_sombra píxeles): deja de dar sombra y de verse en reflejos; < px_fuera: se oculta.
    Se verifica con motor/comparar_render.py (PSNR y mapa de diferencias)."""
    from bpy_extras.object_utils import world_to_camera_view
    import time
    t0 = time.time(); res_y = sc.render.resolution_y * sc.render.resolution_percentage / 100
    objs = [o for o in sc.objects if o.type in ('MESH', 'CURVE') and o.name != 'niebla' and not o.hide_render]
    info = {o.name: [False, 0.0, 1e9] for o in objs}   # visto, px máximo, distancia mínima al encuadre (en fracción)
    n = max(2, muestras); dur = PL['dur']
    for i in range(n):
        tc = dur * i / (n - 1) * 0.999; f = int(round(tc * FPS)); sc.frame_set(f); paso(f); bpy.context.view_layer.update()
        cpos = cam.matrix_world.translation
        for o in objs:
            if o.location.z < -5000 or (o.parent and o.parent.location.z < -5000): continue
            mw = o.matrix_world; esq = [mw @ Vector(c) for c in o.bound_box]
            diag = (esq[6] - esq[0]).length
            centro = sum(esq, Vector()) / 8; dist = max(0.1, (centro - cpos).length)
            px = diag * cam_d.lens / cam_d.sensor_height * res_y / dist
            P = [world_to_camera_view(sc, cam, e) for e in esq]
            delante = [p for p in P if p.z > 0]
            if not delante: continue
            if len(delante) < 8: vis, fuera = True, 0.0   # cruza el plano de la cámara: se considera visible
            else:
                x0, x1 = min(p.x for p in P), max(p.x for p in P); y0, y1 = min(p.y for p in P), max(p.y for p in P)
                fuera = max(0.0, x0 - 1, -x1, y0 - 1, -y1); vis = fuera <= margen
            r = info[o.name]
            if vis: r[0] = True; r[1] = max(r[1], px)
            r[2] = min(r[2], fuera)
    ocultos = sombra = finos = 0
    for o in objs:
        visto, px, fuera = info[o.name]
        diag = max(o.dimensions) if o.type == 'MESH' else 1.0
        if not visto:
            if diag < grande and fuera > 0.5: o.hide_render = True; ocultos += 1
            else:
                for a in ('visible_camera', 'visible_glossy', 'visible_diffuse', 'visible_transmission'):
                    try: setattr(o, a, False)
                    except Exception: pass
                sombra += 1
        elif px < px_fuera: o.hide_render = True; ocultos += 1
        elif px < px_sombra:
            for a in ('visible_shadow', 'visible_glossy', 'visible_diffuse'):
                try: setattr(o, a, False)
                except Exception: pass
            finos += 1
    sc.frame_set(0); paso(0)
    print(f'OPTIMIZAR {PLANO}: {len(objs)} objetos -> {ocultos} ocultos, {sombra} solo sombra, {finos} sin sombra ({time.time() - t0:.1f} s)')

def usar_cycles(muestras=None):
    """Planos de UN fotograma (modo híbrido, 2026-12-14): Cycles en la RTX 2060 (OptiX), muestreo adaptativo y denoiser.
    Misma escena, materiales y luces que en EEVEE; la niebla de volumen se calcula con paso grande para que no se dispare."""
    sc.render.engine = 'CYCLES'; cy = sc.cycles
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences
        for tipo in ('OPTIX', 'CUDA'):
            try: pr.compute_device_type = tipo; pr.get_devices(); break
            except Exception: pass
        for d in pr.devices: d.use = d.type != 'CPU'
        cy.device = 'GPU'
    except Exception as e: print('CYCLES sin GPU:', e)
    cy.samples = muestras or int(os.environ.get('MUESTRAS', '16'))   # 16 + denoiser = 42 dB frente a 96 (no se nota), 9 s en 2K; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
    cy.use_denoising = True
    try: cy.denoiser = 'OPTIX'
    except Exception: cy.denoiser = 'OPENIMAGEDENOISE'
    cy.max_bounces = 6; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 4; cy.volume_bounces = 0
    cy.transparent_max_bounces = 8; cy.volume_step_rate = 8.0; cy.volume_max_steps = 128
    cy.caustics_reflective = cy.caustics_refractive = False; cy.blur_glossy = 1.0
    try: cy.use_light_tree = True
    except Exception: pass

def clasificar(PL, paso, n=7, parallax=0.03, giro=2.0, mueve=0.02):
    """'fija' si el plano es descriptivo/estático: la cámara (sin el temblor de mano) apenas se desplaza respecto a la
    distancia al sujeto (< 3 %: no hay paralaje que un zoom 2D no imite), gira < 2° y ningún objeto visible se mueve > 2 cm.
    'anim' si no. PL['tipo'] = 'fija' | 'anim' lo fuerza (p. ej. agua o humo que deben moverse)."""
    if PL.get('tipo') in ('fija', 'anim'): return PL['tipo'], 'forzado'
    if PL.get('fija'): return 'fija', 'fija'
    cams, objs = [], []
    for j in range(n):
        tc = PL['dur'] * j / (n - 1); f = int(round(tc * FPS)); sc.frame_set(f); paso(f)
        r = PL['cam'](sm(0, PL['dur'], tc), tc); cams.append((Vector(r[0]), Vector(r[1]), r[2]))
        objs.append({o.name: o.matrix_world.translation.copy() for o in sc.objects if o.type in ('MESH', 'EMPTY', 'LIGHT') and not o.hide_render})
    d0 = max(0.1, (cams[0][1] - cams[0][0]).length)
    desp = max((c[0] - cams[0][0]).length for c in cams) / d0
    ang = max(math.degrees((c[1] - c[0]).angle(cams[0][1] - cams[0][0], 0)) for c in cams)
    lente = max(abs(c[2] - cams[0][2]) for c in cams)
    mov = max(((o[k] - objs[0][k]).length if (o[k].z > -999) == (objs[0][k].z > -999) else 99.0 for o in objs for k in o if k in objs[0]), default=0)   # aparecer/desaparecer = movimiento
    if ANIMADOS and PL.get('agua_mueve'): return 'anim', 'agua/sombreado animado'
    if desp > parallax: return 'anim', f'cámara se desplaza {desp * 100:.1f} % de la distancia'
    if ang > giro: return 'anim', f'cámara gira {ang:.1f}°'
    if mov > mueve: return 'anim', f'objetos se mueven {mov:.2f} m'
    return 'fija', f'estático (desplazamiento {desp * 100:.1f} %, giro {ang:.1f}°, zoom de lente {lente:.0f} mm → zoom 2D)'

def _modo_portada(PL):
    """PORTADA=1 (2026-12-20): el plano base en versión portada. Noche #0B1220 con niebla azul (PORTADA_NOCHE=0 en interiores),
    contraluz del color del nicho (PORTADA_COLOR, cian en Shorts) y el ojo del canal pegado en la superficie que hay hacia
    OJO=dx,dy (fracción de la distancia a la derecha/arriba del objetivo), tamaño OJO_TAM (fracción de la distancia)."""
    import cortos_comun as cc
    PL = dict(PL); PL['fija'] = 1; PL['mano'] = 0.0; PL['bloom'] = 0.9
    if os.environ.get('PORTADA_CAM'):
        a, b, l = os.environ['PORTADA_CAM'].split(';'); a = V(*map(float, a.split(','))); b = V(*map(float, b.split(','))); PL['cam'] = lambda k, t: (a, b, float(l))
    col = os.environ.get('PORTADA_COLOR', cc.CIAN)
    r0 = PL['cam'](0.0, 0.0); c0, o0 = Vector(r0[0]), Vector(r0[1]); d = o0 - c0; dist = d.length
    if os.environ.get('PORTADA_NOCHE', '1') == '1':
        for o in [o for o in sc.objects if o.type == 'LIGHT' and o.data.type == 'SUN']: bpy.data.objects.remove(o)
        global SOL; SOL = None
        hdri('lakeside_night', 0.35, rot=0.6, fondo='#1c2c50', fondo_fuerza=1.6)
        PL['niebla_color'] = '#22324f'; PL['niebla'] = float(os.environ.get('PORTADA_NIEBLA', '0.006'))
        dd = d.normalized(); cc.sol_recorte(V(dd.x, dd.y, 0.35), col, float(os.environ.get('PORTADA_RIM', '6')))
        cc.sol_recorte(V(-dd.x, -dd.y, 0.6), '#9fc4ff', 1.2)
    PL['contorno'] = float(os.environ.get('PORTADA_CONTORNO', '3')); PL['contorno_color'] = cc.hx(col); PL['contorno_dist'] = 0.25 * dist; PL['contorno_alto'] = 0.15 * dist
    def colocar(k, tc):   # tras colocar la escena en el fotograma de la portada (las piezas animadas ya están en su sitio)
        oj = os.environ.get('OJO', '0.3,0.15')
        if oj == 'no': return
        r = PL['cam'](k, tc); c1, o1 = Vector(r[0]), Vector(r[1]); d1 = o1 - c1; ds = d1.length
        dx, dy = map(float, oj.split(',')); dh = d1.copy(); dh.z = 0; dh.normalize(); der = Vector((dh.y, -dh.x, 0))
        meta_ = o1 + der * dx * ds + Vector((0, 0, dy * ds))
        P_, N_ = cc.en_superficie(c1, meta_)
        if P_ is None or (P_ - c1).length > 3 * ds:   # sin pared cerca: el ojo como proyección de luz detrás del objeto
            u = (meta_ - c1).normalized(); P_ = c1 + u * 1.6 * ds; N_ = -u
        print('OJO_EN', P_, N_)
        if P_ is not None:
            cc.calco_ojo(P_ + N_ * 0.004 * ds, float(os.environ.get('OJO_TAM', '0.3')) * ds, N_, cc.mat_ojo('ojo_portada', col, emision=float(os.environ.get('OJO_BRILLO', '4'))))
    PL['_ojo'] = colocar
    return PL

def renderizar(PLANOS, actualiza, mano=0.05):
    """PLANOS[nombre] = dict(dur=s, cam=lambda k, t: (pos, objetivo, lente[, giro])). actualiza(t, k, PL) mueve la escena."""
    PL = PLANOS[PLANO]
    if os.environ.get('PORTADA') == '1': PL = _modo_portada(PL)
    # luz de cine: el sol se coloca respecto a la cámara (no respecto al mundo) para que el sujeto tenga volumen:
    # sol_rel ≈ 50–70° = luz de 3/4 (modela); 120–160° = contraluz con borde de luz. Se mantiene la elevación de la escena.
    if SOL is not None and PL.get('sol_rel', 55) is not None:
        r0 = PL['cam'](0.0, 0.0); d = (Vector(r0[1]) - Vector(r0[0])); yaw = math.atan2(d.x, d.y)
        e0 = (SOL.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized(); el = math.asin(max(0.05, min(0.95, e0.z)))
        if 'sol_elev' in PL: el = math.radians(PL['sol_elev'])
        az = yaw + math.radians(PL.get('sol_rel', 55)) + math.pi   # dirección DESDE la que llega la luz
        dd = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
        SOL.rotation_euler = (-dd).to_track_quat('-Z', 'Y').to_euler()
    # duración real de la voz (skill elevenlabs-remotion-sync): DURACIONES=videos/NN/duraciones.json {plano: s}
    if os.environ.get('DURACIONES') and not PL.get('fija'):
        import json
        dd = json.load(open(os.environ['DURACIONES'], encoding='utf-8'))
        if PLANO in dd: print('DUR', PLANO, PL['dur'], '->', dd[PLANO]); PL['dur'] = dd[PLANO]
    # portada (skill portada-youtube-3d): sujeto a un tercio con desplazamiento de lente (no cambia la perspectiva)
    cam_d.shift_x, cam_d.shift_y = PL.get('shift', (0.0, 0.0))
    if PL.get('contorno'):  # luz de contorno detrás del sujeto, opuesta a la cámara: separa el sujeto del fondo
        r0 = PL['cam'](0.0, 0.0); c0, o0 = Vector(r0[0]), Vector(r0[1]); d = o0 - c0; d.z = 0; d.normalize()
        ld = bpy.data.lights.new('contorno', 'AREA'); ld.energy = PL['contorno'] * 100 * max(1, (o0 - c0).length / 4) ** 2
        ld.size = PL.get('contorno_tam', 1.5); ld.color = PL.get('contorno_color', (1.0, 0.86, 0.68))
        lo = bpy.data.objects.new('contorno', ld); sc.collection.objects.link(lo)
        lo.location = o0 + d * PL.get('contorno_dist', 2.5) + Vector((0, 0, PL.get('contorno_alto', 1.2)))
        lo.rotation_euler = (o0 - lo.location).to_track_quat('-Z', 'Y').to_euler()
    # reglas del 2026-12-14: atmósfera siempre, HDRI real, nada flotando, planos cerrados
    if not any(o.name.startswith('niebla') for o in sc.objects): niebla(PL.get('niebla', 0.0015), PL.get('niebla_color', '#aab4bf'))
    elif 'niebla' in PL:   # densidad/color de la niebla por plano
        for o in sc.objects:
            if o.name.startswith('niebla'):
                v = o.data.materials[0].node_tree.nodes['Principled Volume']; v.inputs['Density'].default_value = PL['niebla']
                if 'niebla_color' in PL: v.inputs['Color'].default_value = (*hx(PL['niebla_color']), 1)
    if not (sc.world and any(n.bl_idname == 'ShaderNodeTexEnvironment' for n in sc.world.node_tree.nodes)):
        print('AVISO: sin HDRI real (usa hdri(...) en vez de cielo())')
    asentar_todo()
    r0 = PL['cam'](0.0, 0.0); dcam = (Vector(r0[1]) - Vector(r0[0])).length
    if dcam > 60 and not PL.get('general'):
        print(f'AVISO plano lejano: la cámara está a {dcam:.0f} m del objetivo. Acércala (altura humana o contrapicado) o marca general=True')
    composicion(PL.get('bloom', 0.6))
    sc.frame_start = 0; sc.frame_end = max(0, int(round(PL['dur'] * FPS)) - 1)
    def paso(frame):
        tc = frame / FPS; k = sm(0, PL['dur'], tc)
        r = PL['cam'](k, tc); pos, objv, lente = r[0], r[1], r[2]; giro = r[3] if len(r) > 3 else 0.0
        m = PL.get('mano', mano)
        pos = Vector(pos) + V(ruido(tc, 1.1, 1), ruido(tc, 0.9, 2), ruido(tc, 0.7, 3)) * m
        mira(pos, objv, giro); cam_d.lens = lente
        cam_d.dof.use_dof = PL.get('f', 2.8) > 0; cam_d.dof.focus_distance = PL.get('foco', (Vector(objv) - pos).length); cam_d.dof.aperture_fstop = max(0.5, PL.get('f', 2.8))
        for nz_, vel in ANIMADOS: nz_.inputs['W'].default_value = tc * vel
        actualiza(tc, k, PL)
    if os.environ.get('OPTIMIZAR', '1') == '1': optimizar(PL, paso)
    bpy.app.handlers.frame_change_pre.append(lambda scene, *a: paso(scene.frame_current))
    print('OBJETOS', len(bpy.data.objects), 'PLANO', PLANO)
    os.makedirs(SALIDA, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
    if QUE == 'todos':
        import json
        pres = json.load(open(os.environ['PRESUPUESTO'], encoding='utf-8')).get(PLANO) if os.environ.get('PRESUPUESTO') else None
        if pres:   # techo de fotogramas del vídeo (motor/presupuesto.py): manda sobre la clasificación automática
            tipo, motivo = pres['tipo'], 'presupuesto'
            if tipo == 'anim':
                PL['paso'] = pres.get('paso', 2)
                if pres.get('dur_anim'): sc.frame_end = max(1, int(round(pres['dur_anim'] * FPS)) - 1)
        else: tipo, motivo = clasificar(PL, paso)
        meta = dict(plano=PLANO, tipo=tipo, motivo=motivo, dur=PL['dur'], fps=FPS)
        if tipo == 'fija':   # descriptivo/estático: UN fotograma en calidad final; Remotion le da el movimiento de cámara 2D
            if os.environ.get('HIBRIDO', '1') == '1': usar_cycles(); meta['motor'] = 'CYCLES'
            tf = PL.get('t_fija', PL['dur'] * 0.5); f = int(round(tf * FPS)); sc.frame_set(f); paso(f)
            if PL.get('_ojo'): PL['_ojo'](sm(0, PL['dur'], f / FPS), f / FPS); PL['_ojo'] = None
            sc.render.filepath = os.path.join(SALIDA, 'fija.png'); bpy.ops.render.render(write_still=True); meta['fotogramas'] = 1
        else:                # movimiento 3D: 12 fotogramas reales por segundo (frame_step 2 sobre 24 fps)
            sc.frame_step = PL.get('paso', 2); sc.render.filepath = os.path.join(SALIDA, '')
            bpy.ops.render.render(animation=True); meta['fotogramas'] = len(range(sc.frame_start, sc.frame_end + 1, sc.frame_step)); meta['paso'] = sc.frame_step
            if pres and pres.get('dur_anim'): meta['dur_anim'] = pres['dur_anim']
        json.dump(meta, open(os.path.join(SALIDA, 'plano.json'), 'w'), indent=1); print('PLANO', meta)
    else:
        import time
        if os.environ.get('MOTOR') == 'cycles': usar_cycles()
        for s in [float(x) for x in QUE.split(',')]:
            f = int(round(s * FPS)); sc.frame_set(f); paso(f)
            sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); t1 = time.time(); bpy.ops.render.render(write_still=True)
            print(f'TIEMPO_FOTOGRAMA {sc.render.engine} {sc.render.resolution_x * sc.render.resolution_percentage // 100}x{sc.render.resolution_y * sc.render.resolution_percentage // 100} {time.time() - t1:.2f} s')

# ---------- recursos CC0 de Poly Haven (motor/d20/ph.py los baja a ~/ph_cache) ----------
PH = os.path.expanduser('~/ph_cache'); _MATS = {}; _MODELOS = {}
def hdri(i, fuerza=1.0, rot=0.0, fondo=None, fondo_fuerza=1.0, sol=None):
    """Cielo e iluminación de un HDRI real. fondo='#color': la cámara ve ese color, pero la escena se ilumina con el HDRI.
    sol=(elev, az, energía, color): añade además un sol direccional con sombras nítidas."""
    global SOL
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = rot
    L.new(tc.outputs['Generated'], mp.inputs['Vector']); en = N.new('ShaderNodeTexEnvironment')
    en.image = bpy.data.images.load(os.path.join(PH, 'hdri', f'{i}_2k.hdr'), check_existing=True); L.new(mp.outputs['Vector'], en.inputs['Vector'])
    out = en.outputs['Color']
    if fondo:
        lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixRGB'); L.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
        L.new(out, mx.inputs['Color1']); mx.inputs['Color2'].default_value = (*[c * fondo_fuerza for c in hx(fondo)], 1); out = mx.outputs['Color']
    L.new(out, bg.inputs['Color']); bg.inputs['Strength'].default_value = fuerza
    if sol:
        E, A = math.radians(sol[0]), math.radians(sol[1]); d = Vector((math.sin(A) * math.cos(E), math.cos(A) * math.cos(E), math.sin(E)))
        bpy.ops.object.light_add(type='SUN'); SOL = bpy.context.object; SOL.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
        SOL.data.angle = math.radians(2.5); SOL.data.energy = sol[2]; SOL.data.color = sol[3] if len(sol) > 3 else (1, 0.95, 0.88)
    return w

def pbr(i, escala=4.0, nombre=None, bump=0.6, tinte=None, rough_mul=1.0, proy='MUNDO', respaldo='#888888'):
    """Material PBR real (difuso, rugosidad, normal) con proyección en caja. escala = metros por repetición."""
    nombre = nombre or f'pbr_{i}_{escala}_{tinte}'
    if nombre in _MATS: return _MATS[nombre]
    d = os.path.join(PH, 'tex', i)
    if not os.path.isdir(d): print('FALTA textura', i); return mat(nombre, respaldo)
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    geo = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / escala,) * 3
    tc = N.new('ShaderNodeTexCoord'); L.new(geo.outputs['Position'] if proy == 'MUNDO' else tc.outputs['Object'], mp.inputs['Vector'])
    def img(nom, color=True):
        for ext in ('jpg', 'png'):
            p = os.path.join(d, f'{nom}.{ext}')
            if os.path.exists(p):
                t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p, check_existing=True); t.projection = 'BOX'; t.projection_blend = 0.3
                if not color: t.image.colorspace_settings.name = 'Non-Color'
                L.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    df = img('diff')
    if df:
        if tinte:
            mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1; L.new(df.outputs['Color'], mx.inputs['Color1'])
            mx.inputs['Color2'].default_value = (*hx(tinte), 1); L.new(mx.outputs['Color'], b.inputs['Base Color'])
        else: L.new(df.outputs['Color'], b.inputs['Base Color'])
    rg = img('rough', False)
    if rg:
        mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = rough_mul; L.new(rg.outputs['Color'], mm.inputs[0]); L.new(mm.outputs[0], b.inputs['Roughness'])
    nr = img('nor', False)
    if nr:
        nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump; L.new(nr.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs['Normal'], b.inputs['Normal'])
    variar(m, escala)
    _MATS[nombre] = m; return m

def variar(m, escala=4.0, manchas=0.18, rugos=0.18, suciedad=0.35):
    """Rompe la repetición y el aspecto «de juguete» sin geometría: manchas grandes de color y rugosidad (ruido en el
    espacio del mundo) y suciedad oscura en las esquinas con el nodo de oclusión ambiental (barato en EEVEE)."""
    N, L = m.node_tree.nodes, m.node_tree.links; b = N.get('Principled BSDF')
    if not b: return m
    geo = N.new('ShaderNodeNewGeometry'); nz_ = N.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = 0.35 / max(0.2, escala) * 4
    nz_.inputs['Detail'].default_value = 4; L.new(geo.outputs['Position'], nz_.inputs['Vector'])
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 0.4; ao.samples = 8
    col = b.inputs['Base Color']
    src = col.links[0].from_socket if col.links else None
    k1 = N.new('ShaderNodeMapRange'); L.new(nz_.outputs['Fac'], k1.inputs['Value']); k1.inputs['To Min'].default_value = 1 - manchas; k1.inputs['To Max'].default_value = 1 + manchas * 0.5
    k2 = N.new('ShaderNodeMapRange'); L.new(ao.outputs['AO'], k2.inputs['Value']); k2.inputs['To Min'].default_value = 1 - suciedad; k2.inputs['To Max'].default_value = 1.0
    f = N.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; L.new(k1.outputs['Result'], f.inputs[0]); L.new(k2.outputs['Result'], f.inputs[1])
    mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1
    if src: L.new(src, mx.inputs['Color1'])
    else: mx.inputs['Color1'].default_value = col.default_value
    cv = N.new('ShaderNodeCombineColor'); [L.new(f.outputs[0], cv.inputs[i]) for i in range(3)]; L.new(cv.outputs[0], mx.inputs['Color2'])
    L.new(mx.outputs['Color'], col)
    r = b.inputs['Roughness']; rs = r.links[0].from_socket if r.links else None
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; ad.use_clamp = True
    if rs: L.new(rs, ad.inputs[0])
    else: ad.inputs[0].default_value = r.default_value
    k3 = N.new('ShaderNodeMapRange'); L.new(nz_.outputs['Fac'], k3.inputs['Value']); k3.inputs['To Min'].default_value = -rugos; k3.inputs['To Max'].default_value = rugos
    L.new(k3.outputs['Result'], ad.inputs[1]); L.new(ad.outputs[0], r)
    return m

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'models')
def modelo_ruta(i):
    """Busca el modelo primero en assets/models/ (los suyos: .blend .glb .gltf .fbx .obj, sueltos o en una carpeta con su
    nombre) y después en la caché de Poly Haven (~/ph_cache/model/<id>)."""
    for base in (ASSETS, os.path.join(ASSETS, i)):
        for ext in ('.blend', '.glb', '.gltf', '.fbx', '.obj'):
            for f in ([os.path.join(base, i + ext)] + ([os.path.join(base, x) for x in os.listdir(base) if x.endswith(ext)] if base.endswith(i) and os.path.isdir(base) else [])):
                if os.path.exists(f): return f
    d = os.path.join(PH, 'model', i)
    if os.path.isdir(d): return os.path.join(d, [x for x in os.listdir(d) if x.endswith('.gltf')][0])
    raise SystemExit(f'FALTA el modelo {i}: ponlo en assets/models/ o bájalo con python motor/d20/ph.py model {i}')
def modelo(i, loc=(0, 0, 0), rot=(0, 0, 0), escala=1.0, nombre=None, padre=None, asentar=True, lod=None):
    """Modelo real (glTF de Poly Haven). La primera vez se importa; luego se copia con la malla compartida."""
    """lod = caras máximas (p. ej. 150000): versión simplificada para lo que se ve lejos. Los árboles de Poly Haven tienen
    7–17 millones de caras: cientos de copias a tamaño completo ahogan la GPU de 6 GB (2 min por fotograma)."""
    clave_m = i if not lod else f'{i}@{lod}'
    if clave_m not in _MODELOS:
        antes = set(bpy.data.objects); ruta = modelo_ruta(i); _guardar = None
        # caché: el primer import (glTF/FBX/OBJ, hasta 50 s en los árboles) se guarda como .blend y luego se carga en ~1 s
        bc = os.path.join(PH, 'blend', ('assets_' if ruta.startswith(ASSETS) else '') + i + (f'_lod{lod}' if lod else '') + '.blend')
        if ruta.endswith('.blend'): pass
        elif os.path.exists(bc) and os.path.getmtime(bc) >= os.path.getmtime(ruta): ruta = bc
        else: _guardar = bc
        if ruta.endswith('.blend'):
            with bpy.data.libraries.load(ruta, link=False) as (src, dst): dst.objects = list(src.objects)
            for o in dst.objects:
                if o: sc.collection.objects.link(o)
        elif ruta.endswith('.fbx'): bpy.ops.import_scene.fbx(filepath=ruta)
        elif ruta.endswith('.obj'): bpy.ops.wm.obj_import(filepath=ruta)
        else: bpy.ops.import_scene.gltf(filepath=ruta)
        nuevos = [o for o in bpy.data.objects if o not in antes]
        if lod and _guardar:   # simplificar una vez (colapso de aristas) y guardar esa versión en la caché
            mallas = [o for o in nuevos if o.type == 'MESH']; caras = sum(len(o.data.polygons) for o in mallas)
            if caras > lod:
                r = max(0.002, lod / caras); dg = bpy.context.evaluated_depsgraph_get()
                for o in mallas:
                    md = o.modifiers.new('lod', 'DECIMATE'); md.ratio = r; md.use_collapse_triangulate = True
                dg.update()
                for o in mallas:
                    me2 = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me2
                print('LOD', i, caras, '->', sum(len(o.data.polygons) for o in mallas))
        if _guardar and not ruta.endswith('.blend'):
            os.makedirs(os.path.dirname(_guardar), exist_ok=True)
            bpy.data.libraries.write(_guardar, set(nuevos), path_remap='ABSOLUTE', fake_user=True); print('CACHE modelo', i)
        raiz = [o for o in nuevos if o.parent is None or o.parent not in nuevos]
        e = bpy.data.objects.new(f'base_{i}', None); sc.collection.objects.link(e)
        for o in raiz: o.parent = e
        e.location = (0, 0, -10000); _MODELOS[clave_m] = (e, nuevos)
    base, objs = _MODELOS[clave_m]
    e = bpy.data.objects.new(nombre or i, None); sc.collection.objects.link(e)
    mapa = {base: e}
    for o in objs:
        c = o.copy(); sc.collection.objects.link(c); mapa[o] = c
    for o in objs: mapa[o].parent = mapa.get(o.parent, e)
    e.location = loc; e.rotation_euler = rot; e.scale = (escala,) * 3 if isinstance(escala, (int, float)) else escala
    if padre: e.parent = padre
    elif asentar: e['asentar'] = 1
    return e

def mat_ladera(roca='aerial_rocks_02', nieve='snow_02', esc_roca=30.0, esc_nieve=6.0, umbral=0.78, tinte_roca='#8a8680', nombre='ladera'):
    """Montaña: roca en las pendientes y nieve en lo llano (según la normal), con borde irregular."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; out = N['Material Output']
    N.remove(N['Principled BSDF'])
    def capa(i, esc, tinte):
        sub = pbr(i, esc, tinte=tinte); g = N.new('ShaderNodeGroup')   # copiamos los nodos del material PBR dentro de este
        return sub
    A = pbr(roca, esc_roca, tinte=tinte_roca); Bm = pbr(nieve, esc_nieve)
    # mezcla por nodos: reconstruimos dos BSDF con las texturas de cada material
    def bsdf_de(src):
        bs = N.new('ShaderNodeBsdfPrincipled'); mapa = {}
        for n in src.node_tree.nodes:
            if n.bl_idname in ('ShaderNodeOutputMaterial', 'ShaderNodeBsdfPrincipled'): continue
            c = N.new(n.bl_idname); mapa[n.name] = c
            for attr in ('image', 'projection', 'projection_blend', 'operation', 'blend_type'):
                if hasattr(n, attr):
                    try: setattr(c, attr, getattr(n, attr))
                    except Exception: pass
            for k, inp in enumerate(n.inputs):
                if hasattr(inp, 'default_value'):
                    try: c.inputs[k].default_value = inp.default_value
                    except Exception: pass
        for l in src.node_tree.links:
            a = mapa.get(l.from_node.name); b = bs if l.to_node.bl_idname == 'ShaderNodeBsdfPrincipled' else mapa.get(l.to_node.name)
            if a and b: L.new(a.outputs[l.from_socket.identifier] if l.from_socket.identifier in a.outputs else a.outputs[0], b.inputs[l.to_socket.name])
        return bs
    r, s = bsdf_de(A), bsdf_de(Bm)
    geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sep.inputs[0])
    nz_ = N.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = 0.05; L.new(geo.outputs['Position'], nz_.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; L.new(sep.outputs['Z'], ad.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'
    L.new(nz_.outputs['Fac'], mu.inputs[0]); mu.inputs[1].default_value = 0.25; L.new(mu.outputs[0], ad.inputs[1])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = umbral; mr.inputs['From Max'].default_value = umbral + 0.08; L.new(ad.outputs[0], mr.inputs['Value'])
    mx = N.new('ShaderNodeMixShader'); L.new(mr.outputs['Result'], mx.inputs['Fac']); L.new(r.outputs[0], mx.inputs[1]); L.new(s.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs['Surface']); return m
