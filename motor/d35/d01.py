# Nº 1 · El eco del Big Bang (Penzias y Wilson, 1964): la antena de cuerno de Holmdel en un prado, con palomas en la boca.
from comun import *
def build():
    base('countrytrax_midday', 1.1, rot=0.4, suelo=None)
    plano((0, 0, 0), (400, 400), pbr('leafy_grass', 2.0)); m = mat_ruido('antena', '#b8b8b0', '#d8d8d0', 3, 0.5, 0.1, metal=0.4)
    me = bpy.data.meshes.new('cuerno'); L, b0, b1 = 15, 0.6, 3.0
    vs = [(-b0, 0, -b0), (b0, 0, -b0), (b0, 0, b0), (-b0, 0, b0), (-b1, L, -b1), (b1, L, -b1), (b1, L, b1), (-b1, L, b1)]
    me.from_pydata(vs, [], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); me.update()
    o = bpy.data.objects.new('cuerno', me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m)
    o.location = (0, -6, 4.5); o.rotation_euler = (0.35, 0, 0); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.08
    caja((0, -7.5, 2.5), (2.2, 2.6, 5.0), m); cilindro((0, -6.5, 0.15), 4.5, 0.3, mat('rail', '#4a4a48', 0.5, 0.8), v=64)
    # boca del cuerno: centro aprox. (0, -6 + 15·cos0.35, 4.5 + 15·sin0.35)
    by, bz = -6 + 15 * math.cos(0.35), 4.5 + 15 * math.sin(0.35)
    paloma = mat_ruido('paloma', '#6a6e78', '#9aa0aa', 6, 0.8, 0.2); random.seed(15)
    for k in range(6): ave((random.uniform(-2.2, 2.2), by - 0.8 * math.cos(0.35) + random.uniform(-0.2, 0.2), bz - 3.0 - 0.3 + random.uniform(-0.1, 0.1)), paloma, escala=0.35, rot=random.uniform(0, 6))
SHOTS = [dict(n='a', cam=(16, -18, 3.0), mira=(0, 0, 6), lens=35),
         dict(n='b', cam=(5.0, 22.0, 3.5), mira=(0, 8.0, 7.5), lens=35)]
