# Personas realistas con MPFB (MakeHuman para Blender, recursos CC0 del «makehuman system assets»).
# Uso en una escena:  from personas import persona
#   p = persona('traductor', (x, y, 0), rz, sexo=1.0, edad=0.6, peso=0.5, alto=0.6, piel='middleage_caucasian_male',
#               pelo='short02', ropa=['male_worksuit01', 'shoes02', 'fedora01'], brazos=70)
# Devuelve el objeto raíz (el esqueleto) para moverlo/girarlo; `brazos` baja los brazos de la pose en A (grados).
import bpy, math
from mathutils import Vector
from bl_ext.user_default.mpfb.services.humanservice import HumanService

def persona(nombre, loc=(0, 0, 0), rz=0.0, sexo=1.0, edad=0.5, peso=0.5, musculo=0.5, alto=0.5, piel=None, pelo=None,
            ropa=(), cejas='eyebrow001', pestanas='eyelashes01', ojos='brown', brazos=65, codos=10):
    info = HumanService._create_default_human_info_dict()
    info['phenotype'].update(gender=sexo, age=edad, weight=peso, muscle=musculo, height=alto)
    info['eyes'] = 'high-poly.mhclo'; info['eyebrows'] = f'{cejas}.mhclo'; info['eyelashes'] = f'{pestanas}.mhclo'
    info['teeth'] = 'teeth_base.mhclo'; info['tongue'] = 'tongue01.mhclo'
    if pelo: info['hair'] = f'{pelo}.mhclo'
    info['clothes'] = [f'{c}.mhclo' for c in ropa]
    if piel: info['skin_mhmat'] = f'{piel}.mhmat'; info['skin_material_type'] = 'ENHANCED_SSS'
    info['eyes_material_type'] = 'PROCEDURAL_EYES'; info['eyes_material_settings'] = {}
    info['alternative_materials'] = {}; info['rig'] = 'default'
    ajustes = HumanService.get_default_deserialization_settings(); ajustes['subdiv_levels'] = 1
    antes = set(bpy.data.objects)
    base = HumanService.deserialize_from_dict(info, ajustes)
    nuevos = [o for o in bpy.data.objects if o not in antes]
    rig = next((o for o in nuevos if o.type == 'ARMATURE'), None)
    raiz = rig or base
    raiz.name = nombre
    if rig:   # de la pose en A a brazos caídos
        k = brazos / 65.0   # 65 = brazos caídos naturales (giro medido: x -40, y ±60, z ∓50)
        for lado, s in (('L', 1), ('R', -1)):
            pb = rig.pose.bones.get(f'upperarm01.{lado}')
            if pb: pb.rotation_mode = 'XYZ'; pb.rotation_euler = (math.radians(-40 * k), math.radians(60 * k * s), math.radians(-50 * k * s))
            pb = rig.pose.bones.get(f'lowerarm01.{lado}')
            if pb: pb.rotation_mode = 'XYZ'; pb.rotation_euler.x = math.radians(codos)
    raiz.location = Vector(loc); raiz.rotation_euler.z = rz
    for o in nuevos:   # que no los toque asentar_todo ni la optimización
        o['persona'] = nombre
    return raiz
