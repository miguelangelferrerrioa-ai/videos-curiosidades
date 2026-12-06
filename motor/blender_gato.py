# Vídeo 24 «El gato espía de la CIA» en Blender: estilo títulos de espías de los 60 (recortes de papel, 4 tintas)
# como diorama 3D (piezas de cartulina a distintas alturas, sombras reales de papel, cámara que corta en cada frase).
# Uso:  blender -b -P motor/blender_gato.py -- <salida_dir> [fotogramas: "todos" | "12.5,30,61"] [escala 1.0]
# Tiempos: anim/src/gato.json (frases[].words[].a). Los subtítulos y el papel van luego en Remotion (GatoBlender).
import bpy, bmesh, sys, math, json, os, random
from mathutils import Vector

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = args[0] if args else os.path.join(RAIZ, 'videos/24-gato-espia/blender')
QUE = args[1] if len(args) > 1 else 'todos'
ESC = float(args[2]) if len(args) > 2 else 1.0
FPS = 30
D = json.load(open(os.path.join(RAIZ, 'anim/src/gato.json'), encoding='utf-8'))
FR = D['frases']; TOTAL = D['total']

def nz(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
def T(i): return FR[i]['words'][0]['a'] if i < len(FR) else TOTAL
def kw(i, w, n=0):
    hits = [p['a'] for p in FR[i]['words'] if nz(w) in nz(p['w'])]
    return hits[min(n, len(hits) - 1)] if hits else T(i)
INI = [0.0] + [T(i) for i in range(1, len(FR))]           # corte de cada escena
def fin(i): return INI[i + 1] if i + 1 < len(INI) else TOTAL + 1

# ---------- escena vacía ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(100 * ESC)
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = math.ceil(TOTAL * FPS)
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
try: sc.eevee.taa_render_samples = 16
except Exception: pass
try: sc.eevee.use_shadows = True
except Exception: pass
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0, 0, 0, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0

def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
INK = dict(K='#1b1714', C='#efe4c9', R='#d23a22', M='#e2a52a', R2='#a52c1a', M2='#b98420', C2='#d3c4a0', K2='#3a322b', W='#f7f0dc')
MATS = {}
def mat(k):
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(k); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    col = (*hx(INK.get(k, k)), 1)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = col; em.inputs['Strength'].default_value = 0.62
    df = nt.nodes.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = col
    ad = nt.nodes.new('ShaderNodeAddShader'); out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(em.outputs[0], ad.inputs[0]); nt.links.new(df.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], out.inputs[0])
    MATS[k] = m; return m

# luz: sol desde arriba-izquierda-delante → sombras de papel cortas abajo-derecha
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(-58), math.radians(-24), 0))
sol = bpy.context.object; sol.data.energy = 0.40; sol.data.angle = math.radians(3)

# ---------- formas 2D (x derecha, z arriba) ----------
def circ(cx, cz, r, n=40, a0=0, a1=2 * math.pi):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cz + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + (0 if a1 - a0 >= 6.28 else 1))]
def rect(x, z, w, h): return [(x, z), (x + w, z), (x + w, z + h), (x, z + h)]
def cinta(path, w0, w1=None):
    """polilínea → tira de papel de ancho w0..w1"""
    w1 = w0 if w1 is None else w1; L, R = [], []
    n = len(path)
    for i, (x, z) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, n - 1)]
        dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1
        nx, nzz = -dz / l, dx / l; ww = (w0 + (w1 - w0) * i / max(n - 1, 1)) / 2
        L.append((x + nx * ww, z + nzz * ww)); R.append((x - nx * ww, z - nzz * ww))
    return L + R[::-1]
def curva(pts, n=24):
    """Catmull-Rom por los puntos"""
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        for k in range(n):
            t = k / n; p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1]); return out

def tijera(poly, semilla, amp=0.016, paso=0.085):
    """borde cortado a tijera: remuestrea y desplaza por la normal con ruido suave (fijo para la pieza)"""
    rnd = random.Random(semilla); out = []
    n = len(poly); fases = [rnd.uniform(0, 6.28) for _ in range(3)]
    s = 0
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, int(L / paso))
        nx, nzz = (b[1] - a[1]) / (L or 1), -(b[0] - a[0]) / (L or 1)
        for j in range(k):
            t = j / k; s += L / k
            d = amp * (0.6 * math.sin(s * 3.1 + fases[0]) + 0.3 * math.sin(s * 7.7 + fases[1]) + 0.25 * math.sin(s * 17 + fases[2]))
            if rnd.random() < 0.015: d -= amp * 1.5
            out.append((a[0] + (b[0] - a[0]) * t + nx * d, a[1] + (b[1] - a[1]) * t + nzz * d))
    return out

def tira(nombre, path, w0, tinta, prof=0.0, w1=None, padre=None, grosor=0.012):
    w1 = w0 if w1 is None else w1; n = len(path); bm = bmesh.new(); L, R = [], []
    for i, (x, z) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, n - 1)]; dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1
        nx, nzz = -dz / l, dx / l; ww = (w0 + (w1 - w0) * i / max(n - 1, 1)) / 2
        L.append(bm.verts.new((x + nx * ww, 0, z + nzz * ww))); R.append(bm.verts.new((x - nx * ww, 0, z - nzz * ww)))
    for i in range(n - 1):
        f = bm.faces.new((L[i], R[i], R[i + 1], L[i + 1]))
        if f.normal.y > 0: f.normal_flip()
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nombre, me); sc.collection.objects.link(ob); me.materials.append(mat(tinta))
    so = ob.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = grosor; so.offset = 1
    ob.location.y = prof
    if padre: ob.parent = padre
    return ob

N = [0]
def pieza(nombre, poly, tinta, prof=0.0, grosor=0.018, padre=None, borde=True, gap=None):
    """pieza de cartulina en el plano XZ, cara hacia la cámara (−Y). prof: más negativo = más cerca de la cámara"""
    N[0] += 1
    pts = tijera(poly, N[0]) if borde else poly
    bm = bmesh.new(); vs = [bm.verts.new((x, 0, z)) for x, z in pts]
    try:
        f = bm.faces.new(vs)
    except ValueError:
        bm.free(); return None
    bmesh.ops.triangulate(bm, faces=[f], quad_method='BEAUTY', ngon_method='EAR_CLIP')
    for fc in bm.faces:
        if fc.normal.y > 0: fc.normal_flip()
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nombre, me); sc.collection.objects.link(ob)
    me.materials.append(mat(tinta))
    so = ob.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = grosor; so.offset = 1
    ob.location.y = prof
    if padre: ob.parent = padre
    if gap:  # silueta de corte (hueco en color de fondo alrededor de la figura)
        pass
    return ob

def grupo(nombre, x=0, z=0, prof=0.0, padre=None):
    e = bpy.data.objects.new(nombre, None); sc.collection.objects.link(e)
    e.location = (x, prof, z)
    if padre: e.parent = padre
    return e

FUENTE = bpy.data.fonts.load(os.path.join(RAIZ, 'motor/fuentes/LeagueGothic.ttf'))
def letras(texto, x, z, alto, tinta, prof=0.0, padre=None, sep=0.04, centro=True, semilla=1):
    """cada letra es una pieza (rotación y línea base algo torcidas, como recortadas a mano). Devuelve lista de objetos"""
    rnd = random.Random(semilla); objs = []; cur = 0; tmp = []
    for ch in texto:
        if ch == ' ':
            cur += alto * 0.28; tmp.append(None); continue
        cu = bpy.data.curves.new('L', 'FONT'); cu.body = ch; cu.font = FUENTE; cu.size = alto * 1.3; cu.extrude = 0.009
        ob = bpy.data.objects.new('L_' + ch, cu); sc.collection.objects.link(ob)
        ob.data.materials.append(mat(tinta)); ob.rotation_euler = (math.radians(90), math.radians(rnd.uniform(-1.2, 1.2)), 0)
        bpy.context.view_layer.update()
        bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]; wd = max(v.x for v in bb) - min(v.x for v in bb)
        tmp.append((ob, cur, rnd.uniform(-0.02, 0.02) * alto)); cur += wd + sep * alto
    total = cur - sep * alto; x0 = x - total / 2 if centro else x
    for it in tmp:
        if not it: continue
        ob, cx, dz = it; ob.location = (x0 + cx, prof - 0.012, z + dz)
        if padre: ob.parent = padre
        objs.append(ob)
    return objs

# ---------- títeres ----------
def hombre(nombre, x, z, s=1.0, prof=0.0, mira=1, tinta='K', acento='R', padre=None, sombrero=True):
    """silueta de agente: sombrero, gabardina, piernas y brazo móviles. Origen en los pies."""
    g = grupo(nombre, x, z, prof, padre); g.scale = (s * mira, 1, s)
    pieza(nombre + '_capa', [(-0.32, 0.95), (0.30, 0.95), (0.25, 2.0), (0.12, 2.12), (-0.18, 2.12), (-0.30, 2.0)], tinta, 0, padre=g)
    pieza(nombre + '_cab', circ(0.0, 2.32, 0.2, 24) + [], tinta, 0, padre=g)
    pieza(nombre + '_nariz', [(0.17, 2.36), (0.29, 2.27), (0.16, 2.24)], tinta, 0, padre=g)
    if sombrero:
        pieza(nombre + '_ala', rect(-0.34, 2.43, 0.68, 0.06), tinta, -0.004, padre=g)
        pieza(nombre + '_copa', [(-0.2, 2.48), (0.2, 2.48), (0.17, 2.72), (0.0, 2.68), (-0.17, 2.72)], tinta, -0.004, padre=g)
    pieza(nombre + '_corbata', [(0.08, 2.06), (0.16, 2.06), (0.13, 1.62), (0.09, 1.66)], acento, -0.02, padre=g)
    pz = []
    for j in (0, 1):
        p = grupo(f'{nombre}_pie{j}', 0.0 + 0.05 * j, 1.0, -0.002 * j, g)
        pieza(f'{nombre}_pier{j}', cinta([(0, 0), (0, -0.98)], 0.13, 0.1), tinta, 0, padre=p)
        pieza(f'{nombre}_zap{j}', [(-0.05, -0.92), (0.2, -0.95), (0.22, -1.0), (-0.06, -1.0)], tinta, 0, padre=p)
        pz.append(p)
    br = grupo(nombre + '_brazo', 0.05, 2.0, -0.01, g)
    pieza(nombre + '_bra', cinta([(0, 0), (0.05, -0.75)], 0.11, 0.08), tinta, 0, padre=br)
    pieza(nombre + '_mano', [(0.02, -0.72), (0.12, -0.74), (0.06, -0.92)], tinta, 0, padre=br)
    g['pies'] = [p.name for p in pz]; g['brazo'] = br.name
    return g

def gato(nombre, x, z, s=1.0, prof=0.0, mira=1, tinta='K', padre=None, sentado=False, antena=False):
    """gato de perfil. Origen en el suelo. Patas y cola animables."""
    g = grupo(nombre, x, z, prof, padre); g.scale = (s * mira, 1, s)
    if sentado:
        pieza(nombre + '_cuerpo', curva([(0.05, 0), (0.55, 0.02), (0.6, 0.06), (0.5, 0.1), (0.52, 0.42), (0.58, 0.62), (0.52, 0.72), (0.38, 0.6), (0.18, 0.42), (0.02, 0.2)], 6), tinta, 0, padre=g)
        cab_c = (0.62, 0.78)
    else:
        pieza(nombre + '_cuerpo', curva([(-0.55, 0.42), (-0.3, 0.56), (0.15, 0.55), (0.45, 0.5), (0.55, 0.36), (0.42, 0.28), (0.0, 0.26), (-0.45, 0.28), (-0.6, 0.34)], 6), tinta, 0, padre=g)
        cab_c = (0.62, 0.62)
    cx, cz = cab_c
    cab = grupo(nombre + '_cabeza', cx, cz, 0, g)
    pieza(nombre + '_cab', circ(0, 0, 0.19, 26), tinta, 0, padre=cab)
    pieza(nombre + '_hocico', [(0.12, -0.02), (0.27, -0.06), (0.16, -0.15)], tinta, 0, padre=cab)
    pieza(nombre + '_oreja1', [(-0.02, 0.14), (0.06, 0.34), (0.14, 0.1)], tinta, 0, padre=cab)
    pieza(nombre + '_oreja2', [(-0.16, 0.1), (-0.12, 0.31), (-0.02, 0.15)], tinta, 0.003, padre=cab)
    pieza(nombre + '_ojo', circ(0.07, 0.03, 0.035, 10), 'M', -0.02, grosor=0.005, padre=cab)
    patas = []
    if not sentado:
        for j, (px, d) in enumerate([(-0.42, 0.004), (-0.3, -0.004), (0.3, 0.004), (0.42, -0.004)]):
            p = grupo(f'{nombre}_pata{j}', px, 0.32, d, g)
            pieza(f'{nombre}_pat{j}', cinta([(0, 0), (0, -0.32)], 0.08, 0.06), tinta, 0, padre=p); patas.append(p.name)
    cola = grupo(nombre + '_colag', -0.55 if not sentado else 0.05, 0.42 if not sentado else 0.04, 0.002, g)
    g['patas'] = patas; g['cola'] = cola.name; g['cabeza'] = cab.name; g['sentado'] = sentado
    g['tinta'] = tinta; g['antena'] = antena
    COLAS[nombre] = (cola, tinta, sentado, antena)
    return g

COLAS = {}
def dibuja_cola(nombre, fase):
    """la cola se reconstruye en cada paso (onda que viaja); con antena: punta con bombilla mostaza"""
    cola, tinta, sentado, antena = COLAS[nombre]
    for ch in list(cola.children):
        me = ch.data; bpy.data.objects.remove(ch, do_unlink=True)
        if me and me.users == 0: bpy.data.meshes.remove(me)
    if sentado:
        pts = [(0, 0), (-0.35, 0.02), (-0.55, 0.12 + 0.03 * math.sin(fase)), (-0.6, 0.32 + 0.05 * math.sin(fase + 1))]
    else:
        pts = [(0, 0)] + [(-0.12 * k, 0.12 * k + 0.07 * math.sin(fase + k * 0.9)) for k in range(1, 6)]
    path = curva(pts, 8)
    tira(nombre + '_cola', path, 0.09, tinta, 0, 0.05, cola)
    if antena:
        tira(nombre + '_cable', path, 0.022, 'M', -0.012, padre=cola, grosor=0.004)
        tx, tz = path[-1]
        pieza(nombre + '_bulbo', circ(tx, tz, 0.06, 14), 'M', -0.014, padre=cola, borde=False)

# ---------- utilidades de escena ----------
SX = 40.0                       # separación entre escenas
ESC_GRUPO = {}
def escena(i, fondo):
    g = grupo(f'esc{i}', i * SX, 0, 0)
    pieza(f'fondo{i}', rect(-9, -14, 18, 28), fondo, 0.6, grosor=0.02, padre=g, borde=False)
    ESC_GRUPO[i] = g
    return g

ACT = []                         # funciones f(t) que mueven las piezas
def actua(f): ACT.append(f); return f
def dos(t): return math.floor(t * 12) / 12
def pop(t, at, dur=0.25):
    if t < at: return 0.0001
    u = min(1, (t - at) / dur); return max(0.0001, 1 + 0.25 * math.sin(u * math.pi) * (1 - u) * 2 if u < 1 else 1) if u >= 0.35 else max(0.0001, u / 0.35 * 1.2)
def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def ver(ob, si):
    s = ob.get('s0', None)
    if s is None: ob['s0'] = list(ob.scale); s = ob['s0']
    ob.scale = s if si else (0.0001, 0.0001, 0.0001)
def escala(ob, k):
    s = ob.get('s0', None)
    if s is None: ob['s0'] = list(ob.scale); s = ob['s0']
    k = max(k, 0.0001); ob.scale = (s[0] * k, s[1] * k, s[2] * k)
def anda(g, t, vel=1.0, paso=0.35):
    """ciclo de paseo/carrera en dos: piernas o patas alternas"""
    ph = dos(t) * 2 * math.pi * vel
    for j, n in enumerate(g.get('pies', [])):
        bpy.data.objects[n].rotation_euler.y = paso * math.sin(ph + j * math.pi)
    for j, n in enumerate(g.get('patas', [])):
        bpy.data.objects[n].rotation_euler.y = paso * 1.2 * math.sin(ph + (j % 2) * math.pi + (j // 2) * 0.6)
    if g.get('brazo'): bpy.data.objects[g['brazo']].rotation_euler.y = -0.4 * math.sin(ph)

# ================= ESCENAS =================
# 0 · gancho: «20 MILLONES» recortado en negro sobre rojo; el gato espía sentado encima del 0 con la antena en la cola
e = escena(0, 'R')
pieza('lineas0', rect(-9, -1.27, 18, 0.07), 'R2', 0.3, padre=e, borde=False)
cifra = letras('$20', 0.3, -1.2, 5.0, 'K', 0.1, e, semilla=3)
mill = letras('MILLONES', 0, -4.6, 2.0, 'K', 0.1, e, sep=0.06, semilla=4)
pieza('suelo0', rect(-9, -14, 18, 8.7), 'K', 0.05, padre=e)
bpy.context.view_layer.update(); _bb = [cifra[-1].matrix_world @ Vector(c) for c in cifra[-1].bound_box]
_x0 = (min(v.x for v in _bb) + max(v.x for v in _bb)) / 2; _z0 = max(v.z for v in _bb)
g0 = gato('gato0', _x0 + 0.45, _z0 - 0.02, 1.9, -0.05, -1, 'K', e, sentado=True, antena=True)
ag0 = hombre('ag0', -3.55, -1.25, 1.25, 0.0, 1, 'K', 'M', e)
pieza('maleta0', rect(-0.12, -0.08, 0.5, 0.38), 'M', -0.03, padre=bpy.data.objects['ag0_brazo'])
@actua
def a0(t):
    tt = dos(t)
    escala(bpy.data.objects['gato0'], pop(t, -1) if t < 0 else 1)
    bpy.data.objects['gato0_cabeza'].rotation_euler.y = 0.12 * math.sin(tt * 2.5)
    dibuja_cola('gato0', tt * 4)
    tg = kw(0, 'gato')
    bpy.data.objects['gato0_oreja1'].location.z = 0.05 if abs(t - tg) < 0.25 else 0

# 1 · Guerra Fría: horizonte de Washington y dos agentes que caminan; estrella roja al decir «soviéticos»
e = escena(1, 'M')
pieza('cupula1', circ(-1.6, 1.6, 1.3, 30, 0, math.pi) + [(-2.9, 1.6)], 'M2', 0.35, padre=e)
pieza('capitolio1', rect(-3.6, -0.6, 4.0, 2.25), 'M2', 0.35, padre=e)
pieza('aguja1', [(2.4, -0.6), (3.1, -0.6), (2.85, 5.4), (2.75, 5.6), (2.65, 5.4)], 'M2', 0.4, padre=e)
for k in range(6): pieza(f'col1_{k}', rect(-3.3 + k * 0.62, -0.6, 0.18, 1.9), 'M', 0.3, padre=e)
gf = letras('GUERRA FRÍA', 0, -3.0, 2.3, 'K', 0.1, e, sep=0.05, semilla=5)
pieza('suelo1', rect(-9, -14, 18, 11.05), 'K', 0.05, padre=e)
a1a = hombre('ag1a', -6.5, -0.65, 0.95, -0.05, 1, 'K', 'R', e)
a1b = hombre('ag1b', -7.6, -0.65, 0.95, -0.03, 1, 'K', 'R', e)
est = grupo('estrella1', 1.6, 4.6, -0.1, e)
pieza('est1', [(math.cos(math.pi / 2 + k * math.pi / 5) * (0.9 if k % 2 == 0 else 0.38), math.sin(math.pi / 2 + k * math.pi / 5) * (0.9 if k % 2 == 0 else 0.38)) for k in range(10)], 'R', 0, padre=est)
@actua
def a1(t):
    u = t - INI[1]; tt = dos(u)
    for n, x0 in (('ag1a', -6.2), ('ag1b', -7.3)):
        g = bpy.data.objects[n]; g.location.x = x0 + tt * 1.15; anda(g, u * 1.6)
    escala(bpy.data.objects['estrella1'], pop(t, kw(1, 'sovieticos')))
    bpy.data.objects['estrella1'].rotation_euler.y = dos(u) * 0.3

# 2 · ¿quién sospecha de un gato callejero? valla, farola y un agente asomando; el gato pasea por la valla
e = escena(2, 'C')
for k in range(-12, 13): pieza(f'valla2_{k}', [(k * 0.42 - 0.15, -6), (k * 0.42 + 0.15, -6), (k * 0.42 + 0.15, -0.9), (k * 0.42, -0.72), (k * 0.42 - 0.15, -0.9)], 'K', 0.2, padre=e)
pieza('larguero2', rect(-9, -1.25, 18, 0.16), 'K', 0.18, padre=e)
pieza('farola2', rect(2.9, -6, 0.22, 9.0), 'K2', 0.1, padre=e)
pieza('luz2', circ(3.0, 3.3, 0.55, 24), 'M', 0.08, padre=e)
ag2 = hombre('ag2', 3.35, -1.1, 1.05, 0.15, -1, 'K', 'R', e)
pieza('luna2', circ(-2.4, 4.6, 1.2, 40), 'W', 0.4, padre=e)
g2 = gato('gato2', -5.5, -0.74, 1.25, 0.0, 1, 'K', e)
@actua
def a2(t):
    u = t - INI[2]; tt = dos(u)
    g = bpy.data.objects['gato2']; g.location.x = -5.5 + tt * 2.4; anda(g, u * 2.2, paso=0.45); dibuja_cola('gato2', tt * 5)
    bpy.data.objects['ag2'].location.x = 3.35 - 0.25 * ease(u / 0.6)

# 3 · OPERACIÓN ACOUSTIC KITTY: título que se monta letra a letra (portazo de papel) sobre negro
e = escena(3, 'K')
op = letras('OPERACIÓN', 0, 3.2, 1.0, 'C', 0.0, e, sep=0.12, semilla=6)
ac = letras('ACOUSTIC', 0, 0.6, 2.4, 'R', 0.0, e, sep=0.05, semilla=7)
ki = letras('KITTY', 0, -2.3, 2.6, 'C', 0.0, e, sep=0.05, semilla=8)
g3 = gato('gato3', 3.3, -2.45, 0.95, -0.05, -1, 'M', e, sentado=True, antena=False)
@actua
def a3(t):
    t0 = kw(3, 'operacion') - 0.1; ta = kw(3, 'acoustic'); tk = kw(3, 'kitty')
    for k, ob in enumerate(op): escala(ob, pop(t, t0 + k * 0.04, 0.2))
    for k, ob in enumerate(ac): escala(ob, pop(t, ta - 0.05 + k * 0.05, 0.2))
    for k, ob in enumerate(ki): escala(ob, pop(t, tk - 0.05 + k * 0.06, 0.2))
    escala(bpy.data.objects['gato3'], pop(t, tk + 0.4)); dibuja_cola('gato3', dos(t) * 4)

# 4 · el veterinario: gato enorme de perfil; micrófono al oído y batería bajo la piel (ventana de rayos X)
e = escena(4, 'C')
g4 = gato('gato4', -0.9, -4.6, 6.0, 0.05, 1, 'K', e, sentado=True)
mic = grupo('mic4', 7.0, 2.3, -0.12, e)
pieza('mic4a', rect(-0.6, -0.16, 1.2, 0.32), 'K', 0.01, padre=mic); pieza('mic4b', rect(-0.55, -0.11, 1.1, 0.22), 'M', 0, padre=mic)
pieza('mic4c', circ(-0.65, 0, 0.26, 18), 'M', 0, padre=mic)
pieza('cable4', cinta([(0.55, 0), (1.5, 0.3), (3, 0.1)], 0.06), 'M', 0.0, padre=mic)
ven = grupo('ventana4', 1.2, -2.7, -0.08, e)
pieza('ven4', circ(0, 0, 1.25, 36), 'C', 0.01, padre=ven)
pieza('bat4', rect(-0.8, -0.42, 1.6, 0.84), 'R', 0, padre=ven); pieza('bat4t', rect(0.8, -0.16, 0.18, 0.32), 'R', 0, padre=ven)
mas = letras('+', -0.3, -0.25, 0.7, 'C', -0.02, ven, semilla=9)
@actua
def a4(t):
    tm = kw(4, 'microfono'); tb = kw(4, 'bateria')
    m = bpy.data.objects['mic4']; u = ease((t - tm + 0.4) / 0.5); m.location.x = 7.0 - (7.0 - 4.05) * u; m.location.z = 2.3 - (2.3 - 0.75) * u
    escala(bpy.data.objects['ventana4'], pop(t, tb - 0.1, 0.3))

# 5 · la antena cosida a lo largo de la cola: aguja mostaza que avanza dejando puntadas
e = escena(5, 'R')
g5 = gato('gato5', 1.6, -4.4, 2.6, 0.05, 1, 'K', e, sentado=True)
COLA5 = curva([(1.6, -4.3), (0.2, -4.2), (-1.6, -3.6), (-2.6, -1.8), (-2.2, 0.6), (-0.8, 2.4), (0.2, 4.2)], 14)
tira('cola5', COLA5, 0.42, 'K', 0.05, 0.22, e)
PUNT = []
for k in range(0, len(COLA5) - 1, 3):
    (x0, z0), (x1, z1) = COLA5[k], COLA5[min(k + 2, len(COLA5) - 1)]
    PUNT.append(tira(f'punt5_{k}', [(x0, z0), (x1, z1)], 0.07, 'C', 0.0, padre=e))
agu = grupo('aguja5', 0, 0, -0.08, e)
pieza('agu5', [(-0.05, -0.8), (0.05, -0.8), (0.0, 0.8)], 'M', 0, padre=agu)
bul5 = pieza('bulbo5', circ(0.2, 4.35, 0.3, 20), 'M', -0.02, padre=e)
@actua
def a5(t):
    u = min(1, max(0, (t - INI[5] - 0.6) / max(0.5, kw(5, 'cola') - INI[5] - 0.4)))
    n = int(u * len(PUNT))
    for k, p in enumerate(PUNT): ver(p, k < n)
    i = min(len(COLA5) - 1, int(u * (len(COLA5) - 1))); x, z = COLA5[i]
    a = bpy.data.objects['aguja5']; a.location.x, a.location.z = x + 0.5, z + 0.5 + 0.15 * math.sin(dos(t) * 18); a.rotation_euler.y = -0.6
    escala(bul5, pop(t, kw(5, 'cola') + 0.1))

# 6 · el problema: el gato de espaldas a los agentes; interrogación roja gigante
e = escena(6, 'M')
pieza('suelo6', rect(-9, -14, 18, 9.2), 'M2', 0.3, padre=e)
a6a = hombre('ag6a', -3.4, -4.8, 1.2, 0.0, 1, 'K', 'R', e)
a6b = hombre('ag6b', -1.9, -4.8, 1.2, 0.02, 1, 'K', 'R', e)
g6 = gato('gato6', 2.4, -4.8, 1.6, 0.0, 1, 'K', e, sentado=True)
q = letras('?', 1.5, 0.6, 5.5, 'R', 0.15, e, semilla=10)
@actua
def a6(t):
    escala(q[0], pop(t, kw(6, 'problema'), 0.3))
    for n in ('ag6a', 'ag6b'): bpy.data.objects[n + '_brazo'].rotation_euler.y = -1.6 + 0.4 * math.sin(dos(t) * 7 + len(n))
    bpy.data.objects['gato6_cabeza'].rotation_euler.y = 0.3 * math.sin(dos(t) * 3); dibuja_cola('gato6', dos(t) * 6)

# 7 · distracción, aburrimiento y hambre: mariposa roja, el gato se va hacia la raspa de pescado
e = escena(7, 'C')
pieza('suelo7', rect(-9, -14, 18, 9.0), 'C2', 0.3, padre=e)
g7 = gato('gato7', -3.0, -5.0, 1.5, 0.0, 1, 'K', e)
mar = grupo('mariposa7', 0, 0, -0.1, e)
pieza('ala7a', [(0, 0), (-0.5, 0.45), (-0.55, -0.1)], 'R', 0, padre=mar); pieza('ala7b', [(0, 0), (0.5, 0.45), (0.55, -0.1)], 'R', 0.002, padre=mar)
pez = grupo('pez7', 4.0, -3.2, -0.05, e)
pieza('pez7k', [(-0.95, 0), (-0.2, 0.45), (0.65, 0.12), (1.05, 0.42), (1.0, -0.42), (0.65, -0.12), (-0.2, -0.45)], 'K', 0.01, padre=pez)
pieza('pez7m', [(-0.85, 0), (-0.2, 0.37), (0.62, 0.06), (0.95, 0.32), (0.92, -0.32), (0.62, -0.06), (-0.2, -0.37)], 'M', 0, padre=pez)
pieza('hilo7', rect(3.98, -2.85, 0.04, 9), 'K', 0.02, padre=e, borde=False)
@actua
def a7(t):
    u = t - INI[7]; th = kw(7, 'hambre')
    g = bpy.data.objects['gato7']
    if t < th: g.location.x = -3.0 + 0.4 * math.sin(dos(u) * 2); anda(g, u * 0.8 if u < 1.5 else 0, 0.2)
    else: g.location.x = -3.0 + dos(t - th) * 2.6; anda(g, (t - th) * 2.5, 0.45)
    dibuja_cola('gato7', dos(u) * 5)
    m = bpy.data.objects['mariposa7']; m.location.x = -1.2 + 1.5 * math.sin(dos(u) * 1.7); m.location.z = -1.5 + 0.8 * math.sin(dos(u) * 2.9)
    bpy.data.objects['ala7a'].rotation_euler.z = 0; m.scale.x = 1 if int(u * 12) % 2 else 0.45
    escala(bpy.data.objects['pez7'], pop(t, th - 0.1)); bpy.data.objects['pez7'].rotation_euler.y = 0.15 * math.sin(dos(u) * 4)

# 8 · la misión: parque, banco con dos hombres; furgoneta con antena aparcada
e = escena(8, 'M')
for k, (x, r) in enumerate([(-3.5, 1.4), (-0.6, 1.8), (3.0, 1.5)]):
    pieza(f'tronco8_{k}', rect(x - 0.12, -3.0, 0.24, 3.4), 'M2', 0.35, padre=e); pieza(f'copa8_{k}', circ(x, 1.0 + r * 0.6, r, 30), 'M2', 0.34, padre=e)
pieza('cesped8', rect(-9, -14, 18, 11.1), 'M2', 0.3, padre=e)
pieza('banco8', rect(-0.2, -2.15, 3.2, 0.16), 'K', 0.1, padre=e); pieza('resp8', rect(-0.2, -1.6, 3.2, 0.14), 'K', 0.12, padre=e)
for x in (0.0, 2.7): pieza(f'pata8_{x}', rect(x, -2.9, 0.12, 0.8), 'K', 0.1, padre=e)
s1 = hombre('ban8a', 0.6, -3.0, 0.9, 0.05, 1, 'K', 'C', e); s2 = hombre('ban8b', 2.2, -3.0, 0.9, 0.06, -1, 'K', 'R', e)
van = grupo('furgo8', -4.75, -3.0, -0.05, e)
pieza('fur8', [(0, 0.25), (2.6, 0.25), (2.6, 1.55), (2.0, 1.9), (0, 1.9)], 'C', 0, padre=van)
pieza('fur8v', rect(1.95, 1.05, 0.5, 0.55), 'K', -0.01, padre=van); pieza('fur8r1', circ(0.55, 0.22, 0.28, 18), 'K', -0.01, padre=van); pieza('fur8r2', circ(2.05, 0.22, 0.28, 18), 'K', -0.01, padre=van)
pieza('fur8ant', cinta([(0.4, 1.9), (0.3, 3.0)], 0.05), 'K', 0, padre=van)
pieza('fur8ond', circ(0.3, 3.1, 0.1, 10), 'R', -0.01, padre=van)
cartel = letras('PARQUE', -1.1, 4.4, 0.9, 'K', 0.1, e, semilla=11)
@actua
def a8(t):
    u = t - INI[8]
    for n in ('ban8a', 'ban8b'):
        g = bpy.data.objects[n]
        for p in g['pies']: bpy.data.objects[p].rotation_euler.y = -1.4
        bpy.data.objects[g['brazo']].rotation_euler.y = -0.9 + 0.25 * math.sin(dos(u) * 5 + len(n))
        g.location.z = -2.15 - 1.0 * 0.9 + 0.0
    bpy.data.objects['fur8ond'].scale = (1 + 0.6 * (int(u * 6) % 3), 1, 1 + 0.6 * (int(u * 6) % 3))
    escala(bpy.data.objects['furgo8'], 1)

# 9 · lo soltaron desde la furgoneta… y el taxi (parada en seco en el golpe; no se ve el atropello)
e = escena(9, 'C')
pieza('acera9', rect(-9, -2.2, 18, 0.4), 'C2', 0.3, padre=e)
pieza('calle9', rect(-9, -14, 18, 11.8), 'K2', 0.3, padre=e)
for k in range(-6, 7): pieza(f'raya9_{k}', rect(k * 1.6 - 0.4, -4.3, 0.8, 0.12), 'M', 0.28, padre=e)
van9 = grupo('furgo9', -4.7, -2.0, 0.1, e)
pieza('fur9', [(0, 0.25), (2.6, 0.25), (2.6, 1.55), (2.0, 1.9), (0, 1.9)], 'C2', 0, padre=van9)
pieza('fur9p', rect(1.0, 0.4, 0.8, 1.3), 'K', -0.01, padre=van9)
g9 = gato('gato9', -3.4, -2.0, 1.1, 0.0, 1, 'C', e)
taxi = grupo('taxi9', 9.0, -5.6, -0.15, e)
pieza('tax9', [(-2.0, 0.3), (2.0, 0.3), (2.0, 1.0), (1.2, 1.1), (0.7, 1.75), (-0.9, 1.75), (-1.4, 1.1), (-2.0, 1.0)], 'M', 0, padre=taxi)
pieza('tax9k', [(-2.08, 0.24), (2.08, 0.24), (2.08, 1.06), (1.25, 1.16), (0.74, 1.82), (-0.94, 1.82), (-1.45, 1.16), (-2.08, 1.06)], 'K', 0.012, padre=taxi)
for k in range(8): pieza(f'cuad9_{k}', rect(-1.8 + k * 0.45, 0.62, 0.22, 0.14), 'K', -0.01, padre=taxi)
pieza('vent9', [(-0.8, 1.12), (0.55, 1.12), (0.62, 1.6), (-0.7, 1.6)], 'C', -0.01, padre=taxi)
for x in (-1.2, 1.2): pieza(f'rueda9{x}', circ(x, 0.3, 0.36, 20), 'K', -0.01, padre=taxi)
tx9 = letras('TAXI', 0.0, 1.95, 0.42, 'K', -0.01, taxi, semilla=12)
@actua
def a9(t):
    u = t - INI[9]; tt = kw(9, 'taxi'); para = t >= tt - 0.05
    tq = min(t, tt - 0.05)
    g = bpy.data.objects['gato9']
    salto = max(0, kw(9, 'furgoneta') - 0.2)
    if tq < salto: g.location.x, g.location.z = -3.4, -2.0
    else:
        v = dos(tq - salto); g.location.x = -3.4 + min(v, 1.0) * 2.0 + max(0, v - 1.0) * 1.3; g.location.z = -2.0 - min(1.0, max(0, (v - 0.6) / 0.5)) * 2.6
    if not para: anda(g, tq * 3, 0.5); dibuja_cola('gato9', dos(tq) * 6)
    k = bpy.data.objects['taxi9']; ent = tt - 1.0
    k.location.x = 9.0 if tq < ent else 9.0 - dos(tq - ent) * 6.2
    bpy.data.objects['fondo9'].data.materials[0] = mat('R' if para else 'C')

# 10 · otros dicen que sobrevivió: el gato se aleja, los cables caen; FRACASO estampado
e = escena(10, 'K')
pieza('suelo10', rect(-9, -14, 18, 9.0), 'K2', 0.3, padre=e)
g10 = gato('gato10', -2.0, -5.0, 1.6, 0.0, 1, 'C', e)
CAB = [tira(f'cab10_{k}', curva([(0, 0), (0.3, -0.3 - 0.1 * k), (0.15, -0.8)], 6), 0.05, 'M', -0.03, padre=e) for k in range(3)]
fr10 = letras('FRACASO', 0, 1.8, 2.1, 'R', -0.05, e, sep=0.06, semilla=13)
@actua
def a10(t):
    u = t - INI[10]; g = bpy.data.objects['gato10']; g.location.x = -2.0 + dos(u) * 0.9; anda(g, u * 1.4, 0.35); dibuja_cola('gato10', dos(u) * 4)
    tc = kw(10, 'cables')
    for k, c in enumerate(CAB):
        c.location.x = -1.5 + 0.5 * k + dos(min(t, tc)) * 0 + (g.location.x + 2.0 if t < tc else 0)
        c.location.z = -4.2 if t < tc else -4.2 - min(0.75, (t - tc) * 3)
    tf = kw(10, 'fracaso')
    for k, ob in enumerate(fr10): escala(ob, pop(t, tf + k * 0.03, 0.18))

# 11 · 1967: la CIA lo cancela. Cifra enorme, carpeta y sello NO ES PRÁCTICO
e = escena(11, 'R')
an = letras('1967', 0, 0.2, 4.0, 'K', 0.1, e, sep=0.04, semilla=14)
car = grupo('carpeta11', 0, -4.2, -0.05, e)
pieza('car11', [(-2.6, -1.6), (2.6, -1.6), (2.6, 1.4), (0.2, 1.4), (-0.1, 1.75), (-2.6, 1.75)], 'C', 0, padre=car)
pieza('car11g', circ(-0.2, 0.0, 0.62, 30), 'K', -0.01, padre=car)
gato('gato11', -0.75, -0.5, 0.75, -0.02, 1, 'C', car, sentado=True)
sel = grupo('sello11', 0.2, -4.1, -0.12, e)
pieza('sel11', rect(-2.4, -0.42, 4.8, 0.84), 'R', 0.005, padre=sel); pieza('sel11b', rect(-2.32, -0.34, 4.64, 0.68), 'C', 0.002, padre=sel)
np = letras('NO ES PRÁCTICO', 0, -0.32, 0.62, 'R', -0.003, sel, sep=0.05, semilla=15)
@actua
def a11(t):
    t67 = kw(11, '1967')
    for k, ob in enumerate(an): escala(ob, pop(t, t67 - 0.1 + k * 0.08, 0.2))
    escala(bpy.data.objects['carpeta11'], pop(t, kw(11, 'cancelo') - 0.1, 0.25))
    escala(bpy.data.objects['sello11'], pop(t, kw(11, 'practicos') - 0.05, 0.18)); bpy.data.objects['sello11'].rotation_euler.y = -0.12

# 12 · el informe de 2001, casi todo tachado: barras negras que tapan las líneas
e = escena(12, 'M')
hoja = grupo('hoja12', 0, -0.6, -0.02, e)
pieza('hoj12', rect(-3.6, -4.6, 7.2, 9.6), 'W', 0, padre=hoja)
letras('SECRET', -1.2, 3.6, 0.7, 'R', -0.01, hoja, semilla=16)
LIN, BAR = [], []
for k in range(11):
    z = 2.6 - k * 0.62; wl = 6.2 - (1.6 if k % 4 == 3 else 0)
    LIN.append(pieza(f'lin12_{k}', rect(-3.1, z, wl, 0.12), 'C2', -0.005, padre=hoja, borde=False))
    BAR.append(pieza(f'bar12_{k}', rect(-3.2, z - 0.13, wl + 0.2 if k != 6 else 2.1, 0.4), 'K', -0.02, padre=hoja))
gatos12 = letras('CATS', 1.5, 2.6 - 6 * 0.62 - 0.12, 0.42, 'K', -0.015, hoja, semilla=17)
pieza('sel12', circ(2.3, -3.6, 0.85, 30), 'R', -0.03, padre=hoja)
letras('2001', 2.3, -3.85, 0.5, 'C', -0.04, hoja, semilla=18)
@actua
def a12(t):
    tt = kw(12, 'tachado') - 1.6
    for k, b in enumerate(BAR):
        a = tt + k * 0.16; u = 0 if t < a else min(1, (dos(t) - a) / 0.12 + 0.01)
        escala(b, 1) if u >= 1 else None
        b.scale.x = max(0.0001, u) if u < 1 else 1
    bpy.data.objects['hoja12'].rotation_euler.y = 0.03

# 13 · cierre: el gato contra una luna gigante; paloma y delfín espía aparecen a los lados
e = escena(13, 'K')
pieza('luna13', circ(0, 1.2, 3.6, 60), 'M', 0.35, padre=e)
pieza('tejado13', [(-9, -14), (9, -14), (9, -2.6), (0, -1.9), (-9, -2.6)], 'K2', 0.2, padre=e)
g13 = gato('gato13', -0.4, -2.18, 2.2, 0.0, 1, 'K', e, sentado=True, antena=True)
pal = grupo('paloma13', -3.0, 4.6, -0.1, e)
pieza('pal13', curva([(-0.6, 0), (-0.1, 0.25), (0.35, 0.3), (0.55, 0.42), (0.6, 0.3), (0.3, 0.05), (0.0, -0.15), (-0.6, -0.05)], 5), 'C', 0, padre=pal)
pieza('pal13a', [(-0.1, 0.15), (0.15, 0.9), (0.3, 0.2)], 'C', -0.01, padre=pal)
delf = grupo('delfin13', 3.0, -4.3, -0.1, e)
pieza('del13', curva([(-1.0, 0), (-0.4, 0.35), (0.4, 0.32), (0.9, 0.1), (1.15, 0.12), (0.9, -0.05), (0.3, -0.2), (-0.7, -0.12), (-1.2, 0.2), (-1.25, -0.3)], 5), 'C', 0, padre=delf)
pieza('del13a', [(0.0, 0.3), (0.2, 0.75), (0.35, 0.3)], 'C', 0, padre=delf)
interr = letras('?', 3.3, 3.0, 1.6, 'R', -0.05, e, semilla=19)
@actua
def a13(t):
    u = t - INI[13]
    dibuja_cola('gato13', dos(u) * 3); bpy.data.objects['gato13_cabeza'].rotation_euler.y = 0.15 * math.sin(dos(u) * 1.5)
    escala(bpy.data.objects['paloma13'], pop(t, kw(13, 'animal') + 0.2)); bpy.data.objects['paloma13'].location.z = 4.6 + 0.2 * math.sin(dos(u) * 4)
    escala(bpy.data.objects['delfin13'], pop(t, kw(13, 'animal') + 0.6))
    escala(interr[0], pop(t, kw(13, 'cual')))

# ---------- cámara ----------
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 60; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
cam.rotation_euler = (math.radians(90), 0, 0)
cam.data.dof.use_dof = False
CAM = {  # por escena: (x0, z0, dist0) → (x1, z1, dist1); dist 30 = 18 unidades de alto
    0: ((0, 0.3, 31), (0, 0.3, 28)), 1: ((-1.5, 0.6, 30), (1.5, 0.6, 30)), 2: ((-2.0, 0.5, 30), (1.2, 0.5, 29)),
    3: ((0, 0.4, 32), (0, 0.4, 29)), 4: ((0.5, 0, 30), (0.2, 0.3, 27)), 5: ((0, 0, 30), (0, 0.4, 29)),
    6: ((0, 0, 29), (0, 0, 27.5)), 7: ((-1.5, -0.5, 30), (1.5, -0.5, 30)), 8: ((-1.0, 0.4, 31), (0.8, -0.3, 26)),
    9: ((-2.0, -0.5, 30), (0.5, -1.0, 29)), 10: ((-0.5, -0.5, 30), (0.5, -0.3, 29)), 11: ((0, -0.5, 31), (0, -0.5, 28.5)),
    12: ((0, -0.4, 29), (0, -0.2, 26.5)), 13: ((0, 0, 27), (0, 0, 33)),
}
def escena_en(t):
    for i in range(len(INI) - 1, -1, -1):
        if t >= INI[i] - 0.001: return i
    return 0
def camara(t):
    i = escena_en(t); (x0, z0, d0), (x1, z1, d1) = CAM[i]
    u = (t - INI[i]) / max(0.1, fin(i) - INI[i]); u = 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, u)))
    # sacudida breve en los golpes (cortes de metal)
    cam.location = (i * SX + x0 + (x1 - x0) * u, -(d0 + (d1 - d0) * u), z0 + (z1 - z0) * u)
    sol.location = cam.location

def actualiza(frame):
    t = frame / FPS
    for i, f in enumerate(ACT):
        if not (INI[i] - 0.6 <= t <= fin(i) + 0.6): continue
        try: f(t)
        except Exception as ex: print('ERR', f.__name__, ex)
    camara(t)

def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.clear(); bpy.app.handlers.frame_change_pre.append(al_cambiar)

os.makedirs(SALIDA, exist_ok=True)
if QUE == 'todos':
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = os.path.join(SALIDA, '')
    bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        fr = int(round(s * FPS)); sc.frame_set(fr); actualiza(fr)
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)
print('BLENDER_OK')
