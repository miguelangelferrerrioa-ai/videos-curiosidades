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

# ---------- portadas (2026-12-20): fondo profundo #0B1220, niebla controlada, luz de recorte ámbar/cian ----------
AMBAR, CIAN, FONDO = '#F59E0B', '#38BDF8', '#0B1220'
def luz_area(pos, apunta, color, energia, tam=2.0):
    bpy.ops.object.light_add(type='AREA', location=pos); l = bpy.context.object; l.data.energy = energia; l.data.size = tam
    l.data.color = hx(color); l.rotation_euler = (Vector(apunta) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return l
def luz_punto(pos, color, energia, r=0.1):
    bpy.ops.object.light_add(type='POINT', location=pos); l = bpy.context.object; l.data.energy = energia; l.data.color = hx(color); l.data.shadow_soft_size = r; return l
def sol_recorte(desde, color, energia, angulo=1.5):
    """Sol de contraluz: llega DESDE la dirección `desde` (vector), dibuja el borde de la silueta."""
    bpy.ops.object.light_add(type='SUN'); l = bpy.context.object; l.data.energy = energia; l.data.color = hx(color)
    l.data.angle = math.radians(angulo); l.rotation_euler = (-Vector(desde)).to_track_quat('-Z', 'Y').to_euler(); return l

# ---------- el ojo del canal integrado en la escena (calco con transparencia: motor/ojo_calco.png) ----------
OJO_IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ojo_calco.png')
def mat_ojo(nombre, tinte='#ffffff', emision=0.0, base=None, proy_objeto=False, escala=1.0, rough=0.5):
    """Material con el ojo: sobre transparente (calco) o sobre un color base (p. ej. un globo). emision>0: brilla con el tinte."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    out = N['Material Output']; bs = N['Principled BSDF']; bs.inputs['Roughness'].default_value = rough
    im = N.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(OJO_IMG, check_existing=True); im.extension = 'CLIP'
    if proy_objeto:   # proyección frontal (eje -Y del objeto) para pintarlo sobre una esfera
        tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); cb = N.new('ShaderNodeCombineXYZ'); L.new(tc.outputs['Object'], sp.inputs[0])
        mx = N.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = 0.5 / escala; mx.inputs[2].default_value = 0.5
        mz = N.new('ShaderNodeMath'); mz.operation = 'MULTIPLY_ADD'; mz.inputs[1].default_value = 0.5 / escala; mz.inputs[2].default_value = 0.5
        L.new(sp.outputs['X'], mx.inputs[0]); L.new(sp.outputs['Z'], mz.inputs[0]); L.new(mx.outputs[0], cb.inputs['X']); L.new(mz.outputs[0], cb.inputs['Y'])
        L.new(cb.outputs[0], im.inputs['Vector'])
    ti = N.new('ShaderNodeMixRGB'); ti.blend_type = 'MULTIPLY'; ti.inputs['Fac'].default_value = 1.0; ti.inputs['Color2'].default_value = (*hx(tinte), 1)
    L.new(im.outputs['Color'], ti.inputs['Color1'])
    if base is not None:
        mb = N.new('ShaderNodeMixRGB'); mb.inputs['Color1'].default_value = (*hx(base), 1); L.new(im.outputs['Alpha'], mb.inputs['Fac']); L.new(ti.outputs[0], mb.inputs['Color2'])
        L.new(mb.outputs[0], bs.inputs['Base Color'])
    else:
        L.new(ti.outputs[0], bs.inputs['Base Color']); L.new(im.outputs['Alpha'], bs.inputs['Alpha'])
    if emision > 0:
        L.new(ti.outputs[0], bs.inputs['Emission Color']); fm = N.new('ShaderNodeMath'); fm.operation = 'MULTIPLY'; fm.inputs[1].default_value = emision
        L.new(im.outputs['Alpha'], fm.inputs[0]); L.new(fm.outputs[0], bs.inputs['Emission Strength'])
    return m
def calco_ojo(c, tam, normal, m):
    """Plano cuadrado con el ojo, en c, mirando hacia `normal`."""
    bpy.ops.mesh.primitive_plane_add(size=tam, location=c); o = bpy.context.object; o.name = 'ojo_calco'
    o.rotation_euler = Vector(normal).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m); o['asentar'] = 0; return o
def en_superficie(desde, hacia):
    """Primer punto de la escena entre `desde` y `hacia` (posición, normal), para pegar un calco en una fachada o pared."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); d = (Vector(hacia) - Vector(desde)).normalized()
    o_ = Vector(desde)
    for _ in range(6):   # salta la caja de niebla y los calcos/vidrios
        ok, loc, nor, i_, ob, *_ = sc.ray_cast(dg, o_, d)
        if not ok: return (None, None)
        if ob.name.startswith(('niebla', 'ojo_calco')) or 'cristal' in ob.name: o_ = loc + d * 0.01; continue
        if nor.dot(d) > 0: nor = -nor
        return (loc, nor)
    return (None, None)
