# Nº 5 · Las huellas del koala: bosque de eucaliptos al amanecer con un koala en la rama; dos huellas bajo la lupa.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(5)
    hdri('dikhololo_sunset', 0.6, rot=1.4); luz('SUN', (0, 0, 40), 2.5, '#ffb070', mira=(-30, 40, 2))
    plano((0, 0, 0), (400, 400), pbr('dry_ground_01', 3, proy='MUNDO'))
    corteza = mat_ruido('euca', '#c8bca8', '#7a6e60', 6, 0.7, 0.3, estirar=(1, 1, 6)); hoja = mat_ruido('hoja5', '#4a5a40', '#7a8a60', 4, 0.8, 0.3)
    random.seed(5)
    for _ in range(70):
        x, y = random.uniform(-80, 80), random.uniform(10, 120); h = random.uniform(14, 24)
        arbol_copa((x, y, 0), h, h * 0.22, hoja, corteza, blanco=True)
    # árbol principal con rama y koala (bola de pelo con orejas)
    tr = Vector((0, 6, 0)); cilindro(tr + Vector((0, 0, 6)), 0.45, 12, corteza, r2=0.3)
    entre(tr + Vector((0, 0, 6.5)), tr + Vector((-3, 0.5, 8.5)), 0.22, corteza, r2=0.1)
    pelo = mat_ruido('pelo', '#6a6660', '#a8a49c', 30, 0.95, 0.6)
    K = tr + Vector((-1.6, 0.25, 7.95)); ps = [esfera(K, 0.38, pelo, (0.9, 0.85, 1.1)), esfera(K + Vector((0.18, -0.05, 0.45)), 0.26, pelo)]
    for lado in (-1, 1): ps.append(esfera(K + Vector((0.12, lado * 0.22, 0.62)), 0.13, pelo, (0.5, 1, 1)))
    ps.append(esfera(K + Vector((0.42, -0.05, 0.42)), 0.07, mat('nariz', '#151515', 0.3), (0.6, 0.8, 1.3)))
    for lado in (-1, 1): ps.append(esfera(K + Vector((0.38, lado * 0.09, 0.52)), 0.022, mat('ojo5', '#050505', 0.1)))
    unir(ps, 'koala')
    for k in range(18): esfera(tr + Vector((-3 + random.uniform(-1, 1), 0.5 + random.uniform(-1, 1), 8.6 + random.uniform(0, 1))), 0.25, hoja, (1, 0.3, 0.1), seg=6)
    # mesa con dos huellas y la lupa (a x=500)
    M = Vector((500, 0, 0)); plano(M, (4, 4), pbr('brown_planks_05', 1, nombre='mesa5'))
    for k, dx in enumerate((-0.12, 0.12)):
        tarjeta = caja(M + Vector((dx, 0, 0.002)), (0.2, 0.26, 0.002), mat('papel', '#f2eee6', 0.9))
        m = bpy.data.materials.new(f'huella{k}'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
        wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'RINGS'; wv.inputs['Scale'].default_value = 9; wv.inputs['Distortion'].default_value = 4 + k * 0.3; wv.inputs['Detail'].default_value = 3
        cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.45; cr.color_ramp.elements[0].color = (0.05, 0.05, 0.08, 1); cr.color_ramp.elements[1].position = 0.6; cr.color_ramp.elements[1].color = (0.92, 0.9, 0.86, 1)
        L.new(wv.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], b.inputs['Base Color'])
        esfera(M + Vector((dx, 0, 0.004)), 0.06, m, (0.8, 1.0, 0.001))
    lupa = mat('lente', '#ffffff', 0.0, trans=1.0); cilindro(M + Vector((0.12, -0.02, 0.09)), 0.09, 0.012, lupa)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.095, minor_radius=0.008, location=M + Vector((0.12, -0.02, 0.09))); o = bpy.context.object; o.data.materials.append(mat('aro', '#202020', 0.3, 1.0))
    entre(M + Vector((0.12, -0.115, 0.09)), M + Vector((0.12, -0.3, 0.07)), 0.012, mat('mango', '#3a2416', 0.5))
    luz('AREA', M + Vector((-0.4, -0.5, 0.8)), 5, '#ffe8d0', mira=M, size=0.6)
    return {}

SHOTS = [
    dict(n='b', cam=(-8, -20, 1.6), mira=(0, 30, 10), lens=24),
    dict(n='c', cam=(500.0, -0.42, 0.42), mira=(500.02, 0, 0.0), lens=50, dof=0.55),
]
