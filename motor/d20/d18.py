# Nº 18 · Estrella de neutrones: supernova, la estrella junto a una ciudad a escala y la cucharadita frente al Everest.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(18)
    cielo_color('#000000', '#03030a', 1.0, estrellas=0.8)
    # --- supernova: capa de gas en expansión + núcleo brillante ---
    gas = bpy.data.materials.new('gas'); gas.use_nodes = True; N, L = gas.node_tree.nodes, gas.node_tree.links; N.remove(N['Principled BSDF'])
    v = N.new('ShaderNodeVolumePrincipled'); L.new(v.outputs[0], N['Material Output'].inputs['Volume'])
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 4.0; nz.inputs['Detail'].default_value = 15; nz.inputs['Roughness'].default_value = 0.7; L.new(tc.outputs['Object'], nz.inputs['Vector'])
    gr = N.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; L.new(tc.outputs['Object'], gr.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.0; e[0].color = (0, 0, 0, 1); e[1].position = 0.35; e[1].color = (0, 0, 0, 1)
    el = cr.color_ramp.elements.new(0.18); el.color = (1, 1, 1, 1)
    L.new(gr.outputs['Fac'], cr.inputs[0]); mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; L.new(cr.outputs['Color'], mm.inputs[0]); fil = N.new('ShaderNodeMapRange'); fil.inputs['From Min'].default_value = 0.5; fil.inputs['From Max'].default_value = 0.72; L.new(nz.outputs['Fac'], fil.inputs['Value']); L.new(fil.outputs['Result'], mm.inputs[1])
    m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; L.new(mm.outputs[0], m2.inputs[0]); m2.inputs[1].default_value = 6.0
    L.new(m2.outputs[0], v.inputs['Density']); L.new(m2.outputs[0], v.inputs['Emission Strength'])
    rc = N.new('ShaderNodeValToRGB'); rc.color_ramp.elements[0].position = 0.45; rc.color_ramp.elements[0].color = (1.0, 0.18, 0.03, 1); rc.color_ramp.elements[1].position = 0.7; rc.color_ramp.elements[1].color = (0.2, 0.75, 1.0, 1); ex = rc.color_ramp.elements.new(0.58); ex.color = (1.0, 0.6, 0.2, 1)
    L.new(nz.outputs['Fac'], rc.inputs[0]); L.new(rc.outputs['Color'], v.inputs['Emission Color']); v.inputs['Color'].default_value = (0.1, 0.05, 0.05, 1)
    bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0)); c = bpy.context.object; c.scale = (30, 30, 30); c.data.materials.append(gas)
    esfera((0, 0, 0), 1.2, mat('nucleo', '#000000', emis='#cfe0ff', fuerza=60))
    luz('POINT', (0, 0, 0), 5e5, '#b8ccff', shadow_soft_size=1)
    # --- la estrella de neutrones (a 1000): esfera azul con halo, haces y líneas de campo dentro de una nebulosa ---
    S = Vector((1000, 0, 0))
    esfera(S, 3, mat('neutrones', '#000000', emis='#cfe2ff', fuerza=12), seg=96)
    halo = bpy.data.materials.new('halo'); halo.use_nodes = True; Nh, Lh = halo.node_tree.nodes, halo.node_tree.links; Nh.remove(Nh['Principled BSDF'])
    vh = Nh.new('ShaderNodeVolumePrincipled'); Lh.new(vh.outputs[0], Nh['Material Output'].inputs['Volume']); vh.inputs['Density'].default_value = 0.004
    vh.inputs['Emission Color'].default_value = (0.4, 0.6, 1, 1); vh.inputs['Emission Strength'].default_value = 0.04
    esfera(S, 60, halo, seg=32)
    haz = mat('haz', '#000000', emis='#8ab8ff', fuerza=8)
    for sg in (1, -1):
        h = cilindro(S, 0.2, 120, haz, r2=9.0, v=48); h.rotation_euler = (0.4 if sg > 0 else math.pi + 0.4, 0, 0)
        d = Vector((0, -math.sin(0.4), math.cos(0.4))) * sg; h.location = S + d * 60
    campo = mat('campo', '#000000', emis='#6f9cff', fuerza=4)
    for i in range(10):
        bpy.ops.mesh.primitive_torus_add(major_radius=7 + (i % 3) * 3, minor_radius=0.04, location=S, rotation=(0.4, math.pi / 2, i * math.pi / 10))
        o = bpy.context.object; o.scale = (1, 1, 1.7); o.data.materials.append(campo)
    # --- la cuchara y el Everest (a -1000) ---
    E = Vector((-1000, 0, 0))
    plano(E + Vector((0, 0, 0)), (40, 40), pbr('brown_planks_05', 1.5, tinte='#6a4a3a', nombre='mesa18'))
    acero = mat('cuchara', '#c8ccd2', 0.15, 1.0)
    cz = esfera(E + Vector((0, 0, 0.35)), 1.0, acero, (1.0, 0.7, 0.3), seg=48)
    entre(E + Vector((-0.9, 0, 0.42)), E + Vector((-4.2, 0, 0.9)), 0.16, acero)
    esfera(E + Vector((0, 0, 0.62)), 0.75, mat('materia', '#000000', emis='#8ab8ff', fuerza=10), (1.0, 0.65, 0.12), seg=48)
    luz('POINT', E + Vector((0, 0, 1.2)), 200, '#8ab8ff', shadow_soft_size=0.3)
    luz('SUN', E + Vector((0, 0, 50)), 3, '#ffe2c0', mira=E + Vector((-10, 30, 0)))
    luz('AREA', E + Vector((3, -4, 4)), 300, '#ffd8b0', mira=E + Vector((0, 0, 0.5)), size=3)
    return {}

SHOTS = [
    dict(n='a', cam=(0, -75, 8), mira=(0, 0, 0), lens=30),
    dict(n='b', cam=(1000 - 30, -40, 6), mira=(1000, 0, 2), lens=35),
    dict(n='c', cam=(-1000 + 2.2, -4.0, 2.2), mira=(-1000, 0, 0.5), lens=40, dof=4.0),
]
