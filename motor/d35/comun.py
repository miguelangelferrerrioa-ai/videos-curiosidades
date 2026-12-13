# Piezas comunes de las escenas del vídeo 35 «16 inventos descubiertos por error»: fondo HDRI real visible
# (interiores y exteriores de Poly Haven) con los objetos 3D delante, desenfoque de cámara y luz cálida.
import bpy, math, random
from mathutils import Vector
from lib import *

def base(h, fuerza=1.0, rot=0.0, suelo='old_wood_floor', esc=2.0, tam=40, seed=1):
    nueva(seed); hdri(h, fuerza, rot=rot)
    if suelo: plano((0, 0, 0), (tam, tam), pbr(suelo, esc))

def mesa(loc, tam=(1.8, 0.9), alto=0.8, m=None):
    m = m or pbr('brown_planks_05', 1.0, nombre='mesa35', tinte='#7a5838'); x, y, z = loc
    caja((x, y, z + alto - 0.025), (tam[0], tam[1], 0.05), m)
    for i in (-1, 1):
        for j in (-1, 1): caja((x + i * (tam[0] / 2 - 0.06), y + j * (tam[1] / 2 - 0.06), z + (alto - 0.05) / 2), (0.06, 0.06, alto - 0.05), m)
    return z + alto

def vidrio(nombre='vidrio', color='#e8f4f8'):
    return mat(nombre, color, rough=0.03, trans=1.0)

def frasco(loc, r=0.05, h=0.18, liquido=None, nivel=0.5, cuello=True):
    x, y, z = loc; v = vidrio()
    cilindro((x, y, z + h / 2), r, h, v, v=32)
    if cuello: cilindro((x, y, z + h + 0.03), r * 0.35, 0.06, v, v=16)
    if liquido: cilindro((x, y, z + h * nivel / 2 + 0.003), r * 0.92, h * nivel, mat('liq_' + liquido, liquido, 0.1, trans=0.6), v=32)

def matraz(loc, r=0.08, liquido=None, emis=0.0):
    x, y, z = loc; v = vidrio(); esfera((x, y, z + r), r, v, (1, 1, 0.9), seg=32); cilindro((x, y, z + r * 2.1), r * 0.25, r * 1.2, v, v=16)
    if liquido: esfera((x, y, z + r * 0.75), r * 0.9, mat('liqm_' + liquido, liquido, 0.1, trans=0.4, emis=liquido if emis else None, fuerza=emis), (1, 1, 0.55), seg=32)

def estante_frascos(loc, n=14, ancho=1.6, filas=3, seed=0):
    random.seed(seed); x, y, z = loc; m = pbr('brown_planks_05', 1.0, nombre='mesa35', tinte='#7a5838')
    for f in range(filas):
        zz = z + f * 0.45; caja((x, y, zz), (ancho, 0.3, 0.03), m)
        for k in range(n // filas):
            c = random.choice(['#6a3a1a', '#2a5a3a', '#7a6a2a', '#3a4a6a', None])
            frasco((x - ancho / 2 + 0.1 + k * ancho / (n // filas), y, zz + 0.015), random.uniform(0.03, 0.05), random.uniform(0.1, 0.2), c, random.uniform(0.3, 0.8))

def muelle(loc, r=0.035, vueltas=40, paso=0.0016, grosor=0.0035, m=None, curva=None):
    """Muelle tipo Slinky: hélice como curva con grosor. curva(t) -> (dx, dz) para doblarlo."""
    m = m or mat('acero', '#b8bcc0', 0.25, 1.0)
    cu = bpy.data.curves.new('muelle', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = grosor; cu.bevel_resolution = 2
    sp = cu.splines.new('POLY'); N = vueltas * 24; sp.points.add(N - 1)
    for i in range(N):
        t = i / N; a = t * vueltas * 2 * math.pi; dx, dz = curva(t) if curva else (0, t * vueltas * paso)
        sp.points[i].co = (loc[0] + dx + r * math.cos(a), loc[1] + r * math.sin(a), loc[2] + dz, 1)
    o = bpy.data.objects.new('muelle', cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m); return o

def grieta(nombre, escala=6):
    """Vidrio roto que no se deshace: transparente con las líneas de rotura blancas (Voronoi a los bordes)."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.05; b.inputs['Base Color'].default_value = (0.9, 0.95, 1, 1)
    vz = N.new('ShaderNodeTexVoronoi'); vz.feature = 'DISTANCE_TO_EDGE'; vz.inputs['Scale'].default_value = escala
    cr = N.new('ShaderNodeMapRange'); cr.inputs['From Min'].default_value = 0.0; cr.inputs['From Max'].default_value = 0.03
    L.new(vz.outputs['Distance'], cr.inputs['Value']); L.new(cr.outputs['Result'], b.inputs['Transmission Weight']); return m

def placa(loc, moho=True, seed=0):
    """Placa de Petri con colonias de bacterias; con moho: círculo limpio alrededor."""
    x, y, z = loc; random.seed(seed); v = vidrio()
    cilindro((x, y, z + 0.008), 0.05, 0.016, v, v=48); cilindro((x, y, z + 0.004), 0.048, 0.006, mat('agar', '#c8b070', 0.3, trans=0.4), v=48)
    col = mat('colonia', '#e8dcb0', 0.6)
    for _ in range(70):
        a, r = random.uniform(0, 6.28), random.uniform(0.022 if moho else 0.0, 0.045)
        esfera((x + r * math.cos(a), y + r * math.sin(a), z + 0.008), random.uniform(0.0015, 0.003), col, (1, 1, 0.4), seg=8)
    if moho: esfera((x - 0.005, y + 0.003, z + 0.009), 0.012, mat_ruido('moho', '#3a6a3a', '#d8e0c0', 200, 1.0, 0.6), (1, 1, 0.35), seg=16)

def cardo(loc, r=0.012, m=None, mg=None):
    x, y, z = loc; esfera(loc, r, m, seg=12); random.seed(int(x * 1000 + y * 777) % 997)
    for _ in range(45):
        d = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized(); entre(Vector(loc) + d * r, Vector(loc) + d * r * 1.8, r * 0.05, mg, v=4)

def curva_bezier(pts, grosor, m, nombre='cable'):
    cu = bpy.data.curves.new(nombre, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = grosor; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        bp = sp.bezier_points[i]; bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(nombre, cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m); return o
