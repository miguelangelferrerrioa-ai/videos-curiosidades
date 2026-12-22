# El ojo del canal (la foto de perfil) como pieza 3D reutilizable: marco almendrado de metal con relieve, iris trenzado y espiral que giran.
# NORMA: cuando en un vídeo o portada salga un ojo, es ESTE; nunca uno genérico.
# Uso:  from ojo_canal import OjoCanal;  O = OjoCanal(ancho=.29, color='#F59E0B');  O.raiz.location = …;  O.poner(t, abre)
# Mira hacia -Y local (X = derecha de la imagen, Z = arriba). abre: 0 cerrado (rendija) … 1 abierto.
import bpy, os, math
_D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'anim', 'src', 'ojo'); PX = 1092.0; CX, CY = 548.0, 545.0
# contorno medido en perfil.png: (x, borde de arriba, borde de abajo)
_B = [(52, 540, 549), (100, 474, 615), (160, 398, 688), (220, 340, 744), (280, 292, 792), (340, 253, 829), (400, 226, 855), (460, 209, 872), (520, 201, 880), (580, 201, 880), (640, 210, 871), (700, 227, 854), (760, 253, 828), (820, 290, 792), (880, 339, 745), (940, 401, 685), (1000, 478, 610), (1045, 540, 549)]
def borde(x):
    x = min(_B[-1][0], max(_B[0][0], x))
    for (a, t0, b0), (b, t1, b1) in zip(_B, _B[1:]):
        if x <= b: u = (x - a) / (b - a); return t0 + (t1 - t0) * u, b0 + (b1 - b0) * u
def _lin(h): return tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (1, 3, 5))
def _sm(a, b, x): u = min(1, max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u)
class OjoCanal:
    def __init__(s, ancho=.29, color='#F59E0B', brillo=.55, metal=.16, relieve=.045):
        s.k = k = ancho / (_B[-1][0] - _B[0][0]); s.ancho = ancho; col = bpy.context.scene.collection; s.raiz = bpy.data.objects.new('ojo_canal', None); col.objects.link(s.raiz); s.piezas = []
        def mat(n, img, tinte, em, bump, alfa):
            m = bpy.data.materials.new(n); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.join(_D, img), check_existing=True); i.extension = 'CLIP'
            L.new(i.outputs['Color'], b.inputs['Base Color']); b.inputs['Metallic'].default_value = .55; b.inputs['Roughness'].default_value = .34; mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1; mx.inputs['Color2'].default_value = (*tinte, 1); L.new(i.outputs['Color'], mx.inputs['Color1']); L.new(mx.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = em
            u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .0025; L.new(i.outputs['Color'], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
            if alfa: L.new(i.outputs['Alpha'], b.inputs['Alpha'])
            return m, b
        def malla(n, vs, uv, fs, m, padre):
            me = bpy.data.meshes.new(n); me.from_pydata(vs, [], fs); l = me.uv_layers.new(name='UV')
            for lp in me.loops: l.data[lp.index].uv = uv[lp.vertex_index]
            me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new(n, me); col.objects.link(o); o.parent = padre; s.piezas.append(o); return o
        # marco y fondo: una sola pieza con el borde levantado (labio de metal) y el hueco hundido
        NX, NZ, h = 140, 72, relieve * ancho; vs = []; uv = []; fs = []
        for i in range(NX + 1):
            x = CX - 497 * math.cos(math.pi * i / NX); x = min(_B[-1][0], max(_B[0][0], x)); a, b = borde(x)
            for j in range(NZ + 1):
                y = b + (a - b) * (.5 - .5 * math.cos(math.pi * j / NZ)); d = min(y - a, b - y); y_ = -h * (_sm(0, 9, d) - .85 * _sm(44, 60, d)) - .0008; vs.append(((x - CX) * k, y_, (CY - y) * k)); uv.append((x / PX, 1 - y / PX))
        for i in range(NX):
            for j in range(NZ): q = i * (NZ + 1) + j; fs.append((q, q + NZ + 1, q + NZ + 2, q + 1))
        m, _ = mat('ojo_metal', 'perfil.png', (1, .93, .84), metal, .35, False); malla('ojo_marco', vs, uv, fs, m, s.raiz)
        # iris y espiral: casquetes abombados que giran sueltos
        def casquete(n, r, y0, alto, m):
            vs = [(0, y0 - alto, 0)]; uv = [(.5, .5)]; fs = []
            for a in range(1, 11):
                q = a / 10
                for c in range(72): w = c * math.pi / 36; vs.append((r * q * math.cos(w), y0 - alto * (1 - q * q), r * q * math.sin(w))); uv.append((.5 + .5 * q * math.cos(w), .5 + .5 * q * math.sin(w)))
            for c in range(72):
                d = (c + 1) % 72; fs.append((0, 1 + c, 1 + d))
                for a in range(9): p = 1 + a * 72; fs.append((p + c, p + 72 + c, p + 72 + d, p + d))
            return malla(n, vs, uv, fs, m, s.raiz)
        ac = _lin(color); m1, s.b1 = mat('ojo_iris', 'iris.png', tuple(.35 + .65 * c for c in ac), brillo * .6, .6, True); m2, s.b2 = mat('ojo_espiral', 'nucleo.png', ac, brillo * 3.2, .3, True); s.brillo = brillo
        s.iris = casquete('ojo_iris', 242 * k, -h * .30, h * .55, m1); s.nucleo = casquete('ojo_espiral', 138 * k, -h * .62, h * .36, m2)
    def poner(s, t, abre=1.0, vel=38.0, luz=1.0):
        a = -math.radians(vel) * t; s.iris.rotation_euler.y = a * .35; s.nucleo.rotation_euler.y = a; s.raiz.scale = (1, 1, max(.02, abre)); f = luz * abre * (.85 + .15 * math.sin(t * 5.1)); s.b1.inputs['Emission Strength'].default_value = s.brillo * .6 * f; s.b2.inputs['Emission Strength'].default_value = s.brillo * 3.2 * f
    def contorno(s, ang, fuera=1.0):
        """Punto (x, z) local sobre el borde en la dirección ang, multiplicado por `fuera` (para rayos, grietas…)."""
        c, n = math.cos(ang), math.sin(ang); r = 0
        while r < 500:
            x, y = CX + r * c, CY - r * n; a, b = borde(x)
            if not (_B[0][0] <= x <= _B[-1][0]) or y < a or y > b: break
            r += 2
        return r * c * s.k * fuera, r * n * s.k * fuera

# ---------- versiones integradas en una pared vertical que mira a -X (mundo) ----------
def _mapas():
    """Alturas y trazos sacados de la foto de perfil: (luz suavizada, trazo de carbón), arrays [fila de arriba a abajo, columna]."""
    import numpy as np
    im = bpy.data.images.load(os.path.join(_D, 'perfil.png'), check_existing=True); w, h = im.size; a = np.empty(w * h * 4, 'f'); im.pixels.foreach_get(a); g = a.reshape(h, w, 4)[::-1, :, :3].mean(-1)
    def blur(z, n):
        k = np.ones(2 * n + 1) / (2 * n + 1)
        for _ in range(2): z = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, z); z = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 1, z)
        return z
    return np, g, blur
class OjoPared:
    """estilo 'carbon' (dibujado por los que estuvieron antes), 'relieve' (la pared se abomba con su forma) o 'enterrado' (metal viejo que asoma bajo el yeso)."""
    def __init__(s, estilo, xp, yc, zc, m_pared, ancho=.29, color='#F59E0B'):
        s.estilo = estilo; s.objs = []; s.k = k = ancho / 993.0; s.xp, s.yc, s.zc = xp, yc, zc; s.met = None; np, g, blur = _mapas(); s.np = np; col = bpy.context.scene.collection; s.ac = _lin(color)
        def P(x, y, h): return (xp - h, yc - (x - CX) * k, zc + (CY - y) * k)
        def malla(n, vs, fs, m, uv=None, atr={}):
            me = bpy.data.meshes.new(n); me.from_pydata(vs, [], fs)
            if uv:
                l = me.uv_layers.new(name='UV'); q = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', q); l.data.foreach_set('uv', np.asarray(uv, 'f')[q].ravel())
            for a_, v_ in atr.items(): t = me.attributes.new(a_, 'FLOAT', 'POINT'); t.data.foreach_set('value', np.asarray(v_, 'f').ravel())
            me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new(n, me); col.objects.link(o); s.objs.append(o); return o
        def pared(n, sombra=True, fuego=0):   # el mismo yeso (proyección en el mundo: casa con la pared), con huecos oscurecidos por atributo
            m = m_pared.copy(); m.name = n; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; l = b.inputs['Base Color'].links[0]; src = l.from_socket; L.remove(l); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'hueco'; mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1; s.osc = mx.inputs['Fac']; L.new(src, mx.inputs['Color1']); L.new(at.outputs['Fac'], mx.inputs['Color2']); L.new(mx.outputs[0], b.inputs['Base Color'])
            if fuego: a2 = N.new('ShaderNodeAttribute'); a2.attribute_name = 'fuego'; s.v = N.new('ShaderNodeMath'); s.v.operation = 'MULTIPLY'; s.v.inputs[1].default_value = fuego; s.fuego = fuego; L.new(a2.outputs['Fac'], s.v.inputs[0]); L.new(s.v.outputs[0], b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (*s.ac, 1)
            return m
        if estilo == 'carbon':
            t = np.clip((g - .30 * blur(g, 40).max() * 0 - .26) / .25, 0, 1); yy, xx = np.mgrid[0:1092, 0:1092]; dentro = np.zeros_like(g)
            for x in range(52, 1046): a, b = borde(x); dentro[int(a):int(b) + 1, x] = 1
            r = np.hypot(xx - CX, yy - CY); marco = np.zeros_like(g)
            for x in range(52, 1046):
                a, b = borde(x); mv = 5 * math.sin(x * .021) + 3 * math.sin(x * .05 + 1)
                for c, w in ((a + mv, 11), (a + 44 - mv, 6), (b - mv, 11), (b - 40 + mv, 6)):
                    if a - 14 < c < b + 14: marco[int(max(0, c - w)):int(c + w), x] = 1
            anillo = (np.abs(r - 232 - 4 * np.sin(np.arctan2(yy - CY, xx - CX) * 3)) < 6) * 1.; tr = np.clip(blur(np.maximum(np.maximum(marco, anillo), t * dentro * (r < 226)), 1), 0, 1)
            rg = np.random.default_rng(4); gr = blur(rg.random((1092, 1092)), 1); gr = (gr - gr.min()) / np.ptp(gr); veta = blur(rg.random((1092, 1092)), 5); veta = (veta - veta.min()) / np.ptp(veta); tr = tr * np.clip((gr * .55 + veta * .75 - .30) * 3.2, 0, 1)
            px = np.zeros((1092, 1092, 4), 'f'); ang = (np.arctan2(yy - CY, xx - CX) / (2 * math.pi) + .5); px[..., 0] = np.where(r < 240, .55 * r / 240, .55 + .45 * ang); px[..., 1] = np.clip(1 - r / 150, 0, 1) * (r < 140); px[..., 3] = 1; px[..., 2] = tr
            im = bpy.data.images.new('ojo_carbon', 1092, 1092, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(px[::-1].ravel()); im.pack()
            m = bpy.data.materials.new('ojo_carbon'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (.006, .005, .004, 1); b.inputs['Roughness'].default_value = .95; i = N.new('ShaderNodeTexImage'); i.image = im; i.extension = 'CLIP'; se = N.new('ShaderNodeSeparateColor'); L.new(i.outputs['Color'], se.inputs[0]); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; L.new(se.outputs[0], lt.inputs[0]); s.corte = lt.inputs[1]; al = N.new('ShaderNodeMath'); al.operation = 'MULTIPLY'; L.new(lt.outputs[0], al.inputs[0]); L.new(se.outputs[2], al.inputs[1]); L.new(al.outputs[0], b.inputs['Alpha'])
            s.v = N.new('ShaderNodeMath'); s.v.operation = 'MULTIPLY'; s.fuego = 1.6; L.new(se.outputs[1], s.v.inputs[0]); L.new(s.v.outputs[0], b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (*s.ac, 1)
            c = [(0, 0), (1092, 0), (1092, 1092), (0, 1092)]; malla('ojo_carbon', [P(x, y, .0036) for x, y in c], [(3, 2, 1, 0)], m, [(x / 1092, 1 - y / 1092) for x, y in c])
        if estilo == 'relieve':
            lum = blur(g, 3); X = np.linspace(20, 1076, 330); Y = np.linspace(150, 930, 244); vs = []; cav = []; fue = []; s.h = []
            for y in Y:
                for x in X:
                    a, b = borde(x); d = min(y - a, b - y); fx = max(0, 52 - x, x - 1045); d = -math.hypot(max(0, -d), fx) if fx else d; r = math.hypot(x - CX, y - CY); q = lum[int(y), int(x)]; f = _sm(-52, 14, d)
                    h = f * (.0125 * (1 - .8 * _sm(40, 62, d)) + .0014 * q * _sm(0, 20, d)); iri = 1 - _sm(222, 240, r); h += iri * f * (.0075 + .0045 * math.cos(min(1, r / 240) * math.pi / 2) + .0095 * (q - .3)); esp = 1 - _sm(110, 140, r); h -= esp * .004
                    s.h.append(h); vs.append(P(x, y, h)); cav.append(1 - (.80 * _sm(6, 30, d) * (1 - min(1, 1.9 * q + .18 * (1 - _sm(40, 62, d)))) * (.5 + .5 * _sm(40, 62, d) + .0))); fue.append(esp * _sm(.16, .5, q))
            n = len(X); fs = [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(len(Y) - 1) for i in range(n - 1)]; o = malla('ojo_relieve', vs, fs, pared('yeso_ojo', fuego=1.5), atr=dict(hueco=cav, fuego=fue)); s.rel = o; s.base = -.0024
        if estilo == 'enterrado':
            s.met = O = OjoCanal(ancho=ancho, color=color, brillo=.75, metal=.03, relieve=.034); O.raiz.location = (xp - .0032, yc, zc); O.raiz.rotation_euler.z = -math.pi / 2; s.objs += O.piezas
            for q in O.piezas:   # metal viejo: óxido y polvo de yeso
                m = q.data.materials[0]; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; l = b.inputs['Base Color'].links[0]; src = l.from_socket; L.remove(l); ge = N.new('ShaderNodeNewGeometry'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 26; no.inputs['Detail'].default_value = 9; L.new(ge.outputs['Position'], no.inputs['Vector']); cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .40; e[0].color = (0, 0, 0, 1); e[1].position = .60; e[1].color = (1, 1, 1, 1); L.new(no.outputs['Fac'], cr.inputs[0])
                mu = N.new('ShaderNodeMixRGB'); mu.blend_type = 'MULTIPLY'; mu.inputs['Fac'].default_value = 1; mu.inputs['Color2'].default_value = (.62, .50, .38, 1); L.new(src, mu.inputs['Color1']); ox = N.new('ShaderNodeMixRGB'); fa = N.new('ShaderNodeMath'); fa.operation = 'MULTIPLY'; fa.inputs[1].default_value = .72 if q.name.startswith('ojo_marco') else .35; L.new(cr.outputs[0], fa.inputs[0]); L.new(fa.outputs[0], ox.inputs['Fac']); L.new(mu.outputs[0], ox.inputs['Color1']); m3 = N.new('ShaderNodeMixRGB'); m3.blend_type = 'MULTIPLY'; m3.inputs['Fac'].default_value = .75; m3.inputs['Color1'].default_value = (.13, .055, .022, 1); L.new(src, m3.inputs['Color2']); L.new(m3.outputs[0], ox.inputs['Color2']); L.new(ox.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .62; b.inputs['Metallic'].default_value = .35
            import random; rr = random.Random(9); NA, NR = 220, 16; ru = [sum(math.sin(a * 2 * math.pi / NA * f + p) * w for f, p, w in ((3, 1, .05), (7, 2.2, .045), (13, .4, .03), (29, 3, .022), (53, 5, .014))) + rr.gauss(0, .006) for a in range(NA)]; vs = []; cav = []; fs = []
            for a in range(NA):
                w = a * 2 * math.pi / NA; dx, dz = O.contorno(w); dx /= k; dz /= k; den = .90 + ru[a]
                for j in range(NR + 1):
                    u = j / NR; q = den + (0 if j < 2 else (1.62 - den) * ((j - 1) / (NR - 1)) ** 1.5); h = .0015 if j == 0 else .0148 * (1 - _sm(.0, 1, (j - 1) / (NR - 1))) + rr.gauss(0, .0004) - (.0024 if j > NR - 2 else 0); vs.append(P(CX + dx * q, CY - dz * q, h)); cav.append(.25 if j == 0 else .80 if j == 1 else 1)
            for a in range(NA):
                b = (a + 1) % NA
                for j in range(NR): p, q = a * (NR + 1) + j, b * (NR + 1) + j; fs.append((p, p + 1, q + 1, q))
            malla('ojo_yeso_roto', vs, fs, pared('yeso_roto'), atr=dict(hueco=cav))
    def contorno(s, ang, fuera=1.0): return OjoCanal.contorno(s, ang, fuera)
    def ver(s, si):
        for o in s.objs: o.hide_render = not si
    def poner(s, t, ab, luz=None):
        """ab 0..1: aparece (se dibuja / se abomba / se abre)."""
        f = ab * (.82 + .18 * math.sin(t * 5.1))
        if s.estilo == 'carbon': s.corte.default_value = 1.02 * ab; s.v.inputs[1].default_value = s.fuego * max(0, ab * 2 - 1) * f
        elif s.estilo == 'relieve':
            e = max(.001, ab); s.rel.scale.x = e; s.rel.location.x = s.xp * (1 - e) - .0002; s.osc.default_value = ab; s.v.inputs[1].default_value = s.fuego * (f if luz is None else luz * (.82 + .18 * math.sin(t * 5.1)))
        else: s.met.poner(t, 1, luz=max(.02, ab))
