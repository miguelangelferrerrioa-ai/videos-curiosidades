# Boceto de personajes de «El traductor de casas»: el traductor (abrigo largo, sombrero, libreta y linterna) y la dueña (bata, pelo recogido).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *
cam_d.clip_start = 0.01
hdri('moonless_golf', fuerza=0.4, fondo='#0b1018', fondo_fuerza=0.3)
suelo(caja('suelo', (0, 0, -0.02), (6, 6, 0.02), pbr('wood_floor_worn', 2.5, bump=0.5)))
caja('pared', (0, 1.2, 0), (6, 0.02, 2.8), pbr('beige_wall_001', 2.0, tinte='#a9a296', bump=0.3))
from personas import persona
TR = persona('traductor', (-0.45, 0, 0), math.radians(15), sexo=1.0, edad=0.55, peso=0.45, alto=0.65, piel='middleage_caucasian_male',
             pelo='short02', ropa=['male_elegantsuit01', 'shoes02', 'fedora01'])
DU = persona('duena', (0.55, 0.15, 0), math.radians(-20), sexo=0.0, edad=0.75, peso=0.55, alto=0.4, piel='old_caucasian_female',
             pelo='bob02', ropa=['female_casualsuit02', 'shoes01'])
bpy.ops.object.light_add(type='AREA', location=(1.5, -2.0, 2.4)); L = bpy.context.object; L.data.energy = 220; L.data.size = 1.5
L.rotation_euler = (Vector((0, 0, 1.0)) - L.location).to_track_quat('-Z', 'Y').to_euler(); L.data.color = (1, 0.85, 0.7)
bpy.ops.object.light_add(type='AREA', location=(-1.8, 0.9, 2.0)); C = bpy.context.object; C.data.energy = 90; C.data.size = 1.0; C.data.color = (0.6, 0.7, 1.0)
C.rotation_euler = (Vector((0, 0, 1.2)) - C.location).to_track_quat('-Z', 'Y').to_euler()
niebla(0.03, '#8090a8', ancho=8)
PLANOS = dict(boceto=dict(dur=1, cam=lambda k, t: (V(0.0, -3.3, 1.25), V(0.0, 0.1, 0.95), 30), f=4, foco=3.3, mano=0, fija=True, niebla=0.03))
PL = PLANOS[PLANO]
def actualiza(t, k, PL_): pass
renderizar(PLANOS, actualiza)
