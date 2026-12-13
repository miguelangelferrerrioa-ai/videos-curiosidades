# Nº 1 · Lago Natron: lago rojo con el volcán, un pájaro «de piedra» en una rama y flamencos sobre el agua roja.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(1)
    hdri('aarfontein_pan', 0.5, rot=0.9); luz('SUN', (0, 0, 50), 4.0, '#ffd8a8', mira=(-40, 50, 0))
    # lago: costra blanca, agua roja y rosa (algas y sal)
    m = bpy.data.materials.new('natron'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.004; nz.inputs['Detail'].default_value = 12; nz.inputs['Roughness'].default_value = 0.65
    geo = N.new('ShaderNodeNewGeometry'); L.new(geo.outputs['Position'], nz.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); E_ = cr.color_ramp.elements
    E_[0].position = 0.38; E_[0].color = (0.25, 0.02, 0.01, 1); E_[1].position = 0.62; E_[1].color = (0.92, 0.85, 0.78, 1)
    e = E_.new(0.5); e.color = (0.75, 0.18, 0.12, 1); e2 = E_.new(0.56); e2.color = (0.9, 0.5, 0.42, 1)
    L.new(nz.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], b.inputs['Base Color'])
    rr = N.new('ShaderNodeMapRange'); L.new(nz.outputs['Fac'], rr.inputs['Value']); rr.inputs['From Min'].default_value = 0.5; rr.inputs['From Max'].default_value = 0.6; rr.inputs['To Min'].default_value = 0.05; rr.inputs['To Max'].default_value = 0.9
    L.new(rr.outputs['Result'], b.inputs['Roughness'])
    plano((0, 0, 0), (8000, 8000), m)
    volcan = montana((-600, 3200, -20), 1300, 1800, mat_pendiente('lengai', '#b8b0a0', '#4a4440', 0.7, 0.003, 0.5), rugoso=0.12, semilla=5)
    for i, x in enumerate((-3000, 2200, 3600)): montana((x, 3800, -20), 1500, 600, mat_pendiente('esc', '#8a7a68', '#5a4e44', 0.7, 0.003), semilla=i + 30)
    # flamencos
    rosa = mat('flamenco', '#f09090', 0.7); neg = mat('pico1', '#151515', 0.4)
    random.seed(1)
    fl = [proto([ave((0, 0, 0), rosa, neg, escala=1.4, cuello=1.0, m_pata=mat('pata1', '#d07070', 0.6), alas=a)], 'flamenco') for a in (0.0, 0.0, 0.8)]
    for _ in range(320):
        copia(random.choice(fl), (random.uniform(-70, 70), random.uniform(40, 200), 0), random.uniform(0, 6.28), random.uniform(0.9, 1.1))
    # pájaro calcificado en una rama (a x=900)
    P = Vector((900, 0, 0)); costra = pbr('concrete', 0.3, tinte='#f2ece0', nombre='calcita'); plano(P, (60, 60), m)
    rama = modelo('dead_quiver_branch_01', P, (0, 0, 0.3), 4.0); top, _ = cima(rama, 0.85)
    ave(top + Vector((0, 0, -0.02)), costra, costra, escala=0.32, rot=2.2, m_pata=costra)
    luz('AREA', P + Vector((1.5, -2, 2)), 200, '#fff0d8', mira=P + Vector((0, 0.2, 1.2)), size=1.5)
    niebla(0.00006, '#e8c8b0', 9000, 0.3)
    return {}

SHOTS = [
    dict(n='a', cam=(200, -900, 420), mira=(-300, 1200, 0), lens=30),
    dict(n='b', cam=(10, -10, 1.6), mira=(0, 80, 1.5), lens=50),
    dict(n='c', cam=(903, -3, 1.9), mira=(900.0, 0.2, 1.7), lens=50, dof=2.8),
]
