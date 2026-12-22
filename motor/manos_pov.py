# Manos y brazos en primera persona (MPFB, CC0) para planos POV: un cuerpo sin cabeza cuyos brazos siguen dos objetivos (IK).
#   M = Manos(); M.cuerpo(cam_pos, rumbo); M.mano('R', pos, dedos=dir, palma=dir); M.dedos('R', 'lapiz'|'puno'|'plana'|'agarre'[, otra, k])
# Ejes medidos: hueso wrist -> Y = dirección de los dedos; palma = -X en la derecha y +X en la izquierda; Z = lado del pulgar.
import bpy, bmesh, math
from mathutils import Vector, Matrix
from personas import persona

POSES = {   # flexión (grados) por dedo: (pulgar, índice, corazón, anular, meñique) y por falange
    'plana':  [(5, 5, 5), (4, 6, 4), (4, 6, 4), (5, 7, 5), (6, 8, 6)],
    'relajada': [(12, 12, 10), (18, 24, 14), (24, 30, 18), (28, 34, 20), (32, 36, 22)],
    'lapiz':  [(28, 28, 22), (38, 46, 20), (48, 58, 30), (60, 66, 36), (66, 70, 38)],
    'agarre': [(24, 30, 26), (52, 58, 34), (56, 62, 36), (60, 64, 38), (62, 66, 38)],
    'puno':   [(34, 40, 40), (78, 92, 56), (82, 94, 58), (84, 94, 58), (84, 92, 58)],
}
def base(l, dedos, palma):
    y = Vector(dedos).normalized(); x = Vector(palma) * (-1 if l == 'R' else 1); x = (x - y * x.dot(y)).normalized(); z = x.cross(y)
    return Matrix((x, y, z)).transposed()
class Manos:
    def __init__(s, ropa=('male_elegantsuit01',), piel='middleage_caucasian_male'):
        s.rig = persona('yo', (0, 0, 0), 0.0, sexo=1.0, edad=0.5, peso=0.45, alto=0.6, piel=piel, pelo=None, ropa=list(ropa), brazos=0)
        s.objs = [o for o in bpy.data.objects if o.get('persona') == 'yo']; s.obj = {}
        for o in list(s.objs):   # sin cabeza: la cámara va donde estarían los ojos
            if o.type != 'MESH': continue
            if any(n in o.name for n in ('eyebrow', 'eyelash', 'high-poly', 'teeth', 'tongue')): bpy.data.objects.remove(o); continue
            g = o.vertex_groups.new(name='visible'); g.add([v.index for v in o.data.vertices if abs(v.co.x) > 0.25 and v.co.z > 0.7], 1.0, 'REPLACE')
            m = o.modifiers.new('sin_cabeza', 'MASK'); m.vertex_group = 'visible'
        for l in 'LR':
            e = bpy.data.objects.new(f'mano_{l}', None); bpy.context.scene.collection.objects.link(e); s.obj[l] = e; e.rotation_mode = 'QUATERNION'
            ik = s.rig.pose.bones[f'lowerarm02.{l}'].constraints.new('IK'); ik.target = e; ik.chain_count = 4; ik.iterations = 120
            cr = s.rig.pose.bones[f'wrist.{l}'].constraints.new('COPY_ROTATION'); cr.target = e
    def cuerpo(s, cam, rumbo, atras=0.10, altura=1.70):
        """rumbo: ángulo (rad) hacia el que miras en el plano XY (0 = +Y)."""
        d = Vector((-math.sin(rumbo), math.cos(rumbo), 0))
        s.rig.location = Vector((cam.x, cam.y, cam.z - altura)) - d * atras; s.rig.rotation_euler = (0, 0, rumbo + math.pi)
    def mano(s, l, pos, dedos, palma):
        s.obj[l].location = pos; s.obj[l].rotation_quaternion = base(l, dedos, palma).to_quaternion()
    def dedos(s, l, pose, pose2=None, k=0.0):
        for d in range(5):
            for f in range(3):
                pb = s.rig.pose.bones.get(f'finger{d + 1}-{f + 1}.{l}')
                if not pb: continue
                a = POSES[pose][d][f]
                if pose2: a += (POSES[pose2][d][f] - a) * k
                pb.rotation_mode = 'XYZ'; pb.rotation_euler = (math.radians(a), 0, 0)
    def pinza(s, l):
        """Punto entre la yema del pulgar y la del índice, en coordenadas locales de la muñeca (con la pose actual)."""
        bpy.context.view_layer.update(); b = s.rig.pose.bones
        p = s.rig.matrix_world @ ((b[f'finger1-3.{l}'].tail + b[f'finger2-3.{l}'].tail) / 2)
        w = s.rig.matrix_world @ b[f'wrist.{l}'].matrix
        return w.inverted() @ p
