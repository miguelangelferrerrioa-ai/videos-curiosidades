# Piezas mecánicas realistas para planos de producto / despiece (2026-12-20):
# engranajes cónicos con dientes de verdad (perfil trapecial extruido y estrechado hacia el vértice del cono), bisel fino
# para que los cantos brillen, metales con rugosidad variable y huellas de grasa, tornillería y carcasa en corte con la
# sección pintada (convención de dibujo técnico). Se usa con «from piezas import *» después de blender_base/cortos_comun.
import bpy, bmesh, math
from mathutils import Vector
from blender_base import hx, obj, vacio, cilindro, sc

def metal(nombre, color, rough=0.28, var=0.18, escala=60.0, coat=0.0, aniso=0.0, sucio=None):
    """Metal PBR: rugosidad que varía con ruido fino (rayado/uso), capa de grasa opcional (coat) y suciedad en huecos."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (*hx(color), 1); b.inputs['Metallic'].default_value = 1.0
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = escala; nz.inputs['Detail'].default_value = 12
    nz.inputs['Roughness'].default_value = 0.65; L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = max(0.02, rough - var); mr.inputs['To Max'].default_value = min(1, rough + var)
    L.new(nz.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], b.inputs['Roughness'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.04; bp.inputs['Distance'].default_value = 0.001
    L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    oi = N.new('ShaderNodeObjectInfo'); L.new(oi.outputs['Color'], b.inputs['Emission Color'])   # resaltar una pieza: o.color
    b.inputs['Emission Strength'].default_value = 2.5
    if coat:
        try: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.08
        except Exception: pass
    if aniso:
        try: b.inputs['Anisotropic'].default_value = aniso
        except Exception: pass
    if sucio:   # oscurece las cavidades (oclusión ambiental): grasa y polvo entre dientes
        ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 0.02
        mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Color1'].default_value = (*hx(color), 1)
        cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (*hx(sucio), 1); e[1].color = (1, 1, 1, 1); e[0].position = 0.35
        L.new(ao.outputs['AO'], cr.inputs['Fac']); L.new(cr.outputs['Color'], mx.inputs['Color2']); mx.inputs['Fac'].default_value = 1.0
        L.new(mx.outputs['Color'], b.inputs['Base Color'])
    return m

def pintura(nombre, color, rough=0.45):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*hx(color), 1); b.inputs['Roughness'].default_value = rough
    try: b.inputs['Coat Weight'].default_value = 0.3
    except Exception: pass
    return m

def _bisel(o, w=0.0012, seg=2):
    b = o.modifiers.new('bisel', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35)
    try: b.harden_normals = True
    except Exception: pass
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))

_MALLAS = {}
def malla_engranaje(r, dientes, ancho, cono=0.0, alto_diente=None, agujero=0.0):
    """Corona de dientes trapeciales (perfil 2D) extruida en Z; con cono > 0 la cara de arriba se estrecha hacia el eje
    (engranaje cónico). agujero = radio del taladro central (0 = macizo)."""
    clave = (round(r, 4), dientes, round(ancho, 4), round(cono, 3), agujero)
    if clave in _MALLAS: return _MALLAS[clave]
    h = alto_diente or r * 2.2 / dientes * 1.1; rr = r - h; bm = bmesh.new(); P = []
    for k in range(dientes):
        a0 = 2 * math.pi * k / dientes; p = 2 * math.pi / dientes
        for (fa, rad) in ((0.0, rr), (0.18, rr), (0.32, r), (0.58, r), (0.72, rr)):
            a = a0 + fa * p; P.append(bm.verts.new((rad * math.cos(a), rad * math.sin(a), 0)))
    cara = bm.faces.new(P)
    if agujero > 0:
        bmesh.ops.triangulate(bm, faces=[cara])
    ext = bmesh.ops.extrude_face_region(bm, geom=[f for f in bm.faces])
    top = [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]
    for v in top:
        s = 1 - cono; v.co = Vector((v.co.x * s, v.co.y * s, ancho))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('engranaje'); bm.to_mesh(me); bm.free(); _MALLAS[clave] = me
    return me

def engranaje(nombre, c, r, dientes, ancho, m, cono=0.0, padre=None, cubo=None, m_cubo=None, tornillos=0, m_torn=None):
    """Engranaje (recto o cónico) con cubo central y tornillería opcional. Eje local Z; se orienta luego con rotation_euler."""
    E = vacio(nombre, c); E['asentar'] = 0
    if padre: E.parent = padre
    me = malla_engranaje(r, dientes, ancho, cono)
    if not me.materials: me.materials.append(m)
    g = obj(nombre + '_g', me); g.parent = E; g['asentar'] = 0; _bisel(g)
    rc = cubo or r * 0.32
    cu = cilindro(nombre + '_cubo', (0, 0, -ancho * 0.6), rc, ancho * 2.2, m_cubo or m, 40, E); cu['asentar'] = 0
    cilindro(nombre + '_tal', (0, 0, -ancho * 0.62), rc * 0.45, ancho * 2.25, metal('taladro', '#1a1a1c', 0.5), 24, E)['asentar'] = 0
    if tornillos:
        for k in range(tornillos):
            a = 2 * math.pi * k / tornillos; rt = (r - r * 0.12) * 0.62
            t = cilindro(nombre + '_torn', (rt * math.cos(a), rt * math.sin(a), ancho), r * 0.045, r * 0.05, m_torn or m, 6, E); t['asentar'] = 0
    for h in E.children_recursive: h['asentar'] = 0
    return E

def eje_estriado(nombre, c, r, largo, m, padre=None, estrias=18):
    """Palier con estrías en la punta (cilindro + dientes finos en el último 15 %)."""
    E = vacio(nombre, c); E['asentar'] = 0
    if padre: E.parent = padre
    cilindro(nombre + '_c', (0, 0, 0), r, largo, m, 32, E)['asentar'] = 0
    g = obj(nombre + '_est', malla_engranaje(r * 1.08, estrias, largo * 0.15, 0, r * 0.12)); g.parent = E; g.location.z = largo * 0.85
    if not g.data.materials: g.data.materials.append(m)
    for h in E.children_recursive: h['asentar'] = 0
    return E

def carcasa_corte(nombre, c, r, largo, m_ext, m_corte, grosor=0.02, padre=None):
    """Carcasa (bola del diferencial) cortada por la mitad delantera: se ve el interior y la sección pintada en el corte."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * largo / 2, v.co.y * r, v.co.z * r))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    o = obj(nombre, me, c); o['asentar'] = 0
    if padre: o.parent = padre
    me.materials.append(m_ext); me.materials.append(m_corte)
    so = o.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = grosor; so.material_offset_rim = 1; so.use_rim = True
    cut = bpy.data.objects.new(nombre + '_cut', bpy.data.meshes.new('cut')); sc.collection.objects.link(cut)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * largo * 1.4, v.co.y * r * 1.2 - r * 0.6, v.co.z * r * 1.2 + r * 0.6))
    bm.to_mesh(cut.data); bm.free(); cut.parent = o; cut.hide_render = True; cut.display_type = 'WIRE'
    bo = o.modifiers.new('corte', 'BOOLEAN'); bo.object = cut; bo.operation = 'DIFFERENCE'
    try: bo.solver = 'EXACT'
    except Exception: pass
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    return o

def neumatico(nombre, c, r=0.33, ancho=0.2, m_goma=None, m_llanta=None, padre=None):
    """Rueda con dibujo: toro achatado de goma con tacos y llanta de radios. Eje local Z."""
    E = vacio(nombre, c); E['asentar'] = 0
    if padre: E.parent = padre
    bm = bmesh.new(); seg = 96
    prof = [(r - 0.075, -ancho / 2), (r - 0.02, -ancho / 2 - 0.005), (r, -ancho * 0.42), (r, ancho * 0.42), (r - 0.02, ancho / 2 + 0.005), (r - 0.075, ancho / 2)]
    anillos = []
    for k in range(seg):
        a = 2 * math.pi * k / seg; taco = 0.006 if (k % 4) < 2 else 0.0
        anillos.append([bm.verts.new(((pr + (taco if abs(pz) < ancho * 0.4 else 0)) * math.cos(a), (pr + (taco if abs(pz) < ancho * 0.4 else 0)) * math.sin(a), pz)) for pr, pz in prof])
    for k in range(seg):
        A, B = anillos[k], anillos[(k + 1) % seg]
        for j in range(len(prof) - 1): bm.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m_goma)
    t = obj(nombre + '_goma', me); t.parent = E; t['asentar'] = 0; t.data.polygons.foreach_set('use_smooth', [True] * len(t.data.polygons))
    ll = cilindro(nombre + '_llanta', (0, 0, -ancho * 0.38), r - 0.085, ancho * 0.76, m_llanta, 64, E); ll['asentar'] = 0
    cilindro(nombre + '_buje', (0, 0, ancho * 0.42), 0.06, 0.03, m_llanta, 32, E)['asentar'] = 0
    for k in range(5):
        a = 2 * math.pi * k / 5
        cilindro(nombre + '_perno', (0.045 * math.cos(a), 0.045 * math.sin(a), ancho * 0.45), 0.008, 0.02, m_llanta, 6, E)['asentar'] = 0
    return E

def ciclorama(nombre, c, ancho, fondo, alto, m, radio=1.5):
    """Fondo de estudio sin esquinas: suelo que sube en curva hasta la pared."""
    bm = bmesh.new(); pts = [(-fondo / 2, 0)]
    for k in range(13):
        a = k / 12 * math.pi / 2; pts.append((fondo / 2 - radio + radio * math.sin(a), radio - radio * math.cos(a)))
    pts.append((fondo / 2, alto)); filas = []
    for x in (-ancho / 2, ancho / 2): filas.append([bm.verts.new((x, y, z)) for (y, z) in pts])
    for j in range(len(pts) - 1): bm.faces.new((filas[0][j], filas[1][j], filas[1][j + 1], filas[0][j + 1]))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = obj(nombre, me, c); o['asentar'] = 0; o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
