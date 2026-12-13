# Nº 15 · Los cuervos que recuerdan caras (Seattle): campus nublado, la persona con la máscara y los cuervos en silueta.
import bpy, math, random
from mathutils import Vector
from lib import *
import lib

def build():
    nueva(15)
    hdri('cambridge', 0.8, rot=0.3)
    plano((0, 0, 0), (400, 400), pbr('leafy_grass', 3)); plano((0, 0, 0.02), (4, 160), pbr('cobblestone_01', 2))
    ladr = pbr('brick_4', 1.2, tinte='#c8a090', nombre='ladr15'); vm = ventanas_mat('v15', '#ffd8a0', 1.5)
    for x, y, w, h in [(-28, 40, 30, 16), (30, 50, 28, 20)]:
        caja((x, y, h / 2), (w, 18, h), ladr); caja((x, y, h + 0.4), (w + 0.6, 18.6, 0.8), pbr('concrete', 2, nombre='cornisa'))
        for i in range(int(w // 3.4)):
            for j in range(int(h // 4)): caja((x - w / 2 + 1.8 + i * 3.4, y - 9.05, 2.5 + j * 4), (1.4, 0.1, 2.2), vm if random.random() < 0.35 else ventanas_mat('v15d', dia=True))
    random.seed(15)
    for i in range(16):
        x = random.choice([-1, 1]) * random.uniform(5, 22)
        modelo(random.choice(['island_tree_02', 'island_tree_03', 'tree_small_02']), (x, random.uniform(-25, 30), 0), (0, 0, random.uniform(0, 6)), random.uniform(2.6, 3.4))
    negro = mat('pluma_n', '#060608', 0.45); pico = mat('pico_n', '#0a0a0a', 0.3)
    vuela = [proto([ave((0, 0, 0), negro, pico, escala=0.55, alas=a, patas=False)], 'cuervo') for a in (0.7, 1.0, 0.85)]
    posado = proto([ave((0, 0, 0), negro, pico, escala=0.5, m_pata=pico)], 'cuervo_p')
    for i in range(22):
        a = random.uniform(0, 6.28); r = random.uniform(2, 9)
        copia(random.choice(vuela), (math.cos(a) * r, math.sin(a) * r + 4, random.uniform(3, 9)), a + math.pi / 2 + random.gauss(0, 0.4))
    for i in range(14):
        copia(posado, (random.uniform(-16, 16), random.uniform(10, 26), random.uniform(5.5, 8.5)), random.uniform(-2.5, -0.6))
    # persona con la máscara (de espaldas / perfil)
    mascara = mat_ruido('mascara', '#7a5a44', '#a88466', 10, 0.7, 0.6)
    persona((0, 0, 0), m_ropa=mat('abrigo', '#20242c', 0.85), mascara=mascara, alto=1.8, rot=math.pi / 2)
    esfera((0, -0.08, 1.66), 0.135, mascara, (1.05, 0.9, 1.25))
    niebla(0.006, '#a8b0b8', 300)
    return {}

SHOTS = [
    dict(n='a', cam=(6, -24, 1.4), mira=(0, 10, 6), lens=24),
    dict(n='b', cam=(1.4, -6.5, 0.9), mira=(0, 0, 3.2), lens=20),
]
