# Nº 20 · Tormenta de Carrington (1859): el Sol con la llamarada, la Tierra con auroras y una oficina de telégrafo con chispas.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def sol_mat():
    m = bpy.data.materials.new('sol'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); vz = N.new('ShaderNodeTexVoronoi'); vz.inputs['Scale'].default_value = 60; L.new(tc.outputs['Object'], vz.inputs['Vector'])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 10; L.new(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.0; e[0].color = (0.9, 0.12, 0.0, 1); e[1].position = 0.55; e[1].color = (1.0, 0.6, 0.12, 1)
    mx = N.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; L.new(vz.outputs['Distance'], mx.inputs[0]); mx.inputs[1].default_value = 0.6; L.new(nz.outputs['Fac'], mx.inputs[2])
    L.new(mx.outputs[0], cr.inputs[0])
    # manchas solares
    nz2 = N.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 1.6; nz2.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], nz2.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.70; mr.inputs['From Max'].default_value = 0.74; L.new(nz2.outputs['Fac'], mr.inputs['Value'])
    mix = N.new('ShaderNodeMixRGB'); L.new(mr.outputs['Result'], mix.inputs['Fac']); L.new(cr.outputs['Color'], mix.inputs['Color1']); mix.inputs['Color2'].default_value = (0.05, 0.01, 0.0, 1)
    lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.5
    ld = N.new('ShaderNodeMath'); ld.operation = 'POWER'; L.new(lw.outputs['Facing'], ld.inputs[0]); ld.inputs[1].default_value = 2.0
    inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.15; L.new(ld.outputs[0], inv.inputs[1])
    osc = N.new('ShaderNodeMixRGB'); osc.blend_type = 'MULTIPLY'; osc.inputs['Fac'].default_value = 1; L.new(mix.outputs['Color'], osc.inputs['Color1']); L.new(inv.outputs[0], osc.inputs['Color2'])
    b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = 1.0
    try: b.inputs['Specular IOR Level'].default_value = 0.0
    except Exception: pass
    L.new(osc.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.0
    return m

def tierra_mat():
    m = bpy.data.materials.new('tierra'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.8; nz.inputs['Detail'].default_value = 12
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.52; e[0].color = (0.004, 0.02, 0.06, 1); e[1].position = 0.53; e[1].color = (0.05, 0.07, 0.03, 1)
    L.new(nz.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs['Color'], b.inputs['Base Color'])
    rr = N.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position = 0.52; rr.color_ramp.elements[0].color = (0.15, 0.15, 0.15, 1); rr.color_ramp.elements[1].position = 0.53; rr.color_ramp.elements[1].color = (0.9, 0.9, 0.9, 1)
    L.new(nz.outputs['Fac'], rr.inputs[0]); L.new(rr.outputs['Color'], b.inputs['Roughness'])
    return m

def aurora(radio, altura, lat, color, fuerza, n=220, semilla=0):
    """Cortina de aurora: cinta vertical ondulada alrededor del polo, con degradado hacia arriba."""
    m = bpy.data.materials.new('aurora' + str(semilla)); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    N.remove(N['Principled BSDF']); em = N.new('ShaderNodeEmission'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    ad = N.new('ShaderNodeAddShader')
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'], sx.inputs[0])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.0; e[0].color = (0, 0, 0, 1); e[1].position = 1.0; e[1].color = (0, 0, 0, 1)
    el = cr.color_ramp.elements.new(0.12); el.color = (1, 1, 1, 1); el2 = cr.color_ramp.elements.new(0.5); el2.color = (0.35, 0.35, 0.35, 1)
    L.new(sx.outputs['Y'], cr.inputs[0])
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 40; wv.inputs['Distortion'].default_value = 6; L.new(tc.outputs['UV'], wv.inputs['Vector'])
    mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; L.new(cr.outputs['Color'], mm.inputs[0]); L.new(wv.outputs['Fac'], mm.inputs[1])
    ms = N.new('ShaderNodeMath'); ms.operation = 'MULTIPLY'; L.new(mm.outputs[0], ms.inputs[0]); ms.inputs[1].default_value = fuerza
    em.inputs['Color'].default_value = (*hx(color), 1); L.new(ms.outputs[0], em.inputs['Strength'])
    L.new(tr.outputs[0], ad.inputs[0]); L.new(em.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], N['Material Output'].inputs['Surface'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    me = bpy.data.meshes.new('aurora'); vs, fs, uvs = [], [], []
    for i in range(n + 1):
        a = 2 * math.pi * i / n; r = radio * (1 + 0.06 * math.sin(a * 5 + semilla) + 0.03 * math.sin(a * 13))
        x, y = r * math.cos(a), r * math.sin(a)
        vs += [(x, y, lat), (x * 1.05, y * 1.05, lat + altura)]
    for i in range(n): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    me.from_pydata(vs, [], fs); me.update(); uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; uv.data[li].uv = ((vi // 2) / n * 8, vi % 2)
    o = bpy.data.objects.new('aurora', me); lib.sc.collection.objects.link(o); o.data.materials.append(m); return o

def build():
    nueva(1859)
    cielo_color('#000000', '#020208', 1.0, estrellas=0.6)
    # --- espacio: el Sol (a la izquierda) y la Tierra lejos ---
    sol = esfera((0, 0, 0), 20, sol_mat(), seg=96, nombre='sol'); sol.visible_shadow = False
    # protuberancias y los dos destellos blancos de Carrington
    pm = mat('protu', '#000000', emis='#ff6a1a', fuerza=5)
    for i in range(6):
        a = random.uniform(-0.6, 0.9); b2 = a + random.uniform(0.08, 0.2)
        p1 = Vector((math.cos(a), -0.15, math.sin(a))) * 20; p2 = Vector((math.cos(b2), -0.15, math.sin(b2))) * 20
        cu = bpy.data.curves.new('arco', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = random.uniform(0.06, 0.14)
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(1); mid = (p1 + p2) / 2 * 1.2
        for k, (p, h) in enumerate(((p1, p1 * 1.15), (p2, p2 * 1.15))):
            bp = sp.bezier_points[k]; bp.co = p; bp.handle_left = h; bp.handle_right = h; bp.handle_left_type = bp.handle_right_type = 'FREE'
        o = bpy.data.objects.new('arco', cu); lib.sc.collection.objects.link(o); o.data.materials.append(pm)
    fl = mat('flare', '#000000', emis='#ffffff', fuerza=8)
    for dx in (0, 1.6):
        esfera((12.5 + dx, -15.2, 6.5 + dx * 0.3), 0.5, fl, (1.4, 0.4, 1.0))
    luz('POINT', (0, 0, 0), 4e7, '#ffd08a', shadow_soft_size=20)
    # Tierra
    TL = Vector((300, -80, 10)); t = tierra(TL, 6, sol_dir=-TL, luces=0.0, rot=(0, 0, 3.6))
    for i, (c, f) in enumerate((('#3dff8a', 3), ('#ff3a5a', 1.0))):
        au = aurora(2.9 + i * 0.15, 0.22 + i * 0.2, 5.2 + i * 0.22, c, f, semilla=i * 3); au.location = TL
    # --- oficina de telégrafo (otra zona del mundo, lejos) ---
    O = Vector((0, 3000, 0))
    madera = mat_ruido('madera', '#2a1a10', '#4a2f1a', 3, 0.7, 0.2, estirar=(1, 1, 12)); pared = mat_ruido('pared_of', '#3a2e24', '#4d3d2e', 5, 0.95, 0.1)
    caja(O + Vector((0, 0, -0.05)), (8, 8, 0.1), madera); caja(O + Vector((0, 3, 2)), (8, 0.2, 4), pared); caja(O + Vector((-3.5, 0, 2)), (0.2, 8, 4), pared)
    mesa = caja(O + Vector((0, 1.6, 0.9)), (3.2, 1.2, 0.08), madera)
    for sx in (-1.4, 1.4):
        for sy in (1.1, 2.1): caja(O + Vector((sx, sy, 0.45)), (0.08, 0.08, 0.9), madera)
    laton = mat('laton', '#b08a3a', 0.3, 1.0); negro = mat('negro', '#0a0a0a', 0.4)
    caja(O + Vector((0, 1.5, 0.97)), (0.5, 0.25, 0.04), madera); caja(O + Vector((0.05, 1.5, 1.03)), (0.35, 0.05, 0.03), laton)
    esfera(O + Vector((0.22, 1.5, 1.07)), 0.05, negro)
    cilindro(O + Vector((-0.6, 1.7, 1.05)), 0.18, 0.2, laton)                       # el registrador
    caja(O + Vector((-0.6, 1.45, 0.95)), (0.5, 0.35, 0.005), mat('papel', '#d8ccb0', 0.9))
    vidrio = mat('vidrio', '#6a8a7a', 0.05, trans=0.9)
    for i in range(4): cilindro(O + Vector((0.8 + i * 0.22, 1.9, 1.07)), 0.08, 0.26, vidrio)   # pilas de vidrio
    hilo = mat('hilo', '#1a1410', 0.6)
    for i in range(3): entre(O + Vector((-0.6 + i * 0.4, 2.0, 1.1)), O + Vector((-0.3 + i * 0.5, 2.95, 3.4)), 0.012, hilo)
    # chispas y papel ardiendo
    ch = mat('chispa', '#000000', emis='#ffd28a', fuerza=40)
    for _ in range(22):
        p = O + Vector((random.gauss(-0.4, 0.25), random.gauss(1.6, 0.15), 1.1 + abs(random.gauss(0, 0.25))))
        entre(p, p + Vector((random.gauss(0, 0.06), random.gauss(0, 0.06), random.uniform(0.01, 0.05))), 0.0025, ch, v=4)
    fuego = mat('fuego', '#000000', emis='#ff6a1a', fuerza=25)
    esfera(O + Vector((-0.6, 1.4, 1.0)), 0.1, fuego, (1.6, 1.2, 0.5))
    luz('POINT', O + Vector((-0.5, 1.5, 1.2)), 120, '#ff9a4a', shadow_soft_size=0.1)
    luz('POINT', O + Vector((1.5, 0.5, 2.6)), 60, '#ffc890', shadow_soft_size=0.3)   # lámpara de aceite
    luz('AREA', O + Vector((-2.5, -3, 3)), 80, '#7a9cff', mira=O + Vector((0, 1.5, 1)), size=2)   # luz de aurora por la ventana
    niebla(0.02, '#c8a880', 30).location = O + Vector((0, 0, 4))
    return {}

SHOTS = [
    dict(n='a', cam=(30, -75, 14), mira=(8, -10, 4), lens=45),                                     # el Sol y los destellos
    dict(n='b', cam=(300 + 2, -80 - 14, 10 + 15), mira=(300, -80, 12.5), lens=42),                 # la Tierra con auroras
    dict(n='c', cam=(1.6, 3000 - 1.3, 1.6), mira=(-0.3, 3001.6, 1.0), lens=32, dof=2.8),          # el telégrafo echando chispas
]
