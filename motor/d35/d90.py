# Portada del vídeo 35: microondas antiguo con la palomitas delante, sobre niebla oscura (#0B1220)
# y luz de recorte ámbar (#F59E0B) por detrás; relleno frío (#38BDF8) muy suave por delante.
from comun import *
import os
AC = os.environ.get('ACENTO', '#F59E0B'); DENTRO = os.environ.get('DENTRO', '#ff8a20')   # ACENTO=#A78BFA DENTRO=#a070ff: versión morada
def build():
    nueva(5); cielo_color('#0B1220', '#05080f', 1.0)
    plano((0, 0, 0), (40, 40), mat('suelo_osc', '#0a0d14', 0.6))
    t = mesa((0, 0, 0), (1.6, 0.8), 0.8)
    modelo('vintage_microwave', (0, 0.1, t), (0, 0, 0), 1.0)
    pal = mat_ruido('palom', '#f0e8d0', '#fffaf0', 30, 0.9, 0.5); random.seed(12)
    for _ in range(45):
        c = Vector((random.uniform(-.75, .15), random.uniform(-.4, -.2), t + 0.02))
        for k in range(4): esfera(c + Vector((random.uniform(-.014, .014), random.uniform(-.014, .014), random.uniform(-.004, .012))), random.uniform(0.009, 0.014), pal, (1, random.uniform(0.8, 1.2), 0.85), seg=10)
    niebla(0.012, '#1a2640', tam=20, aniso=0.6)
    luz('SPOT', (0.6, 1.4, 1.6), 2200, AC, mira=(0, 0.1, 1.05), spot_size=0.45, spot_blend=0.6, shadow_soft_size=0.05)       # recorte ámbar
    luz('SPOT', (-1.0, 1.3, 1.5), 1600, AC, mira=(-0.2, 0.1, 1.05), spot_size=0.45, spot_blend=0.6, shadow_soft_size=0.05)
    luz('AREA', (-1.5, -2.5, 1.8), 60, '#38BDF8', mira=(0, 0, 0.9), size=2.0)        # relleno frío
    luz('POINT', (-0.24, -0.42, t + 0.15), 3, '#ffb060')
    luz('POINT', (-0.12, 0.12, t + 0.17), 90, DENTRO)   # microondas encendido por dentro
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
SHOTS = [dict(n='p', cam=(-1.0, -2.4, 1.2), mira=(-0.48, 0.0, 1.0), lens=42, dof=2.8)]
