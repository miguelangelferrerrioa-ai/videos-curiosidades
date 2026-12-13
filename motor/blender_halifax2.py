# Prueba de 15 s «La explosión de Halifax» (6 dic 1917, 9:04) — versión detallada, cámara documental.
# El escenario imita el sitio real: el estrecho de The Narrows (Halifax al oeste, Dartmouth al este), el barrio obrero de
# Richmond en la ladera con calles en cuadrícula paralelas a la orilla y la colina de Fort Needham detrás, la vía del tren
# y los muelles junto al agua, la refinería de azúcar Acadia (el edificio más alto), una iglesia, barcos en los muelles,
# y el Mont-Blanc ardiendo junto al muelle 6. Mañana clara y fría de invierno, sol bajo del sureste, bruma.
# 0–5 s: el barco arde (columna de humo negro); 5 s: destello; 5–9 s: bola de fuego, nube de condensación, onda sobre el
# agua y en tierra (las casas caen), tsunami, escombros; 9–15 s: el hongo sube a ~2 km y la ciudad arde.
# La escena se construye una vez (motor/halifax2_escena.py) y se guarda en videos/_pruebas_halifax/escena_halifax.blend;
# las siguientes veces se abre ese .blend (ahorra los minutos de construir 12.000 casas).
# Uso:  blender -b -P motor/blender_halifax2.py -- <salida_dir> [fotogramas: "todos" | "1,5.3,10"] [escala 0.6667]
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix, noise

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = os.path.abspath(args[0]) if args else os.path.join(RAIZ, 'videos/_pruebas_halifax/blender2')
QUE = args[1] if len(args) > 1 else 'todos'
ESC = float(args[2]) if len(args) > 2 else 0.6667
BORRADOR = os.environ.get('CALIDAD', 'borrador') != 'final'   # borrador: 24 fps, menos muestras (él lo pidió el 2026-12-12)
FPS = 12 if BORRADOR else 30;   # borrador: 12 fps renderizados y ffmpeg rellena hasta 30 (minterpolate)
TOTAL = 15.0; TB = 5.0

def sm(a, b, t):
    u = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return u * u * (3 - 2 * u)
def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


CACHE = os.path.join(RAIZ, 'videos/_pruebas_halifax/escena_halifax.blend')
ESCENA = os.path.join(RAIZ, 'motor/halifax2_escena.py')

def etiquetar():
    """guarda en propiedades de cada objeto lo que necesita la animación (posiciones base, velocidades…)"""
    def tag(o, g, k, **kv):
        o['g'] = g; o['k'] = k
        for a, b in kv.items(): o[a] = list(b) if hasattr(b, '__len__') else b
    for k, (o, p, rz) in enumerate(CASAS): tag(o, 'casa', k, p=p, rz=rz)
    for k, (o, p) in enumerate(VAGONES): tag(o, 'vagon', k, p=p)
    for k, (o, p) in enumerate(ARBOLES): tag(o, 'arbol', k, p=p)
    for k, (o, v, sp) in enumerate(ESC_): tag(o, 'esc', k, v=v, sp=sp)
    for k, (o, p, ph) in enumerate(FUEGOS): tag(o, 'incendio', k, p=p, ph=ph)
    for k, (o, p) in enumerate(LUCES_F): tag(o, 'luzf', k, p=p)
    for k, h in enumerate(HUMO_C): tag(h, 'hc', k, p=cand[k * 3][1])
    for k, h in enumerate(HUMOS): tag(h, 'humo', k)
    for k, b in enumerate(BOLAS): tag(b, 'lobulo', k)
    for k, p in enumerate(MB_PARTES): tag(p, 'mb', k)
    for o, n in ((fuego, 'X_fuego'), (lfu, 'X_lfu'), (DEST, 'X_dest'), (lex, 'X_lex'), (BOLA, 'X_bola'), (CAPA, 'X_capa'), (TALLO, 'X_tallo'),
                 (BOVEDA, 'X_boveda'), (ONDA, 'X_onda'), (SURGE, 'X_oleada'), (OLA, 'X_ola'), (MB, 'X_montblanc')): o.name = n
    bpy.context.scene['cerca'] = list(CERCA)

if os.path.exists(CACHE) and os.path.getmtime(CACHE) > os.path.getmtime(ESCENA):
    bpy.ops.wm.open_mainfile(filepath=CACHE); print('ESCENA desde caché')
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    exec(compile(open(ESCENA, encoding='utf-8').read(), ESCENA, 'exec'), globals())
    etiquetar(); bpy.ops.wm.save_as_mainfile(filepath=CACHE); print('ESCENA construida y guardada')

# ---------- enlazar por nombre lo que anima actualiza() ----------
sc = bpy.context.scene; O = bpy.data.objects; Mt = bpy.data.materials
def grupo(g): return sorted([o for o in O if o.get('g') == g], key=lambda o: o['k'])
CASAS = [(o, Vector(o['p']), o['rz']) for o in grupo('casa')]
VAGONES = [(o, Vector(o['p'])) for o in grupo('vagon')]
ARBOLES = [(o, Vector(o['p'])) for o in grupo('arbol')]
ESC_ = [(o, Vector(o['v']), o['sp']) for o in grupo('esc')]
FUEGOS = [(o, Vector(o['p']), o['ph']) for o in grupo('incendio')]
LUCES_F = [(o, Vector(o['p'])) for o in grupo('luzf')]
HUMO_C = grupo('hc'); HUMOS = grupo('humo'); BOLAS = grupo('lobulo'); MB_PARTES = grupo('mb')
fuego, lfu, DEST, lex, BOLA, CAPA, TALLO, BOVEDA, ONDA, SURGE, OLA, MB = (O[n] for n in ('X_fuego', 'X_lfu', 'X_dest', 'X_lex', 'X_bola', 'X_capa', 'X_tallo', 'X_boveda', 'X_onda', 'X_oleada', 'X_ola', 'X_montblanc'))
def nodos(m): n = Mt[m].node_tree.nodes; return n['EM'], n['DENS'], n['NZ']
E_HUMO, D_HUMO, N_HUMO = nodos('humo'); E_BOLA, D_BOLA, N_BOLA = nodos('bola'); E_HON, D_HON, N_HON = nodos('hongo')
E_BOV, D_BOV, N_BOV = nodos('boveda'); E_SUR, D_SUR, N_SUR = nodos('oleada'); E_ESP, D_ESP, N_ESP = nodos('espuma'); E_HC, D_HC, N_HC = nodos('humo_ciudad')
AGUA_N = Mt['agua'].node_tree.nodes['AGUA_N']; AGUA_MP = Mt['agua'].node_tree.nodes['AGUA_MP']
bsd = Mt['destello'].node_tree.nodes['Principled BSDF']; bse = Mt['escombro'].node_tree.nodes['Principled BSDF']
CIELO = sc.world.node_tree.nodes['Background']
cam = O['cam']; cam_d = cam.data; CERCA = Vector(sc['cerca']); FUERA = Vector((0, 0, -99999))

# ---------- planos del vídeo 29 (PLANO=nombre). t0 = tiempo de la escena al empezar (la explosión es en TB = 5) ----------
IMO = O['imo_raiz']; IMO0 = (IMO.location.copy(), IMO.rotation_euler.z); MB0 = (MB.location.copy(), MB.rotation_euler.z)
def calle(y):   # punto de una calle de Richmond, en la ladera, a ~260 m de la orilla
    from mathutils import Vector as V
    x = -260 + 45 * math.sin(y / 650) + 20 * math.sin(y / 230) - 255
    return x
def _alt(x, y):
    hit = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((x, y, 500)), Vector((0, 0, -1)))
    return hit[1].z if hit[0] else 20
PLANOS = {
    'prueba':   dict(t0=0.0, dur=15.0),
    'gancho':   dict(t0=4.55, dur=4.8),
    'choque':   dict(t0=-6.0, dur=4.2),
    'puerto':   dict(t0=2.0, dur=1.0),
    'arde':     dict(t0=-3.0, dur=8.2),
    'ventanas': dict(t0=3.0, dur=1.0),
    'estalla':  dict(t0=2.4, dur=3.2),
    'onda':     dict(t0=5.4, dur=7.0),
    'hongo':    dict(t0=11.5, dur=3.0),
    'ojos':     dict(t0=13.0, dur=1.0),
    'final':    dict(t0=15.5, dur=1.0),
}
PLANO = os.environ.get('PLANO', 'prueba'); PL = PLANOS[PLANO]
YC = 75; XC = calle(YC); ZC = _alt(XC, YC)
def camara(tc, t, sac):
    """devuelve (pos, objetivo, lente) para el plano elegido"""
    C = CERCA; d = PL['dur']; k = sm(0, d, tc)
    if PLANO == 'gancho':
        return C + Vector((450, -520, 100)).lerp(Vector((820, -980, 210)), k), C + Vector((-150, 100, 150)).lerp(Vector((-80, 60, 520)), k), 30 - 4 * k
    if PLANO == 'choque':
        b = MB0[0] + Vector((0, 0, 8))
        return b + Vector((330, -400, 80)).lerp(Vector((290, -340, 65)), k), b + Vector((-20, 70, 0)), 30
    if PLANO == 'puerto':
        return C + Vector((1300, -1600, 700)), C + Vector((-450, 250, 0)), 30
    if PLANO == 'arde':
        a = math.radians(-70 + 40 * k)
        return C + Vector((math.cos(a) * 330, math.sin(a) * 330, 55 - 15 * k)), C + Vector((0, 0, 70 + 40 * k)), 36
    if PLANO in ('ventanas', 'ojos'):
        return Vector((XC, YC, ZC + 3)), (C + Vector((0, 0, 110)) if PLANO == 'ventanas' else Vector((XC + 120, YC + 160, ZC + 8))), 26
    if PLANO == 'estalla':
        return Vector((XC + 20 * k, YC, ZC + 3.5)), C + Vector((0, 0, 120 + 250 * sm(0.9, d, tc))), 26 - 4 * k
    if PLANO == 'onda':
        return C + Vector((450, -520, 100)).lerp(Vector((1400, -1900, 480)), k ** 0.8), C + Vector((-260, 180, 20)).lerp(Vector((-80, 60, 900)), k), 32 - 8 * k
    if PLANO == 'hongo':
        return C + Vector((1500, -2100, 480)).lerp(Vector((1700, -2400, 560)), k), C + Vector((-80, 60, 950)), 24
    if PLANO == 'final':
        return C + Vector((2300, -2900, 650)), C + Vector((-100, 60, 1100)), 24
    p0, p1, p2 = Vector((560, -650, 125)), Vector((450, -520, 100)), Vector((1400, -1900, 480))   # prueba de 15 s
    pos = C + (p0.lerp(p1, sm(0, TB, t)) if t < TB + 0.8 else p1.lerp(p2, sm(TB + 0.8, TOTAL, t) ** 0.8))
    return pos, C + Vector((-260, 180, 20)).lerp(Vector((-80, 60, 900)), sm(TB + 0.6, TOTAL - 1, t)), 34 - 2 * sm(0, TB, t) - 10 * sm(TB + 0.8, TOTAL, t)

def barcos(tc):
    """en el plano del choque: el Mont-Blanc avanza por el centro del estrecho y el Imo le embiste la proa por estribor"""
    if PLANO != 'choque':
        MB.location, MB.rotation_euler.z = MB0[0].copy(), MB0[1]; IMO.location, IMO.rotation_euler.z = IMO0[0].copy(), IMO0[1]; return 1.0
    MB.location, MB.rotation_euler.z = MB0[0].copy(), MB0[1]
    r = MB0[1]; proa = MB0[0] + Vector((-math.sin(r) * 47, math.cos(r) * 47, 0))
    imp = 2.6; th = r + math.radians(125); fw = Vector((-math.sin(th), math.cos(th), 0))
    IMO.rotation_euler.z = th + 0.08 * sm(imp, imp + 1.4, tc)
    IMO.location = proa - fw * 60 - fw * 5.0 * (imp - min(tc, imp)) + fw * 1.0 * sm(imp, imp + 0.6, tc) + Vector((0, 0, 0))
    return sm(imp, imp + 1.2, tc)   # el fuego empieza tras el golpe

# ---------- calidad (se aplica siempre, también al abrir la caché) ----------
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(round(100 * ESC))
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = int(round(PL['dur'] * FPS)) - 1
for k, v in dict(taa_render_samples=8 if BORRADOR else 16, shadow_ray_count=1, volumetric_samples=32 if BORRADOR else 48, volumetric_end=6000, volumetric_sample_distribution=0.9).items():
    try: setattr(sc.eevee, k, v)
    except Exception: pass

def ruido(t, f, s): return sum(math.sin(t * f * m + s * 3.7 + m * 1.3) / m for m in (1, 2.3, 4.1)) / 1.6
def mira(pos, objv, roll=0.0):
    d = (Vector(objv) - Vector(pos)).normalized(); zc = -d; xc = Vector((0, 0, 1)).cross(zc).normalized(); yc = zc.cross(xc)
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ Matrix((xc, yc, zc)).transposed().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')

def actualiza(frame):
    tc = frame / FPS; t = PL['t0'] + tc; e = t - TB; u = max(0.0, e)
    fuego_choque = barcos(tc)
    llega = 0.75   # la onda llega a la cámara
    sac = max(0.0, 1 - (e - llega) / 2.8) if e > llega else 0.0
    # cámara
    pos, objv, lente = camara(tc, t, sac)
    pos = pos + Vector((ruido(t, 1.1, 1), ruido(t, 0.9, 2), ruido(t, 0.7, 3))) * 1.5 + Vector((ruido(t, 23, 4), ruido(t, 21, 8), ruido(t, 19, 5))) * 9 * sac
    mira(pos, objv, roll=ruido(t, 0.4, 6) * 0.008 + ruido(t, 17, 7) * 0.03 * sac)
    cam_d.lens = lente
    # oleaje
    AGUA_N.inputs['W'].default_value = t * 0.15; AGUA_MP.inputs['Location'].default_value = (t * 0.8, t * 0.5, 0)
    # el Mont-Blanc arde: llamas y columna de humo negro (desaparece en el destello)
    pre = 1 - sm(TB, TB + 0.04, t)
    s = (5 + 1.4 * math.sin(t * 9) + 1.0 * math.sin(t * 23)) * (fuego_choque if PLANO == 'choque' else 1); fuego.scale = (s * pre + 1e-3, s * pre + 1e-3, s * 1.6 * pre + 1e-3)
    lfu.data.energy = (1.8e5 + 5e4 * math.sin(t * 13)) * pre * (fuego_choque if PLANO == 'choque' else 1)
    base = MB.matrix_world @ Vector((0, 30, 12))
    for k, h in enumerate(HUMOS):
        a = (t * 0.06 + k / len(HUMOS)) % 1.0; r = 16 + 40 * a
        h.location = base + Vector((-60 * a * a + 4 * math.sin(k), 25 * a, 6 + 320 * a)) if t < TB and PLANO != 'choque' else FUERA
        h.scale = (r, r, r * 1.4)
    N_HUMO.inputs['W'].default_value = t * 0.35; E_HUMO.inputs[1].default_value = 0.15
    for p in MB_PARTES: p.hide_render = t >= TB + 0.04
    # destello
    f = sm(TB, TB + 0.05, t) * (1 - sm(TB + 0.12, TB + 0.9, t))
    rr = 6 + 220 * sm(TB, TB + 0.5, t); DEST.location = CERCA + Vector((0, 0, 20)) if f > 0.002 else FUERA; DEST.scale = (rr, rr, rr * 0.8)
    bsd.inputs['Emission Strength'].default_value = 300 * f
    lex.data.energy = 4e9 * f + 1.5e6 * sm(TB, TB + 0.3, t) * math.exp(-u / 1.5)
    CIELO.inputs['Strength'].default_value = 0.05 + 1.2 * f
    # bola de fuego
    rb = 30 + 260 * (1 - math.exp(-u / 0.6))
    BOLA.location = CERCA + Vector((0, 0, rb * 0.55 + 120 * u)) if 0 < e < 4 else FUERA; BOLA.scale = (rb, rb, rb * 0.85)
    E_BOLA.inputs[1].default_value = 500 * math.exp(-u / 0.3) + 12 * math.exp(-u / 0.9); D_BOLA.inputs[1].default_value = 0.05 * (1 - sm(TB + 2.5, TB + 4, t))
    N_BOLA.inputs['W'].default_value = t * 0.8
    # nube de condensación
    rv = 40 + 1500 * sm(TB, TB + 1.4, t) ** 0.6
    BOVEDA.location = CERCA if TB <= t < TB + 2.3 else FUERA; BOVEDA.scale = (rv, rv, rv * 0.5)
    D_BOV.inputs[1].default_value = 0.0025 * sm(TB + 0.05, TB + 0.25, t) * (1 - sm(TB + 0.9, TB + 2.2, t))
    # onda sobre el agua
    ro = 1050 * u - 70 * u * u if e > 0 else 0
    ONDA.location = CERCA + Vector((0, 0, 1.2)) if 0 < e < 6 else FUERA; ONDA.scale = (max(ro, 1), max(ro, 1), 25 * (1 - sm(TB, TB + 6, t)) + 1)
    # oleada de humo y polvo a ras de suelo
    rs = 60 + 1300 * (1 - math.exp(-u / 1.6))
    SURGE.location = CERCA + Vector((0, 0, 15)) if e > 0.2 else FUERA; SURGE.scale = (rs, rs, 55 + 25 * sm(TB, TB + 3, t))
    D_SUR.inputs[1].default_value = 0.02 * sm(TB + 0.2, TB + 0.8, t) * (1 - 0.6 * sm(TB + 6, TOTAL, t)); E_SUR.inputs[1].default_value = 40 * math.exp(-u / 0.8)
    N_SUR.inputs['W'].default_value = t * 0.4
    # tsunami: anillo de espuma más lento que la onda
    rt = 25 * u + 8 * u * u if e > 0 else 0
    OLA.location = CERCA + Vector((0, 0, 6)) if 0.3 < e < 10 else FUERA; OLA.scale = (max(rt, 1), max(rt, 1), 40 * sm(TB + 0.3, TB + 1.5, t) + 1)
    D_ESP.inputs[1].default_value = 0.03 * (1 - sm(TB + 6, TB + 10, t)); N_ESP.inputs['W'].default_value = t * 0.6
    # casas y vagones que caen y se desplazan al paso de la onda
    for o, p, rz in CASAS:
        d = (p.xy - CERCA.xy).length
        if d > 2300: continue
        k = sm(d / 1000.0, d / 1000.0 + 0.3, e) * max(0.0, 1 - d / 2300) if e > 0 else 0
        if k <= 0: o.rotation_euler = (0, 0, rz); o.location.z = p.z - 0.3; continue
        dv = (p.xy - CERCA.xy).normalized()
        o.rotation_euler = (-dv.y * 1.5 * k, dv.x * 1.5 * k, rz); o.location.z = p.z - 0.3 - 2.5 * k
    for o, p in VAGONES:
        d = (p.xy - CERCA.xy).length; k = sm(d / 1000.0, d / 1000.0 + 0.3, e) * max(0.0, 1 - d / 1500) if e > 0 else 0
        dv = (p.xy - CERCA.xy).normalized(); o.rotation_euler.x = -dv.y * 1.4 * k; o.rotation_euler.y = dv.x * 1.4 * k
    for o, p in ARBOLES:
        d = (p.xy - CERCA.xy).length
        if d > 2000: continue
        k = sm(d / 1000.0, d / 1000.0 + 0.25, e) * max(0.0, 1 - d / 2000) if e > 0 else 0
        dv = (p.xy - CERCA.xy).normalized(); o.rotation_euler.x = -dv.y * 1.3 * k; o.rotation_euler.y = dv.x * 1.3 * k
    # escombros
    for o, v, sp in ESC_:
        if e <= 0: o.location = FUERA; continue
        tt = u; drag = (1 - math.exp(-tt * 0.6)) / 0.6
        pz = CERCA.z + 20 + v.z * drag - 4.9 * tt * tt
        if pz < 0: o.location = FUERA; continue
        o.location = (CERCA.x + v.x * drag, CERCA.y + v.y * drag, pz); o.rotation_euler = (tt * sp, tt * sp * 0.7, 0)
    bse.inputs['Emission Strength'].default_value = 12 * math.exp(-u / 1.2)
    # hongo
    hc = 140 + 1750 * (1 - math.exp(-u / 4.0)); rc = 130 + 520 * (1 - math.exp(-u / 3.0)); vis = e > 0.25
    CAPA.location = CERCA + Vector((0, 0, hc)) if vis else FUERA; CAPA.scale = (rc, rc, rc * 0.55)
    TALLO.location = CERCA + Vector((0, 0, hc * 0.5 + 30)) if vis else FUERA; TALLO.scale = (rc * 0.28, rc * 0.28, hc * 0.5)
    for k, b in enumerate(BOLAS):
        a = k / len(BOLAS) * 2 * math.pi + u * 0.06
        b.location = CERCA + Vector((math.cos(a) * rc * 0.78, math.sin(a) * rc * 0.78, hc - rc * 0.08 + 25 * math.sin(k * 2.1))) if vis else FUERA
        r_ = rc * (0.42 + 0.06 * math.sin(k * 1.7)); b.scale = (r_, r_, r_ * 0.8)
    D_HON.inputs[1].default_value = 0.04 * sm(TB + 0.25, TB + 0.8, t)
    E_HON.inputs[1].default_value = (60 * math.exp(-u / 0.5) + 0.3 * math.exp(-u / 2.5)) if vis else 0
    N_HON.inputs['W'].default_value = t * 0.25
    # incendios en Richmond
    for f_, p, ph in FUEGOS:
        d = (p.xy - CERCA.xy).length; on = sm(d / 1000 + 0.6, d / 1000 + 1.6, e) if e > 0 else 0
        if on <= 0.01: f_.location = FUERA; continue
        s_ = (3 + 1.5 * math.sin(t * 8 + ph)) * on; f_.location = p + Vector((0, 0, 4)); f_.scale = (s_, s_, s_ * 1.8)
    for l, p in LUCES_F:
        d = (p.xy - CERCA.xy).length; on = sm(d / 1000 + 0.6, d / 1000 + 1.6, e) if e > 0 else 0
        l.location = p + Vector((0, 0, 10)) if on > 0.01 else FUERA; l.data.energy = 6e4 * on * (1 + 0.3 * math.sin(t * 11 + p.x))
    for k, h in enumerate(HUMO_C):
        p = Vector(h['p']); a = ((t - TB - 2) * 0.12 + k / len(HUMO_C)) % 1.0; on = sm(TB + 2, TB + 4, t)
        r = (15 + 60 * a) * on + 1e-3; h.location = p + Vector((-40 * a, 20 * a, 10 + 160 * a)) if on > 0.01 else FUERA; h.scale = (r, r, r * 1.3)
    N_HC.inputs['W'].default_value = t * 0.3; E_HC.inputs[1].default_value = 0.2

def al_cambiar(scene, *a): actualiza(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(al_cambiar)
print('OBJETOS', len(bpy.data.objects), 'CASAS', len(CASAS), 'ARBOLES', len(ARBOLES))
print('OBJETOS', len(bpy.data.objects), 'CASAS', len(CASAS), 'ARBOLES', len(ARBOLES))

os.makedirs(SALIDA, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if QUE == 'todos' or QUE.startswith('desde'):
    if QUE.startswith('desde'): sc.frame_start = int(QUE.split(':')[1])
    sc.render.filepath = os.path.join(SALIDA, '')
    bpy.ops.render.render(animation=True)
else:
    for s in [float(x) for x in QUE.split(',')]:
        sc.frame_set(int(round(s * FPS))); actualiza(int(round(s * FPS)))
        sc.render.filepath = os.path.join(SALIDA, f'still_{s:05.1f}.png'); bpy.ops.render.render(write_still=True)

