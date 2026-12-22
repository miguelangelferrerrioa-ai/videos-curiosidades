# «El traductor de casas · Parte 2» (vídeo 54): plano secuencia en primera persona, 0–53 s, en el mismo pasillo de la Parte 1 (reutiliza su decorado).
# Contestas con dos golpes -> todo se calla (lluvia parada, péndulo) -> regla 3 -> la dueña detrás de ti -> el papel se despega: nombres tachados -> portazo -> A/B.
# Uso: [MOTOR=cycles] blender -b -P motor/blender_traductor3.py -- <salida> <"3.2,8" | a:b | a:b:paso> <escala>   (reanudable; f_00000 por fotograma global)
import sys, os; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from blender_base import *
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
from manos_pov import Manos, base as base_mano
from personas import persona
from duena import Duena
from ojo_canal import OjoCanal, OjoPared
import time
rnd = random.Random(52); T0_ = time.time(); VX, VY, VZ = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); FIN = 53.0; CICLOS = os.environ.get('MOTOR') == 'cycles'
E = dict(nombre=-9, direc=-9)
SRC = open(os.path.join(AQUI, 'blender_traductor2.py'), encoding='utf-8').read()
def trozo(a, b, cambios=()):
    s = SRC[SRC.index(a):SRC.index(b)]
    for x, y in cambios: assert x in s, x; s = s.replace(x, y)
    exec(compile(s, 'traductor2', 'exec'), globals())
trozo('# ================= luz y ambiente', '# ================= personas', [("(1, 4.9, 1.4, 0.5, 0.62, '#40352c'), ", '')])
for _x in list(bpy.data.materials) + list(bpy.data.meshes): _x.use_fake_user = True   # MPFB purga lo que aún no se usa
YO = Manos(); D = Duena(); ELLA = D.rig
PIES = persona('pies', FUERA, 0, sexo=1.0, edad=0.5, peso=0.45, alto=0.6, piel='middleage_caucasian_male', pelo=None, ropa=['male_elegantsuit01', 'shoes01'], brazos=0)
for o in list(PIES.children_recursive):
    if o.type != 'MESH': continue
    if any(n in o.name for n in ('eyebrow', 'eyelash', 'high-poly', 'teeth', 'tongue')) or not any(n in o.name for n in ('suit', 'shoes')): bpy.data.objects.remove(o); continue
    g = o.vertex_groups.new(name='abajo'); g.add([v.index for v in o.data.vertices if v.co.z < 0.62 and abs(v.co.x) < 0.30], 1.0, 'REPLACE'); mk = o.modifiers.new('abajo', 'MASK'); mk.vertex_group = 'abajo'
M_PANTA = mat_ruido('pantalon', '#23252b', '#34373f', 60, .9, .3); [o.data.materials.clear() or o.data.materials.append(M_PANTA) for o in PIES.children_recursive if 'suit' in o.name]
for pb in PIES.pose.bones: pb.rotation_mode = 'XYZ'
for l in 'LR':   # muslos: del corte del pantalón a la cadera, que queda detrás de la cámara
    b_ = PIES.data.bones[f'upperleg01.{l}']; k0 = PIES.data.bones[f'lowerleg01.{l}'].head_local.copy(); k0.z = .60; h0 = b_.head_local.copy(); h1 = h0 + Vector((0, .30, .22)); o = cilindro('muslo', (0, 0, 0), .078, 1.0, M_PANTA, 40, r2=.105); suave(o); r_ = esfera('rodilla', (0, 0, 0), .080, M_PANTA, 3)
    for q in (o, r_): q.parent = PIES; q.parent_type = 'BONE'; q.parent_bone = b_.name; q.matrix_parent_inverse = (b_.matrix_local @ Matrix.Translation((0, b_.length, 0))).inverted()
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (h1 - k0).to_track_quat('Z', 'Y'); o.scale = (1, 1, (h1 - k0).length); o.location = (k0 + h1) / 2; r_.location = k0
trozo('# ================= linterna, fonendo', 'R1 = [Escrito'); trozo('# ---------- las palabras que se rajan', '# papel que respira'); trozo('def pchip', 'C_POS = '); trozo('def puls', 'def cadenas'); trozo('def titila', 'PINZA = {}'); trozo('def hacia', '# el ojo del canal'); trozo('def _disco', 'OJO = vacio')
def cur(C, t): xs = [c[0] for c in C]; return [pchip(xs, [c[k] for c in C], t) for k in range(1, len(C[0]))]
def lerp(a, b, k): return a + (b - a) * k
def tramo(t, *p):
    for (a, x), (b, y) in zip(p, p[1:]):
        if t <= b: return x + (y - x) * sm(a, b, t)
    return p[-1][1]
# ---------- cuaderno: regla uno (que se tacha), dos y tres, y lo que la mano escribe sola ----------
R1 = [Escrito(['Regla 1'], -1, 0, .0185, -9, -8, M_ROJO), Escrito(['Nunca contestes', 'a una casa con', 'su mismo ruido.'], -1, 1, .0165, -9, -8)]
R2 = [Escrito(['Regla 2'], 1, 0, .0185, -9, -8, M_ROJO), Escrito(['Tres noches', 'diciendo lo mismo', 'ya no es un mensaje.'], 1, 1, .0165, -9, -8), Escrito(['Es una cita.'], 1, 5, .022, -9, -8, M_ROJO)]
R3 = [Escrito(['Regla 3'], -1, 0, .0185, 12.85, 13.5, M_ROJO), Escrito(['Si una casa', 'se calla, es que', 'está pensando.'], -1, 1, .0175, 13.6, 16.1)]
R4 = [Escrito(['Por fin.'], 1, 1, .033, 26.75, 27.75, M_ROJO), Escrito(['El siguiente.'], 1, 4, .0265, 27.95, 29.0, M_ROJO)]
ESCR = R3 + R4; M_TACHA = mat('tacha', '#7a0f0a', 0.6); TACHAS = []
for j in range(3):   # tachones sobre la regla 1
    for rep in range(2):
        cu = bpy.data.curves.new('tacha', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0009; sp = cu.splines.new('POLY'); sp.points.add(24); y0 = PH_ / 2 - .028 - (1 + j) * SEP + .006; r_ = random.Random(j * 7 + rep); inc = r_.uniform(-.004, .004)
        for k_, q in enumerate(sp.points): x_ = -PW + .010 + (PW - .024) * k_ / 24; q.co = (x_, y0 + inc * (k_ / 12 - 1) + .0012 * math.sin(k_ * .9 + rep) + rep * .002, alt_pag(x_) + .0022, 1); q.radius = .6 + .7 * r_.random()
        cu.materials.append(M_TACHA); o = obj('tacha', cu); o.parent = CUAD; TACHAS.append((3.05 + .42 * j + .16 * rep, o))
# ---------- lluvia que se queda parada en la puerta, y péndulo ----------
bm = bmesh.new(); rl = random.Random(4)
for i in range(620):
    x, y, z = rl.uniform(-.85, .85), rl.uniform(-4.6, -2.8), rl.uniform(0, 8); L_ = rl.uniform(.05, .13); w = rl.uniform(.0022, .0042)
    for a in (0, 1): d_ = V(w, 0, 0) if a else V(0, w, 0); bm.faces.new([bm.verts.new(p) for p in (V(x, y, z) - d_ * .4, V(x, y, z) + d_ * .4, V(x, y, z + L_) + d_, V(x, y, z + L_) - d_)])
me = bpy.data.meshes.new('gotas'); bm.to_mesh(me); bm.free(); M_GOTA = mat_luz('gota', '#cfe0ff', 1.3); alpha(M_GOTA, .75); me.materials.append(M_GOTA); GOTAS = [obj('gotas', me), obj('gotas', me)]
for o in GOTAS: o.visible_shadow = False
RELOJ.rotation_euler.z = .12; caja('caja_pe', (-.70, 8.475, .52), (.27, .02, .78), M_NEGRO); [caja('marco_pe', (-.70 + dx, 8.468, z_), (w_, .03, h_), M_OSC) for dx, z_, w_, h_ in ((-.145, .50, .03, .82), (.145, .50, .03, .82), (0, .50, .29, .03), (0, 1.29, .29, .03))]
PEND = vacio('pendulo', (-.70, 8.455, 1.27)); cilindro('pe_v', (0, 0, -.52), .006, .52, M_LATON, 10, padre=PEND); _p = cilindro('pe_d', (0, 0, 0), .070, .012, M_LATON, 40, padre=PEND); _p.rotation_euler.x = math.pi / 2; _p.location = (0, 0, -.55)
# esfera de marfil con números romanos y agujas clavadas a las tres (el cristal sucio del modelo la tapaba)
DIAL = bpy.data.objects.new('dial', None); sc.collection.objects.link(DIAL); DIAL.location = (-.685, 8.452, 1.75); DIAL.scale = (1.12,) * 3; DIAL.rotation_euler = (0, 0, .0)
def _dial(nombre, r0, r1, ancho, ang, y, m):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = nombre; o.parent = DIAL; o.scale = (ancho, .0025, r1 - r0); k_ = (r0 + r1) / 2; o.location = (k_ * math.sin(ang), y, k_ * math.cos(ang)); o.rotation_euler = (0, ang, 0); o.data.materials.append(m); return o
for r_, y_, m_ in ((.128, .004, mat('dial_oro', '#7a5a22', .35)), (.119, .0, mat('dial_marfil', '#cbbd98', .6))):
    bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=r_, depth=.006); o_ = bpy.context.object; o_.name = 'dial_disco'; o_.parent = DIAL; o_.location = (0, y_, 0); o_.rotation_euler = (math.pi / 2, 0, 0); o_.data.materials.append(m_)
M_AGU = mat('dial_aguja', '#0c0a08', .5)
for i_ in range(60): _dial('dial_marca', .108 if i_ % 5 else .104, .114, .0012 if i_ % 5 else .003, i_ * math.pi / 30, -.004, M_AGU)
for i_, n_ in enumerate('XII I II III IIII V VI VII VIII IX X XI'.split()):
    cu_ = bpy.data.curves.new('dial_num', 'FONT'); cu_.body = n_; cu_.size = .027; cu_.align_x = 'CENTER'; cu_.align_y = 'CENTER'; cu_.font = bpy.data.fonts.load('C:/Windows/Fonts/timesbd.ttf', check_existing=True); cu_.materials.append(M_AGU); a_ = i_ * math.pi / 6; o_ = bpy.data.objects.new('dial_num', cu_); sc.collection.objects.link(o_); o_.parent = DIAL; o_.location = (.088 * math.sin(a_), -.0045, .088 * math.cos(a_)); o_.rotation_euler = (math.pi / 2, a_, 0)
_dial('dial_hora', -.012, .058, .0075, math.pi / 2 + .02, -.007, M_AGU); _dial('dial_min', -.018, .098, .0048, .06, -.010, M_AGU)
L_RELOJ = luz('SPOT', (.45, 6.6, 1.9), 0, (1, .8, .55), .05, spot_size=math.radians(34), spot_blend=.8); apunta(L_RELOJ, (.45, 6.6, 1.9), (-.68, 8.5, 1.0)); L_RELOJ.data.volume_factor = 0.0
# ---------- pared derecha: yeso con decenas de nombres tachados bajo el papel, que se despega a tiras ----------
NY0, NY1, NZ0, NZ1 = 3.93, 6.02, .97, 2.27; M_YESOV = pbr('damaged_plaster', 1.5, nombre='yeso_v', tinte='#b7ab96', bump=1.0); caja('yeso_n', (XP - .001, (NY0 + NY1) / 2, NZ0), (.004, NY1 - NY0, NZ1 - NZ0), M_YESOV)
M_CARB = mat('carbon', '#120e0c', .95); M_SANG = mat('tachon', '#4a0b07', .7); MWN = Matrix(((0, 0, -1), (-1, 0, 0), (0, 1, 0)))   # X del texto = -y, Y = z, normal = -x
NOMB = ['Ana R.', 'Julián', 'Marta', 'Elías V.', 'Rosa', 'Tomás', 'Inés', 'Damián', 'Carmen L.', 'Iván', 'Lucía', 'Bruno', 'Adela', 'Óscar', 'Nieves', 'Hugo P.', 'Clara', 'Simón', 'Berta', 'Gael', 'Irene', 'Mateo', 'Alba S.', 'Félix', 'Noa', 'Raúl', 'Olga', 'Pablo', 'Vera', 'Andrés', 'Emma', 'Lázaro', 'Pilar', 'Teo', 'Sara M.', 'Nico', 'Elena', 'Darío', 'Greta', 'Leo', 'Amparo', 'Joel', 'Dora', 'Martín', 'Luz', 'Abel', 'Celia', 'Víctor', 'Nora', 'Izan', 'Aurora', 'Saúl', 'Eva', 'Ramón', 'Julia', 'Omar', 'Lola', 'Ciro', 'Mina', 'Jorge', 'Paz', 'Iker', 'Ada', 'Blas', 'Rita', 'Alan', 'Emilia', 'Dani', 'Lara', 'Gonzalo']
FU = [bpy.data.fonts.load('C:/Windows/Fonts/' + f) for f in ('segoesc.ttf', 'Inkfree.ttf', 'segoescb.ttf', 'segoepr.ttf') if os.path.exists('C:/Windows/Fonts/' + f)]; rn = random.Random(11); YN, ZN = 4.93, 1.36
def texto(s, y, z, tam, m, f, giro=0.0, gros=.0012, x=XP - .0050):
    cu = bpy.data.curves.new('nombre', 'FONT'); cu.body = s; cu.size = tam; cu.font = f; cu.materials.append(m); cu.offset = gros; o = obj('nombre', cu); o.matrix_world = Matrix.Translation(V(x, y, z)) @ (MWN @ Matrix.Rotation(giro, 3, 'Z')).to_4x4(); return o
def raya(y0, z0, y1, z1, r, m, sem, x=XP - .0062):
    r_ = random.Random(sem); cu = bpy.data.curves.new('tachon', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; sp = cu.splines.new('POLY'); sp.points.add(12)
    for k_, q in enumerate(sp.points): u = k_ / 12; q.co = (x, lerp(y0, y1, u), lerp(z0, z1, u) + r_.gauss(0, .0022), 1); q.radius = .5 + r_.random() * .9
    cu.materials.append(m); o = obj('tachon', cu); return o
z = NZ1 - .10; k = 0
while z > NZ0 + .03:
    y = NY1 - rn.uniform(.03, .10)
    while y > NY0 + .16:
        s = NOMB[k % len(NOMB)]; k += 1; tam = rn.uniform(.058, .088); w = tam * .50 * len(s)
        if abs(z + .02 - ZN) < .115 and y > YN - .42 and y - w < YN + .36: y -= .1; continue      # hueco para el tuyo
        if z > 1.70 and z < 2.12 and abs(y - w / 2 - YN) < .16 + w / 2: y -= .1; continue                                # hueco para el ojo
        if y - w < NY0 + .02: break
        texto(s, y, z + rn.uniform(-.012, .012), tam, M_CARB, rn.choice(FU), rn.uniform(-.07, .07))
        for _ in range(rn.choice((1, 2, 2, 3))): raya(y + .015, z + tam * .28 + rn.uniform(-.016, .016), y - w - .01, z + tam * .28 + rn.uniform(-.016, .016), rn.uniform(.0022, .0042), rn.choice((M_CARB, M_SANG, M_SANG)), k * 5 + _)
        y -= w + rn.uniform(.05, .10)
    z -= .104
MIO = []; M_MIO = mat('mio', '#2e0402', .8); _y = YN + .262
for ch, w in zip('TU NOMBRE', (.066, .080, .042, .080, .086, .100, .072, .072, .066)):
    if ch != ' ': MIO.append(texto(ch, _y, ZN - .035, .100, M_MIO, FU[min(2, len(FU) - 1)], rn.uniform(-.05, .05), .0028))
    _y -= w * .86
SUBR = raya(YN + .27, ZN - .065, YN - .31, ZN - .058, .0035, M_MIO, 3)
L_MIO = luz('SPOT', (.35, YN - .1, 1.75), 0, (1, .55, .32), .03, spot_size=math.radians(42), spot_blend=.9); apunta(L_MIO, (.35, YN - .1, 1.75), (1, YN, ZN))
# el ojo del canal (el de la foto de perfil), hecho con la propia pared; despierta cuando llegas a tu nombre
BOCETO = os.environ.get('OJO_BOCETO'); OJOS = {e_: OjoPared(e_, XP - .003, YN, 1.915, M_YESOV) for e_ in (BOCETO.split(',') if BOCETO else [os.environ.get('OJO', 'relieve')])}; OJ = list(OJOS.values())[0]; GR_OJO = []
for i_, a_ in enumerate((.35, .95, 1.75, 2.45, 2.95, 3.75, 4.35, 5.2, 5.85)):   # grietas que abre al empujar
    (x0_, z0_), (x1_, z1_) = OJ.contorno(a_, 1.02), OJ.contorno(a_ + .10 * (-1) ** i_, 1.22 + .10 * (i_ % 3)); GR_OJO.append(raya(YN - x0_, 1.915 + z0_, YN - x1_, 1.915 + z1_, .0011, M_TAJO, 90 + i_, x=XP - .0032))
# tiras de papel: malla que se recalcula; el dibujo del papel va pegado a la posición original
M_TIRA = M_PAPEL.copy(); M_TIRA.name = 'papel_tira'; N_, L_ = M_TIRA.node_tree.nodes, M_TIRA.node_tree.links; at_ = N_.new('ShaderNodeAttribute'); at_.attribute_name = 'pos0'
for l_ in list(L_):
    if l_.from_node.type == 'NEW_GEOMETRY' and l_.from_socket.name == 'Position': s_ = l_.to_socket; L_.remove(l_); L_.new(at_.outputs['Vector'], s_)
b_ = N_['Principled BSDF']; c0 = b_.inputs['Base Color'].links[0].from_socket; mx = N_.new('ShaderNodeMixRGB'); g_ = N_.new('ShaderNodeNewGeometry'); L_.new(g_.outputs['Backfacing'], mx.inputs[0]); L_.new(c0, mx.inputs[1]); mx.inputs[2].default_value = (.42, .36, .25, 1); L_.new(mx.outputs[0], b_.inputs['Base Color'])
TIRAS = []; y = NY0; rt = random.Random(8); NU, NVV = 8, 70
while y < NY1 - .02:
    w = min(rt.uniform(.17, .34), NY1 - y); w = NY1 - y if NY1 - y - w < .12 else w; b1 = [rt.gauss(0, .006) for _ in range(NVV + 1)]; vs = [(XP - .0145, y + w * i / NU, lerp(NZ1, NZ0, j / NVV)) for j in range(NVV + 1) for i in range(NU + 1)]
    fs = [(j * (NU + 1) + i, j * (NU + 1) + i + 1, (j + 1) * (NU + 1) + i + 1, (j + 1) * (NU + 1) + i) for j in range(NVV) for i in range(NU)]
    me = bpy.data.meshes.new('tira'); me.from_pydata(vs, [], fs); me.update(); at = me.attributes.new('pos0', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', [c for v in vs for c in v]); me.materials.append(M_TIRA); o = obj('tira', me); suave(o)
    TIRAS.append(dict(o=o, v=[V(*q) for q in vs], y=y, w=w, t0=29.45 + rt.uniform(0, 1.25), dur=rt.uniform(1.1, 1.9), R=rt.uniform(.045, .085), fin=rt.uniform(.86, 1.02), tor=rt.uniform(-.5, .5), ult=None)); y += w
def tiras(t):
    for q in TIRAS:
        u = sm(q['t0'], q['t0'] + q['dur'], t) ** 1.3 * q['fin']
        if u == q['ult']: continue
        q['ult'] = u; H = NZ1 - NZ0; fr = u * H; R = q['R'] * (1 + .5 * u); co = []; bal = .10 * math.sin((t - q['t0']) * 5) * math.exp(-max(0, t - q['t0'] - q['dur']) * 1.6)
        for v in q['v']:
            a = fr - (NZ1 - v.z) + .05 * q['tor'] * (v.y - q['y'] - q['w'] / 2) / q['w']; n = 0.0; z = v.z
            if a > 0:   # parte despegada: sube curvándose y cuelga
                zf = v.z - a; th = min(a / R, math.pi * .97); n = R * (1 - math.cos(th)); z = zf + R * math.sin(th); r_ = a - R * math.pi * .97
                if r_ > 0: z -= r_ * .985; n += r_ * (.10 + bal) + .012 * math.sin(r_ * 14)
                if z < .02: n += (.02 - z) * .8; z = .02 + .006 * math.sin(v.y * 40)
            co += (v.x - n, v.y + (a * .05 * q['tor'] if a > 0 else 0), z)
        me = q['o'].data; me.vertices.foreach_set('co', co); me.update()
# grietas que salen de su boca por las dos paredes
GRIE = [grieta(V(sx * (XP - .004), 4.35 + .1 * j, 1.35 + .12 * j), j * 1.57 + .4 * sx, .9 + .25 * (j % 2), M_NEGRO, 40 + j + 7 * sx, 'x') for sx in (-1, 1) for j in range(4)]
for g_ in GRIE: g_.data.bevel_depth = .0045
L_CONTRA = luz('AREA', (-.55, 2.9, 2.25), 0, (.50, .66, 1.0), size=.5); L_CARA = luz('AREA', (.75, 5.0, 1.05), 0, (1, .68, .40), size=.22); L_CONTRA.data.volume_factor = L_CARA.data.volume_factor = 0.0

# ================= cámara =================
C_POS = [(0, .60, 5.24, 1.52), (.5, .02, 4.92, 1.47), (1.05, -.02, 4.88, 1.47), (2.0, .50, 5.18, 1.51), (2.3, .46, 5.10, 1.52), (2.9, .13, 4.72, 1.51), (4.8, .14, 4.76, 1.50), (5.3, -.16, 4.80, 1.46), (6.05, -.20, 4.82, 1.45), (7.6, .30, 5.00, 1.51), (8.4, 0, 4.66, 1.52), (9.95, .02, 4.15, 1.53), (10.4, .04, 4.35, 1.55), (11.3, .06, 4.75, 1.56), (12.4, .10, 5.42, 1.52), (12.9, .10, 5.50, 1.49), (16.3, .11, 5.52, 1.47), (17.0, .10, 5.52, 1.52),
         (19.9, .08, 5.50, 1.53), (20.75, .06, 5.56, 1.50), (22.0, .05, 5.50, 1.48), (24.6, .05, 5.12, 1.46), (25.0, .06, 5.24, 1.47), (25.7, .10, 5.50, 1.50), (29.1, .10, 5.50, 1.49), (29.6, -.40, 5.05, 1.52), (31.9, -.42, 4.98, 1.54), (33.2, .02, 5.35, 1.60), (35.2, .10, 4.70, 1.66), (36.6, .12, 4.62, 1.52), (37.5, .10, 4.87, 1.50), (38.2, .10, 4.89, 1.50), (40.5, .15, 4.895, 1.49), (41.0, .12, 4.86, 1.52), (42.9, .10, 4.84, 1.50), (44.6, .10, 4.90, 1.50), (48.2, .14, 4.895, 1.49), (49.0, .08, 4.72, 1.50), (51.2, .22, 4.86, 1.49), (53, .32, 4.98, 1.47)]
C_MIRA = [(0, -1, 5.47, 1.44), (.5, -1, 5.24, 1.37), (1.05, -1, 5.24, 1.37), (2.0, -1, 5.46, 1.43), (2.3, -1, 5.44, 1.42), (2.85, .15, 5.16, 1.09), (4.75, .15, 5.16, 1.10), (5.25, -1, 5.22, 1.36), (6.05, -1, 5.24, 1.37), (7.6, -1, 5.36, 1.44), (7.85, -1, 5.30, 1.43), (8.25, -1, 4.2, 1.42), (8.75, -.3, 0, 1.40), (9.9, 0, 0, 1.34), (10.1, -1, 3.6, 1.4), (10.28, -1, 6.4, 1.4), (10.5, -.62, 8.75, 1.22), (11.25, -.62, 8.75, 1.15), (11.6, .06, 5.75, .0), (12.2, .10, 6.25, .10), (12.75, .10, 5.95, 1.07), (16.3, .10, 5.95, 1.08), (17.1, -.05, 7.1, 2.8), (19.5, -.06, 6.9, 2.8),
          (19.95, -.10, 7.0, 2.4), (20.25, -1, 6.5, 1.7), (20.5, -1, 4.7, 1.5), (20.8, .05, 4.2, 1.42), (22, .05, 4.2, 1.41), (24.6, .05, 4.2, 1.395), (25.0, .05, 4.2, 1.40), (25.7, .10, 5.06, 1.10), (29.05, .10, 5.06, 1.09), (29.5, 1, 5.0, 1.55), (31.9, 1, 4.96, 1.55), (33.2, 1, 5.55, 1.66), (35.2, 1, 4.55, 1.66), (36.6, 1, 4.52, 1.54), (37.5, 1, 4.88, 1.475), (38.2, 1, 4.895, 1.475), (40.5, 1, 4.895, 1.465), (40.8, .25, .3, 1.25), (41.35, .05, 0, 1.1), (41.7, .0, 2.9, .0), (42.4, .06, 3.95, .0), (42.95, .07, 4.20, .0), (43.4, .12, 4.20, .1), (44.5, 1, 4.895, 1.41), (48.2, 1, 4.895, 1.40), (49.0, .86, 5.60, 1.47), (53, .84, 5.62, 1.485)]
C_LEN = [(0, 14), (.5, 17.5), (1.05, 18), (2.0, 14.3), (2.3, 14.8), (2.9, 19.5), (4.8, 20.5), (5.3, 19), (6.05, 20), (7.6, 15.5), (8.8, 20), (9.9, 26), (10.5, 27), (11.2, 30), (11.65, 15), (12.3, 15), (12.9, 19.5), (16.3, 21), (17.1, 15), (20.0, 15), (20.8, 21), (22, 25), (24.6, 38), (25.0, 33), (25.75, 19), (29.0, 20.5), (29.5, 14), (31.9, 14.5), (33.2, 17), (35.2, 17), (36.8, 17), (38.0, 17.2), (40.5, 19), (40.85, 18), (41.35, 20), (41.8, 15), (42.9, 16), (44.5, 19.5), (48.2, 20.5), (49.0, 25), (53, 34)]
GOLPES = (.55, .98, 5.45, 5.92); RESPUESTA = (19.62, 20.0); PORTAZO = 40.84; CRUJ = 24.62; APAGA = 52.62
CHOQUES = [(g, .28) for g in GOLPES] + [(RESPUESTA[0], .5), (RESPUESTA[1], .7), (CRUJ, 1.0), (PORTAZO, 1.8), (APAGA, .8)]
def camara(t):
    p = V(*cur(C_POS, t)); m = V(*cur(C_MIRA, t)); f = cur(C_LEN, t)[0]; v = (V(*cur(C_POS, t + .05)) - V(*cur(C_POS, t - .05))).length / .1; anda = min(1, v / 1.1); fase = t * 2 * math.pi * .95
    p += V(.022 * math.sin(fase) * anda, 0, .026 * abs(math.sin(fase)) * anda) + V(ruido(t, .9, 1), ruido(t, .8, 2), ruido(t, 1.0, 3)) * .0045; dist = (m - p).length; mi = 1 + 1.4 * (20.8 < t < 25.5); m += V(ruido(t, 1.1, 5), ruido(t, .9, 6), ruido(t, 1.3, 7)) * .006 * dist * mi; giro = .012 * math.sin(fase) * anda + .006 * ruido(t, .7, 9)
    for t0, a in CHOQUES:
        if 0 <= t - t0 < .7: g = a * math.exp(-(t - t0) * 7); m += V(math.sin(t * 91), math.sin(t * 73 + 1), math.sin(t * 83 + 2)) * .02 * dist * g; giro += .02 * g * math.sin(t * 67)
    return p, m, f, giro
def CUAD_POS(t):
    rx = Matrix.Rotation(math.radians(47), 4, 'X')
    if t < 10: k = sm(2.3, 2.85, t) * (1 - sm(4.85, 5.2, t)); return Matrix.Translation(V(.15, 5.16 - .20 * (1 - k), 1.10 - .16 * (1 - k))) @ rx
    if t < 20: k = sm(12.3, 12.75, t) * (1 - sm(16.4, 16.9, t)); return Matrix.Translation(V(.10, 5.94 - .20 * (1 - k), 1.08 - .16 * (1 - k))) @ rx
    k = sm(25.25, 25.75, t) * (1 - sm(29.1, 29.4, t)); return Matrix.Translation(V(.10, 5.07 + .20 * (1 - k), 1.10 - .16 * (1 - k))) @ Matrix.Rotation(math.pi, 4, 'Z') @ rx

# ================= la dueña =================
def R(b, x=0, y=0, z=0): ELLA.pose.bones[b].rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
def ella(t):
    if not (20.2 < t < 29.45 or t > 48.3): ELLA.location = FUERA; return
    k = math.sin(t * 2 * math.pi / 2.6); R('spine02', -.7 * k); R('neck01', .5 * k); b = 1.5; tir = 0.0; nn = lambda f, s: noise.noise(V(t * f, s * 7.3, .5))
    def cab(x, y, z): R('neck02', x * .35, y * .35, z * .35); R('head', x * .65, y * .65, z * .65)
    def parp(k_, abre=0): [(R(f'orbicularis03.{l}', 30 * k_ - abre), R(f'orbicularis04.{l}', -12 * k_ + abre * .5)) for l in 'LR']
    pes = lambda *cu: max([0] + [max(0, 1 - abs(t - c) / (.075 if t < c else .14)) ** .7 for c in cu])
    if t < 40:
        ELLA.location = (.05, 4.20 + .05 * sm(24.4, 24.8, t), 0); ELLA.rotation_euler = (0, 0, math.pi)
        for g, v in ((21.95, 5), (22.42, 11), (22.95, 16), (23.5, 22), (24.0, 27), (CRUJ, 37), (24.95, 40)): b = lerp(b, v, sm(g, g + .13, t)); tir += math.exp(-max(0, t - g) * 13) * (t > g)
        cie = sm(26.0, 27.2, t); b = lerp(b, 9, cie); R('jaw', b + .5 * nn(9, 1), 2.5 * sm(22.8, 24.6, t) * (1 - cie)); cab(lerp(0, -8, sm(22, 24.7, t)) + 1.5 * tir * nn(20, 2), 2 * tir * nn(23, 3), lerp(-3, 14, sm(22.6, 24.7, t)) + 2.2 * tir * nn(19, 5)); D.mirar(.5 * nn(4, 2), lerp(0, 5, sm(22, 24, t)) - 9 * cie); parp(pes(21.35), 6 * sm(23, 24.6, t))
    else:   # la oreja pegada a la pared: lleva años escuchando
        ELLA.location = (.70, 5.86, 0); ELLA.rotation_euler = (0, math.radians(5), math.radians(-12)); cab(3, 0, 13 + .8 * nn(1.4, 3)); D.mirar(tramo(t, (48.3, 25), (49.9, 25), (50.0, -9), (53, -9)), tramo(t, (49.9, -6), (50.0, 2))); parp(pes(49.95, 51.6), 3 * sm(50, 50.3, t)); R('jaw', lerp(2, 13, sm(51.3, 52.5, t)))

# ================= coreografía =================
PINZA = {}; TODO_ELLA = [o for o in bpy.data.objects if o.get('persona') == 'duena' and o.type != 'ARMATURE' and not o.hide_render]
def poner(t):
    p, m, f, giro = camara(t); mira(p, m, giro); cam_d.lens = f; d, der, arr = hacia(p, m); _nm[0] = 0
    for q in MOTAS: q.location = FUERA
    dh = V(d.x, d.y, 0).normalized(); rumbo = math.atan2(-dh.x, dh.y); ella(t); ve_ella = ELLA.location.x < 50
    for o in TODO_ELLA: o.hide_render = not ve_ella
    PARA, SIGUE = 8.07, 19.62; tc = t if t < PARA else PARA if t < SIGUE else PARA + t - SIGUE; mudo = PARA < t < SIGUE        # el tiempo de la casa se para
    fin = 1 - sm(APAGA, APAGA + .04, t)
    # --- luces ---
    LUNA.data.energy = .9; MUNDO.default_value = .10; EM_ESTOR.default_value = 0; L_VENT.data.energy = 0; puerta_ve = (8.2 < t < 10.3) or (20.2 < t < 29.5) or (40.6 < t < 41.5); FAROL.rotation_euler = (.10 * math.sin(tc * 2.1), .14 * math.sin(tc * 1.7 + 1), 0); L_FAROL.data.energy = 190
    kl = (1.0 if not mudo else .80) * titila(t, .55, .75) * titila(t, .98, 1.2, 2) * titila(t, 20.0, 20.45, 3) * (0 if 20.45 <= t < 20.86 else 1) * titila(t, 20.86, 21.1, 5) * titila(t, CRUJ, CRUJ + .5, 7) * titila(t, 38.3, 38.7, 4) * titila(t, PORTAZO, PORTAZO + .5, 6) * titila(t, 51.4, 51.8, 9) * fin
    cerca = sm(20.3, 20.6, t) * (1 - sm(29.2, 29.6, t)); b_fin = sm(48.2, 48.9, t)
    L_LAMP.data.energy = 95 * kl * (1 - .82 * cerca) * (1 - .78 * b_fin) * (1 - .35 * sm(37.6, 38.4, t) * (1 - sm(40.6, 40.8, t))) * (1 + 1.1 * sm(41.3, 41.7, t) * (1 - sm(43.2, 43.7, t))); EM_TUL.default_value = 1.4 * kl * (1 - .6 * cerca); EM_BOMB.default_value = 8 * kl; L_MESA.data.energy = 22 * kl * (1 - .8 * cerca); EM_PANT.default_value = 1.2 * kl; L_SAL.data.energy = kl * (14 * (8 < t < 10.3) + 34 * (40.6 < t < 41.9)); L_CUAD.data.energy = 0; L_FIG.data.energy = 0; L_HAB.data.energy = 0
    NIEBLA_IN.default_value = .040 - .026 * sm(8.1, 8.6, t) * (1 - sm(11.6, 12.3, t)) ; EM_CIELO.default_value = .55; L_VF.data.energy = 900; L_RELOJ.data.energy = 95 * (10.1 < t < 11.7)
    LAMP.rotation_euler = (.05 * math.sin(tc * 1.9), .02 * math.sin(tc * 1.4), 0)
    L_CONTRA.location = (-.55, 2.9, 2.25) if t < 40 else (-.2, 7.0, 2.1); apunta(L_CONTRA, L_CONTRA.location, (.05, 4.2, 1.45) if t < 40 else (.8, 5.8, 1.4)); L_CONTRA.data.energy = (22 * cerca + 7 * b_fin) * (fin if t > 40 else 1)
    apunta(L_CARA, (.62, 5.05, 1.02) if t < 40 else (-.1, 5.0, 1.1), (.05, 4.3, 1.42) if t < 40 else (.8, 5.7, 1.42)); L_CARA.data.energy = 1.35 * sm(20.5, 20.9, t) * (1 - sm(29.2, 29.5, t)) + 1.9 * b_fin * fin
    L_MIO.data.energy = 15 * sm(37.0, 37.6, t) * (1 - .45 * b_fin) * fin * (0 if 40.75 < t < 43.3 else 1)
    # --- puertas, reloj, lluvia ---
    P_ENT.rotation_euler.z = math.radians(80 + 2.5 * math.sin(tc * 1.5)) * (1 - sm(PORTAZO - .22, PORTAZO, t) ** 1.6); P_LAD.rotation_euler.z = -math.pi / 2
    PEND.rotation_euler.y = .22 * math.sin((t - 10.95) * math.pi * 1.7 + .85) if t < 10.95 else .22 * math.sin(.85) if t < SIGUE else .22 * math.sin((t - SIGUE) * math.pi)   # se clava torcido
    for j, o in enumerate(LLUVIA): o.location.z = ((-tc * 9.0 + j * 8) % 16) - 8.6 if puerta_ve else -9999
    for j, o in enumerate(GOTAS): o.location.z = ((-(t if t < 9.13 else 9.13 + max(0, t - SIGUE)) * 8.0 * (1 if t < 9.13 or t > SIGUE else 0) - (0 if t < 9.13 or t > SIGUE else 9.13 * 8.0) + j * 8) % 16) - 8.6 if puerta_ve and t < 41 else -9999
    # --- polvo: los golpes lo levantan y a los 8 s se queda colgado en el aire ---
    pu = V(-XP + .03, 5.22, 1.40)
    for g in GOLPES: polvo(pu, g, tc, 26, r=.12, vz=.5, g=1.3, vida=9 if g > 5 else 2.4)
    if mudo:
        for j in range(100): q = MOTAS[-1 - j]; h = [math.sin((j + 1) * a) * 43758.5 % 1 for a in (12.9, 78.2, 37.7)]; q.location = (-.9 + 1.8 * h[0], 1.6 + 5.6 * h[1], .5 + 2.1 * h[2])
    for g in RESPUESTA: polvo(V(0, 4.2, ZP - .03), g, t, 30, r=.4, g=2.0, vida=2.0)
    polvo(V(XP - .1, 5, 2.1), 29.7, t, 60, r=.9, g=1.9, vida=3.4, ax=V(.15, 1, .3)); polvo(V(0, .4, 2.3), PORTAZO, t, 50, r=.6, g=2.2, vida=2.0)
    for g_ in GRIE: g_.data.bevel_factor_end = max(.001, sm(CRUJ, CRUJ + .35, t)); g_.location.x = 0 if CRUJ <= t < (29.3 if g_ in GRIE[4:] else 99) else -99
    tiras(t); ab = sm(38.15, 38.5, t) * (1 - .96 * puls(t, 39.9, .07, .09)) * (1 - .96 * puls(t, 47.6, .07, .09)); emp = sm(38.12, 38.80, t) * (1 + .05 * math.sin(t * 2.6) * sm(38.8, 39.4, t)); [o_.poner(t, emp, sm(38.35, 38.95, t) * (.25 + .75 * ab)) for o_ in OJOS.values()]
    for i_, g_ in enumerate(GR_OJO): g_.data.bevel_factor_end = max(.001, sm(38.2 + .03 * i_, 38.6 + .03 * i_, t)); g_.location.x = 0 if t > 38.2 else 9
    polvo(V(XP - .03, YN, 1.88), 38.2, t, 45, r=.13, g=1.7, vida=1.5)
    borra = [sm(45.75 + .14 * i, 45.95 + .14 * i, t) * (1 - sm(48.3, 48.5, t)) if t > 45 else 1 - sm(37.22 + .105 * i, 37.30 + .105 * i, t) for i in range(len(MIO))]; SUBR.data.bevel_factor_end = max(.001, sm(38.2, 38.48, t))   # tu nombre se escribe solo cuando la voz dice «el tuyo»
    for o, k_ in zip(MIO, borra): o.location.x = XP - .0050 + .02 * (k_ > .5)
    for j, (k_, _) in enumerate(PISADAS): _.value = .5; K_PASO[j].value = .5; k_.hide_render = False
    K_GOLPE.value = 0
    for g_ in GR_TECHO: g_.location.z = -999
    for o in CASC: o.location = FUERA
    for ta, cs, q in RAYAS:
        for o in cs: o.data.bevel_factor_end = 1; o.location.x = -XP + (.0016 if o.data.materials[0] == M_BORDE else .003)
    v = sum(a * math.exp(-(t - t0) * 9) * math.sin((t - t0) * 75) for t0, a in [(g, .5) for g in GOLPES] + [(g, 1.1) for g in RESPUESTA] if t > t0); TUBO.location = V(.013 * v, .004 * v, .010 * v)
    for k_ in K_CORT: k_.value = .35 + .35 * math.sin(tc * 1.3)
    # ================= manos y objetos =================
    libreta = (2.3 < t < 5.2) or (12.3 < t < 16.9) or (25.25 < t < 29.4); escribe = (12.3 < t < 16.9) or (25.25 < t < 29.4); puno = t < 1.76 or 5.0 < t < 6.86; muro = 44.3 < t < 48.5; ido = t > 48.5
    YO.cuerpo(p, rumbo, atras=.10 - .10 * libreta, altura=1.70 - .05 * libreta); M_ = YO
    def rel(x, y, z): return p + der * x + d * y + arr * z
    saca = .55 * (1 - sm(8.0, 8.5, t) + sm(12.0, 12.3, t) * (1 - sm(16.7, 17.2, t)) + sm(25.0, 25.3, t) * (1 - sm(29.3, 29.7, t)) + sm(43.7, 44.2, t)) + .10 * sm(36.9, 37.8, t) * (1 - sm(40.5, 40.8, t)); bob = .012 * math.sin(t * 6)
    pl = rel(.105, .36, -.185 - saca + bob * .4); obj_l = m + V(ruido(t, 1.7, 21), ruido(t, 1.3, 22), ruido(t, 1.5, 23)) * .02 * (m - p).length; dl = (obj_l - pl).normalized(); LINT.location = pl; LINT.rotation_quaternion = dl.to_track_quat('Z', 'Y')
    en_mano = saca < .27; fpos, fobj = (pl + dl * .14, obj_l) if en_mano else (p + der * .22 + VZ * .16 - d * .05, obj_l); pot = (1.0 if (m - p).length > 1.6 else .42 if (m - p).length > .8 else .20) * fin * (1 - .82 * cerca) * (1 - .6 * b_fin)
    apunta(FOCO, fpos, fobj); apunta(FOCO2, fpos, fobj); FOCO.data.energy = 38 * pot; FOCO2.data.energy = 55 * pot; EM_LENTE.default_value = 14 * fin
    def escribir(tip, nm, ex, ey, clave_='l'):
        dl_ = (nm * .74 + ex * .46 - ey * .30).normalized(); dd, pal = (-ex * .42 + ey * .74 - nm * .42), (-ex * .80 - nm * .42 - ey * .1); B_ = base_mano('R', dd, pal); M_.dedos('R', 'lapiz')
        if 'l' not in PINZA: M_.mano('R', tip, dd, pal); PINZA['l'] = M_.pinza('R')
        M_.mano('R', tip + dl_ * .036 - B_ @ PINZA['l'], dd, pal); LAPIZ.location = tip; LAPIZ.rotation_quaternion = dl_.to_track_quat('Z', 'Y')
    if puno:   # nudillos contra la pared: dos golpes secos
        toque = max(max(0, 1 - abs(t - g) / (.16 if t < g else .24)) for g in GOLPES); entra = sm(-.5, .12, t) * (1 - sm(1.2, 1.75, t)) if t < 3 else sm(5.0, 5.3, t) * (1 - sm(6.2, 6.85, t)); lejos = .125 * (1 - toque ** 1.4)
        pf = V(-XP + .128 + lejos, 5.15, 1.30 - .5 * (1 - entra)) + V(.25, -.12, 0) * (1 - entra); M_.mano('R', pf, V(-.93, .18, .34), V(.15, -.45, -.88)); M_.dedos('R', 'puno')
    elif escribe:
        mw = CUAD_POS(t); e_ = next((x for x in ESCR if x.t0 - .25 <= t <= x.t1 + .1), None)
        if e_: q = e_.punta(min(max(t, e_.t0), e_.t1 - .001))
        else:
            ant = [x for x in ESCR if x.t1 < t and x.t1 > t - 6]; sig = [x for x in ESCR if t < x.t0 < t + 6]; a = ant[-1].punta(ant[-1].t1 - .001) if ant else sig[0].punta(sig[0].t0) + V(.05, .02, .03); b = sig[0].punta(sig[0].t0) if sig else a + V(.05, -.04, .03); u = sm(ant[-1].t1 if ant else t - 1, sig[0].t0 - .25 if sig else t + .5, t); q = a.lerp(b, u) + V(0, 0, .015)
        if t > 26.6 and e_: q = q + V(.0012 * math.sin(t * 83), .0012 * math.sin(t * 97), 0)      # la mano tiembla: no escribes tú
        ent = 1 - sm(12.3, 12.8, t) + sm(16.2, 16.6, t) if t < 20 else 1 - sm(25.5, 26.2, t) + sm(29.0, 29.3, t); q = q + V(.12, -.16, .05) * ent; r3 = mw.to_3x3(); escribir(mw @ q, (r3 @ VZ).normalized(), (r3 @ VX).normalized(), (r3 @ VY).normalized())
    elif muro:   # A: el lápiz va y viene sobre tu nombre
        k_ = sm(44.5, 45.3, t) * (1 - sm(48.0, 48.45, t)); u = sm(45.6, 47.1, t); yy = lerp(lerp(YN + .27, YN - .30, u), YN + .20, sm(47.15, 47.75, t)) + .03 * math.sin(t * 21) * (45.6 < t < 47.1); tip = V(XP - .010 - .20 * (1 - k_), yy - .15 * (1 - k_), ZN + .012 * math.sin(t * 27) * (45.6 < t < 47.1) - .5 * (1 - k_) - .02); escribir(tip, -VX, -VY, VZ)
    elif en_mano:
        dd, pal = (-der * .9 + arr * .35 + dl * .15), (arr * .75 - der * .45); B_ = base_mano('R', dd, pal); M_.mano('R', pl - dl * .045 - B_.col[1] * .088 + B_.col[0] * .036, dd, pal); M_.dedos('R', 'agarre')
    else: M_.mano('R', p - VZ * .95 + der * .28 + dh * .05, V(0, 0, -1) + dh * .2, -der); M_.dedos('R', 'relajada')
    if libreta:
        mw = CUAD_POS(t); ex, ey, nm = (mw.to_3x3() @ a for a in (VX, VY, VZ)); q = mw @ V(-PW * .78, -.06, -.050); dd, pal = (ex * .62 + ey * .72), nm; sub = min(1, max(0, ((1.08 if 10 < t < 20 else 1.10) - mw.translation.z) / .06)); M_.mano('L', q - dd.normalized() * .055 - ex * (.02 + .05 * sub) - nm * (.03 + .06 * min(1, sub * 3)), dd, pal); M_.dedos('L', 'relajada', 'plana', .4 + .75 * min(1, sub * 3))
    elif ido:   # B: la palma en la pared, que respira
        k_ = sm(48.5, 49.1, t); late = .5 + .5 * math.sin((t - 49) * 2 * math.pi * .75); M_.mano('L', V(XP - .055 - .010 * late - .25 * (1 - k_), 5.33, 1.27 - .5 * (1 - k_)), V(.10, .22, .95), V(1, -.05, -.05)); M_.dedos('L', 'plana')
    else: M_.mano('L', p - VZ * .95 - der * .28 + dh * .05, V(0, 0, -1) + dh * .2, der); M_.dedos('L', 'relajada')
    mw = CUAD_POS(t); CUAD.location = mw.translation if libreta else FUERA; CUAD.rotation_quaternion = mw.to_quaternion()
    for x in R1 + R2: x.pon(t, t < 10)
    for x in R3: x.pon(t, t > 10)
    for x in R4: x.pon(t, t > 20)
    for ta, o in TACHAS: o.data.bevel_factor_end = max(.001, sm(ta, ta + .3, t)); o.location.z = 0 if ta <= t < 10 else -99
    # el lápiz llega rodando a tu pie
    if 40.9 < t < 44.3:
        u = sm(41.15, 42.75, t) ** .8; q = V(-.22, 1.5, .005).lerp(V(.03, 4.52, .005), u); eje = V(1, .16, 0).normalized(); LAPIZ.location = q - eje * .09; LAPIZ.rotation_quaternion = eje.to_track_quat('Z', 'Y') @ Matrix.Rotation(-(u * 2.8) / .0045, 3, 'Z').to_quaternion()
    elif not escribe and not muro: LAPIZ.location = FUERA
    FONE.location = FUERA; F_TUBO.location = FUERA
    # tus pies: andando sin ruido, y quietos cuando llega el lápiz
    if 11.2 < t < 12.75 or 41.3 < t < 44.0:
        PIES.location = V(p.x, p.y, 0) - dh * .14; PIES.rotation_euler = (0, 0, rumbo + math.pi); w = math.sin((t - 11.3) * math.pi * 1.9) if t < 12.6 else .75; b = PIES.pose.bones
        for l, sg in (('L', 1), ('R', -1)): a = 24 * w * sg; b[f'upperleg01.{l}'].rotation_euler = (math.radians(-a), 0, 0); b[f'lowerleg01.{l}'].rotation_euler = (math.radians(max(0, -a) * 1.2 + 4), 0, 0)
    else: PIES.location = FUERA
    apunta(L_REL, p - d * .3 + VZ * .3, p + d); L_REL.data.energy = 4.0 * fin * (1 - .6 * cerca) * (1 - .5 * b_fin)
    enf = pchip([0, 2.4, 2.9, 4.8, 5.3, 7.8, 8.8, 9.9, 10.5, 11.3, 11.7, 12.4, 12.9, 16.3, 17.1, 20, 20.8, 22, 24.6, 25.1, 25.8, 29.0, 29.5, 31.9, 33.2, 37, 38.2, 40.6, 40.9, 41.7, 42.9, 44.6, 48.2, 49.0, 53], [1.05, 1.0, .57, .57, .9, .9, 5, 6, 4.2, 3.9, 1.5, 1.4, .60, .60, 2.3, 2.2, 1.22, 1.16, .79, .9, .58, .58, 1.45, 1.45, 1.05, .95, .90, .84, 4.5, 2.2, 1.55, .90, .86, 1.10, .92], t); cam_d.dof.use_dof = True; cam_d.dof.focus_distance = enf; cam_d.dof.aperture_fstop = 3.2 if enf < 1.3 else 4.0

# ================= render =================
cam_d.clip_start = .03; cam_d.clip_end = 80; sc.view_settings.exposure = .75
if CICLOS:
    sc.render.engine = 'CYCLES'; p_ = bpy.context.preferences.addons['cycles'].preferences; p_.compute_device_type = 'OPTIX'; p_.get_devices(); [setattr(x, 'use', x.type == 'OPTIX') for x in p_.devices]; cy = sc.cycles; cy.device = 'GPU'; cy.samples = int(os.environ.get('SPP', 64)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03; cy.use_denoising = True; cy.denoiser = 'OPTIX'; cy.max_bounces = 4; cy.transparent_max_bounces = 10; cy.sample_clamp_indirect = 3
    for o in bpy.data.objects:
        if o.name.startswith('niebla_'): o.hide_render = True
composicion(.55)
print('ESCENA', round(time.time() - T0_, 1), 's', len(bpy.data.objects), 'objetos', flush=True)
os.makedirs(SALIDA, exist_ok=True)
if ':' in QUE: a, b, *r = QUE.split(':'); FR = list(range(int(round(float(a) * FPS)), int(round(float(b) * FPS)), int(r[0]) if r else 1))
else: FR = [int(round(float(x) * FPS)) for x in QUE.split(',')]
if os.environ.get('SOLO_OJO'):   # rehacer solo los fotogramas en los que el ojo (o sus rayos) entra en cuadro
    from bpy_extras.object_utils import world_to_camera_view as w2c
    def se_ve(f):
        p, m, l, g = camara(f / FPS); mira(p, m, g); cam_d.lens = l; bpy.context.view_layer.update()
        q = [w2c(sc, cam, V(XP, YN + a * .035, 1.915 + b * .035)) for a in range(-6, 7) for b in range(-6, 7)]
        return any(c.z > 0 and -.08 < c.x < 1.08 and -.05 < c.y < 1.05 for c in q)
    FR = [f for f in FR if se_ve(f)]
    print('CON OJO', len(FR), 'fotogramas:', FR, flush=True)
    if not FR: sys.exit()
if os.environ.get('BLUR', '1') == '1' and ':' in QUE:
    sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .45
    try: sc.eevee.motion_blur_steps = 1
    except Exception: pass
    cam.rotation_mode = 'QUATERNION'; q0 = None
    for f in range(FR[0] - 1, FR[-1] + 2):
        p, m, l, g = camara(f / FPS); mira(p, m, g); M4 = cam.matrix_world.copy(); q = M4.to_quaternion()
        if q0 and q.dot(q0) < 0: q.negate()
        q0 = q; cam.location = M4.translation; cam.rotation_quaternion = q; cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam_d.lens = l; cam_d.keyframe_insert('lens', frame=f)
sc.render.image_settings.file_format = 'JPEG' if os.environ.get('JPG') else 'PNG'; sc.render.image_settings.quality = 95
if BOCETO:
    for f in FR:
        sc.frame_set(f); poner(f / FPS)
        for e_ in OJOS: [o_.ver(n_ == e_) for n_, o_ in OJOS.items()]; sc.render.filepath = os.path.join(SALIDA, f'{e_}_{f:05d}.jpg'); bpy.ops.render.render(write_still=True); print('FOT', e_, f, flush=True)
    sys.exit()
for f in FR:
    dst = os.path.join(SALIDA, f'f_{f:05d}' + ('.jpg' if os.environ.get('JPG') else '.png'))
    if ':' in QUE and os.path.exists(dst): continue
    t1 = time.time(); sc.frame_set(f); poner(f / FPS); t2 = time.time() - t1; sc.render.filepath = dst; bpy.ops.render.render(write_still=True); print(f'FOT {f} {time.time() - t1:.2f}s (poner {t2:.2f})', flush=True)
