# Reparto de personajes realistas y reutilizables para las historias POV (Cycles). Misma técnica que la dueña (motor/duena.py): MPFB (CC0), piel tallada,
# ojos con córnea y pelo de verdad; la ropa es propia (motor/ropa_persona.py), nunca la de MPFB.
#   En una escena (rápido, ya hecho):  from reparto import trae;  P = trae('vecino')      -> P.rig, P.pose(hueso, x, y, z), P.mirar(lado, arriba), P.parpado(k), P.boca(k), P.pon((x, y), giro)
#   Rehacer uno desde cero:            from reparto import Personaje;  P = Personaje('vecino')
import bpy, math, os, sys, time
import numpy as np
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
AQUI = os.path.dirname(os.path.abspath(__file__)); CASA = os.path.abspath(os.path.join(AQUI, '..', 'personajes')); CACHE = os.environ.get('CACHE_REPARTO', os.path.join(CASA, '_cache'))
V = lambda *a: Vector(a)
def dos(**k): return {p + n.replace('_', '-'): v for n, v in k.items() for p in ('l-', 'r-')}   # mismo rasgo a los dos lados
def asim(d, semilla):   # ninguna cara es simétrica: cada lado un poco distinto, nariz y boca algo descentradas
    g = np.random.default_rng(semilla); d = {k: v * (1 + (g.uniform(-.28, .28) if k[:2] in ('l-', 'r-') else 0)) for k, v in d.items()}; d.update({g.choice(['nose-trans-in', 'nose-trans-out']): .13, g.choice(['mouth-trans-in', 'mouth-trans-out']): .16, g.choice(['l-eye-trans-up', 'r-eye-trans-up']): .14, g.choice(['l-ear-trans-up', 'r-ear-trans-up']): .2}); return d
CAUC, AFRI, ASIA = dict(caucasian=1., african=0., asian=0.), dict(caucasian=0., african=1., asian=0.), dict(caucasian=0., african=0., asian=1.)
CASTANO, NEGRO, CANO, RUBIO, GRIS = ((.085, .046, .026), (.018, .011, .008)), ((.020, .015, .013), (.006, .005, .005)), ((.80, .78, .74), (.36, .34, .32)), ((.42, .27, .13), (.17, .095, .045)), ((.30, .27, .24), (.045, .035, .028))
IRIS = dict(pardo=((.030, .014, .007), (.105, .048, .018), (.070, .030, .012), (.045, .020, .009)), negro=((.012, .006, .004), (.040, .018, .009), (.028, .013, .007), (.018, .009, .006)), verde=((.10, .075, .025), (.16, .19, .10), (.11, .15, .085), (.06, .08, .05)), azul=((.12, .13, .12), (.17, .27, .36), (.12, .21, .30), (.06, .10, .15)), hielo=((.20, .20, .18), (.42, .50, .54), (.34, .43, .49), (.14, .18, .21)))
FICHAS = {
 'vecino': dict(que='El vecino, 55 años: ancho, curtido, barba de días y entradas', nuevo=True, fen=dict(gender=1., age=.76, muscle=.50, weight=.70, height=.52, proportions=.42, race=CAUC), piel='middleage_caucasian_male', arrugas=.62, bulto=.95, parpado=.20, parpado_inf=-4,
    rasgos=asim({'head-age-incr': .35, 'head-square': .30, 'chin-jaw-drop-incr': .35, 'chin-prominent-incr': .2, 'neck-double-incr': .5, 'nose-hump-incr': .55, 'nose-volume-incr': .5, 'nose-scale-vert-incr': .2, 'nose-point-down': .2, 'mouth-upperlip-volume-decr': .55, 'mouth-lowerlip-volume-decr': .3, 'mouth-laugh-lines-in': .4, 'mouth-angles-down': .25, 'eyebrows-trans-down': .45, 'eyebrows-angle-down': .35, 'forehead-nubian-incr': .15, **dos(eye_bag_incr=.65, cheek_volume_incr=.2, eye_eyefold_down=.6, eye_scale_decr=.25, eye_corner2_down=.25, ear_scale_incr=.2, ear_wing_incr=.25)}, 1),
    aj=dict(manchas=70, ojeras=.65, labio=(.42, .27, .24), k_labio=.45, rojez=.75, venas=1.3, satura=.62, tinte=(.90, .86, .84), brillo=-.02, ceja=.30, barba=.20, cuero=.45, tonos=.17, forma_labio=(.0265, .0042, .0085), poros=2.2, rel_labio=1., celda=.22, fino=1.7), iris='verde', pelo=dict(tipo='corto', n=46000, color=((.060, .040, .028), (.014, .009, .006)), mezcla=.8, largo=.036, lados=.016, frente=-.010, entradas=.022, peina='atras', alza=.30, ior=1.36), ceja=dict(n=460, color=CASTANO, r=.00005, largo=1.15, caos=.30), barba=dict(n=26000, largo=.0026, color=((.085, .062, .048), (.016, .011, .008)), mezcla=.8)),
 'joven': dict(que='La joven, 25 años: melena oscura y larga, con pecas', nuevo=True, fen=dict(gender=0., age=.49, muscle=.42, weight=.40, height=.52, proportions=.52, cupsize=.35, firmness=.5, race=CAUC), piel='young_caucasian_female', arrugas=.07, bulto=.45, parpado=.60, parpado_inf=-10, iris_k=1.05,
    rasgos=asim({'head-oval': .5, 'nose-scale-horiz-decr': .15, 'nose-hump-incr': .22, 'nose-volume-incr': .15, 'chin-triangle': .12, 'chin-prominent-incr': .15, 'mouth-lowerlip-volume-incr': .1, 'mouth-angles-down': .08, 'eyebrows-trans-down': .30, 'forehead-scale-vert-decr': .3, **dos(cheek_bones_incr=.35, cheek_volume_decr=.25, eye_bag_incr=.15, eye_eyefold_down=.30, eye_scale_decr=.18, eye_push1_in=.2, ear_wing_decr=.9, ear_scale_decr=.3)}, 2),
    aj=dict(manchas=18, pecas=260, ojeras=.34, labio=(.66, .37, .34), k_labio=.50, rojez=.6, venas=.3, satura=.74, tinte=(.92, .87, .85), cj=(.0125, .0050, .0040), ceja=.30, cuero=.7, tonos=.10, forma_labio=(.0255, .0070, .0125), poros=1.5, rel_labio=.35, celda=.12, fino=2.1), iris='pardo', pelo=dict(tipo='largo', n=62000, color=((.052, .027, .016), (.016, .009, .006)), mezcla=.6, largo=.34, frente=-.010, raya=.010, ior=1.36), ceja=dict(n=440, color=CASTANO, r=.000040, largo=.85, caos=.26)),
 'abuelo': dict(que='El abuelo, 80 años: calvo con pelo a los lados y cejas pobladas', fen=dict(gender=1., age=.96, muscle=.28, weight=.42, height=.44, proportions=.4, race=CAUC), piel='old_caucasian_male', arrugas=1.0, bulto=1.0,
    rasgos={'head-age-incr': .8, 'head-fat-decr': .35, 'head-rectangular': .3, 'nose-scale-vert-incr': .3, 'nose-volume-incr': .45, 'nose-hump-incr': .3, 'chin-prominent-incr': .3, 'mouth-upperlip-volume-decr': .6, 'mouth-lowerlip-volume-decr': .4, 'mouth-laugh-lines-in': .5, 'neck-double-incr': .45, **dos(ear_scale_incr=.4, ear_lobe_incr=.6, cheek_volume_decr=.6, eye_bag_incr=.7, eye_eyefold_down=.65, eye_corner2_down=.3)},
    aj=dict(manchas=120, ojeras=.85, labio=(.47, .30, .27), k_labio=.45, rojez=.8, venas=1.0, satura=.55, ceja=.10, cuero=.10, tinte=(.93, .90, .88)), iris='azul', pelo=dict(tipo='corto', n=9000, color=CANO, mezcla=.35, largo=.026, lados=.026, calva=True, peina='atras', alza=.25), ceja=dict(n=380, color=CANO, r=.00006, largo=1.5, caos=.40)),
 'nina': dict(que='La niña, 9 años: pelo castaño claro, con raya al lado y pecas', nuevo=True, fen=dict(gender=0., age=.175, muscle=.45, weight=.40, height=.5, proportions=.5, cupsize=.0, firmness=.5, race=CAUC), piel='young_caucasian_female2', arrugas=.0, bulto=.30, parpado=.90, parpado_inf=-10, iris_k=1.16,
    rasgos=asim({'head-oval': .2, 'nose-volume-incr': .1, 'eyebrows-trans-down': .2, 'forehead-scale-vert-decr': .25, **dos(cheek_volume_incr=.12, ear_wing_decr=.9, ear_scale_decr=.3, eye_scale_decr=.60, eye_eyefold_down=.3, eye_push1_in=.30)}, 3),
    aj=dict(manchas=5, pecas=170, ojeras=.28, labio=(.74, .47, .42), k_labio=.60, rojez=.55, venas=.3, satura=.72, tinte=(.95, .90, .88), cj=(.0128, .0040, .0032), ceja=.14, cuero=.6, tonos=.08, forma_labio=(.0225, .0060, .0105), poros=.9, rel_labio=.20, celda=.10, fino=2.4), iris='azul', pelo=dict(tipo='largo', n=60000, color=((.20, .115, .058), (.075, .040, .021)), mezcla=.6, largo=.21, frente=-.010, raya=.022, ior=1.38), ceja=dict(n=300, color=((.12, .07, .035), (.05, .03, .016)), r=.000034, largo=.75, caos=.26)),
 'trajeado': dict(que='El hombre del traje, 50 años: alto, chupado y pálido, repeinado', nuevo=True, fen=dict(gender=1., age=.72, muscle=.36, weight=.22, height=.61, proportions=.5, race=CAUC), piel='middleage_caucasian_male', arrugas=.62, bulto=.9, parpado=.16, parpado_inf=-4,
    rasgos=asim({'head-age-incr': .3, 'head-fat-decr': .7, 'head-scale-vert-incr': .3, 'head-rectangular': .3, 'nose-scale-horiz-decr': .35, 'nose-hump-incr': .6, 'nose-scale-vert-incr': .3, 'nose-point-down': .3, 'chin-width-decr': .3, 'chin-height-incr': .25, 'chin-cleft-incr': .4, 'mouth-upperlip-volume-decr': .75, 'mouth-lowerlip-volume-decr': .5, 'mouth-scale-horiz-incr': .3, 'mouth-angles-down': .3, 'mouth-laugh-lines-in': .4, 'eyebrows-trans-down': .5, 'eyebrows-angle-down': .4, 'forehead-temple-decr': .5, **dos(cheek_bones_incr=.8, cheek_volume_decr=.9, cheek_inner_decr=.6, eye_push1_in=.55, eye_bag_incr=.55, eye_eyefold_down=.45, eye_scale_decr=.15, ear_scale_incr=.25)}, 4),
    aj=dict(manchas=45, ojeras=.95, labio=(.38, .27, .25), k_labio=.5, rojez=.5, venas=1.2, satura=.50, tinte=(.88, .86, .86), ceja=.32, cuero=.75, barba=.14, tonos=.14, forma_labio=(.0280, .0036, .0075), poros=2.0, rel_labio=1., celda=.22, fino=1.7), iris='hielo', pelo=dict(tipo='corto', n=50000, color=NEGRO, mezcla=.5, largo=.085, lados=.045, frente=-.006, entradas=.018, peina='atras', alza=.04, brillo=.24, ior=1.42), ceja=dict(n=460, color=NEGRO, r=.000048, largo=1.05, caos=.30), barba=dict(n=14000, largo=.0009, color=NEGRO, mezcla=.6)),
 'amigo': dict(que='El amigo, 30 años: negro, rapado y con barba corta', fen=dict(gender=1., age=.52, muscle=.62, weight=.52, height=.56, proportions=.6, race=AFRI), piel='young_african_male', arrugas=.05, bulto=.30,
    rasgos={'head-oval': .3, 'chin-width-incr': .2, 'nose-scale-horiz-incr': .1, 'mouth-lowerlip-volume-incr': .1, **dos(cheek_bones_incr=.25, eye_eyefold_down=.15)},
    aj=dict(manchas=10, ojeras=.15, labio=(.22, .115, .10), k_labio=.40, rojez=.15, venas=.0, satura=.66, tinte=(1.30, 1.24, 1.20), brillo=-.02, ceja=.75, cuero=.88, barba=.72), iris='negro', pelo=dict(tipo='rapado', n=60000, color=NEGRO, mezcla=.5, largo=.0045, frente=-.004), ceja=dict(n=480, color=NEGRO, r=.000055, largo=.85), barba=dict(n=22000, largo=.0042, color=NEGRO, mezcla=.5, rizo=True)),
}
TUERCE = float(os.environ.get('TUERCE', 1))
def nrm(a): return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
def lerp(a, b, k): return a + (b - a) * k
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)

def _clase():
    bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
    import duena; from duena import Duena, HumanService, LocationService, coords, curvas, mat_pelo
    from ropa_persona import viste
    class Personaje_(Duena):
        def __init__(s, nombre, ropa=True):
            f = s.f = FICHAS[nombre]; s.nombre = nombre; antes = set(bpy.data.objects), set(bpy.data.materials), set(bpy.data.meshes), set(bpy.data.hair_curves); t0 = time.time()
            duena.RASGOS = f['rasgos']; duena.FUERZA = .56 * f['arrugas']; duena.CACHE = os.path.join(CACHE, nombre); os.makedirs(duena.CACHE, exist_ok=True); duena.AJ.update(dict(bulto=f['bulto'], iris_rel=True, moteado=.35 + .65 * f['arrugas'], tono=tuple(q * .8 for q in f['pelo']['color'][1])), **f['aj'])
            s._cuerpo(HumanService); rb = s.rig.data.bones; co = s.co = coords(s.base); g = s.base.vertex_groups['body'].index; s.enc = np.array([any(q.group == g for q in v.groups) for v in s.base.data.vertices]); mz = rb['jaw'].tail_local.z
            s.L = L = dict(ojo=tuple(rb['eye.L'].head_local), boca_z=(rb['oris05'].tail_local.z + rb['oris05'].head_local.z) / 2 - .0005, nariz_z=rb['levator06.L'].head_local.z + .002, ment_z=mz, oreja_y=rb['jaw'].head_local.y, boca_x=rb['levator04.L'].tail_local.x * 1.025, esc=(mz - .156) / 1.17); s.K = K = (L['ojo'][2] - mz) / .1089; s.K2 = (float(co[s.enc][:, 2].max()) - L['ojo'][2]) / .107
            if f.get('nuevo'):   # la línea entre los labios se mide en la malla: el punto más hundido entre los dos labios
                bl = BVHTree.FromPolygons([Vector(map(float, c)) for c in co], [tuple(p.vertices) for p in s.base.data.polygons if all(s.enc[i] for i in p.vertices)]); zz = np.arange(L['nariz_z'] - .010 * K, L['ment_z'] + .018 * K, -.0004); yy = []
                for z_ in zz: h = [bl.ray_cast(V(x_, -.5, z_), V(0, 1, 0), .9)[0] for x_ in (-.004, .004)]; yy.append(np.mean([q.y for q in h if q is not None]) if any(q is not None for q in h) else 9)
                yy = np.array(yy); m_ = 5; hund = [yy[i] - max(yy[max(0, i - 24):i].min(), yy[i + 1:i + 25].min()) if m_ < i < len(yy) - m_ and abs(zz[i] - L['boca_z']) < .013 * K else -1 for i in range(len(yy))]; zb_ = float(zz[int(np.argmax(hund))]); print('LABIOS', nombre if 'nombre' in dir() else '', round(L['boca_z'], 4), '->', round(zb_, 4), 'hundido', round(float(max(hund)), 4), flush=True)
                if max(hund) > .001 and abs(zb_ - L['boca_z']) < .02: L['boca_z'] = zb_
            sk = os.path.join(LocationService.get_user_data(), 'skins'); L['tex'] = next(os.path.join(sk, f['piel'], q) for q in os.listdir(os.path.join(sk, f['piel'])) if q.endswith('.png')); L['tex_pelo'] = os.path.join(sk, 'old_caucasian_female', 'old_lightskinned_female_diffuse.png')
            print('MARCAS', nombre, 'K', round(K, 3), {k: v for k, v in L.items() if 'tex' not in k}, 'alto', co[s.enc][:, 2].max(), flush=True)
            if os.environ.get('SOLO_ROPA'): s.capas = []; s.prendas = viste(s, nombre); s.base.hide_render = True; return   # probar la ropa sin esperar a la piel
            s.fs = duena.mapas(s.base, L); print('T mapas', round(time.time() - t0, 1), flush=True)
            if os.environ.get('SOLO_MAPAS'): return
            s.piel = duena.mat_piel(s.fs); s.base.data.materials.clear(); s.base.data.materials.append(s.piel)
            for p in s.base.data.polygons: p.use_smooth = True
            s._dentro(co, L, K); s._malla(); s._ojos(); s._colores(f); s.capas = s._cabeza_bvh()
            if f['pelo']['tipo'] == 'largo': s._orejas(); s.capas = [s.bvh_sin]
            k_ = f.get('parpado', .10); [s.pose(f'orbicularis03.{l}', 30 * k_) or s.pose(f'orbicularis04.{l}', -f.get('parpado_inf', 12 * k_)) for l in 'LR']
            if ropa: s.prendas = viste(s, nombre)
            s._pelo(); s._cejas()
            if f.get('nuevo'): s._pestanas()
            if f.get('barba'): s._barba(f['barba'])
            for o in set(bpy.data.objects) - antes[0]: o['persona'] = nombre; o.name = o.name.replace('duena', nombre) if 'duena' in o.name else f'{nombre}_{o.name}'
            for q in (set(bpy.data.materials) - antes[1]) | (set(bpy.data.meshes) - antes[2]) | (set(bpy.data.hair_curves) - antes[3]): q.name = q.name.replace('duena', nombre) if 'duena' in q.name else f'{nombre}_{q.name}'
            print('T total', round(time.time() - t0, 1), flush=True)
        def _cuerpo(s, HS):
            f = s.f; info = HS._create_default_human_info_dict(); info['phenotype'].update(f['fen']); info['targets'] = [dict(target=k, value=v) for k, v in f['rasgos'].items()]
            info['eyes'] = 'high-poly.mhclo'; info['eyelashes'] = 'eyelashes01.mhclo'; info['teeth'] = 'teeth_base.mhclo'; info['tongue'] = 'tongue01.mhclo'; info['skin_mhmat'] = f['piel'] + '.mhmat'; info['skin_material_type'] = 'ENHANCED_SSS'; info['eyes_material_type'] = 'PROCEDURAL_EYES'; info['alternative_materials'] = {}; info['rig'] = 'default'
            aj = HS.get_default_deserialization_settings(); aj['subdiv_levels'] = 1; antes = set(bpy.data.objects); s.base = HS.deserialize_from_dict(info, aj); nuevos = [o for o in bpy.data.objects if o not in antes]; s.rig = next(o for o in nuevos if o.type == 'ARMATURE')
            for pb in s.rig.pose.bones: pb.rotation_mode = 'XYZ'
            for l, q in (('L', 1), ('R', -1)): s.pose(f'upperarm01.{l}', -40, 60 * q, -50 * q)
            def gira(h, eje, g): bpy.context.view_layer.update(); b = s.rig.pose.bones[h]; T = Matrix.Translation(b.head); b.matrix = T @ Matrix.Rotation(math.radians(g), 4, eje) @ T.inverted() @ b.matrix; bpy.context.view_layer.update()
            bpy.context.view_layer.update(); pb = s.rig.pose.bones   # postura natural: pies a la anchura de la cadera y brazos caídos cerca del cuerpo
            for l, q in (('L', 1), ('R', -1)):
                a, b = pb[f'upperleg01.{l}'].head, pb[f'foot.{l}'].head; g = math.degrees(math.atan2(abs(b.x) - abs(a.x) * .92, a.z - b.z)); gira(f'upperleg01.{l}', 'Y', g * q); gira(f'foot.{l}', 'Y', -g * q); ho = pb[f'shoulder01.{l}'].tail.copy()
                for h, fin, sep in ((f'upperarm01.{l}', f'lowerarm01.{l}', .050), (f'lowerarm01.{l}', f'wrist.{l}', .068)): a, b = pb[h].head, pb[fin].head; g = math.degrees(math.atan2(abs(b.x) - abs(a.x), a.z - b.z) - math.atan2(abs(ho.x) + sep * f.get('brazos', 1.) - abs(a.x), a.z - b.z)); gira(h, 'Y', g * q)
                for h, g in ((f'lowerarm01.{l}', -17), (f'lowerarm02.{l}', -26), (f'wrist.{l}', -11)): gira(h, (pb[f'wrist.{l}'].head - pb[f'lowerarm01.{l}'].head).normalized(), g * q * TUERCE)   # palmas hacia el muslo
                # dedos relajados: algo doblados hacia la palma y más juntos
                w_ = pb[f'wrist.{l}'].head.copy(); i_, m_ = pb[f'finger2-1.{l}'].head.copy(), pb[f'finger5-1.{l}'].head.copy(); lar = (m_ - i_).normalized(); no = lar.cross((i_ + m_) / 2 - w_).normalized(); no = no if no.dot(pb[f'finger1-3.{l}'].tail - w_) > 0 else -no; med = (pb[f'finger3-3.{l}'].tail - pb[f'finger3-1.{l}'].head).normalized()
                for d_, dob in ((2, (3, 6, 3)), (3, (6, 8, 4)), (4, (8, 10, 5)), (5, (10, 11, 5)), (1, (0, 3, 6))):
                    if d_ > 1: v_ = (pb[f'finger{d_}-3.{l}'].tail - pb[f'finger{d_}-1.{l}'].head); v_ = (v_ - no * v_.dot(no)).normalized(); mm = (med - no * med.dot(no)).normalized(); an_ = math.degrees(math.atan2(no.dot(v_.cross(mm)), v_.dot(mm))); gira(f'finger{d_}-1.{l}', no, an_ * .62)
                    for j_, g_ in enumerate(dob, 1):
                        if g_: h_ = f'finger{d_}-{j_}.{l}'; v_ = (pb[h_].tail - pb[h_].head).normalized(); ej_ = v_.cross(no if d_ > 1 else lar).normalized(); gira(h_, ej_, g_)
                print('POSTURA', l, 'muñeca', tuple(round(x, 3) for x in pb[f'wrist.{l}'].head), 'pie', tuple(round(x, 3) for x in pb[f'foot.{l}'].head))
            s.P = {n: next((o for o in nuevos if n in o.name), None) for n in ('eyelashes', 'high-poly', 'teeth', 'tongue')}
        def _dentro(s, co, L, K):   # interior de la boca (carne oscura) y manos
            bv = BVHTree.FromPolygons([Vector(map(float, c)) for c in co], [tuple(p.vertices) for p in s.base.data.polygons if all(s.enc[i] and co[i][2] > L['ment_z'] - .02 for i in p.vertices)]); den = np.zeros(len(co), np.float32); lab = float(min(co[s.enc & (np.abs(co[:, 0]) < .004) & (np.abs(co[:, 2] - L['boca_z']) < .012 * K)][:, 1]))
            for i in np.nonzero(s.enc & (np.abs(co[:, 0]) < .036 * K) & (np.abs(co[:, 2] - L['boca_z']) < .034 * K) & (co[:, 1] > lab + .003))[0]:
                q = Vector(map(float, co[i])); den[i] = float(bv.ray_cast(q - V(0, .0012, 0), V(0, -1, 0), .08)[0] is not None and abs(q.z - L['boca_z']) < .030 * K and q.z < L['nariz_z'] + .002)
            wx = s.rig.data.bones['wrist.L'].head_local.x; mano = sm(wx - .11, wx - .05, np.abs(co[:, 0])) * min(1, .25 + s.f['arrugas'])
            for n, v in (('dentro', den), ('mano', mano.astype(np.float32))): d = s.base.data.attributes.new(n, 'FLOAT', 'POINT'); d.data.foreach_set('value', v)
        def _malla(s):
            b = s.base; su = next(m for m in b.modifiers if m.type == 'SUBSURF'); su.levels = 0; su.render_levels = 4; wx = s.rig.data.bones['wrist.L'].head_local.x; mu_ = np.array(s.rig.data.bones['wrist.L'].head_local); ej = mu_ - np.array(s.rig.data.bones['lowerarm01.L'].head_local); ej /= np.linalg.norm(ej)   # la mano entera, con su pulgar
            g = b.vertex_groups.new(name='visible'); s.visible = set(int(i) for i in np.nonzero(s.enc & ((s.co[:, 2] > s.L['ment_z'] - .136) & (np.abs(s.co[:, 0]) < .15) | (((np.abs(s.co) * [1, 0, 0] + s.co * [0, 1, 1] - mu_) @ ej > -.05) & (np.abs(s.co[:, 0]) > wx * .72))))[0]); g.add(list(s.visible), 1, 'REPLACE')
            mk = b.modifiers.new('solo_visible', 'MASK'); mk.vertex_group = 'visible'; mk.threshold = .5; b.modifiers.move(len(b.modifiers) - 1, 1)
            t = bpy.data.textures.new('altura', 'IMAGE'); t.image = bpy.data.images.load(s.fs[0], check_existing=True); t.image.colorspace_settings.name = 'Non-Color'; t.extension = 'EXTEND'; d = b.modifiers.new('arrugas', 'DISPLACE'); d.texture = t; d.texture_coords = 'UV'; d.mid_level = .5; d.strength = .003
        def _cabeza_bvh(s): s.bvh = BVHTree.FromPolygons([Vector(map(float, c)) for c in s.co], [tuple(p.vertices) for p in s.base.data.polygons if all(s.enc[i] and s.co[i][2] > s.L['ment_z'] - .10 and abs(s.co[i][0]) < .14 for i in p.vertices)]); L, K = s.L, s.K; ore = (np.abs(s.co[:, 0]) > .062 * K) & (np.abs(s.co[:, 1] - L['oreja_y'] - .004) < .040 * K) & (s.co[:, 2] < L['ojo'][2] + .030 * K) & (s.co[:, 2] > L['ojo'][2] - .055 * K); s.bvh_sin = BVHTree.FromPolygons([Vector(map(float, c)) for c in s.co], [tuple(p.vertices) for p in s.base.data.polygons if all(s.enc[i] and not ore[i] and s.co[i][2] > L['ment_z'] - .10 and abs(s.co[i][0]) < .14 for i in p.vertices)]); return [s.bvh]
        def _colores(s, f):
            viejo = f['arrugas'] > .8
            nuevo = f.get('nuevo'); esc_ = .8 if nuevo else 1.
            for m in bpy.data.materials:
                if not m.use_nodes or not m.name.startswith('duena'): continue
                for n in m.node_tree.nodes:
                    if n.type == 'VALTORGB' and len(n.color_ramp.elements) == 9:
                        e = n.color_ramp.elements
                        for i, c in zip((2, 3, 4, 5), IRIS[f['iris']]): e[i].color = (*(np.array(c) * esc_), 1)
                        e[6].color = (*(np.array(IRIS[f['iris']][3]) * .5 + .12), 1); e[7].color = (.72, .68, .63, 1) if not viejo else (.70, .64, .57, 1); e[8].color = (.64, .47, .41, 1)
                        if nuevo:   # blanco del ojo que no es blanco, pupila más abierta y sombra del párpado de arriba
                            e[7].color = (.50, .455, .41, 1); e[8].color = (.50, .34, .29, 1); e[2].position = .0029 / .0128; e[1].position = .0026 / .0128; [setattr(e[i_], 'position', min(.99, e[i_].position * f.get('iris_k', 1))) for i_ in range(7, 0, -1)]; T, Lk = m.node_tree.nodes, m.node_tree.links; bs = T['Principled BSDF']; sal = bs.inputs['Base Color'].links[0].from_socket; tc = T.new('ShaderNodeTexCoord'); sx = T.new('ShaderNodeSeparateXYZ'); Lk.new(tc.outputs['Object'], sx.inputs[0]); mr = T.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = -.001; mr.inputs['From Max'].default_value = .0068; mr.inputs['To Min'].default_value = 1; mr.inputs['To Max'].default_value = .22; Lk.new(sx.outputs[2], mr.inputs['Value']); mm = T.new('ShaderNodeMixRGB'); mm.blend_type = 'MULTIPLY'; mm.inputs[0].default_value = 1; Lk.new(sal, mm.inputs[1]); Lk.new(mr.outputs[0], mm.inputs[2]); Lk.new(mm.outputs[0], bs.inputs['Base Color'])
                    if n.type == 'MIX_RGB' and 'globo' in m.name or n.type == 'MIX_RGB' and abs(n.inputs[2].default_value[0] - .42) < 1e-3 and abs(n.inputs[2].default_value[1] - .06) < 1e-3: n.inputs[2].default_value = (.42, .06, .04, 1) if viejo else (.60, .34, .29, 1)
                    if 'diente' in m.name and n.type == 'VALTORGB' and not viejo: n.color_ramp.elements[0].color = (.42, .34, .24, 1); n.color_ramp.elements[1].color = (.62, .55, .44, 1)
                    if nuevo and 'cornea' in m.name and n.type == 'BUMP': n.inputs['Distance'].default_value = .000006
                    if 'pestana' in m.name and n.type == 'BSDF_PRINCIPLED': n.inputs['Base Color'].default_value = (.02, .014, .011, 1) if not viejo else (.12, .10, .08, 1)
        # ---------- pelo ----------
        def _raices_pelo(s, n, rng, p):
            D = np.load(s.fs[3], allow_pickle=True).item(); M = D['m']; K, L, R = s.K, s.L, duena.RES
            def en_pelo(P, u, nn, r):
                y = np.clip(((u[:, 1] * R - D['y0']) / 4).astype(int), 0, M.shape[0] - 1); x = np.clip(((u[:, 0] * R - D['x0']) / 4).astype(int), 0, M.shape[1] - 1); a = np.abs(P[:, 0]) / K; r1 = r.normal(0, 1, len(P)); z = P[:, 2] - L['ojo'][2]; z = np.where(z > 0, z / s.K2, z / K); yo = (P[:, 1] - L['oreja_y']) / K
                lin = .073 + p.get('frente', 0) - .020 * sm(.022, .062, a) + p.get('entradas', 0) * np.exp(-((a - .036) / .015) ** 2) + .0035 * r1; sien = (a > .058) & (z > .002 + .004 * r1) & (yo > -.028 + .005 * r1) & (yo < .01); ok = (M[y, x] > .25 + .6 * r.random(len(P))) | (z > lin) | sien; ok &= ~((yo < -.030) & (a < .060) & (z < lin)) & ~((yo < -.03) & (z < .012)) & (z > lerp(-.004, -.078, sm(.0, .062, yo)) + .003 * r1)
                if p.get('calva'): ok &= z < .040 + .012 * sm(-.02, .05, yo) + .004 * r1
                return ok
            P, N = s.raices(int(n * 3.2), rng, en_pelo); fuera = np.sign(((P - np.array([0, L['oreja_y'], L['ojo'][2]])) * N).sum(1))[:, None]; return P[:n], (N * fuera)[:n]
        def _crece(s, P, N, t, largo, pasos, peina, caida, hueco, rng, capas, ruido=.05, pega=0., suelta=-9.):   # hace crecer cada pelo paso a paso, sin atravesar cabeza ni ropa
            q = P.copy(); out = [q.copy()]; h = (largo / (pasos - 1))[:, None]; t = nrm(t)
            for j in range(1, pasos):
                u = j / (pasos - 1); t = nrm(t + peina(q, u) + np.array([0, 0, -1.]) * caida(u) + rng.normal(0, ruido, t.shape)); q = q + t * h
                for b, extra in capas:
                    lim = hueco * min(1, u * 5 + .12) + extra
                    for i in range(len(q)):
                        r = b.find_nearest(q[i], .12 if pega and b is s.bvh_sin else .05)
                        if r[0] is None: continue
                        n = r[1]; d = (q[i][0] - r[0][0]) * n[0] + (q[i][1] - r[0][1]) * n[1] + (q[i][2] - r[0][2]) * n[2]
                        if d < lim[i]: q[i] += np.array(n) * (lim[i] - d)
                        elif pega and b is s.bvh_sin and q[i][2] > suelta: q[i] -= np.array(n) * (d - lim[i]) * pega
                d_ = q - out[-1]; t = nrm(.35 * t + .65 * nrm(d_)); q = out[-1] + nrm(d_) * h; out.append(q.copy())
            return np.stack(out, 1)
        def _mechones(s, H, cuantos, fuerza, rng):   # junta las puntas en mechones, que es lo que hace que parezca pelo y no peluche
            P = H[:, 0]; g = rng.choice(len(P), min(cuantos, len(P)), replace=False); kd = KDTree(len(g)); [kd.insert(P[i], k) for k, i in enumerate(g)]; kd.balance(); ci = g[np.array([kd.find(p)[1] for p in P])]; u = np.linspace(0, 1, H.shape[1])[None, :, None]; dif = H - H[ci]; k = fuerza * sm(0, .8, u) * rng.uniform(.5, 1, (len(P), 1, 1)); return H - dif * k
        def _orejas(s):   # bajo la melena la oreja va pegada al cráneo, para que el pelo no haga bulto
            L, K, c = s.L, s.K, s.co; ore = s.enc & (np.abs(c[:, 0]) > .058 * K) & (np.abs(c[:, 1] - L['oreja_y'] - .004) < .040 * K) & (c[:, 2] < L['ojo'][2] + .030 * K) & (c[:, 2] > L['ojo'][2] - .055 * K); D = np.zeros_like(c); S_ = np.sign(c[:, 0])
            for i in np.nonzero(ore)[0]:
                h = s.bvh_sin.find_nearest(V(*c[i]), .08)
                if h[0] is None: continue
                n = h[1] if h[1].x * S_[i] > 0 else -h[1]; d = (V(*c[i]) - h[0]).dot(n)
                if d > .002: D[i] = np.array(n) * -(d - .002) * .88
            print('OREJAS', int((np.abs(D).sum(1) > 0).sum()), round(float(np.linalg.norm(D, axis=1).max()), 4)); me = s.base.data; bl = [k.data for k in me.shape_keys.key_blocks] if me.shape_keys else []; a = np.empty(len(c) * 3, np.float32)
            for q in [me.vertices, *bl]: q.foreach_get('co', a); q.foreach_set('co', (a.reshape(-1, 3) + D).astype(np.float32).ravel())
            me.update(); s.co = c + D
        def _llena(s, H, PT, rng, lado=None):   # solo crecen los pelos guía; los demás siguen a sus tres vecinos (como en cine) y sale en segundos
            G = len(H)
            if len(PT) <= G: return H
            cl = lambda Q: Q + (np.stack([lado(Q) * .06, 0 * Q[:, 0], 0 * Q[:, 0]], 1) if lado else 0); kg, ka = cl(H[:, 0]), cl(PT[G:]); kd = KDTree(G); [kd.insert(q, i) for i, q in enumerate(kg)]; kd.balance(); ix = np.array([[q[1] for q in kd.find_n(p, 3)] for p in ka]); w = rng.random((len(ka), 3)) ** 3 * np.array([1.6, 1, .7]); w /= w.sum(1)[:, None]; D = H - H[:, :1]
            return np.concatenate([H, PT[G:, None] + (D[ix] * w[:, :, None, None]).sum(1) * rng.uniform(.86, 1.05, (len(ka), 1, 1))])
        def _peinado(s, H, N, niveles, rng, rizo=0.):   # mechones dentro de mechones: cada nivel junta puntas, separa el mechón de los vecinos y le da su propia onda y su tono
            P = H[:, 0]; n, m = H.shape[:2]; u = np.linspace(0, 1, m)[None, :, None]; tono = np.zeros(n); tot = 0
            for q, (cuantos, fuerza, sep) in enumerate(niveles):
                g = rng.choice(n, min(cuantos, n), replace=False); kd = KDTree(len(g)); [kd.insert(P[i], k) for k, i in enumerate(g)]; kd.balance(); cu = np.array([kd.find(p + rng.normal(0, .0016 * s.K, 3))[1] for p in P]); ci = g[cu]; k = fuerza * sm(.02, .75, u) * rng.uniform(.45, 1, (n, 1, 1)); H = H - (H - H[ci]) * k
                o = rng.normal(0, 1, (len(g), 3)); o -= N[g] * (o * N[g]).sum(1)[:, None]; o = nrm(o) * rng.uniform(.3, 1, (len(g), 1)) + N[g] * rng.uniform(0, 1.1, (len(g), 1)); fa, fr = rng.uniform(0, 6.28, (len(g), 1, 1)), rng.uniform(3.5, 7.5, (len(g), 1, 1)); on = nrm(rng.normal(0, 1, (len(g), 1, 3)))
                H = H + (o[cu][:, None] * sep * s.K * sm(.05, .9, u)) + on[cu] * (np.sin(u * fr[cu] + fa[cu]) - np.sin(fa[cu])) * sep * s.K * (.45 + rizo) * sm(.05, .6, u); pe = 1 / (q + 1.4); tono += rng.normal(0, 1, len(g))[cu] * pe; tot += pe ** 2
            return H, np.clip(.5 + .24 * tono / math.sqrt(tot), 0, 1)
        def _tinte(s, m):   # raíz más oscura, puntas aclaradas y cada mechón con su tono
            T, Lk = m.node_tree.nodes, m.node_tree.links; h = next(q for q in T if q.type == 'BSDF_HAIR_PRINCIPLED'); rp = next(q for q in T if q.type == 'VALTORGB'); inf = next(q for q in T if q.type == 'HAIR_INFO'); at = T.new('ShaderNodeAttribute'); at.attribute_name = 'tono'; mx = T.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; a1 = T.new('ShaderNodeMath'); a1.operation = 'MULTIPLY'; a1.inputs[1].default_value = .42; Lk.new(inf.outputs['Random'], a1.inputs[0]); Lk.new(at.outputs['Fac'], mx.inputs[0]); mx.inputs[1].default_value = .58; Lk.new(a1.outputs[0], mx.inputs[2]); Lk.new(mx.outputs[0], rp.inputs[0])
            it = T.new('ShaderNodeValToRGB'); e = it.color_ramp.elements; e[0].color = (.42, .40, .40, 1); e[1].position = .30; e[1].color = (.95, .95, .95, 1); q = e.new(1.0); q.color = (1.30, 1.22, 1.12, 1); Lk.new(inf.outputs['Intercept'], it.inputs[0]); mm = T.new('ShaderNodeMixRGB'); mm.blend_type = 'MULTIPLY'; mm.inputs[0].default_value = 1; Lk.new(rp.outputs[0], mm.inputs[1]); Lk.new(it.outputs[0], mm.inputs[2]); Lk.new(mm.outputs[0], h.inputs['Color']); h.inputs['Random Roughness'].default_value = .5
        def _pelo(s):
            p = s.f['pelo']; rng = np.random.default_rng(3); K = s.K; PT, NT = s._raices_pelo(p['n'], rng, p); G_ = len(PT) if p['tipo'] == 'rapado' else min(len(PT), 6500 if p['tipo'] == 'largo' else 9000); P, N = PT[:G_], NT[:G_]; n = len(P); print('PELO', s.nombre, len(PT), n, flush=True); C = np.array([0, s.L['oreja_y'] + .02 * K, s.L['ojo'][2] + .02 * K]); a = np.abs(P[:, 0]) / K; z = (P[:, 2] - s.L['ojo'][2]) / s.K2; lado = sm(.045, .066, a) * sm(.085, .055, z); atras = sm(.03, .07, (P[:, 1] - s.L['oreja_y']) / K); lado = np.maximum(lado, atras * sm(.07, .03, z)); cap = rng.random(n) ** 1.4; capas = [(s.bvh_sin, 0)] + ([(s.bvh, 0)] if p['tipo'] != 'largo' else [])
            m = mat_pelo('duena_pelo', *p['color'], p.get('mezcla', .5)); [setattr(q.inputs['Roughness'], 'default_value', p['brillo']) for q in m.node_tree.nodes if q.type == 'BSDF_HAIR_PRINCIPLED' and p.get('brillo')]; [setattr(q.inputs['IOR'], 'default_value', p['ior']) for q in m.node_tree.nodes if q.type == 'BSDF_HAIR_PRINCIPLED' and p.get('ior')]; H2 = []
            tono = rng.random(n)
            if p['tipo'] == 'rapado': rz = nrm(rng.normal(0, 1, P.shape)); L_ = p['largo'] * rng.uniform(.6, 1.1, n); H = np.stack([P + (N * u + rz * .5 * math.sin(u * 5)) * L_[:, None] * .8 for u in np.linspace(0, 1, 5)], 1); r = .000045
            elif p['tipo'] == 'corto':
                ruta = lambda v, k: np.array([noise.noise(V(*(q * v)) + V(k, 0, 0)) for q in P]); L_ = (p['largo'] * (1 - lado) + p['lados'] * lado) * K * rng.uniform(.70, 1.1, n) * (1 + .28 * ruta(38 / K, 3)); tangente = lambda d: nrm(d - N * (d * N).sum(1)[:, None]); base_ = dict(atras=np.array([0, 1, .1]), lado=np.array([.9, -.15, .1]), frente=np.array([.25, -1, 0]))[p['peina']]; d = tangente(base_[None] * (1 - lado)[:, None] + np.array([0, .45, -1])[None] * lado[:, None] + rng.normal(0, .09, P.shape) + np.stack([ruta(26 / K, k) for k in (11, 23, 37)], 1) * (.75 if p['alza'] > .1 else .22)); al = p['alza']; t = nrm(N * (al + .12) + d)
                H = s._crece(P, N, t, L_, 12, lambda q, u: d * .22, lambda u: .05 + .16 * u, (.0010 + (.010 if al > .1 else .0045) * cap * (1 - .6 * lado)) * K, rng, capas, .05, .15 if al > .1 else .75); H = s._llena(H, PT, rng); H, tono = s._peinado(H, NT, ((5200, .55, .0004), (1500, .62, .0008), (260, .18, .0007)) if al > .1 else ((3800, .6, .0003), (620, .80, .0016), (110, .30, .0022)), rng); r = .000050 + .000014 * rng.random(len(H))
            else:
                capas += [(b, .001) for b in s.capas[1:]]; nuca = sm(.004, -.035, z)[:, None]; x0 = p['raya'] + .0015 * np.sin(P[:, 1] * 300); sg = np.sign(P[:, 0] - x0); sg[sg == 0] = 1; fl = np.zeros(n, bool)
                if p.get('flequillo'): fl = (P[:, 1] < s.L['oreja_y'] - .045 * K) & (a < .046) & (z > .045)
                d = np.stack([sg * .95, .42 + .5 * sm(.03, .06, a) * (P[:, 1] < s.L['oreja_y']), np.full(n, .10)], 1); d = d * (1 - atras[:, None]) + np.stack([P[:, 0] * 3, np.full(n, .25), np.full(n, -.8)], 1) * atras[:, None]; d[fl] = np.array([0, -1, .05]) + np.stack([P[fl, 0] * 6, 0 * P[fl, 0], 0 * P[fl, 0]], 1); d = nrm(nrm(d) * (1 - nuca) + np.array([0, .10, -1.]) * nuca); t = nrm(N * (.45 - .35 * nuca) + d); L_ = p['largo'] * rng.uniform(.78, 1.05, n) * (1 + .1 * atras); L_[fl] = .066 * K * rng.uniform(.88, 1.05, fl.sum())
                f0 = rng.uniform(0, 6.28, n); hu = (.0012 + .011 * cap) * K; hu[fl] *= .55
                H = np.empty((n, 30, 3)); H[~fl] = s._crece(P[~fl], N[~fl], t[~fl], L_[~fl], 30, lambda q, u: d[~fl] * .34 * max(0, 1 - u * 3.2) + (np.stack([sg[~fl] * .60, np.full(len(q), .30), np.zeros(len(q))], 1) * ((q[:, 1] < s.L['oreja_y'] - .012 * K) & (np.abs(q[:, 0]) < .070 * K) & (q[:, 2] < s.L['ojo'][2] + .055 * K))[:, None] if s.f.get('nuevo') else 0) + np.stack([np.where(P[~fl, 1] < s.L['oreja_y'] + .02, .010, -.02) * np.sign(q[:, 0]), np.where(P[~fl, 1] < s.L['oreja_y'] + .02, -.05, .16), 0 * q[:, 0]], 1) * (q[:, 2] < s.L['boca_z'])[:, None], lambda u: .12 + .45 * sm(.05, .30, u), hu[~fl], rng, capas, .022, .8, s.L['ojo'][2] - .012 * K)
                if fl.any(): H[fl] = s._crece(P[fl], N[fl], t[fl], L_[fl], 30, lambda q, u: d[fl] * .20 * max(0, 1 - u * 2.5), lambda u: .06 + .22 * u, hu[fl], rng, capas, .02, .5)
                u = np.linspace(0, 1, 30)[None, :, None]; g = nrm(rng.normal(0, 1, (n, 1, 3))); H = s._llena(H, PT, rng, lambda Q: np.sign(Q[:, 0] - p['raya'] - .0015 * np.sin(Q[:, 1] * 300))); H, tono = s._peinado(H, NT, ((5200, .50, .0005), (900, .66, .0022), (120, .42, .0062)), rng, .35); r = .000040 + .000016 * rng.random(len(H))
                k = rng.choice(n, 700, replace=False); H2 = [H[i] + (np.cumsum(rng.normal(0, .0011, (30, 3)), 0) + g[i] * np.linspace(0, .010, 30)[:, None]) for i in k]
                bo = np.nonzero((P[:, 1] < s.L['oreja_y'] - .03 * K) & (z < np.interp(a, [0, .03, .06], [.082, .076, .062])))[0]
                if s.f.get('nuevo') and len(bo):   # pelillos cortos del nacimiento, para que la línea no parezca pintada
                    for i in rng.choice(bo, 1100): l = rng.uniform(.006, .030); t_ = nrm(d[i] + N[i] * rng.uniform(.1, .5) + rng.normal(0, .35, 3)); w = np.linspace(0, 1, 9)[:, None]; H2.append(P[i] + rng.normal(0, .0025, 3) * np.array([1, .2, 1]) + t_ * l * w + np.array([0, 0, -1]) * l * .35 * w ** 2)
            if p['tipo'] == 'corto': k = rng.choice(n, 500, replace=False); H2 = [H[i] + N[i] * np.linspace(0, .006, H.shape[1])[:, None] + np.cumsum(rng.normal(0, .0007, (H.shape[1], 3)), 0) for i in k]
            s._tinte(m); s.pelo = [s.hueso(curvas('duena_pelo', list(H), r, m), 'head')]; at_ = s.pelo[0].data.attributes.new('tono', 'FLOAT', 'CURVE'); at_.data.foreach_set('value', np.asarray(tono, np.float32))
            if len(H2): s.pelo.append(s.hueso(curvas('duena_sueltos', list(H2), .000034, m), 'head')); at_ = s.pelo[1].data.attributes.new('tono', 'FLOAT', 'CURVE'); at_.data.foreach_set('value', rng.random(len(H2)).astype(np.float32))
        def _cejas(s):
            p = s.f['ceja']; rng = np.random.default_rng(5); ex, _, ez = s.L['ojo']; K = s.K; H = []; ca = p.get('caos', .20)
            for sg in (-1, 1):
                for k in range(p['n']):
                    u = rng.random() ** .9; x = sg * K * (.0105 + .036 * u); cj = duena.AJ['cj']; z = ez + K * (cj[0] + cj[1] * math.sin(math.pi / 2 * min(1, u / .66)) - cj[2] * max(0, (u - .66) / .34) ** 2 + rng.normal(0, .0019 * (1 - .65 * u))); h = s.bvh.ray_cast(V(x, -.4, z), V(0, 1, 0), .6)
                    if not h[0]: continue
                    q, n = np.array(h[0]), np.array(h[1]); n = n if n[1] < 0 else -n; t = np.array([sg * (.45 + .8 * u), 0, .70 - 1.15 * u]) + rng.normal(0, ca, 3); t -= n * (t @ n); t /= np.linalg.norm(t); l = K * p['largo'] * rng.uniform(.0045, .0095); H.append(np.array([q + t * l * w + n * (.0007 * math.sin(w * 2.6) + .0007 * w) * p['largo'] - np.array([0, 0, .0014 * w * w]) for w in np.linspace(0, 1, 7)]))
            s.cejas = s.hueso(curvas('duena_cejas', H, p['r'], mat_pelo('duena_ceja', *p['color'], .7), punta=.1), 'head')
        def _pestanas(s):   # pestañas de verdad, plantadas en el borde de cada párpado
            rng = np.random.default_rng(11); mujer = s.f['fen']['gender'] < .5; m = mat_pelo('duena_pestanas', (.030, .020, .015), (.010, .007, .005), .6); U, D = {}, {}
            for l, sg in (('L', 1), ('R', -1)):
                c = np.array(s.rig.data.bones[f'eye.{l}'].head_local); g = s.ojo[l]; R_ = .014365 * g.scale[0]; c = np.array(g.matrix_basis.translation) if False else c; U[l], D[l] = [], []
                bordes = []
                for x in np.linspace(-.0145, .0155, 44) * s.K ** .5:
                    ab = []
                    for z in np.arange(.013, -.013, -.0003): h = s.bvh.ray_cast(V(c[0] + sg * x, -.5, c[2] + z), V(0, 1, 0), .8); d2 = R_ ** 2 - x * x - z * z; ye = c[1] - math.sqrt(d2) if d2 > 0 else 9; ab.append((h[0] is None or (ye < 9 and h[0].y > ye + .0012), h[0], z))
                    k = [i for i, q in enumerate(ab) if q[0]]
                    if len(k) > 4 and k[0] > 0 and k[-1] < len(ab) - 1: bordes.append((x, np.array(ab[k[0] - 1][1]), np.array(ab[k[-1] + 1][1])))
                print('PESTAÑAS', l, len(bordes))
                if len(bordes) < 8: continue
                x0, x1 = bordes[0][0], bordes[-1][0]; UP, DN = np.array([b[1] for b in bordes]), np.array([b[2] for b in bordes]); suav = lambda A: np.stack([np.convolve(np.pad(A[:, i], 3, 'edge'), np.ones(7) / 7, 'valid') for i in range(3)], 1); UP, DN = suav(UP), suav(DN)
                for Q, B, n, largo, arr in ((U, UP, 150, .0088 if mujer else .0066, 1), (D, DN, 80, .0045, -1)):
                    for _ in range(n):
                        u = rng.uniform(.04, 1); f = u * (len(B) - 1); i = min(int(f), len(B) - 2); p = B[i] * (1 - f + i) + B[i + 1] * (f - i) + np.array([0, -.0002, 0]) + rng.normal(0, .0002, 3); L_ = largo * s.K ** .5 * rng.uniform(.6, 1.1) * (.55 + .6 * math.sin(math.pi * min(1, u * .85 + .08))); ab = (u - .42) * 1.5 + rng.normal(0, .14); w = np.linspace(0, 1, 9)[:, None]
                        Q[l].append(p + L_ * (w * np.array([sg * ab * .75, -1., -.10 * arr]) * .80 + w ** 2.2 * np.array([0, .10, .62 * arr])))
                for Q, h in ((U, 'orbicularis03'), (D, 'orbicularis04')): s.hueso(curvas(f'duena_pestanas_{h[-1]}{l}', Q[l], .000042, m, punta=.12), f'{h}.{l}')
            if U['L'] and U['R']: bpy.data.objects.remove(s.P['eyelashes'])
        def _barba(s, p):
            rng = np.random.default_rng(8); L, K = s.L, s.K; mz, me = L['boca_z'], L['ment_z']
            def zona(P, u, n, r):
                a = np.abs(P[:, 0]) / K; z = P[:, 2]; r1 = r.normal(0, 1, len(P)); yo = (P[:, 1] - L['oreja_y']) / K; techo = mz + K * (-.004 + .034 * sm(.036, .066, a) + .0035 * r1); cara = (z < techo) & (z > me - .030 * K + .006 * r1) & (yo < .004) & ~((np.abs(z - mz) < .0105 * K) & (a < .030)) ; bigote = (a < .027) & (z > mz + .0065 * K) & (z < L['nariz_z'] - .005) & (yo < -.03); patilla = (a > .060) & (yo > -.024) & (yo < .001) & (z > mz) & (z < L['ojo'][2] + .01); den = .35 + .65 * sm(.05, .02, a) + .5 * sm(.05, .066, a); return (cara | bigote | patilla) & (r.random(len(P)) < den)
            P, N = s.raices(p['n'] * 9, rng, zona); P, N = P[:p['n']], N[:p['n']]; C = np.array([0, L['oreja_y'], mz]); N = N * np.sign(((P - C) * N).sum(1))[:, None]; m = mat_pelo('duena_barba', *p['color'], p['mezcla']); print('BARBA', len(P))
            for hueso, k in (('jaw', P[:, 2] < mz - .003), ('head', P[:, 2] >= mz - .003)):
                n = int(k.sum()); t = np.array([0, -.1, -1.]) + rng.normal(0, .35 if not p.get('rizo') else .9, (n, 3)); q = N[k]; t -= q * (t * q).sum(1)[:, None]; t = nrm(t); l = p['largo'] * rng.uniform(.5, 1.15, n)[:, None]; H = np.stack([P[k] + t * l * w * .75 + q * l * .75 * math.sin(w * 1.8) for w in (0, .3, .6, .8, 1)], 1); s.hueso(curvas('duena_barba', list(H), .000065, m, punta=.45), hueso)
    return Personaje_
def Personaje(nombre, **k): return _clase()(nombre, **k)

# ================= guardar y traer =================
def guarda(P):   # deja el personaje en personajes/<nombre>.blend con sus texturas dentro
    import json; c = bpy.data.collections.new(f'REPARTO_{P.nombre}'); ob = [o for o in bpy.data.objects if o.get('persona') == P.nombre and o.type != 'LIGHT' and 'fibra_tela' not in o.name]; [c.objects.link(o) for o in ob]; P.rig['ficha'] = json.dumps(dict(nombre=P.nombre, que=P.f['que'], K=P.K, L={k: v for k, v in P.L.items() if 'tex' not in k}, base={b.name: list(b.rotation_euler) for b in P.rig.pose.bones}))
    c.asset_mark(); c.asset_data.description = P.f['que']; bpy.ops.file.pack_all(); os.makedirs(CASA, exist_ok=True); r = os.path.join(CASA, f'{P.nombre}.blend'); bpy.data.libraries.write(r, {c}, compress=True, fake_user=True); print('GUARDADO', r, round(os.path.getsize(r) / 1e6, 1), 'MB', flush=True)
class trae:
    cierra = (-23, 12)   # grados del párpado de arriba y del de abajo con el ojo cerrado
    '''Personaje ya hecho, listo para mover. Las posturas se suman a su postura natural (de pie, brazos caídos).'''
    def __init__(s, nombre, sitio=(0, 0, 0), giro=0):
        import json
        with bpy.data.libraries.load(os.path.join(CASA, f'{nombre}.blend'), link=False) as (de, a): a.collections = [c for c in de.collections if c.startswith('REPARTO_')]
        s.col = a.collections[0]; bpy.context.scene.collection.children.link(s.col); s.nombre = nombre; [s.col.objects.unlink(o) for o in list(s.col.objects) if 'fibra_tela' in o.name]; s.objetos = list(s.col.objects); s.rig = next(o for o in s.objetos if o.type == 'ARMATURE'); f = json.loads(s.rig['ficha']); s.K, s.L, s.base_ = f['K'], f['L'], f['base']; s.ojo = {l: next(o for o in s.objetos if o.type == 'EMPTY' and f'ojo_{l}' in o.name) for l in 'LR'}; s.ojo_y = {l: s.ojo[l].location.y for l in 'LR'}; s.pon(sitio, giro); s.mirar()   # de serie, mirada al frente
    def pon(s, sitio, giro=0): s.rig.location = (*sitio, 0)[:3]; s.rig.rotation_euler = (0, 0, math.radians(giro))
    def pose(s, hueso, x=0, y=0, z=0): b = s.base_[hueso]; s.rig.pose.bones[hueso].rotation_euler = [q + math.radians(d) for q, d in zip(b, (x, y, z))]
    def cabeza(s, x=0, y=0, z=0): s.pose('neck02', x * .35, y * .35, z * .35); s.pose('head', x * .65, y * .65, z * .65)   # asiente, gira, ladea
    def mirar(s, lado=0, arriba=-7):
        for l in 'LR': s.ojo[l].rotation_euler = (math.radians(-arriba), 0, math.radians(lado))
    def parpado(s, k):   # 0 abierto, 1 cerrado (el globo se hunde un poco para que la córnea no asome)
        for l in 'LR':
            for h, g in zip(('orbicularis03', 'orbicularis04'), s.cierra): s.pose(f'{h}.{l}', (g - math.degrees(s.base_[f'{h}.{l}'][0])) * k)
            s.ojo[l].location.y = s.ojo_y[l] + .0012 * k
    def brazo(s, l, levanta=0, dobla=0, abre=0):   # l = 'L' o 'R'; levanta hacia delante, dobla el codo, abre hacia fuera (grados)
        g = 1 if l == 'R' else -1; s.pose(f'upperarm01.{l}', 0, -levanta * g, -abre * g); s.pose(f'lowerarm01.{l}', dobla * .58, -dobla * .5 * g, -dobla * .58 * g)
    def boca(s, grados): s.pose('jaw', grados)
    def anima(s, cuadro): [b.keyframe_insert('rotation_euler', frame=cuadro) for b in s.rig.pose.bones if tuple(b.rotation_euler) != tuple(s.base_[b.name])]; [o.keyframe_insert('rotation_euler', frame=cuadro) for o in (*s.ojo.values(), s.rig)]; [o.keyframe_insert('location', frame=cuadro) for o in s.ojo.values()]; s.rig.keyframe_insert('location', frame=cuadro)
