# «El traductor de casas · Parte 1» v2 (2026-12-22): UN plano secuencia en primera persona, 0–52 s, sincronizado con la voz.
# Calle con lluvia -> porche -> pasillo -> cuaderno -> suelo -> pared rayada -> sombras -> A/B. Tus manos, linterna, lápiz y cuaderno son 3D.
# La casa actúa: tablas que se levantan en ola, tubería que golpea, techo que se abomba con los pasos, papel que respira, pared que se raja.
# Uso: blender -b -P motor/blender_traductor2.py -- <salida> <"3.2,8" | a:b | a:b:paso> <escala>     (segundos; sale f_00000.png por fotograma global)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_base import *
from manos_pov import Manos, base as base_mano
from personas import persona
import time
rnd = random.Random(52); T0_ = time.time()
VX, VY, VZ = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
FIN = 52.2
# ---------- momentos de la voz (anim/src/traductor1.json) ----------
E = dict(flash=0.12, cruza=2.5, apaga=3.55, abre=3.9, cruje1=6.64, tubo1=7.55, pasos1=8.55, fonen=10.5, r1=12.4, r2=17.44, cita=23.0, sienta=23.9,
         oscuro=25.35, ola=26.45, tonk=(28.0, 28.42), pisa=(30.0, 30.5, 31.0), apunta=31.5, cae=33.4, nombre=35.1, direc=35.9, duena=37.2, dice=38.6,
         golpe=40.65, vuelve=41.25, A=44.66, B=46.98, comenta=49.86, portazo=51.15)

# ================= luz y ambiente =================
hdri('moonless_golf', fuerza=0.5, rot=1.0, fondo='#0b1424', fondo_fuerza=1.1)
MUNDO = sc.world.node_tree.nodes['Background'].inputs['Strength']
def luz(tipo, loc, e, color, r=0.05, **k):
    bpy.ops.object.light_add(type=tipo, location=loc); o = bpy.context.object; d = o.data; d.energy = e; d.color = color if isinstance(color, tuple) else tuple(hx(color))
    if tipo in ('POINT', 'SPOT'): d.shadow_soft_size = r
    for a, b in k.items(): setattr(d, a, b)
    if tipo == 'SPOT': d.volume_factor = 0.3
    return o
def apunta(o, desde, hacia): o.location = desde; o.rotation_euler = (Vector(hacia) - Vector(desde)).to_track_quat('-Z', 'Y').to_euler()
LUNA = luz('SUN', (0, 0, 20), 0.5, (0.55, 0.68, 1.0)); LUNA.rotation_euler = V(-0.45, 0.62, -0.62).to_track_quat('-Z', 'Y').to_euler(); LUNA.data.angle = 0.03
def volumen(nombre, c, s, dens, color):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.object; o.scale = s; o.name = 'niebla_' + nombre
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    v = nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = dens; v.inputs['Color'].default_value = (*hx(color), 1)
    nt.links.new(v.outputs[0], nt.nodes['Material Output'].inputs['Volume']); o.data.materials.append(m); return v.inputs['Density']
volumen('fuera', (0, -14, 7), (60, 27.4, 16), 0.022, '#8fa3bd'); NIEBLA_IN = volumen('dentro', (0, 5.2, 1.4), (1.98, 10.3, 2.78), 0.045, '#b9b2a6')
for k_, v_ in dict(volumetric_end=22.0, volumetric_start=0.1, volumetric_sample_distribution=0.85).items(): setattr(sc.eevee, k_, v_)

# ================= materiales =================
M_TABLON = pbr('wood_floor_worn', 1.6, nombre='tablon', bump=0.7, tinte='#b89a80'); M_TECHO = pbr('damaged_plaster', 2.4, nombre='techo_y', tinte='#b8b0a2', bump=0.8)
M_PAPEL = pbr('decrepit_wallpaper', 2.0, nombre='papel', bump=0.7); _N, _L = M_PAPEL.node_tree.nodes, M_PAPEL.node_tree.links; _b = _N['Principled BSDF'].inputs['Base Color']; _src = _b.links[0].from_socket   # papel a rayas verdosas, viejo
_g = _N.new('ShaderNodeNewGeometry'); _s = _N.new('ShaderNodeSeparateXYZ'); _L.new(_g.outputs['Position'], _s.inputs[0]); _a = _N.new('ShaderNodeMath'); _a.operation = 'ADD'; _L.new(_s.outputs[0], _a.inputs[0]); _L.new(_s.outputs[1], _a.inputs[1])
_m = _N.new('ShaderNodeMath'); _m.operation = 'MULTIPLY'; _L.new(_a.outputs[0], _m.inputs[0]); _m.inputs[1].default_value = 6.283 / 0.17; _w = _N.new('ShaderNodeMath'); _w.operation = 'SINE'; _L.new(_m.outputs[0], _w.inputs[0])
_r = _N.new('ShaderNodeMapRange'); _r.inputs['From Min'].default_value = 0.25; _r.inputs['From Max'].default_value = 0.45; _L.new(_w.outputs[0], _r.inputs['Value'])
_t = _N.new('ShaderNodeMixRGB'); _L.new(_r.outputs['Result'], _t.inputs['Fac']); _t.inputs['Color1'].default_value = (*hx('#c4cfae'), 1); _t.inputs['Color2'].default_value = (*hx('#7f9274'), 1)
_x = _N.new('ShaderNodeMixRGB'); _x.blend_type = 'MULTIPLY'; _x.inputs['Fac'].default_value = 1; _L.new(_src, _x.inputs['Color1']); _L.new(_t.outputs['Color'], _x.inputs['Color2']); _L.new(_x.outputs['Color'], _b)
M_ZOCALO = pbr('fine_grained_wood', 0.9, nombre='zocalo_m', tinte='#8a6040', bump=0.4)
M_BLANCO = mat_ruido('madera_blanca', '#8f8877', '#b3ab98', 6, 0.55, 0.15); M_OSC = pbr('fine_grained_wood', 0.7, nombre='madera_osc', tinte='#7a5236', bump=0.35)
M_COBRE = mat_ruido('cobre_v', '#7a4428', '#a8643c', 9, 0.32, 0.12, metal=1.0); M_HIERRO = mat('hierro', '#17181a', 0.42, 0.8); M_LATON = mat('laton', '#9a7434', 0.3, 1.0)
M_NEGRO = mat('negro', '#050505', 0.95); M_YESO = mat('yeso', '#cfc7b6', 0.95); M_GOMA = mat('goma', '#0b0b0c', 0.35); M_CROMO = mat('cromo', '#c9ccd0', 0.12, 1.0)
M_LISTON = pbr('black_painted_planks', 1.6, nombre='listones', bump=0.9); M_TEJA = pbr('black_painted_planks', 0.8, nombre='tejas', tinte='#8a8a90')
M_VIDRIO = mat('vidrio', '#05070b', 0.05); M_LUZ_V = mat_luz('ventana', '#ffb060', 3.0); M_MARCO = mat_ruido('marco_ext', '#8b8a82', '#b6b3a6', 5, 0.6, 0.2)
M_PIEDRA = pbr('cobblestone_01', 1.3, nombre='camino', bump=1.0, rough_mul=0.45, tinte='#8f949c'); M_TIERRA = pbr('brown_mud_leaves_01', 2.2, nombre='tierra', rough_mul=0.7, tinte='#8a8f86')

# ================= exterior: jardín, verja, casa victoriana de listones =================
suelo(caja('jardin', (0, -15, -0.75), (60, 29.5, 0.2), M_TIERRA)); caja('camino', (0, -7.3, -0.6), (1.5, 9.6, 0.06), M_PIEDRA)
AN, ZT = 8.4, 6.4                       # ancho y alero de la fachada (y = 0 cara exterior en y = -0.16)
HUECO = (-0.62, 0.62, 2.42)             # hueco de la puerta
VENT = [(-2.7, 0.75, 1.15, 1.75, 0), (2.7, 0.75, 1.15, 1.75, 0), (-2.7, 3.75, 1.05, 1.6, 0), (0.0, 3.75, 0.95, 1.6, 0), (2.3, 3.75, 1.25, 1.75, 1)]   # x, z, ancho, alto, encendida
def tramos_x(z0, z1):
    cor = [(x - w / 2, x + w / 2) for x, z, w, h, _ in VENT if z < z1 and z + h > z0] + ([HUECO[:2]] if z0 < HUECO[2] else [])
    xs = -AN / 2; r = []
    for a, b in sorted(cor): r.append((xs, a)); xs = b
    r.append((xs, AN / 2)); return r
z = -0.55; k = 0
while z < ZT:
    for a, b in tramos_x(z, z + 0.19):
        o = caja('liston', ((a + b) / 2, -0.17, z), (round(b - a, 2), 0.035, 0.205), M_LISTON); o.rotation_euler.x = -0.09
    z += 0.19; k += 1
for a, b, z0, z1 in ((-AN / 2, HUECO[0], -0.6, ZT), (HUECO[1], AN / 2, -0.6, ZT), (HUECO[0], HUECO[1], HUECO[2], ZT)) if False else [(a, b, z0, z1) for z0, z1 in ((-0.6, HUECO[2]), (HUECO[2], 3.75), (3.75, 5.5), (5.5, ZT)) for a, b in (((-AN / 2, HUECO[0]), (HUECO[1], AN / 2)) if z0 < 0 else ((-AN / 2, 2.3 - 0.625), (2.3 + 0.625, AN / 2)) if z0 == 3.75 else ((-AN / 2, AN / 2),))]:   # muro ciego detrás (no deja pasar luz)
    caja('muro', ((a + b) / 2, -0.04, z0), (b - a, 0.16, z1 - z0), M_NEGRO)
for sx in (-1, 1): caja('esquina', (sx * AN / 2, -0.18, -0.6), (0.2, 0.12, ZT + 0.6), M_MARCO)
caja('cornisa', (0, -0.3, ZT - 0.05), (AN + 0.5, 0.35, 0.22), M_MARCO)
def poli(nombre, pts, caras, m, grosor=0.0):
    me = bpy.data.meshes.new(nombre); me.from_pydata(pts, [], caras); me.update(); me.materials.append(m); o = obj(nombre, me)
    if grosor: so = o.modifiers.new('g', 'SOLIDIFY'); so.thickness = grosor
    return o
CUM = 9.6   # hastial con ventanuco redondo y tejado empinado
poli('hastial', [(-AN / 2, -0.15, ZT), (AN / 2, -0.15, ZT), (0, -0.15, CUM)], [(0, 1, 2)], M_LISTON)
for sx in (-1, 1):
    poli('faldon', [(sx * (AN / 2 + 0.5), -0.7, ZT - 0.4), (sx * (AN / 2 + 0.5), 11.5, ZT - 0.4), (0, 11.5, CUM + 0.1), (0, -0.7, CUM + 0.1)], [(0, 1, 2, 3)], M_TEJA, 0.12)
    d_ = V(AN / 2 + 0.5, 0, CUM + 0.5 - ZT); o = caja('tapajuntas', (sx * (AN / 4 + 0.25), -0.72, (ZT - 0.4 + CUM + 0.1) / 2 - 0.12), (d_.length, 0.08, 0.26), M_MARCO); o.rotation_euler.y = sx * math.atan2(d_.z, d_.x)
_cil = cilindro('ojo_buey', (0, -0.16, 7.55), 0.42, 0.06, M_VIDRIO, v=32); _cil.rotation_euler.x = math.pi / 2
bpy.ops.mesh.primitive_torus_add(location=(0, -0.2, 7.58), rotation=(math.pi / 2, 0, 0), major_radius=0.44, minor_radius=0.05); bpy.context.object.data.materials.append(M_MARCO)
caja('chimenea', (2.4, 3.0, 7.4), (0.8, 0.8, 3.2), pbr('dark_brick_wall', 1.5))
for x, z, w, h, on in VENT:
    if not on: caja('v_fondo', (x, 0.0, z), (w, 0.04, h), M_VIDRIO)
    for sx in (-1, 1): caja('v_jamba', (x + sx * (w / 2 + 0.05), -0.2, z - 0.1), (0.13, 0.12, h + 0.22), M_MARCO)
    caja('v_dintel', (x, -0.22, z + h + 0.05), (w + 0.42, 0.18, 0.14), M_MARCO); caja('v_alfeizar', (x, -0.25, z - 0.14), (w + 0.4, 0.24, 0.07), M_MARCO)
    caja('v_mv', (x, -0.12, z), (0.045, 0.05, h), M_MARCO); caja('v_mh', (x, -0.12, z + h / 2 - 0.03), (w, 0.05, 0.06), M_MARCO)
WX, WZ, WW, WH, _ = VENT[4]             # la ventana encendida: estor de luz y, delante, la figura
M_ESTOR = mat_luz('estor', '#ffa850', 2.2); EM_ESTOR = M_ESTOR.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
caja('estor', (WX, 0.95, WZ - 0.3), (WW + 1.6, 0.03, WH + 0.8), M_ESTOR)
for s_, sz, p_ in (((0.02, 1.0, WH + 0.8), 0, (-1.4, 0.5)), ((0.02, 1.0, WH + 0.8), 0, (1.4, 0.5))): caja('cuarto_v', (WX + p_[0], p_[1], WZ - 0.3), s_, M_NEGRO)
L_VENT = luz('AREA', (WX, -0.5, WZ + 0.9), 40, (1, 0.62, 0.3), size=1.2); L_VENT.rotation_euler = (math.radians(70), 0, math.pi)
# porche: tarima, tres escalones, postes, barandilla, tejadillo y farol que se mece
caja('tarima', (0, -1.25, -0.16), (3.6, 2.2, 0.14), M_LISTON); caja('tarima_f', (0, -1.25, -0.6), (3.4, 2.0, 0.44), M_NEGRO)
for i in range(3): caja('escalon', (0, -2.5 - 0.3 * i, -0.31 - 0.15 * i), (1.7, 0.34, 0.14), M_LISTON)
for x in (-1.7, -0.85, 0.85, 1.7): caja('poste', (x, -2.25, -0.02), (0.13, 0.13, 2.75), M_MARCO)
for sx in (-1, 1):
    caja('pasamanos', (sx * 1.27, -2.25, 0.85), (0.8, 0.09, 0.07), M_MARCO)
    for i in range(6): caja('balaustre', (sx * (0.95 + i * 0.13), -2.25, 0.05), (0.035, 0.035, 0.82), M_MARCO)
caja('porche_viga', (0, -2.25, 2.7), (3.8, 0.18, 0.2), M_MARCO); poli('porche_tejado', [(-2.1, -2.75, 2.85), (2.1, -2.75, 2.85), (2.1, -0.1, 3.4), (-2.1, -0.1, 3.4)], [(0, 1, 2, 3)], M_TEJA, 0.1)
FAROL = vacio('farol', (1.05, -1.5, 2.95)); cilindro('farol_c', (0, 0, -0.42), 0.006, 0.42, M_HIERRO, padre=FAROL)
modelo('wooden_lantern_01', (0, 0, -0.78), (0, 0, 0.4), 1.0, padre=FAROL); esfera('farol_b', (0, 0, -0.62), 0.035, mat_luz('farol_b', '#ffb35a', 14)).parent = FAROL; bpy.data.objects['farol_b'].visible_shadow = False
for _o in FAROL.children_recursive:
    if _o.type == 'MESH' and not _o.name.startswith('farol'): _o.visible_shadow = False; print('FAROL', _o.name, [m.name for m in _o.data.materials])
L_FAROL = luz('POINT', (0, 0, -0.62), 45, (1, 0.6, 0.28), 0.04); L_FAROL.parent = FAROL
# verja de hierro, árboles muertos y arbustos
for sx in (-1, 1):
    cilindro('pilar', (sx * 0.95, -10.6, -0.6), 0.05, 1.9, M_HIERRO); esfera('bola', (sx * 0.95, -10.6, 1.36), 0.075, M_HIERRO)
    for i in range(30): x = sx * (1.1 + i * 0.16); cilindro('barrote', (x, -10.6, -0.6), 0.012, 1.45, M_HIERRO, 6); cilindro('punta', (x, -10.6, 0.85), 0.022, 0.09, M_HIERRO, 6, r2=0.001)
    for z in (-0.35, 0.65): caja('verja_h', (sx * 3.4, -10.6, z), (4.9, 0.02, 0.035), M_HIERRO)
VERJA = vacio('verja_p', (-0.9, -10.6, -0.55)); VERJA.rotation_euler.z = 1.25
for i in range(10): cilindro('vp', (0.1 + i * 0.17, 0, 0), 0.012, 1.3 + 0.25 * math.sin(i / 9 * math.pi), M_HIERRO, 6, padre=VERJA)
def arbol_muerto(x, y, alto, sem):
    r_ = random.Random(sem); cu = bpy.data.curves.new('arbol', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 2
    def rama(p, d, L, r, n):
        sp = cu.splines.new('POLY'); pts = [(p.copy(), r)]
        for j in range(6): d = (d + V(r_.uniform(-1, 1), r_.uniform(-1, 1), r_.uniform(-0.3, 0.6)) * 0.28).normalized(); p = p + d * L / 6; pts.append((p.copy(), r * (1 - 0.72 * (j + 1) / 6)))
        sp.points.add(len(pts) - 1)
        for q, (a, b) in zip(sp.points, pts): q.co = (*a, 1); q.radius = b
        if n:
            for _ in range(r_.randint(3, 4)): i_ = r_.randint(2, 6); rama(pts[i_][0], (d + V(r_.uniform(-1, 1), r_.uniform(-1, 1), r_.uniform(-0.2, 0.7)) * 1.1).normalized(), L * r_.uniform(0.45, 0.7), pts[i_][1] * 0.75, n - 1)
    rama(V(x, y, -0.7), VZ.copy(), alto, 0.2, 4); cu.materials.append(pbr('bark_brown_01', 1.0, tinte='#6a6a70')); return obj('arbol', cu)
arbol_muerto(-3.6, -5.6, 5.0, 4); arbol_muerto(4.4, -4.2, 5.6, 9); arbol_muerto(-6.5, -1.5, 6.5, 12); arbol_muerto(3.0, -9.2, 3.6, 21)
for i in range(34):
    x = rnd.choice((-1, 1)) * rnd.uniform(0.95, 4.2); y = rnd.uniform(-10.2, -2.9); modelo('grass_medium_01', (x, y, -0.56), (0, 0, rnd.uniform(0, 6)), rnd.uniform(0.7, 1.3), asentar=False, lod=20000)
for x, y, s in ((-2.6, -1.0, 1.0), (2.7, -1.1, 0.9), (-3.4, -1.2, 1.1)): modelo('shrub_01', (x, y, -0.56), (0, 0, x), s, asentar=False, lod=60000)
# lluvia: una malla de hilos que cae en bucle alrededor de la cámara
bm = bmesh.new()
for i in range(1500):
    x, y, z = rnd.choice((-1, 1)) * rnd.uniform(0.4, 5), rnd.uniform(-13, -2.95), rnd.uniform(0, 8); L = rnd.uniform(0.16, 0.34); w = 0.0016
    bm.faces.new([bm.verts.new(p) for p in ((x - w, y, z), (x + w, y, z), (x + w + 0.02, y, z + L), (x - w + 0.02, y, z + L))])
me = bpy.data.meshes.new('lluvia'); bm.to_mesh(me); bm.free(); M_LLUVIA = mat_luz('lluvia', '#a9bfe0', 0.35); alpha(M_LLUVIA, 0.35); me.materials.append(M_LLUVIA)
LLUVIA = [obj('lluvia', me), obj('lluvia', me)]
for o in LLUVIA: o.visible_shadow = False

# ================= pasillo: x -1…1, y 0…10.4, z 0…2.8 =================
XP, YF, ZP = 1.0, 10.4, 2.8
P0, P1 = 6.15, 7.05                    # puerta lateral (pared derecha), habitación de la dueña
ESC0 = 7.75                            # desde aquí la derecha es el hueco de la escalera
TABLAS = []
y = 0.0; i = 0
while y < YF:
    o = caja('tabla', (0, y + 0.07, -0.03), (2.0, 0.137, 0.03), M_TABLON); TABLAS.append((o, y + 0.07, rnd.uniform(-1, 1))); y += 0.14; i += 1
caja('bajo_suelo', (0, YF / 2, -0.35), (2.2, YF, 0.2), M_NEGRO)
def pared(sx, y0, y1, z0=0.0, z1=ZP): return caja('pared', (sx * (XP + 0.06), (y0 + y1) / 2, z0), (0.12, y1 - y0, z1 - z0), M_PAPEL)
pared(-1, 0, YF); pared(1, 0, P0); pared(1, P1, ESC0); pared(1, P0, P1, 2.12)
caja('pared_f', (0.6, YF + 0.06, 0), (3.4, 0.12, 0.9), M_PAPEL); caja('pared_f', (0.6, YF + 0.06, 2.2), (3.4, 0.12, 4.0), M_PAPEL)
for a, b in ((-1.1, -0.5), (0.5, 2.3)): caja('pared_f', ((a + b) / 2, YF + 0.06, 0.9), (b - a, 0.12, 1.3), M_PAPEL)
def zocalo(sx, y0, y1):   # friso de madera con cuarterones, moldura y rodapié
    n = max(1, round((y1 - y0) / 0.62)); p = (y1 - y0) / n; x = sx * (XP - 0.012)
    caja('friso', (x, (y0 + y1) / 2, 0), (0.024, y1 - y0, 0.92), M_ZOCALO); caja('friso_t', (sx * (XP - 0.03), (y0 + y1) / 2, 0.92), (0.06, y1 - y0, 0.045), M_ZOCALO)
    caja('rodapie', (sx * (XP - 0.025), (y0 + y1) / 2, 0), (0.05, y1 - y0, 0.14), M_ZOCALO)
    for j in range(n):
        yc = y0 + (j + 0.5) * p
        for dz in (0.22, 0.8): caja('mold', (sx * (XP - 0.032), yc, dz), (0.018, p - 0.16, 0.028), M_ZOCALO)
        for dy in (-p / 2 + 0.08, p / 2 - 0.08): caja('mold', (sx * (XP - 0.032), yc + dy, 0.22), (0.018, 0.028, 0.6), M_ZOCALO)
zocalo(-1, 0, YF); zocalo(1, 0, P0 - 0.09); zocalo(1, P1 + 0.09, ESC0)
for sx, a, b in ((-1, 0, YF), (1, 0, ESC0)): caja('moldura_t', (sx * (XP - 0.05), (a + b) / 2, ZP - 0.12), (0.1, b - a, 0.12), M_BLANCO); caja('moldura_c', (sx * (XP - 0.012), (a + b) / 2, 2.28), (0.024, b - a, 0.04), M_ZOCALO)
# techo de yeso: malla con abombamientos (pasos) y golpe
PASO_P = [V(-0.40, 6.2, 0), V(-0.62, 5.5, 0), V(-0.36, 4.8, 0)]; GOLPE_P = V(-0.1, 6.1, 0)
def rejilla(nombre, nx, ny, fn, m):
    vs = [fn(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], fs); me.update(); me.materials.append(m); o = obj(nombre, me); suave(o); return o
def clave(o, nombre, fn):
    if not o.data.shape_keys: o.shape_key_add(name='Base')
    k_ = o.shape_key_add(name=nombre); [setattr(k_.data[i], 'co', fn(v.co.copy())) for i, v in enumerate(o.data.vertices)]; return k_
TECHO = rejilla('techo', 88, 450, lambda u, v: (-1.02 + 2.04 * u, YF * v, ZP), M_TECHO)
def hue(c, p):   # huella de un pie que empuja el yeso desde arriba
    a = math.exp(-(((c.x - p.x) / 0.085) ** 2 + ((c.y - p.y + 0.11) / 0.13) ** 2)) + 0.8 * math.exp(-(((c.x - p.x) / 0.06) ** 2 + ((c.y - p.y - 0.13) / 0.07) ** 2))
    return a + 0.35 * math.exp(-((c.x - p.x) ** 2 + (c.y - p.y) ** 2) / 0.1)
K_PASO = [clave(TECHO, f'paso{j}', lambda c, p=p: c - VZ * 0.13 * hue(c, p)) for j, p in enumerate(PASO_P)]
M_PISA = mat('pisada', '#1c120c', 0.95); PISADAS = []
def alt_paso(x, y, p): return ZP - 0.007 - 0.13 * hue(V(x, y, 0), p)
for j_, p_ in enumerate(PASO_P):
    vs = []; fs = []; rr = random.Random(j_)
    for cy, ax_, ay_ in ((-0.085, 0.078, 0.155), (0.145, 0.058, 0.066)):
        b0 = len(vs); vs.append((p_.x, p_.y + cy, 0))
        for a1 in range(1, 6):
            for a2 in range(28): an = a2 * 2 * math.pi / 28; k1 = a1 / 5 * (1 + (rr.uniform(-0.07, 0.07) if a1 == 5 else 0)); vs.append((p_.x + ax_ * k1 * math.cos(an), p_.y + cy + ay_ * k1 * math.sin(an), 0))
        for a2 in range(28): fs.append((b0, b0 + 1 + a2, b0 + 1 + (a2 + 1) % 28))
        for a1 in range(4):
            for a2 in range(28): q0 = b0 + 1 + a1 * 28; n2 = (a2 + 1) % 28; fs.append((q0 + a2, q0 + 28 + a2, q0 + 28 + n2, q0 + n2))
    me_ = bpy.data.meshes.new('pisada'); me_.from_pydata([(x, y, ZP - 0.009) for x, y, _ in vs], [], fs); me_.materials.append(M_PISA); o_ = obj('pisada', me_); suave(o_)
    PISADAS.append((o_, clave(o_, 'baja', lambda c, p=p_: c - VZ * 0.13 * hue(c, p))))
K_GOLPE = clave(TECHO, 'golpe', lambda c: c - VZ * (0.17 * math.exp(-((c.x - GOLPE_P.x) ** 2 + (c.y - GOLPE_P.y) ** 2) / 0.09) + 0.02 * noise.noise(c * 9) * math.exp(-((c.x - GOLPE_P.x) ** 2 + (c.y - GOLPE_P.y) ** 2) / 0.3)))
caja('sobre_techo', (0, YF / 2, ZP + 0.3), (2.4, YF, 0.1), M_NEGRO)
# grietas del golpe: líneas quebradas que crecen
def grieta(p, ang, L, m, sem, eje='z'):
    r_ = random.Random(sem); cu = bpy.data.curves.new('grieta', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.006; cu.bevel_resolution = 0; sp = cu.splines.new('POLY'); n = 14; sp.points.add(n); q = p.copy()
    for j in range(n + 1):
        sp.points[j].co = (*q, 1); sp.points[j].radius = 1 - 0.85 * j / n; ang += r_.uniform(-0.55, 0.55); d = L / n; q = q + (V(math.cos(ang) * d, math.sin(ang) * d, 0) if eje == 'z' else V(0, math.cos(ang) * d, math.sin(ang) * d))
    cu.materials.append(m); return obj('grieta', cu)
GR_TECHO = [grieta(V(GOLPE_P.x, GOLPE_P.y, ZP - 0.012), j * 6.283 / 7 + 0.2, rnd.uniform(0.55, 0.95), M_NEGRO, j) for j in range(7)]
for g_ in GR_TECHO:      # las grietas siguen el bulto del techo, si no quedan enterradas
    for pt in g_.data.splines[0].points: pt.co.z -= 0.11 * math.exp(-((pt.co.x - GOLPE_P.x) ** 2 + (pt.co.y - GOLPE_P.y) ** 2) / 0.09); pt.radius *= 1.7
# entrada: marco, puerta con cristal, abre hacia dentro (bisagra a la izquierda)
for sx in (-1, 1): caja('marco_e', (sx * 0.56, -0.08, 0), (0.13, 0.3, 2.42), M_BLANCO); caja('pared_e', (sx * 0.83, 0.02, 0), (0.42, 0.1, ZP), M_PAPEL)
caja('marco_e', (0, -0.08, 2.18), (1.0, 0.3, 0.24), M_BLANCO); caja('pared_e', (0, 0.02, 2.4), (1.3, 0.1, 0.4), M_PAPEL); caja('umbral', (0, -0.1, -0.02), (1.0, 0.32, 0.035), M_OSC)
def hoja(nombre, piv, w, h, m, sg=1):
    P_ = vacio(nombre, piv); caja(nombre + 'h', (sg * w / 2, 0, 0.01), (w, 0.045, h), m, padre=P_)
    for z0, hh in ((0.18, 0.62), (0.98, 0.95)):
        for sy in (-1, 1):
            for dz in (z0, z0 + hh): caja(nombre + 'm', (sg * w / 2, sy * 0.027, dz), (w - 0.24, 0.014, 0.03), m, padre=P_)
            for dx in (0.13, w - 0.13): caja(nombre + 'm', (sg * dx, sy * 0.027, z0), (0.03, 0.014, hh), m, padre=P_)
    for sy in (-1, 1): e_ = esfera(nombre + 'p', (sg * (w - 0.07), sy * 0.07, 1.0), 0.03, M_LATON); e_.parent = P_
    return P_
P_ENT = hoja('ent', (-0.495, -0.02, 0), 0.99, 2.16, M_OSC); P_LAD = hoja('lad', (XP + 0.03, P1, 0), P1 - P0, 2.08, M_BLANCO); P_LAD.rotation_euler.z = -math.pi / 2
for yy in (P0 - 0.045, P1 + 0.045): caja('marco_l', (XP - 0.01, yy, 0), (0.2, 0.09, 2.17), M_BLANCO)
caja('marco_l', (XP - 0.01, (P0 + P1) / 2, 2.1), (0.2, P1 - P0 + 0.18, 0.1), M_BLANCO)
# habitación de al lado: caja cerrada con un foco cálido al fondo (hace las sombras)
for c, s in (((3.6, P0 - 1.1, 0), (5.0, 0.1, 2.8)), ((3.6, P1 + 1.1, 0), (5.0, 0.1, 2.8)), ((6.1, 6.6, 0), (0.1, 3.2, 2.8)), ((3.6, 6.6, 2.8), (5.0, 3.2, 0.1)), ((3.6, 6.6, -0.1), (5.0, 3.2, 0.1))): caja('hab', c, s, M_PAPEL)
L_HAB = luz('SPOT', (5.6, 6.62, 1.35), 0, (1, 0.62, 0.28), 0.03, spot_size=math.radians(50), spot_blend=0.3); apunta(L_HAB, (5.6, 6.62, 1.35), (-1, 6.62, 1.25))
# escalera que sube a la oscuridad
caja('esc_pared', (2.16, 9.2, 0), (0.12, 3.2, 6), M_PAPEL); caja('esc_techo', (1.55, 9.2, 5.2), (1.4, 3.2, 0.1), M_NEGRO); caja('esc_f', (1.55, ESC0 - 0.05, 2.7), (1.3, 0.1, 3), M_PAPEL); caja('esc_l', (XP + 0.05, 9.1, ZP), (0.1, 2.8, 2.6), M_PAPEL)
for i in range(13):
    caja('peld', (1.55, ESC0 + 0.12 + i * 0.21, 0), (1.05, 0.23, 0.19 * (i + 1)), M_TABLON); caja('huella', (1.53, ESC0 + 0.10 + i * 0.21, 0.19 * (i + 1)), (1.1, 0.26, 0.03), M_OSC)
    if i < 12: caja('balau', (1.03, ESC0 + 0.12 + i * 0.21, 0.19 * (i + 1)), (0.035, 0.035, 0.86), M_BLANCO)
caja('poste_e', (1.03, ESC0 - 0.05, 0), (0.12, 0.12, 1.25), M_OSC); esfera('poste_b', (1.03, ESC0 - 0.05, 1.32), 0.075, M_OSC)
o = caja('pasam', (1.03, ESC0 + 1.27, 2.2), (0.07, 3.35, 0.06), M_OSC); o.rotation_euler.x = math.atan2(0.19, 0.21)
# ventana del fondo con luna y cortina que se mueve
caja('vf_v', (0, YF + 0.1, 0.9), (0.05, 0.05, 1.3), M_BLANCO); caja('vf_h', (0, YF + 0.1, 1.52), (1.0, 0.05, 0.05), M_BLANCO)
for a in (-0.53, 0.53): caja('vf_j', (a, YF - 0.02, 0.86), (0.09, 0.08, 1.4), M_BLANCO)
caja('vf_a', (0, YF - 0.05, 0.84), (1.25, 0.18, 0.05), M_BLANCO); caja('vf_cielo', (0, YF + 0.7, 0.4), (3, 0.02, 2.4), mat_luz('cielo_v', '#27406e', 0.55))
EM_CIELO = bpy.data.materials['cielo_v'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
L_VF = luz('SPOT', (0.9, YF + 2.6, 3.6), 900, (0.5, 0.66, 1.0), 0.05, spot_size=math.radians(40)); apunta(L_VF, (0.9, YF + 2.6, 3.6), (-0.1, 8.6, 0))
M_CORT = pbr('rough_linen', 0.5, nombre='cortina', tinte='#8d8778', bump=0.5)
CORT = [rejilla('cortina', 26, 8, lambda u, v, sg=sg: (sg * (0.30 + 0.36 * u), YF - 0.12 + 0.035 * math.sin(u * 26), 0.35 + 1.95 * v), M_CORT) for sg in (-1, 1)]
K_CORT = [clave(c_, 'aire', lambda c: c + V(-0.06, -0.42, 0.10) * (1 - (c.z - 0.35) / 1.95) ** 1.5 * (0.6 + 0.4 * math.sin(c.x * 9))) for c_ in CORT]
# ---------- tubería (pared izquierda, por encima del friso) ----------
TUBO = vacio('tubo', (0, 0, 0)); TX = -XP + 0.06
def tubo(a, b, r=0.024):
    a, b = Vector(a), Vector(b); o = cilindro('tubo', (0, 0, 0), r, 1.0, M_COBRE, 20, padre=TUBO); o.scale.z = (b - a).length; o.location = (a + b) / 2; o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); return o
tubo((TX, 1.3, 1.02), (TX, 4.35, 1.02)); tubo((TX, 4.35, 1.02), (TX, 4.35, 2.75)); tubo((TX, 1.3, 1.02), (TX, 1.3, 2.75)); tubo((TX, 2.0, 1.10), (TX, 4.2, 1.10), 0.014); tubo((TX, 4.2, 1.1), (TX, 4.2, 2.75), 0.014)
for p in ((TX, 4.35, 1.02), (TX, 1.3, 1.02)): esfera('codo', p, 0.036, M_COBRE).parent = TUBO
for yy in (1.7, 2.5, 3.3, 4.0): caja('abraz', (TX - 0.01, yy, 0.985), (0.075, 0.035, 0.16), M_HIERRO)
VALV = vacio('valvula', (TX + 0.05, 2.9, 1.02)); VALV.parent = TUBO
bpy.ops.mesh.primitive_torus_add(major_radius=0.055, minor_radius=0.009, rotation=(0, math.pi / 2, 0)); _v = bpy.context.object; _v.data.materials.append(mat('rojo_v', '#6e1a12', 0.5)); _v.parent = VALV; _v.location = (0.05, 0, 0); suave(_v)
for a in range(3): c_ = caja('radio', (0.05, 0, 0), (0.008, 0.1, 0.01), M_HIERRO, padre=VALV); c_.rotation_euler.x = a * math.pi / 3
cc_ = cilindro('eje_v', (0, 0, 0), 0.012, 0.07, M_LATON, padre=VALV); cc_.rotation_euler.y = math.pi / 2; cc_.location = (0.02, 0, 0)
# ---------- muebles y detalles ----------
RELOJ = modelo('vintage_grandfather_clock_01', (-0.72, 8.75, 0), (0, 0, math.pi / 2), 1.0, asentar=False)
MESA_Y = 3.35; M_MESA = pbr('old_wood_floor', 1.1, nombre='mesa', tinte='#c8a078', bump=0.4); caja('mesa_t', (0.66, MESA_Y, 0.76), (0.62, 1.0, 0.035), M_MESA); caja('mesa_c', (0.68, MESA_Y, 0.64), (0.54, 0.92, 0.12), M_OSC)
for a in (0.42, 0.92):
    for b in (-0.44, 0.44): cilindro('mesa_p', (a, MESA_Y + b, 0), 0.018, 0.66, M_OSC, 12, r2=0.03)
cilindro('lamp_b', (0.82, MESA_Y + 0.42, 0.795), 0.07, 0.02, M_LATON, 28); cilindro('lamp_c', (0.82, MESA_Y + 0.42, 0.81), 0.011, 0.27, M_LATON)
M_PANT = mat_luz('pantalla', '#f0b468', 1.5); EM_PANT = M_PANT.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
_p = cilindro('lamp_p', (0.82, MESA_Y + 0.42, 1.06), 0.15, 0.2, M_PANT, 32, r2=0.09); L_MESA = luz('POINT', (0.82, MESA_Y + 0.42, 1.03), 14, (1, 0.62, 0.3), 0.05); _p.visible_shadow = False
modelo('book_encyclopedia_set_01', (0.84, MESA_Y - 0.36, 0.795), (0, 0, -1.2), 0.7, asentar=False)
modelo('painted_wooden_chair_01', (-0.66, 9.6, 0), (0, 0, -1.9), 1.0, asentar=False)
for sx, yy, zz, w, h, c in ((1, 1.2, 1.35, 0.42, 0.55, '#3d3428'), (1, 2.05, 1.5, 0.34, 0.44, '#2f3a36'), (1, 4.9, 1.4, 0.5, 0.62, '#40352c'), (-1, 7.6, 1.45, 0.4, 0.5, '#2d3238'), (-1, 0.7, 1.45, 0.4, 0.52, '#3a2f2a')):
    caja('cuadro', (sx * (XP - 0.02), yy, zz), (0.04, w, h), M_LATON); caja('lienzo', (sx * (XP - 0.036), yy, zz + 0.045), (0.02, w - 0.09, h - 0.09), mat_ruido(f'lienzo{yy}', c, '#15110d', 5, 0.35, 0.1))
LAMP = vacio('lampara', (0.0, 5.45, ZP)); cilindro('cadena', (0, 0, -0.55), 0.006, 0.55, M_HIERRO, padre=LAMP); cilindro('roseton', (0, 0, -0.03), 0.13, 0.03, M_YESO, 32, padre=LAMP)
_t = cilindro('tulipa', (0, 0, -0.72), 0.17, 0.17, mat_luz('tulipa', '#f3bd78', 1.6), 32, padre=LAMP, r2=0.05); _t.visible_shadow = False; EM_TUL = bpy.data.materials['tulipa'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
_b = esfera('bomb', (0, 0, -0.68), 0.04, mat_luz('bomb', '#ffc880', 10)); _b.parent = LAMP; _b.visible_shadow = False; EM_BOMB = bpy.data.materials['bomb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
L_LAMP = luz('POINT', (0, 0, -0.74), 40, (1, 0.66, 0.34), 0.05); L_LAMP.parent = LAMP
L_SAL = luz('AREA', (0, 3.9, 2.55), 0, (1, 0.70, 0.42), size=0.5); apunta(L_SAL, (0, 3.9, 2.55), (0, 0.6, 0.9)); L_SAL.data.volume_factor = 0.0
L_FIG = luz('SPOT', (-0.5, 8.75, 2.6), 0, (0.55, 0.70, 1.0), 0.05, spot_size=math.radians(130), spot_blend=0.6); apunta(L_FIG, (-0.5, 8.75, 2.6), (0.1, 10.4, 1.3))
L_CUAD = luz('AREA', (0.95, 3.9, 1.7), 0, (1, 0.72, 0.44), size=0.35)
L_REL = luz('AREA', (0, 0, 0), 0, (0.45, 0.6, 1.0), size=0.8)   # relleno frío muy suave junto a la cámara
# ---------- polvo y cascotes ----------
M_POLVO = mat('polvo', '#b8ab94', 1.0); bm = bmesh.new()
MOTAS = [esfera('mota', FUERA, 0.0011 + 0.0011 * (i % 4), M_POLVO, 1) for i in range(230)]
def cascote(i):
    me = bpy.data.meshes.new('casc'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); [setattr(v, 'co', Vector((v.co.x * rnd.uniform(0.6, 1.3), v.co.y * rnd.uniform(0.6, 1.3), v.co.z * 0.4)) * rnd.uniform(0.7, 1.2)) for v in bm.verts]
    bm.to_mesh(me); bm.free(); me.materials.append(M_YESO); o = obj('casc', me, FUERA); o.scale = (rnd.uniform(0.012, 0.045),) * 3; return o
CASC = [cascote(i) for i in range(26)]
_nm = [0]
def polvo(p, t0, t, n, r=0.1, vz=0.0, g=2.2, vida=2.6, ax=V(1, 1, 0)):
    """n motas que salen de p en t0; caen con freno del aire y se dispersan."""
    b0 = _nm[0]; _nm[0] += n
    if t < t0 or t > t0 + vida: return
    for j in range(n):
        q = MOTAS[(b0 + j) % len(MOTAS)]; h1, h2, h3 = (math.sin((j + 1) * a) * 43758.5 % 1 for a in (12.9, 78.2, 37.7)); u = t - t0 - h3 * 0.18
        if u < 0: continue
        a_ = h1 * 6.283; f = 1 - math.exp(-u * 3); d = V(math.cos(a_) * ax.x, math.sin(a_) * ax.y, math.sin(a_) * ax.z) * r * (0.25 + h2) * (0.4 + 0.9 * f)
        z = vz * (0.5 + h3) * f / 3 - g * (0.25 + 0.75 * h2) * (u - f / 3) / 3
        w = p + d + V(0, 0, z); w.z = max(0.006, w.z); q.location = w

# ================= personas: la dueña y «lo otro» (solo se ven sus sombras y la silueta de la ventana) =================
for _x in list(bpy.data.materials) + list(bpy.data.meshes): _x.use_fake_user = True   # MPFB purga lo que aún no se usa
DUENA = persona('duena', FUERA, 0, sexo=0.0, edad=0.75, peso=0.55, alto=0.4, piel='old_caucasian_female', pelo='bob02', ropa=['female_elegantsuit01', 'shoes01'])
OTRO = persona('otro', FUERA, 0, sexo=1.0, edad=0.6, peso=0.12, musculo=0.2, alto=0.95, piel='middleage_caucasian_male', pelo=None, ropa=['male_elegantsuit01', 'shoes01'], brazos=65)
OTRO.scale = (0.9, 0.9, 1.04)
YO = Manos()
for o_ in OTRO.children_recursive:        # siempre silueta: vestido y negro entero, nunca se le ve la cara
    if o_.type == 'MESH':
        for i_ in range(len(o_.data.materials)): o_.data.materials[i_] = M_NEGRO
for r_ in (DUENA, OTRO):
    for n_ in ('head', 'neck02', 'neck01', 'upperarm01.R', 'upperarm01.L', 'lowerarm01.R', 'spine03'): r_.pose.bones[n_].rotation_mode = 'XYZ'
BR0 = OTRO.pose.bones['upperarm01.R'].rotation_euler.copy()

# ================= linterna, fonendo, lápiz y cuaderno =================
LINT = vacio('linterna'); LINT.rotation_mode = 'QUATERNION'   # eje Z = hacia donde alumbra
cilindro('l_cuerpo', (0, 0, -0.09), 0.0165, 0.17, M_HIERRO, 28, padre=LINT); cilindro('l_cab', (0, 0, 0.075), 0.0175, 0.045, M_HIERRO, 28, padre=LINT, r2=0.028); cilindro('l_aro', (0, 0, 0.12), 0.0295, 0.014, M_LATON, 28, padre=LINT)
for j in range(5): cilindro('l_an', (0, 0, -0.07 + j * 0.022), 0.0176, 0.006, M_GOMA, 28, padre=LINT)
cilindro('l_len', (0, 0, 0.128), 0.025, 0.004, mat_luz('lente', '#fff0d0', 18), 28, padre=LINT); EM_LENTE = bpy.data.materials['lente'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
FOCO = luz('SPOT', (0, 0, 0), 0, (1, 0.9, 0.74), 0.012, spot_size=math.radians(46), spot_blend=0.55); FOCO2 = luz('SPOT', (0, 0, 0), 0, (1, 0.94, 0.82), 0.012, spot_size=math.radians(20), spot_blend=0.8)
FONE = vacio('fonendo'); FONE.rotation_mode = 'QUATERNION'    # eje Z = hacia la pared
cilindro('f_disco', (0, 0, -0.012), 0.029, 0.012, M_CROMO, 36, padre=FONE); cilindro('f_aro', (0, 0, -0.004), 0.031, 0.006, M_GOMA, 36, padre=FONE); cilindro('f_cuello', (0, 0, -0.035), 0.008, 0.024, M_CROMO, 20, padre=FONE)
_cu = bpy.data.curves.new('f_tubo', 'CURVE'); _cu.dimensions = '3D'; _cu.bevel_depth = 0.0055; _cu.resolution_u = 24; F_SP = _cu.splines.new('BEZIER'); F_SP.bezier_points.add(2); _cu.materials.append(M_GOMA); F_TUBO = obj('f_tubo', _cu)
LAPIZ = vacio('lapiz'); LAPIZ.rotation_mode = 'QUATERNION'    # origen en la punta, eje Z hacia la goma
cilindro('z_mina', (0, 0, 0), 0.0004, 0.006, M_NEGRO, 10, padre=LAPIZ, r2=0.0012); cilindro('z_mad', (0, 0, 0.006), 0.0012, 0.018, mat('mad_lap', '#c9a070', 0.8), 12, padre=LAPIZ, r2=0.0042)
_c = cilindro('z_cue', (0, 0, 0.024), 0.0042, 0.135, mat('lap_am', '#c07a12', 0.35), 6, padre=LAPIZ); cilindro('z_vir', (0, 0, 0.159), 0.0045, 0.01, M_LATON, 16, padre=LAPIZ); cilindro('z_gom', (0, 0, 0.169), 0.0042, 0.01, mat('goma_l', '#a8544c', 0.9), 16, padre=LAPIZ)
CUAD = vacio('cuaderno'); CUAD.rotation_mode = 'QUATERNION'   # abierto: X = ancho, Y = alto (hacia arriba de la página), Z = normal
PW, PH_ = 0.165, 0.235
M_HOJA = mat_ruido('hoja', '#d9c9a4', '#e6d9b8', 14, 0.9, 0.05); M_CUERO = mat_ruido('cuero_c', '#2a1710', '#3b2116', 30, 0.55, 0.4)
caja('c_tapa', (0, 0, -0.012), (PW * 2 + 0.02, PH_ + 0.02, 0.006), M_CUERO, padre=CUAD)
for sx in (-1, 1):
    def pag(u, v, sx=sx): x = u * PW; return (sx * x, (v - 0.5) * PH_, 0.004 + 0.011 * math.sin(min(1, x / PW * 1.15 + 0.02) * math.pi) ** 0.8)
    h_ = rejilla('hoja', 24, 2, pag, M_HOJA); h_.parent = CUAD
    caja('c_hojas', (sx * PW / 2, 0, -0.006), (PW - 0.004, PH_ - 0.004, 0.011), M_HOJA, padre=CUAD)
M_RAYA = mat('raya', '#8fa0b0', 0.95)
def alt_pag(x): return 0.004 + 0.011 * math.sin(min(1, abs(x) / PW * 1.15 + 0.02) * math.pi) ** 0.8
SEP = 0.0205
for sx in (-1, 1):
    for j in range(10):
        yy = PH_ / 2 - 0.028 - j * SEP; cu = bpy.data.curves.new('raya', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.00022; sp = cu.splines.new('POLY'); sp.points.add(12)
        for q, u in zip(sp.points, range(13)): xx = sx * (0.012 + (PW - 0.02) * u / 12); q.co = (xx, yy, alt_pag(xx) + 0.0004, 1)
        cu.materials.append(M_RAYA); obj('raya', cu).parent = CUAD
_f = bpy.data.fonts.load('C:/Windows/Fonts/segoesc.ttf'); M_TINTA = mat('grafito', '#15151c', 0.7); M_ROJO = mat('rojo_l', '#8e1c14', 0.8)
from bisect import bisect_right
def ancho_txt(s, tam):
    cu = bpy.data.curves.new('m', 'FONT'); cu.body = s; cu.size = tam; cu.font = _f; o = obj('m', cu); bpy.context.view_layer.update(); w = o.dimensions.x; bpy.data.objects.remove(o); return w
class Escrito:
    """Texto a mano en una página: cada letra es un objeto; se escribe entre t0 y t1 y da la posición de la punta del lápiz."""
    def __init__(s, lineas, sx, fila, tam, t0, t1, m=None, desde=0.012):
        s.L = []; tot = sum(len(l) for l in lineas); n = 0
        for j, l in enumerate(lineas):
            y = PH_ / 2 - 0.028 - (fila + j) * SEP + 0.002; W = ancho_txt(l + '.', tam) or 0.01; x = desde if sx > 0 else -PW + desde; pre = 0.0
            for k_, ch in enumerate(l):
                w = ancho_txt(l[:k_ + 1] + '.', tam) - ancho_txt('.', tam) if ch != ' ' else pre + tam * 0.3
                ta = t0 + (t1 - t0) * n / tot; n += 1
                if ch != ' ':
                    cu = bpy.data.curves.new('letra', 'FONT'); cu.body = ch; cu.size = tam; cu.font = _f; cu.materials.append(m or M_TINTA); o = obj('letra', cu); o.parent = CUAD; _xa, _xb = x + pre, x + max(pre + 0.004, w); o.rotation_euler.y = -math.atan2(alt_pag(_xb) - alt_pag(_xa), _xb - _xa); o.location = (_xa, y, alt_pag(_xa) + 0.0013); o.scale = (0, 0, 0); s.L.append((ta, o, x + pre, y, max(0.004, w - pre)))
                pre = w
        s.t0, s.t1 = t0, t1; s.ts = [l[0] for l in s.L]; s.dt = (t1 - t0) / tot
    def pon(s, t, ver=True):
        for ta, o, x, y, w in s.L: o.scale = (1, 1, 1) if (ver and t >= ta + s.dt * 0.4) else (0, 0, 0)
    def punta(s, t):
        i = max(0, bisect_right(s.ts, t) - 1); ta, o, x, y, w = s.L[i]; u = min(1, (t - ta) / s.dt)
        x2, y2 = (s.L[i + 1][2:4]) if i + 1 < len(s.L) else (x + w, y); nueva = abs(y2 - y) > 0.005
        z = 0.0
        if u < 0.8: px, py = x + w * u / 0.8, y + 0.0045 * math.sin(u * 16)
        else: v = (u - 0.8) / 0.2; px, py = x + w + (x2 - x - w) * v, y + (y2 - y) * v; z = 0.004 * math.sin(v * math.pi)
        return V(px, py, alt_pag(px) + 0.001 + z)
R1 = [Escrito(['Regla 1'], -1, 0, 0.0185, 12.75, 13.7, M_ROJO), Escrito(['Nunca contestes', 'a una casa con', 'su mismo ruido.'], -1, 1, 0.0165, 14.1, 17.2)]
R2 = [Escrito(['Regla 2'], 1, 0, 0.0185, 18.12, 18.7, M_ROJO), Escrito(['Tres noches', 'diciendo lo mismo', 'ya no es un mensaje.'], 1, 1, 0.0165, 18.8, 22.2), Escrito(['Es una cita.'], 1, 5, 0.022, 22.45, 23.35, M_ROJO)]
R3 = [Escrito(['—————'], -1, 1, 0.024, 31.75, 32.15), Escrito(['•  •'], -1, 3, 0.03, 32.2, 32.55), Escrito(['•  •  •'], -1, 5, 0.03, 32.6, 33.3)]
ESCR = R1 + R2 + R3
# ---------- las palabras que se rajan en la pared izquierda ----------
M_TAJO = mat('tajo', '#060403', 1.0); M_BORDE = mat('borde_yeso', '#d6ccb8', 1.0)
TRAZOS = {   # letras hechas a tajos (0–1 de ancho y alto)
    'T': [[(0, .97), (1, 1.02)], [(.52, 1.05), (.46, 0)]], 'U': [[(.05, 1.03), (.1, .3), (.35, .0), (.7, .04), (.92, .35), (.95, 1.05)]],
    'N': [[(.08, 0), (.05, 1.04)], [(.03, 1.0), (.95, .02)], [(.94, -.04), (.97, 1.06)]], 'O': [[(.55, 1.02), (.1, .8), (.04, .3), (.4, -.02), (.9, .22), (.95, .75), (.45, 1.03)]],
    'M': [[(.04, 0), (.1, 1.04)], [(.1, 1.0), (.5, .35)], [(.5, .33), (.93, 1.05)], [(.92, 1.0), (1, -.03)]], 'B': [[(.1, 1.03), (.08, 0)], [(.05, 1), (.75, .85), (.7, .6), (.1, .52)], [(.1, .53), (.9, .38), (.8, .06), (.03, .0)]],
    'R': [[(.1, 1.03), (.08, -.02)], [(.05, 1), (.85, .84), (.75, .58), (.1, .48)], [(.3, .5), (.95, -.04)]], 'E': [[(.1, 1.03), (.07, 0)], [(.05, 1), (.9, 1.03)], [(.08, .52), (.7, .54)], [(.04, .02), (.95, -.02)]],
    'D': [[(.1, 1.04), (.08, -.03)], [(.03, 1), (.75, .85), (.97, .45), (.7, .1), (.02, .0)]], 'I': [[(.5, 1.05), (.46, -.02)]], 'C': [[(.95, .88), (.5, 1.03), (.08, .7), (.08, .28), (.5, -.03), (.95, .14)]],
    'Ó': [[(.55, 1.02), (.1, .8), (.04, .3), (.4, -.02), (.9, .22), (.95, .75), (.45, 1.03)], [(.4, 1.14), (.7, 1.36)]]}
def rayado(txt, y0, z, tam, t0, t1, sem):
    """Cada tajo: surco negro que crece y, debajo, un borde de yeso arrancado más ancho e irregular."""
    r_ = random.Random(sem); L = []; n = sum(len(TRAZOS[c]) for c in txt if c != ' '); x = 0.0; j = 0
    for ch in txt:
        if ch == ' ': x += tam * 0.30; continue
        W = tam * (0.22 if ch == 'I' else 0.72 if ch == 'M' else 0.55); dz = r_.uniform(-0.05, 0.05) * tam
        for tr in TRAZOS[ch]:
            ta = t0 + (t1 - t0) * j / n; j += 1; cs = []
            for rep in range(5):   # 0-1: bordes de yeso; 2-4: surcos
                yeso = rep < 2; cu = bpy.data.curves.new('tajo', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 1; sp = cu.splines.new('POLY'); pts = []
                des = V(0, r_.gauss(0, 0.028), r_.gauss(0, 0.022)) * tam * (0.6 if yeso else 1.0)
                for a, b in zip(tr[:-1], tr[1:]):
                    m_ = 9
                    for q in range(m_): u = q / m_; pts.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
                pts.append(tr[-1]); sp.points.add(len(pts) - 1)
                for k_, (pt, (u, v)) in enumerate(zip(sp.points, pts)):
                    f = k_ / (len(pts) - 1); g = (0.35 + 0.65 * math.sin(min(1, f * 1.15 + 0.1) * math.pi) ** 0.5)
                    pt.co = (0, u * W + des.y + r_.gauss(0, 0.004) * tam * 2, v * tam + des.z + r_.gauss(0, 0.004) * tam * 2, 1); pt.radius = tam * (r_.uniform(0.020, 0.052) if yeso else r_.uniform(0.011, 0.026)) * g
                cu.materials.append(M_BORDE if yeso else M_TAJO); o = obj('tajo', cu); o.scale = (0.10 if yeso else 0.16, 1, 1); o.location = (-XP + 0.0016 if yeso else -XP + 0.0030, y0 + x, z + dz); cs.append(o)
            c_ = tr[len(tr) // 2]; L.append((ta, cs, V(-XP + 0.03, y0 + x + c_[0] * W, z + c_[1] * tam)))
        x += W + tam * 0.17
    return L
RAYAS = rayado('TU NOMBRE', 4.70, 1.56, 0.30, E['nombre'] - 0.12, E['nombre'] + 0.5, 3) + rayado('TU DIRECCIÓN', 4.72, 1.13, 0.25, E['direc'] - 0.12, E['direc'] + 0.85, 8)
# papel que respira bajo el fonendo (pared izquierda, y 2.05)
FY, FZ = 2.32, 1.5
RESP = rejilla('papel_resp', 60, 60, lambda u, v: (-XP + 0.0025, FY - 0.55 + 1.1 * u, FZ - 0.44 + 1.2 * v), M_PAPEL)
def onda(c, r0): d = math.hypot(c.y - FY, c.z - FZ); return math.exp(-((d - r0) / 0.07) ** 2)
K_RESP = clave(RESP, 'late', lambda c: c + VX * 0.05 * math.exp(-((c.y - FY) ** 2 + (c.z - FZ) ** 2) / 0.05)); K_ONDA = [clave(RESP, f'onda{j}', lambda c, j=j: c + VX * 0.022 * onda(c, 0.08 + 0.10 * j) * sm(0.52, 0.36, max(abs(c.y - FY), abs(c.z - FZ)))) for j in range(4)]

# ================= cámara: curva sin paradas (pchip) + pasos, respiración y golpes =================
def pchip(xs, ys, x):
    n = len(xs)
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    i = bisect_right(xs, x) - 1; h = lambda k: xs[k + 1] - xs[k]; d = lambda k: (ys[k + 1] - ys[k]) / h(k)
    def m(k):
        if k == 0 or k == n - 1: return 0.0
        a, b = d(k - 1), d(k)
        if a * b <= 0: return 0.0
        w1, w2 = 2 * h(k) + h(k - 1), h(k) + 2 * h(k - 1); return (w1 + w2) / (w1 / a + w2 / b)
    H = h(i); s = (x - xs[i]) / H; s2, s3 = s * s, s ** 3
    return ys[i] * (2 * s3 - 3 * s2 + 1) + H * m(i) * (s3 - 2 * s2 + s) + ys[i + 1] * (3 * s2 - 2 * s3) + H * m(i + 1) * (s3 - s2)
C_POS = [(0.0, 0.0, -11.3, 0.95), (2.6, 0.02, -7.2, 0.98), (4.2, 0.0, -4.0, 1.0), (5.2, 0.0, -2.3, 1.35), (6.2, 0.05, -0.5, 1.66), (7.4, 0.08, 0.75, 1.64), (8.6, 0.05, 1.25, 1.62), (9.7, 0.0, 1.55, 1.6),
         (10.6, -0.22, 1.72, 1.6), (11.9, -0.26, 1.78, 1.58), (12.7, 0.42, 2.72, 1.42), (14, 0.42, 2.80, 1.34), (16.95, 0.41, 2.82, 1.30), (17.35, 0.30, 2.80, 1.42), (17.75, 0.30, 2.80, 1.42), (18.15, 0.5, 2.82, 1.31), (22.2, 0.51, 2.93, 1.23), (23.5, 0.48, 2.86, 1.30),
         (24.0, 0.12, 3.2, 1.38), (24.6, 0.12, 3.8, 1.25), (25.3, 0.45, 4.22, 0.98), (31.4, 0.48, 4.24, 0.96), (33.4, 0.5, 4.26, 0.97), (34.5, 0.5, 4.3, 0.98), (35.3, 0.55, 4.34, 1.14), (37.0, 0.6, 4.4, 1.3), (39.5, 0.64, 4.52, 1.36), (40.6, 0.64, 4.55, 1.36), (41.0, 0.66, 4.45, 1.3),
         (43.4, 0.62, 4.45, 1.36), (44.6, 0.42, 4.5, 1.42), (46.6, 0.36, 4.52, 1.44), (47.4, 0.2, 4.35, 1.46), (49.6, 0.1, 3.7, 1.48), (51.1, 0.05, 3.2, 1.48), (52.2, 0.06, 3.32, 1.46)]
C_MIRA = [(0.0, 0.25, 0.0, 3.3), (1.6, 0.9, 0.0, 3.5), (2.6, 1.7, 0.0, 4.0), (3.55, 1.6, 0.0, 3.8), (4.2, 0.25, 0.0, 1.9), (5.2, 0.0, 0.6, 1.4), (6.1, 0.0, 3.4, 1.25), (6.55, 0.05, 1.5, 0.0), (7.2, 0.0, 2.1, 0.0), (7.65, -1.0, 2.7, 1.0), (8.3, -1.0, 3.0, 1.05),
          (8.75, 0.0, 3.6, 2.8), (9.6, 0.0, 4.0, 2.8), (10.3, -1.0, 2.35, 1.5), (11.9, -1.0, 2.4, 1.48), (12.7, 0.6, 3.4, 0.62), (16.95, 0.58, 3.42, 0.62), (17.32, 0.0, 9.0, 1.42), (17.75, 0.0, 9.0, 1.40), (18.12, 0.66, 3.42, 0.62), (22.1, 0.66, 3.44, 0.64), (23.5, 0.6, 3.6, 0.72),
          (24.4, 0.1, 5.4, 0.8), (25.3, -0.1, 7.6, 0.95), (26.3, -0.1, 8.2, 0.8), (26.9, -0.1, 6.6, 0.0), (27.75, -0.05, 5.3, 0.0), (28.05, -1.0, 4.28, 1.35), (29.3, -1.0, 4.28, 1.45), (29.9, 0.05, 7.0, 2.8), (30.4, -0.25, 6.0, 2.8), (31.05, -0.15, 5.1, 2.8), (31.3, -0.12, 5.1, 2.7),
          (31.8, 0.5, 4.68, 0.48), (33.35, 0.5, 4.68, 0.48), (33.75, 0.2, 4.85, 0.05), (34.5, -0.75, 5.3, 0.05), (35.05, -1.0, 5.25, 1.45), (37.0, -1.0, 5.45, 1.42), (38.0, -1.0, 6.4, 1.28), (39.6, -1.0, 6.5, 1.3), (40.6, -1.0, 6.45, 1.3), (40.95, -0.1, 6.1, 2.8), (41.7, -0.1, 6.0, 2.75),
          (42.4, -1.0, 6.5, 1.35), (43.6, -1.0, 6.5, 1.35), (44.6, -1.0, 5.55, 1.36), (46.5, -1.0, 5.5, 1.36), (47.35, -0.1, 0.0, 1.35), (49.5, 0.0, 0.0, 1.3), (52.2, 0.0, 0.0, 1.25)]
C_LEN = [(0, 15), (3.3, 17), (5.2, 16), (6.2, 15), (9.6, 15), (10.8, 17), (12.8, 19), (14, 25), (16.9, 26), (17.32, 24), (17.75, 26), (18.15, 25), (22.0, 27), (23.3, 17.5), (25.2, 15), (31.3, 15), (31.9, 18.5), (33.4, 18.5), (34.5, 16.5), (35.2, 15.5), (37, 16.5), (39.6, 17), (40.95, 14), (42.4, 17), (43.6, 18), (44.7, 17), (46.6, 17), (47.4, 14.5), (51.1, 19), (52.2, 19)]
def cur(C, t): xs = [c[0] for c in C]; return [pchip(xs, [c[k] for c in C], t) for k in range(1, len(C[0]))]
CHOQUES = [(E['tonk'][0], 0.35), (E['tonk'][1], 0.4), (E['pisa'][0], 0.35), (E['pisa'][1], 0.55), (E['pisa'][2], 0.8), (E['golpe'], 1.6), (E['portazo'], 1.8), (E['flash'], 0.3)]
def camara(t):
    p = V(*cur(C_POS, t)); m = V(*cur(C_MIRA, t)); f = cur(C_LEN, t)[0]
    v = (V(*cur(C_POS, t + 0.05)) - V(*cur(C_POS, t - 0.05))).length / 0.1; anda = min(1, v / 1.1); fase = t * 2 * math.pi * 0.95
    p += V(0.022 * math.sin(fase) * anda, 0, 0.026 * abs(math.sin(fase)) * anda) + V(ruido(t, 0.9, 1), ruido(t, 0.8, 2), ruido(t, 1.0, 3)) * 0.0045
    dist = (m - p).length; m += V(ruido(t, 1.1, 5), ruido(t, 0.9, 6), ruido(t, 1.3, 7)) * 0.006 * dist
    giro = 0.012 * math.sin(fase) * anda + 0.006 * ruido(t, 0.7, 9)
    for t0, a in CHOQUES:
        if 0 <= t - t0 < 0.7: g = a * math.exp(-(t - t0) * 7); m += V(math.sin(t * 91), math.sin(t * 73 + 1), math.sin(t * 83 + 2)) * 0.02 * dist * g; giro += 0.02 * g * math.sin(t * 67)
    return p, m, f, giro

# ================= coreografía =================
def puls(t, t0, sube=0.05, baja=0.4): return 0.0 if t < t0 else min(1, (t - t0) / sube) * math.exp(-max(0, t - t0 - sube) / baja)
def cadenas(t): return sum(a * math.exp(-(t - t0) * 0.55) * math.sin((t - t0) * 4.3) for t0, a in ((8.55, 0.10), (E['pisa'][0], 0.05), (E['pisa'][1], 0.08), (E['pisa'][2], 0.13), (E['golpe'], 0.33)) if t > t0)
def titila(t, a, b, sem=1): return 1.0 if not a <= t < b else (0.12 if math.sin(math.floor(t * 17) * 12.9 * sem) * 43758.5 % 1 < 0.5 else 0.85)
PINZA = {}
def hacia(p, m): d = (m - p); d.normalize(); der = d.cross(VZ).normalized(); arr = der.cross(d); return d, der, arr
# el ojo del canal es la ventana redonda del ático: se abre, te sigue al acercarte y parpadea
def _disco(n, r, y, m, r0=0.0, seg=64):
    vs = []; fs = []
    for i in range(seg):
        a = i * 2 * math.pi / seg; vs += [(r0 * math.cos(a), y, r0 * math.sin(a)), (r * math.cos(a), y, r * math.sin(a))]
    for i in range(seg): j = (i + 1) % seg; fs.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    me = bpy.data.meshes.new(n); me.from_pydata(vs, [], fs); me.materials.append(m); return obj(n, me)
OJO = vacio('ojo', (0, -0.215, 7.58)); IRIS = vacio('iris', (0, 0, 0)); IRIS.parent = OJO
M_IR1 = mat_luz('iris1', '#F59E0B', 2.2); M_IR2 = mat_luz('iris2', '#a85a06', 1.0); EM_OJO = [m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for m_ in (M_IR1, M_IR2)]
_disco('ojo_fondo', 0.43, 0.012, M_NEGRO).location = OJO.location
for n_, r_, y_, m_, r0_ in (('iris_b', 0.27, 0, M_IR2, 0.0), ('iris_a', 0.27, -0.004, M_IR1, 0.225), ('iris_c', 0.165, -0.004, M_IR1, 0.13), ('pupila', 0.12, -0.008, M_NEGRO, 0.0)): _disco(n_, r_, y_, m_, r0_).parent = IRIS
for i_ in range(28):
    a_ = i_ * 2 * math.pi / 28; o_ = _disco('fibra', 0.0065, -0.004, M_IR1, 0, 8); o_.parent = IRIS; o_.scale = (1, 1, 6); o_.rotation_euler.y = math.pi / 2 - a_; o_.location = (0.197 * math.cos(a_), 0, 0.197 * math.sin(a_))
_g = _disco('brillo', 0.035, -0.012, mat_luz('brillo_o', '#fff4dc', 5), 0, 24); _g.parent = IRIS; _g.location = (0.075, 0, 0.085)
def ojo(t):
    ab = sm(0.55, 0.85, t) * (1 - 0.96 * puls(t, 2.05, 0.07, 0.09)) * (1 - sm(E['apaga'], E['apaga'] + 0.12, t)); OJO.scale = (1, 1, max(0.001, ab)); OJO.hide_render = ab < 0.01
    IRIS.location = (0.10 * sm(1.0, 1.35, t) - 0.13 * sm(1.6, 1.9, t), 0, -0.09 * sm(0.9, 2.4, t))
def poner(t):
    ojo(t)
    p, m, f, giro = camara(t); mira(p, m, giro); cam_d.lens = f; d, der, arr = hacia(p, m); dentro = sm(5.6, 6.6, t); _nm[0] = 0
    for q in MOTAS: q.location = FUERA
    dh = V(d.x, d.y, 0).normalized(); rumbo = math.atan2(-dh.x, dh.y)
    # --- luces ---
    rayo = 6.5 * (puls(t, 0.02, 0.02, 0.10) + 0.8 * puls(t, 0.24, 0.02, 0.22)) + 3.0 * puls(t, 3.05, 0.03, 0.18) + 5 * puls(t, 49.0, 0.02, 0.16) + 4 * puls(t, 49.25, 0.02, 0.2)
    fuera_b = sm(46.7, 47.3, t)
    LUNA.data.energy = 0.9 + 1.2 * fuera_b + (2.2 - 1.1 * fuera_b) * rayo; MUNDO.default_value = max(0.5 * (1 - dentro), 0.06, 0.22 * fuera_b) + 0.16 * rayo * (1 - dentro) + 0.02 * rayo
    enc = (1 - sm(E['apaga'], E['apaga'] + 0.06, t)) * titila(t, E['apaga'] - 0.45, E['apaga'], 2); EM_ESTOR.default_value = 2.4 * enc; L_VENT.data.energy = 40 * enc
    FAROL.rotation_euler = (0.10 * math.sin(t * 2.1), 0.14 * math.sin(t * 1.7 + 1), 0); L_FAROL.data.energy = (90 + 160 * fuera_b) * (0.85 + 0.15 * math.sin(t * 9) * math.sin(t * 23))
    osc = sm(E['oscuro'], E['oscuro'] + 0.25, t); apag = 1.0 if t < E['golpe'] + 0.05 or t > E['vuelve'] else 0.0; final = 1 - sm(E['portazo'], E['portazo'] + 0.03, t)
    kl = titila(t, 8.6, 9.2) * titila(t, 16.95, 17.3, 2) * (0.0 if 17.3 <= t < 17.62 else 1) * titila(t, 17.62, 17.8, 4) * (0.55 + 0.45 * titila(t, 20.25, 20.55, 6)) * titila(t, 22.9, 23.5, 3) * titila(t, E['oscuro'] - 0.35, E['oscuro'], 5) * titila(t, 31.0, 31.35, 7) * titila(t, E['vuelve'], E['vuelve'] + 0.4, 4) * titila(t, 50.2, 50.7, 6) * apag * final
    L_LAMP.data.energy = 130 * kl * (1 - 0.80 * osc - 0.12 * sm(36.8, 37.6, t) + 0.35 * sm(46.6, 47.2, t)); EM_TUL.default_value = 1.5 * kl * (1 - 0.72 * osc); EM_BOMB.default_value = 9 * kl * (1 - 0.6 * osc); L_MESA.data.energy = 34 * kl * (1 - 0.93 * osc + 1.3 * sm(46.4, 47.0, t)); EM_PANT.default_value = 1.4 * kl * (1 - 0.93 * osc + 0.8 * sm(46.4, 47.0, t))
    L_SAL.data.energy = 42 * kl * sm(46.6, 47.1, t)
    L_CUAD.data.energy = 9 * kl * sm(12.0, 12.6, t) * (1 - sm(23.6, 24.4, t)); apunta(L_CUAD, (0.98, 4.0, 1.75), (0.5, 3.2, 0.8))
    NIEBLA_IN.default_value = 0.045 + 0.02 * osc - 0.04 * fuera_b
    vis = 1.0 if 17.3 <= t < 17.62 else 0.0; EM_CIELO.default_value = 0.55 + vis * 7 * (0.6 + 0.4 * math.sin(t * 90)); L_VF.data.energy = 900 + 9000 * vis; L_FIG.data.energy = 420 * vis * (0.65 + 0.35 * math.sin(t * 90))
    LAMP.rotation_euler = (cadenas(t), 0.3 * cadenas(t + 0.3) if t > 9 else 0, 0)
    # --- puertas ---
    P_ENT.rotation_euler.z = math.radians(104) * (0.10 * sm(E['abre'] - 0.3, E['abre'], t) + 0.90 * sm(E['abre'] + 0.1, E['abre'] + 1.5, t)) * (1 - sm(E['portazo'] - 0.16, E['portazo'], t) ** 2) if t < 47 else math.radians(78 + 3 * math.sin(t * 1.5)) * (1 - sm(E['portazo'] - 0.2, E['portazo'], t))
    a_l = 0.72 * sm(E['cita'] - 0.15, E['cita'] + 0.9, t) + 0.28 * sm(E['duena'] - 0.3, E['duena'] + 0.5, t); P_LAD.rotation_euler.z = -math.pi / 2 + math.radians(100) * a_l
    L_HAB.data.energy = 3800 * apag * titila(t, E['vuelve'], E['vuelve'] + 0.35, 9) * sm(E['cita'] - 0.3, E['cita'], t) * final
    # --- la dueña y lo otro ---
    if t < 6: DUENA.location = V(WX - 1.0 + 1.0 * sm(E['cruza'] - 1.6, E['cruza'] + 0.2, t), 0.45, WZ + 0.08); DUENA.rotation_euler.z = math.pi / 2 * (1 - sm(E['cruza'], E['cruza'] + 0.4, t))
    else:
        ll = sm(E['duena'], E['duena'] + 1.0, t); atras = 0.22 * sm(E['golpe'], E['golpe'] + 0.3, t)
        DUENA.location = V(1.55 + 0.75 * sm(38.1, 40.5, t) * (1 - sm(43.6, 44.4, t)), 7.75 - 1.02 * ll + atras * 0.4, 0.012 * abs(math.sin(t * 7)) * (ll * (1 - ll) * 4)) if t > E['duena'] - 0.05 else FUERA; DUENA.rotation_euler.z = -math.pi / 2 + 0.9 * (1 - ll)
        b = DUENA.pose.bones; lad = sm(E['dice'] - 0.1, E['dice'] + 0.4, t) * (1 - sm(E['golpe'], E['golpe'] + 0.2, t)); up = sm(E['golpe'] + 0.05, E['golpe'] + 0.35, t) * (1 - sm(43.5, 44.5, t))
        b['head'].rotation_euler = (-0.35 * up + 0.05 * math.sin(t * 1.4), 0, 0.32 * lad); b['neck02'].rotation_euler = (-0.12 * up, 0, 0.1 * lad)
    if 47.2 < t:              # el rayo lo enseña fuera, esperándote en el camino; al segundo destello ya no está
        OTRO.location = V(0.0, -4.6, -0.57) if 48.95 < t < 49.24 else FUERA; OTRO.rotation_euler.z = math.pi; OTRO.pose.bones['head'].rotation_euler = (0.1, 0, 0.4)
    elif t > E['vuelve']:   # al volver la luz hay una segunda sombra detrás de ella; levanta el brazo muy despacio
        OTRO.location = V(1.62, 6.27 + 0.06 * sm(42.5, 50, t), 0); OTRO.rotation_euler.z = -math.pi / 2; sub = sm(42.3, 44.0, t); b = OTRO.pose.bones
        b['upperarm01.R'].rotation_euler = (BR0.x, BR0.y, BR0.z); b['head'].rotation_euler = (0.25, 0, -0.45 * sub)
    elif 17.3 <= t < 17.62:   # sin luz: hay alguien de pie al fondo, delante de la ventana; vuelve la luz y no hay nadie
        OTRO.location = V(0.12, 8.2, 0); OTRO.rotation_euler.z = 0; OTRO.pose.bones['head'].rotation_euler = (0.1, 0, 0.35)
    else: OTRO.location = FUERA
    polvo(V(0.52, 3.35, 1.75), 20.25, t, 26, r=0.16, g=1.6, vida=1.5)
    # --- tablas del suelo ---
    for o, y, r in TABLAS:
        z = 0.0; g = 0.0
        d1 = abs(y - 1.45); 
        if d1 < 0.5: a = puls(t, E['cruje1'] + 0.05 + d1 * 0.25, 0.12, 0.35); z -= 0.022 * a * (1 - d1 / 0.5); g += 0.02 * a * r
        tw = E['ola'] + (9.6 - y) / 4.6                      # la ola: del fondo hacia ti
        u = t - tw
        if y > 4.4 and -0.25 < u < 0.6: a = math.exp(-(u / 0.13) ** 2); z += 0.085 * a * sm(4.3, 5.1, y); g += 0.05 * a * r
        for t0, a0 in ((E['golpe'], 0.018),):
            a = puls(t, t0, 0.02, 0.12); z += a0 * a * (0.5 + 0.5 * r)
        o.location.z = -0.03 + z; o.rotation_euler = (-0.35 * z / 0.085 * 0.6 if z > 0.004 else 0, g, 0)
    for j in range(5): polvo(V(0, 8.4 - 1.0 * j, 0.03), E['ola'] + (1.2 + 1.0 * j) / 4.6, t, 16, r=0.9, vz=1.5, g=1.0, vida=1.6, ax=V(1, 0.25, 0))
    polvo(V(0.05, 1.45, 0.02), E['cruje1'] + 0.1, t, 16, r=0.3, vz=1.0, g=0.8, vida=1.4)
    # --- tubería ---
    v = sum(a * math.exp(-(t - t0) * 9) * math.sin((t - t0) * 75) for t0, a in ((E['tubo1'], 0.6), (E['tubo1'] + 0.3, 0.6), (E['tonk'][0], 1.0), (E['tonk'][1], 1.25)) if t > t0)
    TUBO.location = V(0.013 * v, 0.004 * v, 0.010 * v); VALV.rotation_euler.x = 1.4 * sm(E['tubo1'], E['tubo1'] + 0.7, t) + 1.0 * sm(E['tonk'][0], E['tonk'][0] + 0.15, t) + 1.3 * sm(E['tonk'][1], E['tonk'][1] + 0.2, t)
    for t0 in (E['tubo1'], E['tonk'][0], E['tonk'][1]):
        for yy in ((2.5, 3.3) if t0 < 10 else (4.35, 4.0)): polvo(V(TX, yy, 1.0 if t0 < 10 else 1.5), t0, t, 12, r=0.05, g=2.4, vida=1.6)
    # --- techo ---
    for j, (k_, t0) in enumerate(zip(K_PASO, E['pisa'])): k_.value = 0.5 * sm(t0, t0 + 0.05, t) + 0.5 * puls(t, t0, 0.05, 0.22); PISADAS[j][1].value = k_.value; PISADAS[j][0].hide_render = t < t0; polvo(PASO_P[j] + V(0, 0, ZP - 0.05), t0, t, 34, r=0.22, g=2.2)
    pre = puls(t, 8.55, 0.05, 0.2) + puls(t, 8.95, 0.05, 0.2)
    polvo(V(0.05, 3.4, ZP - 0.02), 8.55, t, 22, r=0.25, g=2.0, vida=1.8); polvo(V(0.1, 4.2, ZP - 0.02), 8.95, t, 22, r=0.25, g=2.0, vida=1.6)
    K_GOLPE.value = sm(E['golpe'], E['golpe'] + 0.05, t) * 0.55 + 0.45 * puls(t, E['golpe'], 0.05, 0.18) + 0.12 * puls(t, 42.9, 0.4, 0.7)
    for g_ in GR_TECHO: g_.data.bevel_factor_end = sm(E['golpe'], E['golpe'] + 0.22, t); g_.location.z = 0 if t >= E['golpe'] else -999
    polvo(V(GOLPE_P.x, GOLPE_P.y, ZP - 0.12), E['golpe'], t, 70, r=0.55, g=2.3, vida=3.0)
    for j, o in enumerate(CASC):
        u = t - E['golpe'] - 0.02 * (j % 5)
        if u < 0: o.location = FUERA; continue
        a_, r_ = j * 2.4, 0.12 + 0.5 * (j * 37 % 10) / 10; h = ZP - 0.15; tf = math.sqrt(2 * h / 9.8); xy = V(math.cos(a_), math.sin(a_), 0) * r_ * min(u, tf + 0.35) * 1.1
        z = h - 4.9 * u * u if u < tf else 0.012 + 0.10 * abs(math.sin(min(1, (u - tf) / 0.3) * math.pi)) * (1 if u < tf + 0.3 else 0)
        o.location = V(GOLPE_P.x, GOLPE_P.y, 0) + xy + V(0, 0, max(0.012, z)); o.rotation_euler = (min(u, tf + 0.3) * (4 + j % 3), min(u, tf + 0.3) * (3 + j % 4), j)
    # --- ventana del fondo y papel que late ---
    for j, k_ in enumerate(K_CORT): k_.value = 0.35 + 0.35 * math.sin(t * 1.3 + j) + 0.2 * math.sin(t * 2.9 + 2 * j)
    late = sm(10.55, 10.9, t) * (1 - sm(12.2, 12.6, t)); K_RESP.value = late * (0.5 + 0.5 * math.sin((t - 10.7) * 2 * math.pi * 0.9)); 
    for j, k_ in enumerate(K_ONDA): k_.value = late * max(0, math.sin((t - 10.7) * 2 * math.pi * 1.15 - j * 1.25))
    # --- la pared se raja ---
    for ta, cs, q in RAYAS:
        k_ = sm(ta, ta + 0.09, t)
        for o in cs: o.data.bevel_factor_end = max(0.001, k_); o.location.x = (-XP + (0.0016 if o.data.materials[0] == M_BORDE else 0.003)) if t >= ta else -9
        if ta <= t < ta + 1.4 and ta > 0: polvo(q, ta, t, 9, r=0.07, vz=0.3, g=3.4, vida=1.4)
    # --- lluvia ---
    for j, o in enumerate(LLUVIA): o.location.z = ((-t * 9.0 + j * 8) % 16) - 8.6 if (t < 7 or t > 46.5) else -9999
    # ================= manos y objetos =================
    YO.cuerpo(p, rumbo, atras=0.10 - 0.16 * (sm(12.2, 12.8, t) * (1 - sm(23.5, 24.0, t)) + sm(31.3, 31.6, t) * (1 - sm(33.6, 34.0, t))), altura=1.70 - 0.08 * sm(12.2, 12.8, t) * (1 - sm(23.5, 24.0, t))); M_ = YO
    def rel(x, y, z): return p + der * x + d * y + arr * z
    bob = 0.012 * math.sin(t * 6)
    # linterna: en la derecha al andar y escuchar; fuera de la mano al escribir
    escribe = (12.2 < t < 23.75) or (31.35 < t < 33.55); saca = 0.55 * (sm(12.0, 12.35, t) * (1 - sm(23.7, 24.3, t)) + sm(31.15, 31.45, t) * (1 - sm(33.5, 33.95, t)) + sm(43.7, 44.3, t) * (1 - sm(46.7, 47.2, t)))
    pl = rel(0.105, 0.36, -0.185 - saca + bob * 0.4); obj_l = m + V(ruido(t, 1.7, 21), ruido(t, 1.3, 22), ruido(t, 1.5, 23)) * 0.02 * (m - p).length; dl = (obj_l - pl).normalized()
    LINT.location = pl; LINT.rotation_quaternion = dl.to_track_quat('Z', 'Y'); luzl = (1 - sm(12.0, 12.4, t) + sm(24.4, 24.6, t)) * final
    en_reg = sm(31.2, 31.6, t) * (1 - sm(33.79, 34.09, t)); en_man = sm(43.8, 44.2, t) * (1 - sm(46.6, 47.1, t))
    fpos, fobj = (pl + dl * 0.14), obj_l
    if en_reg > 0.5: fpos, fobj = p + V(-0.28, 0.05, 0.22), V(0.5, 4.64, 0.45)
    if en_man > 0.5: fpos, fobj = p + V(0.15, -0.1, 0.18), V(-1, 5.45, 1.4)
    pot = (1.3 - 0.3 * dentro) * luzl * (0.25 if en_reg > 0.5 else 1.0)
    apunta(FOCO, fpos, fobj); apunta(FOCO2, fpos, fobj); FOCO.data.energy = 38 * pot; FOCO2.data.energy = 55 * pot; EM_LENTE.default_value = 16 * min(1, luzl)
    # derecha
    if not escribe and not (43.95 < t < 46.95):
        dd, pal = (-der * 0.9 + arr * 0.35 + dl * 0.15), (arr * 0.75 - der * 0.45); B_ = base_mano('R', dd, pal); pos = pl - dl * 0.045 - B_.col[1] * 0.088 + B_.col[0] * 0.036
        M_.mano('R', pos, dd, pal); M_.dedos('R', 'agarre')
    elif escribe:
        e_ = next((x for x in ESCR if x.t0 - 0.3 <= t <= x.t1 + 0.12), None); cq = CUAD_POS(t); mw = cq
        if e_: q = e_.punta(min(max(t, e_.t0), e_.t1 - 0.001))
        else:
            ant = [x for x in ESCR if x.t1 < t]; sig = [x for x in ESCR if x.t0 > t]; a = ant[-1].punta(ant[-1].t1 - 0.001) if ant else V(0.05, 0.05, 0.05); b = sig[0].punta(sig[0].t0) if sig else a + V(0.05, -0.03, 0.03); u = sm(ant[-1].t1 if ant else t, sig[0].t0 - 0.3 if sig else t + 0.4, t); q = a.lerp(b, u) + V(0, 0, 0.02)
        entra = 1 - sm(12.2, 12.7, t) if t < 20 else (sm(23.35, 23.7, t) if t < 25 else 1 - sm(31.4, 31.72, t)); q = q + V(0.10, -0.16, 0.05) * entra
        tip = mw @ q; nm = (mw.to_3x3() @ VZ).normalized(); ex = (mw.to_3x3() @ VX).normalized(); ey = (mw.to_3x3() @ VY).normalized()
        dl_ = (nm * 0.74 + ex * 0.46 - ey * 0.30).normalized(); suelta = t >= E['cae']
        dd, pal = (-ex * 0.42 + ey * 0.74 - nm * 0.42), (-ex * 0.80 - nm * 0.42 - ey * 0.1); M_.dedos('R', 'lapiz', 'plana', 0.55 * sm(E['cae'], E['cae'] + 0.12, t)); B_ = base_mano('R', dd, pal)
        if 'l' not in PINZA: M_.dedos('R', 'lapiz'); M_.mano('R', tip, dd, pal); PINZA['l'] = M_.pinza('R')
        pz = tip + dl_ * 0.036 if not suelta else mw @ (R3[-1].punta(R3[-1].t1 - 0.001)) + dl_ * 0.036 + nm * 0.03 * sm(E['cae'], E['cae'] + 0.15, t)
        M_.mano('R', pz - B_ @ PINZA['l'], dd, pal)
        if not suelta: LAPIZ.location = tip; LAPIZ.rotation_quaternion = dl_.to_track_quat('Z', 'Y')
    else:   # el puño a punto de llamar en la pared
        ac = sm(44.0, 44.75, t); am = 0.05 * math.sin((t - 44.9) * 5) * sm(44.9, 45.2, t) * (1 - sm(45.9, 46.3, t)); re = sm(46.4, 46.9, t)
        pf = p.lerp(V(-0.86, 5.18, 1.30), 0.62 * ac + 0.05 + am) + der * 0.07 - VZ * (0.42 * (1 - ac) + 0.5 * re + 0.03); dd = (V(-0.9, 0.35, 0.42)); M_.mano('R', pf, dd, V(-0.35, -0.5, -0.8)); M_.dedos('R', 'relajada', 'puno', sm(44.2, 44.6, t))
    # izquierda: fonendo en la pared, o sujeta el cuaderno, o recogida
    fo = sm(9.9, 10.5, t) * (1 - sm(11.9, 12.3, t))
    if 9.8 < t < 12.35:
        ap = V(-XP + 0.004 + 0.05 * K_RESP.value + 0.022 * K_ONDA[0].value, FY, FZ); q = rel(-0.2, 0.35, -0.55).lerp(ap, fo); FONE.location = q; FONE.rotation_quaternion = (-VX).to_track_quat('Z', 'Y')
        dd, pal = V(-0.12, 0.62, 0.62), V(-1, -0.1, 0.05); B_ = base_mano('L', dd, pal); M_.dedos('L', 'plana'); M_.mano('L', q + VX * 0.047 - B_.col[1] * 0.150 + VY * 0.035 + VZ * 0.01, dd, pal)
        a, b, c = F_SP.bezier_points; a.co = q + VX * 0.035; c.co = p - VZ * 0.26 + dh * 0.05; b.co = a.co.lerp(c.co, 0.45) - VZ * 0.24 + VY * 0.10
        for w in (a, b, c): w.handle_left_type = w.handle_right_type = 'AUTO'
        F_TUBO.location = V(0, 0, 0)
    else:
        FONE.location = FUERA; F_TUBO.location = FUERA; mw = CUAD_POS(t)
        if escribe or 31.2 < t < 34.0:
            ex, ey, nm = (mw.to_3x3() @ a for a in (VX, VY, VZ)); q = mw @ V(-PW * 0.78, -0.06, -0.050); dd, pal = (ex * 0.62 + ey * 0.72), nm
            if t < 25: dd, pal = (ex * 0.72 + ey * 0.66 - nm * 0.1), (-nm); q = mw @ V(-PW * 0.78, -PH_ / 2 - 0.02, 0.034); q -= dd.normalized() * 0.06
            M_.mano('L', q - dd.normalized() * 0.055 - ex * 0.02 - (nm * 0.03 if t > 25 else nm * 0), dd, pal); M_.dedos('L', 'relajada' if t > 25 else 'plana', 'plana', 0.4)
        else: M_.mano('L', p - VZ * 0.95 - der * 0.28 + dh * 0.05, V(0, 0, -1) + dh * 0.2, der); M_.dedos('L', 'relajada')
    mw = CUAD_POS(t); CUAD.location = mw.translation; CUAD.rotation_quaternion = mw.to_quaternion()
    for x in R1 + R2: x.pon(t, t < 28)
    for x in R3: x.pon(t, t > 28)
    # el lápiz cae, rebota y rueda hasta la pared
    if t >= E['cae']:
        ini = CUAD_POS(E['cae']) @ (R3[-1].punta(R3[-1].t1 - 0.001)) + V(0, 0, 0.03); u = t - E['cae']; h = ini.z - 0.005; tf = math.sqrt(2 * h / 9.8); fin = V(-0.86, 5.35, 0.005); suelo_ = ini.lerp(fin, 0.16); suelo_.z = 0.005
        if u < tf: q = ini.lerp(V(suelo_.x, suelo_.y, ini.z), u / tf); q.z = ini.z - 4.9 * u * u; ang = 1.2 + u * 9
        else: w = u - tf; av = sm(0, 1.25, w) * 0.5 + 0.5 * min(1, w / 1.0); q = suelo_.lerp(fin, min(1, av)); q.z = 0.005 + (0.07 * abs(math.sin(w / 0.2 * math.pi)) if w < 0.2 else 0.022 * abs(math.sin((w - 0.2) / 0.13 * math.pi)) if w < 0.33 else 0); ang = 0
        eje = (V(0.55, 0.72, 0) if u >= tf else V(0.55, 0.72, 0.9 * math.cos(u * 11))).normalized(); LAPIZ.location = q - eje * 0.09; LAPIZ.rotation_quaternion = eje.to_track_quat('Z', 'Y') @ Matrix.Rotation(-(q - suelo_).length / 0.0045 if u >= tf else 0, 3, 'Z').to_quaternion()
    elif not escribe: LAPIZ.location = CUAD.location + V(0.12, 0.02, 0.012); LAPIZ.rotation_quaternion = V(0.2, 1, 0.02).to_track_quat('Z', 'Y')
    # relleno y enfoque
    apunta(L_REL, p - d * 0.3 + VZ * 0.3, p + d); L_REL.data.energy = 5.0 * dentro * final + 1.5 * (1 - dentro)
    enf = pchip([0, 5, 6.5, 9.6, 10.6, 12, 12.8, 23.3, 24.2, 31.4, 31.9, 33.4, 34, 35, 39, 44, 44.8, 46.6, 47.3, 52.2], [9, 5, 1.8, 2.4, 1.0, 1.0, 0.75, 0.72, 3.5, 2.6, 0.62, 0.62, 0.95, 1.9, 2.5, 2.3, 1.2, 1.2, 4.2, 3.4], t)
    cam_d.dof.use_dof = True; cam_d.dof.focus_distance = enf; cam_d.dof.aperture_fstop = 3.2 if enf < 1.2 else 4.0
def CUAD_POS(t):
    if t < 25: return Matrix.Translation(V(0.60, MESA_Y - 0.08, 0.812)) @ Matrix.Rotation(0.10, 4, 'Z')
    k_ = sm(31.2, 31.75, t) * (1 - sm(33.7, 34.1, t)); return Matrix.Translation(V(0.5, 4.64, 0.47 - 0.75 * (1 - k_))) @ Matrix.Rotation(0.04, 4, 'Z') @ Matrix.Rotation(math.radians(24), 4, 'X')

# ================= render =================
cam_d.clip_start = 0.03; cam_d.clip_end = 80; composicion(0.55)
sc.view_settings.exposure = 0.75
print('ESCENA', round(time.time() - T0_, 1), 's', len(bpy.data.objects), 'objetos')
os.makedirs(SALIDA, exist_ok=True)
if ':' in QUE:
    a, b, *r = QUE.split(':'); paso_ = int(r[0]) if r else 1; FR = list(range(int(round(float(a) * FPS)), int(round(float(b) * FPS)), paso_))
else: FR = [int(round(float(x) * FPS)) for x in QUE.split(',')]
if os.environ.get('BLUR', '1') == '1' and ':' in QUE:   # desenfoque de movimiento: la cámara va con claves (el resto se coloca por fotograma)
    sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.45
    try: sc.eevee.motion_blur_steps = 1
    except Exception: pass
    cam.rotation_mode = 'QUATERNION'; q0 = None
    for f in range(FR[0] - 1, FR[-1] + 2):
        p, m, l, g = camara(f / FPS); mira(p, m, g); M4 = cam.matrix_world.copy(); q = M4.to_quaternion()
        if q0 and q.dot(q0) < 0: q.negate()
        q0 = q; cam.location = M4.translation; cam.rotation_quaternion = q; cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam_d.lens = l; cam_d.keyframe_insert('lens', frame=f)
sc.render.image_settings.file_format = 'JPEG' if os.environ.get('JPG') else 'PNG'; sc.render.image_settings.quality = 95
for f in FR:
    dst = os.path.join(SALIDA, f'f_{f:05d}' + ('.jpg' if os.environ.get('JPG') else '.png'))
    if ':' in QUE and os.path.exists(dst): continue   # se puede cortar y seguir
    t1 = time.time(); sc.frame_set(f); poner(f / FPS); t2 = time.time() - t1; sc.render.filepath = dst; bpy.ops.render.render(write_still=True); print(f'FOT {f} {time.time() - t1:.2f}s (poner {t2:.2f})', flush=True)
if os.environ.get('DEP'):
    for t in (16.0, 32.6):
        poner(t); bpy.context.view_layer.update(); b = YO.rig.pose.bones; W = YO.rig.matrix_world
        print('DEP', t, 'punta', LAPIZ.location[:], 'muñeca', (W @ b['wrist.R'].head)[:], 'obj', YO.obj['R'].location[:], 'pinza', (W @ ((b['finger1-3.R'].tail + b['finger2-3.R'].tail) / 2))[:], 'PINZA', PINZA['l'][:], 'ejeY', [round(x, 2) for x in (W.to_3x3() @ b['wrist.R'].y_axis)], [round(x, 2) for x in YO.obj['R'].matrix_world.col[1][:3]])
