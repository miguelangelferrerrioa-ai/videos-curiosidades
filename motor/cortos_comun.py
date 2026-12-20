# Piezas comunes de las escenas de los Shorts 45–51 (2026-12-20): texto 3D, carteles, personas y suelo de interior.
from blender_base import *

def texto(t, c, tam, m, rz=0.0, padre=None, extr=0.02, alin='CENTER', rx=math.pi / 2, fuente='arialbd'):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = t; cu.size = tam; cu.extrude = extr; cu.align_x = alin; cu.align_y = 'CENTER'
    try: cu.font = bpy.data.fonts.load(f'C:/Windows/Fonts/{fuente}.ttf', check_existing=True)
    except Exception: pass
    o = bpy.data.objects.new('txt', cu); sc.collection.objects.link(o); o.location = c; o.rotation_euler = (rx, 0, rz)
    o.data.materials.append(m)
    if padre: o.parent = padre
    o['asentar'] = 0
    return o

def cartel(nombre, c, ancho, alto, m_fondo, lineas, m_txt, rz=0.0, grosor=0.04, padre=None):
    """Placa vertical con varias líneas de texto [(texto, tamaño, dz)] centradas, mirando a -Y (antes de girar rz)."""
    E = vacio(nombre, c, rz)
    if padre: E.parent = padre
    caja(nombre + '_placa', (0, 0, -alto / 2), (ancho, grosor, alto), m_fondo, padre=E)
    for t, tam, dz in lineas: texto(t, (0, -grosor / 2 - 0.004, dz), tam, m_txt, padre=E, extr=0.004)
    for h in [E] + list(E.children_recursive): h['asentar'] = 0
    return E

def persona(c, rz=0.0, ropa='#3a3e46', gorro=None, pose=0, m_gorro=None):
    return figura('p', c, rz, mat('ropa' + ropa, ropa, 0.85), mat('piel_p', '#c8a080', 0.6), gorro=gorro, m_gorro=m_gorro, pose=pose)

def sala(x0, ancho, fondo, alto, m_suelo, m_pared, m_techo=None, luz=None):
    """Interior cerrado centrado en (x0, 0): suelo, 4 paredes y techo. luz=(energía, color) = lámpara de área en el techo."""
    suelo(caja('suelo_i', (x0, 0, -0.1), (ancho, fondo, 0.1), m_suelo))
    for (x, y, sx, sy) in ((0, fondo / 2, ancho, 0.2), (0, -fondo / 2, ancho, 0.2), (ancho / 2, 0, 0.2, fondo), (-ancho / 2, 0, 0.2, fondo)):
        caja('pared', (x0 + x, y, 0), (sx, sy, alto), m_pared)
    caja('techo', (x0, 0, alto), (ancho, fondo, 0.2), m_techo or m_pared)
    if luz:
        bpy.ops.object.light_add(type='AREA', location=(x0, 0, alto - 0.3)); l = bpy.context.object
        l.data.energy = luz[0]; l.data.size = min(ancho, fondo) * 0.5; l.data.color = luz[1]
        return l

def tope(o):
    """Altura real de la cara de arriba de un modelo (mesa, escritorio): lo de encima se coloca ahí, nunca a ojo."""
    bpy.context.view_layer.update()
    zs = [(h.matrix_world @ Vector(v)).z for h in [o] + list(o.children_recursive) if h.type == 'MESH' for v in h.bound_box]
    return max(zs) if zs else 0.0
