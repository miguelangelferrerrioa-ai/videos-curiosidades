# Ropa propia para el reparto (motor/reparto.py): sudadera con capucha, cazadora, jersey con camisa, traje con corbata, vaqueros, pantalón de vestir y calzado.
# Cada prenda sale del cuerpo del personaje, se le da holgura y se deja caer con simulación de tela (arrugas de verdad); luego se le ponen pesos para que siga al esqueleto.
import bpy, bmesh, math, os, time, hashlib
import numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree
V = lambda *a: Vector(a)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def lerp(a, b, k): return a + (b - a) * k
def lejos(c): return np.where(np.abs(c) > .020, np.where(c < 0, -1., 1.), c)   # lejos de una costura no hay costura (evita grietas falsas donde cambia de signo)
def rgb(h): h = h.lstrip('#'); return tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (0, 2, 4))

# ================= telas =================
def fibra():   # un pelillo de tela: se reparte a miles por la prenda
    o = bpy.data.objects.get('fibra_tela')
    if o: return o
    vs, fs = [], []
    for j, (z, x, ra) in enumerate(((0, 0, .030), (.45, .05, .026), (.8, .22, .018), (1, .45, .006))): vs += [(x + ra * math.cos(a), ra * math.sin(a), z) for a in (0, 2.094, 4.189)]
    for j in range(3): fs += [(j * 3 + k, j * 3 + (k + 1) % 3, j * 3 + 3 + (k + 1) % 3, j * 3 + 3 + k) for k in range(3)]
    me = bpy.data.meshes.new('fibra_tela'); me.from_pydata(vs, [], fs); return bpy.data.objects.new('fibra_tela', me)
def pelusa(mat, densidad, largo):   # nodos: siembra pelillos según la tela en reposo (así no bailan al moverse) y los planta en la prenda ya colocada
    g = bpy.data.node_groups.new('duena_pelusa', 'GeometryNodeTree'); g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); N, L = g.nodes, g.links; e, s_ = N.new('NodeGroupInput'), N.new('NodeGroupOutput')
    def nom(a): q = N.new('GeometryNodeInputNamedAttribute'); q.data_type = 'FLOAT_VECTOR'; q.inputs['Name'].default_value = a; return q.outputs['Attribute']
    def guarda(geo, a, v): q = N.new('GeometryNodeStoreNamedAttribute'); q.data_type = 'FLOAT_VECTOR'; q.domain = 'POINT'; q.inputs['Name'].default_value = a; L.new(geo, q.inputs['Geometry']); L.new(v, q.inputs['Value']); return q.outputs[0]
    a = guarda(e.outputs[0], 'p_pos', N.new('GeometryNodeInputPosition').outputs[0]); a = guarda(a, 'p_nor', N.new('GeometryNodeInputNormal').outputs[0]); sp = N.new('GeometryNodeSetPosition'); L.new(a, sp.inputs['Geometry']); L.new(nom('rest'), sp.inputs['Position']); d = N.new('GeometryNodeDistributePointsOnFaces'); L.new(sp.outputs[0], d.inputs['Mesh']); d.inputs['Density'].default_value = densidad
    s2 = N.new('GeometryNodeSetPosition'); L.new(d.outputs['Points'], s2.inputs['Geometry']); L.new(nom('p_pos'), s2.inputs['Position']); rv = N.new('FunctionNodeRandomValue'); rv.data_type = 'FLOAT_VECTOR'; rv.inputs[0].default_value = (-1, -1, -1); rv.inputs[1].default_value = (1, 1, 1); ad = N.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; L.new(nom('p_nor'), ad.inputs[0]); L.new(rv.outputs[0], ad.inputs[1])
    al = N.new('FunctionNodeAlignRotationToVector'); al.axis = 'Z'; L.new(ad.outputs[0], al.inputs['Vector']); rf = N.new('FunctionNodeRandomValue'); rf.data_type = 'FLOAT'; fi = [i for i in rf.inputs if i.type == 'VALUE' and i.name in ('Min', 'Max')]; fi[0].default_value = largo * .35; fi[1].default_value = largo * 1.25; oi = N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value = fibra()
    sm_ = N.new('GeometryNodeSetMaterial'); L.new(oi.outputs['Geometry'], sm_.inputs['Geometry']); sm_.inputs['Material'].default_value = mat; ip = N.new('GeometryNodeInstanceOnPoints'); L.new(s2.outputs[0], ip.inputs['Points']); L.new(sm_.outputs[0], ip.inputs['Instance']); L.new(al.outputs[0], ip.inputs['Rotation']); L.new(next(o for o in rf.outputs if o.type == 'VALUE' and o.enabled), ip.inputs['Scale']); j = N.new('GeometryNodeJoinGeometry'); L.new(ip.outputs[0], j.inputs[0]); L.new(e.outputs[0], j.inputs[0]); L.new(j.outputs[0], s_.inputs[0]); return g
PELUSA = dict(felpa=(120000, .0017), punto=(80000, .0030), lana=(45000, .0011))
def tela(nombre, color, tipo='felpa', canale=False, color2=None, hilo=None):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; c = np.array(rgb(color)); c2 = np.array(rgb(color2)) if color2 else c * .55
    def n(t, **k):
        q = N.new(t)
        for a, v in k.items():
            if a in q.inputs: q.inputs[a].default_value = v
            else: setattr(q, a, v)
        return q
    def mt(op, a, b_=0., c_=None):
        q = n('ShaderNodeMath', operation=op)
        for i, x in enumerate((a, b_, c_)):
            if x is None: continue
            if hasattr(x, 'links'): L.new(x, q.inputs[i])
            else: q.inputs[i].default_value = x
        return q.outputs[0]
    at = lambda a: n('ShaderNodeAttribute', attribute_name=a); re = at('rest').outputs['Vector']
    def rui(esc, det=3, dist=0., est=None):
        q = n('ShaderNodeTexNoise', Scale=esc, Detail=det, Distortion=dist); v = re
        if est: mp = n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = est; L.new(re, mp.inputs[0]); v = mp.outputs[0]
        L.new(v, q.inputs['Vector']); return q.outputs[0]
    sep = n('ShaderNodeSeparateXYZ'); L.new(re, sep.inputs[0]); X, Y, Z = sep.outputs; onda = lambda v, paso: mt('SINE', mt('MULTIPLY', v, 2 * math.pi / paso)); hor, ver = mt('ADD', X, mt('MULTIPLY', Y, .8)), Z
    if CORTE and tipo != 'trenza':   # la trama rodea de verdad el tronco, cada manga y cada pierna (si no, el dibujo se estira y hace aguas)
        aX = mt('ABSOLUTE', X); ab = lambda v, c_: mt('ABSOLUTE', mt('SUBTRACT', v, c_)); mez_ = lambda k, a, b_: mt('ADD', mt('MULTIPLY', a, mt('SUBTRACT', 1., k)), mt('MULTIPLY', b_, k)); pun_ = lambda e: mt('ADD', mt('MULTIPLY', aX, float(e[0])), mt('ADD', mt('MULTIPLY', Y, float(e[1])), mt('MULTIPLY', Z, float(e[2]))))
        yc, xl, zl, e1, e2, c2_, ya = CORTE['c']; hor = mt('SUBTRACT', aX, ab(Y, yc))
        if tipo in ('vaquero', 'lana', 'algodon'): hor = mez_(mt('LESS_THAN', Z, zl), hor, mt('SUBTRACT', ab(aX, xl), ab(Y, yc)))
        if tipo != 'vaquero': k_ = mt('GREATER_THAN', at('manga').outputs['Fac'], .5); hor = mez_(k_, hor, mt('SUBTRACT', ab(Y, ya), ab(pun_(e2), c2_))); ver = mez_(k_, Z, pun_(e1))
    grande = rui(7, 4); medio = lambda esc, fuerza: mt('MULTIPLY', mt('MULTIPLY', mt('POWER', mt('SUBTRACT', 1., mt('ABSOLUTE', mt('SUBTRACT', mt('MULTIPLY', rui(esc, 2, .9, (1.5, 1.5, .8)), 2.), 1.))), 7.), mt('MAXIMUM', mt('SUBTRACT', mt('MULTIPLY', rui(3.4, 2), 3.), 1.15), 0.)), fuerza)   # arruguitas de uso, solo a ratos
    if tipo == 'felpa': grano = rui(1500, 3, est=(1, 1, .45)); mota = rui(900, 4); pun = mt('MULTIPLY', mt('ABSOLUTE', onda(hor, .0030)), mt('ADD', .6, mt('MULTIPLY', onda(mt('ADD', ver, mt('MULTIPLY', mt('ABSOLUTE', onda(hor, .0030)), .0009)), .0013), .4))); alto = mt('ADD', mt('ADD', mt('MULTIPLY', grano, .00030), mt('MULTIPLY', pun, .00016)), medio(13, .0011)); mez = mt('ADD', mt('MULTIPLY', mt('SUBTRACT', mota, .5), 1.7), mt('MULTIPLY', grande, .55)); rug, brillo = .95, .30
    elif tipo == 'punto': w1 = mt('ABSOLUTE', onda(hor, .0072)); w2 = mt('ABSOLUTE', onda(mt('ADD', ver, mt('MULTIPLY', w1, .0014)), .0056)); alto = mt('MULTIPLY', mt('ADD', mt('MULTIPLY', w1, w2), mt('MULTIPLY', rui(1400, 3), .4)), .0013); alto = mt('ADD', alto, medio(10, .0008)); mez = mt('MULTIPLY', mt('SUBTRACT', 1., mt('MULTIPLY', w1, w2)), .75); rug, brillo = .95, .35
    elif tipo == 'vaquero': tw = onda(mt('ADD', hor, mt('MULTIPLY', Z, 1.6)), .0017); hil_ = rui(1700, 2, est=(1, 1, .10)); alto = mt('ADD', mt('ADD', mt('MULTIPLY', tw, .00011), mt('MULTIPLY', hil_, .00030)), medio(17, .0013)); gast = at('gasto').outputs['Fac']; mez = mt('SUBTRACT', mt('ADD', .62, mt('MULTIPLY', mt('SUBTRACT', hil_, .5), 1.5)), mt('ADD', mt('MULTIPLY', gast, .75), mt('MULTIPLY', mt('SUBTRACT', grande, .5), .5))); rug, brillo = .88, .12
    elif tipo == 'lana': tw = onda(mt('ADD', hor, ver), .0014); alto = mt('ADD', mt('ADD', mt('MULTIPLY', tw, .00008), mt('MULTIPLY', rui(1600, 3), .00020)), medio(8, .0006)); mez = mt('ADD', mt('MULTIPLY', mt('ADD', mt('MULTIPLY', rui(1100, 3), .8), mt('MULTIPLY', tw, .12)), .85), mt('MULTIPLY', grande, .15)); rug, brillo = .82, .30
    elif tipo == 'nailon': rej = mt('MAXIMUM', mt('POWER', mt('ABSOLUTE', onda(hor, .0100)), 40.), mt('POWER', mt('ABSOLUTE', onda(ver, .0100)), 40.)); alto = mt('ADD', mt('ADD', medio(26, .0006), medio(10, .0009)), mt('ADD', mt('MULTIPLY', rej, .00004), mt('MULTIPLY', rui(1300, 2), .00006))); mez = mt('ADD', mt('MULTIPLY', grande, .5), mt('MULTIPLY', rej, .07)); rug, brillo = .54, .14
    elif tipo == 'seda': tw = onda(mt('ADD', X, Z), .0016); alto = mt('MULTIPLY', tw, .00005); mez = mt('ADD', .35, mt('MULTIPLY', tw, .30)); rug, brillo = .36, 0
    elif tipo == 'trenza': tw = mt('MULTIPLY', onda(mt('ADD', Z, mt('ADD', X, Y)), .0042), onda(mt('SUBTRACT', Z, mt('ADD', X, Y)), .0042)); alto = mt('MULTIPLY', tw, .00055); mez = mt('ADD', .30, mt('MULTIPLY', tw, .45)); rug, brillo = .9, .2
    elif tipo == 'cuero': alto = mt('MULTIPLY', rui(420, 5), .0005); mez = rui(30, 5); rug, brillo = .38, 0
    elif tipo == 'goma': alto = mt('MULTIPLY', rui(300, 3), .00012); mez = mt('MULTIPLY', rui(40, 5), .55); rug, brillo = .6, 0
    else: alto = mt('ADD', mt('MULTIPLY', mt('MULTIPLY', onda(hor, .0010), onda(ver, .0010)), .00003), mt('MULTIPLY', rui(1500, 2), .00010)); alto = mt('ADD', alto, medio(15, .0009)); mez = mt('MULTIPLY', grande, .35); rug, brillo = .85, .12   # algodón liso
    if canale: k = onda(at('canal').outputs['Fac'], .0046); alto = mt('ADD', alto, mt('MULTIPLY', k, .0007)); mez = mt('ADD', mez, mt('MULTIPLY', mt('SUBTRACT', 0., k), .22))
    co = at('costura').outputs['Fac']; g = mt('EXPONENT', mt('MULTIPLY', mt('POWER', mt('DIVIDE', co, .0013), 2.), -1.)); lomo = mt('EXPONENT', mt('MULTIPLY', mt('POWER', mt('DIVIDE', co, .0055), 2.), -1.)); alto = mt('ADD', alto, mt('ADD', mt('MULTIPLY', g, -.0014), mt('MULTIPLY', lomo, .0010))); mez = mt('ADD', mez, mt('MULTIPLY', g, .8))
    r = n('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*np.clip(c * 1.12, 0, 1), 1); r.color_ramp.elements[1].color = (*c2, 1); L.new(mez, r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
    if tipo in ('felpa', 'vaquero', 'lana', 'nailon', 'algodon', 'cuero') and not canale:   # pespunte: hilo de verdad, puntada a puntada, a los lados de cada costura
        ac = mt('ABSOLUTE', co); li = lambda d_: mt('EXPONENT', mt('MULTIPLY', mt('POWER', mt('DIVIDE', mt('SUBTRACT', ac, d_), .00052), 2.), -1.)); lin = mt('ADD', li(.0042), li(.0092)) if tipo in ('vaquero', 'felpa', 'nailon') else li(.0046); pa = mt('MINIMUM', mt('MAXIMUM', mt('ADD', mt('MULTIPLY', onda(mt('ADD', mt('ADD', X, mt('MULTIPLY', Y, .9)), mt('MULTIPLY', Z, 1.1)), .0040), 3.), 1.6), 0.), 1.); pes = mt('MINIMUM', mt('MULTIPLY', lin, pa), 1.); alto = mt('ADD', alto, mt('ADD', mt('MULTIPLY', pes, .00055), mt('MULTIPLY', lin, -.00025))); mh = n('ShaderNodeMixRGB'); L.new(mt('MULTIPLY', pes, .9), mh.inputs[0]); L.new(r.outputs[0], mh.inputs[1]); mh.inputs[2].default_value = (*(rgb(hilo) if hilo else np.clip(c * 1.45 + .012, 0, 1)), 1); L.new(mh.outputs[0], b.inputs['Base Color'])
    if tipo == 'vaquero': r.color_ramp.elements[0].color = (*np.clip(c * 2.6 + .03, 0, 1), 1); e = r.color_ramp.elements.new(.45); e.color = (*c, 1)
    bu = n('ShaderNodeBump'); bu.inputs['Strength'].default_value = 1; bu.inputs['Distance'].default_value = 1.0; L.new(alto, bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = rug; b.inputs['Sheen Weight'].default_value = brillo; b.inputs['Sheen Roughness'].default_value = .45; b.inputs['Specular IOR Level'].default_value = .5 if tipo in ('nailon', 'cuero', 'goma', 'seda') else .22
    if tipo in PELUSA:
        mf = bpy.data.materials.new(nombre + '_pelillo'); mf.use_nodes = True; q = mf.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = (*np.clip(c * 1.25 + .004, 0, 1), 1); q.inputs['Roughness'].default_value = .9; q.inputs['Specular IOR Level'].default_value = .15; m['pelusa'] = 1; PEL[m.name] = pelusa(mf, *PELUSA[tipo])
    return m
PEL, CORTE = {}, {}
def liso(nombre, color, rug=.4, metal=0.):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb(color), 1); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal; return m

# ================= sastre =================
class Sastre:
    def __init__(s, per):
        s.p = per; s.rig = per.rig; s.base = per.base; s.K = per.K; s.co = per.co.astype(np.float64); bo = s.rig.data.bones; s.bo = bo; s.capas = []; s.prendas = []; bpy.context.view_layer.update()
        s.hs = [b.name for b in bo]; ih = {h: i for i, h in enumerate(s.hs)}; gi = {g.index: ih[g.name] for g in s.base.vertex_groups if g.name in ih}; s.W = np.zeros((len(s.co), len(s.hs)), np.float32)
        for v in s.base.data.vertices:
            for q in v.groups:
                if q.group in gi: s.W[v.index, gi[q.group]] = q.weight
        s.W /= s.W.sum(1, keepdims=True) + 1e-9; s.M = np.array([np.array(s.rig.pose.bones[h].matrix @ bo[h].matrix_local.inverted()) for h in s.hs]); s.po = s.piel(s.co, s.W)
        s.caras = [tuple(p.vertices) for p in s.base.data.polygons if all(per.enc[i] for i in p.vertices)]; s.cuerpo = BVHTree.FromPolygons([Vector(c) for c in s.po], s.caras)
        h = lambda n: np.array(bo[n].head_local); s.mu = h('wrist.L'); s.co_ = h('lowerarm01.L'); s.eje = (s.mu - s.co_) / np.linalg.norm(s.mu - s.co_); s.hom = np.array(bo['shoulder01.L'].tail_local); s.cla = h('clavicle.L')[2]; s.n1 = h('neck01'); s.cad = h('upperleg01.L'); s.rod = h('lowerleg01.L'); s.tob = h('foot.L'); s.H = per.L['ojo'][2] / 1.5; s.menton = per.L['ment_z']
        s.cintura = lerp(s.cad[2], s.cla, .28); e1 = (s.mu - s.hom) / np.linalg.norm(s.mu - s.hom); e2 = np.cross(e1, [0, 1, 0]); e2 /= np.linalg.norm(e2); CORTE['c'] = (float(s.hom[1]), float(s.cad[0]), float(s.cad[2] - .09 * s.H), e1, e2, float(s.co_ @ e2), float(s.co_[1])); print('SASTRE', per.nombre, 'cadera', s.cad.round(3), 'cintura', round(s.cintura, 3), 'clav', round(s.cla, 3), 'tobillo', s.tob.round(3), 'hombro', s.hom.round(3), flush=True)
    def piel(s, co, W, inv=False):
        M = np.einsum('vb,bij->vij', W, s.M); M = np.linalg.inv(M) if inv else M; return np.einsum('vij,vj->vi', M[:, :3, :3], co) + M[:, :3, 3]
    def puno(s, c): return (np.abs(c[:, 0]) - s.mu[0]) * s.eje[0] + (c[:, 1] - s.mu[1]) * s.eje[1] + (c[:, 2] - s.mu[2]) * s.eje[2]   # metros más allá de la muñeca
    def cuello(s, y, sube=0): return lerp(s.cla + .014 * s.K + sube, s.n1[2] + .004 * s.K + sube, sm(s.n1[1] - .055 * s.K, s.n1[1] + .045 * s.K, y))
    def escote(s, c, sube=0): return s.cuello(c[:, 1], sube) + .028 * s.K * sm(0, .056, np.abs(c[:, 0]) / s.K) + 1.15 * np.maximum(0, np.abs(c[:, 0]) - .060 * s.K) + 9 * (np.abs(c[:, 0]) > .13 * s.K)   # hasta dónde sube la tela: escote que sigue la caída del hombro
    def brazo(s, c):   # ¿es brazo? (en reposo, cerca de la línea hombro-codo-muñeca)
        q = np.stack([np.abs(c[:, 0]), c[:, 1], c[:, 2]], 1); d = np.full(len(q), 9.)
        for a, b in ((s.hom, s.co_), (s.co_, s.mu + s.eje * .2)): v = b - a; t = np.clip((q - a) @ v / (v @ v), 0, 1); d = np.minimum(d, np.linalg.norm(q - a - t[:, None] * v, axis=1))
        return (d < .092 * s.H) & (q[:, 0] > s.hom[0] * 1.06)
    def lee(s, me, usados):   # posición, reposo y pesos de una malla
        n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); R = np.empty(n * 3, np.float32); me.attributes['rest'].data.foreach_get('vector', R); W = np.zeros((n, len(s.hs)), np.float32)
        for v in me.vertices:
            for q in v.groups: W[v.index, usados[q.group]] = q.weight
        return P.reshape(-1, 3).astype(float), R.reshape(-1, 3).astype(float), W / (W.sum(1, keepdims=True) + 1e-9)
    # ---------- prenda pegada al cuerpo -> con holgura -> tela que cae ----------
    def prenda(s, nombre, region, holgura, sujeta, mats, zona=None, costura=None, gasto=None, alisa=8, niveles=2, sobra=.06, cuadros=20, rigidez=(18, .6), grosor=.0026, masa=.25, abre=None, cortes=(), ciñe=None, entero=True):
        t0 = time.time(); r_ok = region(s.co); f = [c for c in s.caras if all(r_ok[i] for i in c)]; us = sorted({i for c in f for i in c}); mp = {v: k for k, v in enumerate(us)}; us = np.array(us); me = bpy.data.meshes.new('t'); me.from_pydata([tuple(c) for c in s.co[us]], [], [[mp[i] for i in c] for c in f]); me.update(); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o)
        a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', s.co[us].astype(np.float32).ravel()); usados = np.nonzero(s.W[us].sum(0) > 1e-4)[0]
        for b in usados: g = o.vertex_groups.new(name=s.hs[b]); w = s.W[us, b]; [g.add([int(k)], float(w[k]), 'REPLACE') for k in np.nonzero(w > 1e-4)[0]]
        bm = bmesh.new(); bm.from_mesh(me)
        for quien, punto, normal in cortes:   # dobladillos rectos: se corta la malla por un plano, no por donde caigan las caras
            ca_ = [x for x in bm.faces if quien(np.array(x.calc_center_median())[None])[0]]; bmesh.ops.bisect_plane(bm, geom=list({v for x in ca_ for v in x.verts}) + list({e for x in ca_ for e in x.edges}) + ca_, dist=.0004, plane_co=punto, plane_no=normal, clear_outer=True)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        if cortes and entero:   # fuera los retales sueltos (dedos, etc.): se queda el trozo más grande
            vistos, trozos = set(), []
            for v in bm.verts:
                if v in vistos: continue
                pila, tz = [v], []; vistos.add(v)
                while pila: w = pila.pop(); tz.append(w); [(vistos.add(x), pila.append(x)) for e in w.link_edges for x in (e.other_vert(w),) if x not in vistos]
                trozos.append(tz)
            bmesh.ops.delete(bm, geom=[v for tz in sorted(trozos, key=len)[:-1] for v in tz], context='VERTS')
        bm.to_mesh(me); bm.free(); P0, R0, W0 = s.lee(me, usados); me.vertices.foreach_set('co', s.piel(P0, W0).astype(np.float32).ravel()); a = me.attributes['rest']; a.data.foreach_set('vector', P0.astype(np.float32).ravel()); me.update()
        bm = bmesh.new(); bm.from_mesh(me)
        for _ in range(alisa): bmesh.ops.smooth_vert(bm, verts=[v for v in bm.verts if not v.is_boundary], factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        bm.to_mesh(me); bm.free()
        su = o.modifiers.new('s', 'SUBSURF'); su.levels = niveles; bpy.context.view_layer.update(); ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m2 = bpy.data.meshes.new_from_object(ev); P, R, W = s.lee(m2, usados); n = len(P); NN = np.empty(n * 3, np.float32); m2.vertices.foreach_get('normal', NN); NN = NN.reshape(-1, 3); q = P + NN * holgura(R, P)[:, None]
        if ciñe is not None:   # el tronco cae como tela, no como piel: contorno tenso en horizontal, cuelga en vertical y sin marcar el cuerpo
            k = ciñe(R); ii = np.nonzero(k > 0)[0]; cy = (q[ii, 1].min() + q[ii, 1].max()) / 2; an = np.arctan2(q[ii, 0], -(q[ii, 1] - cy)); ra = np.hypot(q[ii, 0], q[ii, 1] - cy); nb, nz = 72, 40; z0, z1 = q[ii, 2].min(), q[ii, 2].max() + 1e-4; fa = (an + np.pi) / (2 * np.pi) * nb; fz = (q[ii, 2] - z0) / (z1 - z0) * (nz - 1); G = np.zeros((nz, nb)); ok_ = k[ii] > .75; np.maximum.at(G, (np.round(fz).astype(int)[ok_], np.round(fa).astype(int)[ok_] % nb), ra[ok_])
            for _ in range(8): v = np.maximum.reduce([np.roll(G, 1, 1), np.roll(G, -1, 1), np.vstack([G[1:], G[-1:]]), np.vstack([G[:1], G[:-1]])]); G = np.where(G > 0, G, v)
            ce = np.arange(nb) / nb * 2 * np.pi; C = np.cos(ce[:, None] - ce[None]); G = np.max(np.where(C > .45, G[:, None, :] * C[None], 0), 2); paso = (z1 - z0) / (nz - 1)
            for j in range(nz - 2, -1, -1): G[j] = np.maximum(G[j], G[j + 1] - .30 * paso)
            for _ in range(5): G = (np.roll(G, 1, 1) + 2 * G + np.roll(G, -1, 1)) / 4; G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4
            j0 = np.clip(fz.astype(int), 0, nz - 2); a0 = fa.astype(int) % nb; tz, ta = fz - j0, fa - fa.astype(int); a1 = (a0 + 1) % nb; nu = (G[j0, a0] * (1 - ta) + G[j0, a1] * ta) * (1 - tz) + (G[j0 + 1, a0] * (1 - ta) + G[j0 + 1, a1] * ta) * tz; f_ = 1 + (nu / (ra + 1e-9) - 1) * k[ii]; q[ii, 0] *= f_; q[ii, 1] = cy + (q[ii, 1] - cy) * f_
        for i in range(n):   # nada por dentro de la piel
            h = s.cuerpo.find_nearest(q[i], .05)
            if h[0] is not None: d = (Vector(q[i]) - h[0]).dot(h[1]); q[i] += np.array(h[1]) * max(0, .003 - d)
        bpy.data.objects.remove(o); clave = hashlib.md5((repr((n, sobra, cuadros, rigidez, masa)) + str(np.round(q[::37], 4).sum())).encode()).hexdigest()[:10]; ru = os.path.join(__import__('duena').CACHE, f'{nombre}_{clave}.npy')
        q_ant = q.copy()
        if cuadros and os.path.exists(ru): q = np.load(ru)
        elif cuadros: q = s.cae(m2, q, sujeta(R, P), sobra, cuadros, rigidez, masa); np.save(ru, q)
        if ciñe is not None and zona is None:   # bajo de la chaqueta: plancha, cae recto y no se dobla
            no_br = ~s.brazo(R); zm = R[no_br, 2].min(); dz_ = (R[:, 2] - zm) / s.H; cy_ = (q[no_br, 1].min() + q[no_br, 1].max()) / 2; an_ = np.arctan2(q_ant[:, 0], -(q_ant[:, 1] - cy_)); bi = ((an_ + np.pi) / (2 * np.pi) * 60).astype(int) % 60; fr = no_br & (dz_ > .055) & (dz_ < .095); ra_ = np.hypot(q[:, 0], q[:, 1] - cy_); porang = lambda val: np.array([np.median(val[fr & (bi == b_)]) if (fr & (bi == b_)).any() else np.nan for b_ in range(60)]); llena = lambda m: np.interp(np.arange(60), np.nonzero(~np.isnan(m))[0], m[~np.isnan(m)], period=60); me2, ca2 = llena(porang(ra_)), llena(porang(q_ant[:, 2] - q[:, 2]))
            for _ in range(4): me2 = (np.roll(me2, 1) + 2 * me2 + np.roll(me2, -1)) / 4; ca2 = (np.roll(ca2, 1) + 2 * ca2 + np.roll(ca2, -1)) / 4
            fb = ((an_ + np.pi) / (2 * np.pi) * 60 - .5) % 60; ro = np.interp(fb, np.arange(61), np.append(me2, me2[0])); rec = np.stack([np.sin(an_) * ro, cy_ - np.cos(an_) * ro, q_ant[:, 2] - np.interp(fb, np.arange(61), np.append(ca2, ca2[0]))], 1); ba = sm(.095, .055, dz_) * no_br; q = q + (rec - q) * ba[:, None]
        if ciñe is not None:   # la malla del cuerpo es muy densa en el pecho y ahí la tela se frunce: se plancha esa zona
            ed = np.array([e.vertices for e in m2.edges]); le = np.linalg.norm(R[ed[:, 0]] - R[ed[:, 1]], axis=1); gr = np.bincount(ed.ravel(), minlength=n); Lm = (np.bincount(ed[:, 0], le, n) + np.bincount(ed[:, 1], le, n)) / gr; pe = np.zeros(n)
            for sg in (1, -1):
                c = np.nonzero((R[:, 0] * sg > .025 * s.H) & (R[:, 0] * sg < .10 * s.H) & (R[:, 2] < s.hom[2] - .04 * s.H) & (R[:, 2] > s.hom[2] - .22 * s.H) & (R[:, 1] < s.n1[1]))[0]
                if len(c): d = np.linalg.norm(R - R[c[np.argmin(Lm[c])]], axis=1); pe = np.maximum(pe, sm(.060 * s.K, .022 * s.K, d))
            for _ in range(70): me_ = np.stack([np.bincount(ed[:, 0], q[ed[:, 1], i], n) + np.bincount(ed[:, 1], q[ed[:, 0], i], n) for i in range(3)], 1) / gr[:, None]; q = q + (me_ - q) * (.6 * pe)[:, None]
        m2.vertices.foreach_set('co', q.astype(np.float32).ravel()); m2.update()
        bv0 = BVHTree.FromPolygons([Vector(c) for c in q], [tuple(p.vertices) for p in m2.polygons])
        if abre is not None:
            bm = bmesh.new(); bm.from_mesh(m2); bm.verts.ensure_lookup_table(); k = abre(R, q); bmesh.ops.delete(bm, geom=[v for v in bm.verts if k[v.index]], context='VERTS'); queda = ~k; bm.to_mesh(m2); bm.free(); R, W, q, P = R[queda], W[queda], q[queda], P[queda]
            if len(m2.vertices) != len(q): raise RuntimeError('abre')
        for ma in mats: m2.materials.append(ma)
        ca = np.zeros(len(q)); br = np.abs(R[:, 0]) > s.hom[0]; e1 = np.cross(s.eje, [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(s.eje, e1); d = np.stack([np.abs(R[:, 0]), R[:, 1], R[:, 2]], 1) - s.mu; ca = np.where(br, np.arctan2(d @ e2, d @ e1) * .034 * s.K, np.arctan2(R[:, 0], -(R[:, 1] + .02)) * .150 * s.H)
        if zona is not None: z = zona(R, P); [setattr(p, 'material_index', int(round(np.mean([z[i] for i in p.vertices])))) for p in m2.polygons]
        return dict(bv0=bv0) | s.remata(nombre, m2, q, W, dict(rest=R, canal=ca, costura=lejos(costura(R)) if costura else np.full(len(q), 1.), gasto=gasto(R) if gasto else np.zeros(len(q))), grosor, t0)
    def cae(s, m2, q, pin, sobra, cuadros, rig, masa):
        sc = bpy.context.scene; me = m2.copy(); me.vertices.foreach_set('co', q.astype(np.float32).ravel()); o = bpy.data.objects.new('sim', me); sc.collection.objects.link(o); o.vertex_groups.clear(); g = o.vertex_groups.new(name='pin'); [g.add([int(i)], float(pin[i]), 'REPLACE') for i in np.nonzero(pin > .001)[0]]
        cm = bpy.data.meshes.new('cu'); cm.from_pydata([tuple(c) for c in s.po], [], s.caras); cu = bpy.data.objects.new('cu', cm); sc.collection.objects.link(cu); c = cu.modifiers.new('c', 'COLLISION'); cu.collision.thickness_outer = .003; cu.collision.cloth_friction = 12
        k = o.modifiers.new('tela', 'CLOTH'); t = k.settings; t.quality = 5; t.mass = masa; t.tension_stiffness = t.compression_stiffness = rig[0]; t.shear_stiffness = rig[0] * .5; t.bending_stiffness = rig[1]; t.air_damping = 2.; t.vertex_group_mass = 'pin'; t.pin_stiffness = 1.; t.shrink_min = -sobra; k.collision_settings.distance_min = .003; k.collision_settings.collision_quality = 2; k.collision_settings.use_self_collision = False; k.point_cache.frame_start = 1; k.point_cache.frame_end = cuadros + 2
        for f in range(1, cuadros + 1): sc.frame_set(f)
        ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); r = np.empty(len(me.vertices) * 3, np.float32); ev.data.vertices.foreach_get('co', r); sc.frame_set(1); r = r.reshape(-1, 3).astype(float); print('  tela', len(r), 'movida', round(float(np.linalg.norm(r - q, axis=1).mean()), 4), round(float(np.linalg.norm(r - q, axis=1).max()), 3), flush=True); bpy.data.objects.remove(o); bpy.data.objects.remove(cu); return r
    def remata(s, nombre, me, q, W, atr, grosor, t0=None, sub=1, borde=True):   # de la postura a la malla en reposo, con pesos
        r = s.piel(q, W, inv=True); me.vertices.foreach_set('co', r.astype(np.float32).ravel()); me.update()
        for a in list(me.attributes):
            if a.name in ('rest',): me.attributes.remove(a)
        atr = dict(atr, manga=s.brazo(np.asarray(atr['rest'], float).reshape(-1, 3))) if 'manga' not in atr else atr
        for a, v in atr.items():
            d = me.attributes.new(a, 'FLOAT_VECTOR' if a == 'rest' else 'FLOAT', 'POINT'); d.data.foreach_set('vector' if a == 'rest' else 'value', np.asarray(v, np.float32).ravel())
        o = bpy.data.objects.new(f'duena_{nombre}', me); bpy.context.scene.collection.objects.link(o); o.vertex_groups.clear()
        for b in np.nonzero(W.sum(0) > 1e-3)[0]: g = o.vertex_groups.new(name=s.hs[b]); w = W[:, b]; [g.add([int(k)], float(w[k]), 'REPLACE') for k in np.nonzero(w > 1e-3)[0]]
        for p in me.polygons: p.use_smooth = True
        o.parent = s.rig; a = o.modifiers.new('arm', 'ARMATURE'); a.object = s.rig
        if grosor: so = o.modifiers.new('g', 'SOLIDIFY'); so.thickness = grosor; so.offset = -1; so.use_rim = True
        if sub: su = o.modifiers.new('s', 'SUBSURF'); su.levels = 0; su.render_levels = sub
        if me.materials and me.materials[0] and me.materials[0].name in PEL: ge = o.modifiers.new('pelusa', 'NODES'); ge.node_group = PEL[me.materials[0].name]; ge.show_viewport = False
        bv = BVHTree.FromPolygons([Vector(c) for c in q], [tuple(p.vertices) for p in me.polygons]); o['persona'] = s.p.nombre; s.prendas.append(o); print('  prenda', nombre, len(q), '' if t0 is None else round(time.time() - t0, 1), flush=True); return dict(o=o, q=q, W=W, bv=bv, me=me)
    def pesos(s, pts, de):   # pesos de la prenda (o el cuerpo) más cercana
        from mathutils.kdtree import KDTree
        if 'kd' not in de: kd = KDTree(len(de['q'])); [kd.insert(c, i) for i, c in enumerate(de['q'])]; kd.balance(); de['kd'] = kd
        return de['W'][[de['kd'].find(p)[1] for p in pts]]
    def malla(s, nombre, G, m, de, grosor=.002, cerrada=False, canal=None, costura=None, sub=1, rest=None):   # rejilla (a, b, 3) ya colocada
        a, b = G.shape[:2]; q = G.reshape(-1, 3).astype(float); F = [(i * b + j, ((i + 1) % a) * b + j, ((i + 1) % a) * b + j + 1, i * b + j + 1) for i in range(a if cerrada else a - 1) for j in range(b - 1)]; me = bpy.data.meshes.new(nombre); me.from_pydata([tuple(c) for c in q], [], F); me.materials.append(m)
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); f0 = max(bm.faces, key=lambda f: -f.calc_center_median().y if not cerrada else f.calc_center_median().z); fl = (f0.normal.y > 0) if not cerrada else (f0.normal.z < 0); (bmesh.ops.reverse_faces(bm, faces=bm.faces) if fl else None); bm.to_mesh(me); bm.free()
        W = s.pesos(q, de); return s.remata(nombre, me, q, W, dict(manga=np.zeros(len(q)), rest=q if rest is None else rest, canal=np.zeros(len(q)) if canal is None else canal.reshape(-1), costura=np.full(len(q), 1.) if costura is None else costura.reshape(-1), gasto=np.zeros(len(q))), grosor, sub=sub)
    # ---------- piezas que se apoyan sobre una prenda, dibujadas de frente (x, z) ----------
    def sobre(s, xz, de, alza, recto=2):
        G = np.zeros((*xz.shape[:2], 3)); prev = None
        for i in range(xz.shape[0]):
            for j in range(xz.shape[1]):
                x, z = xz[i, j]; h = de['bv'].ray_cast(V(x, -1, z), V(0, 1, 0), 1.05)
                if h[0] is None: h = de['bv'].find_nearest(V(x, prev[1] if prev is not None else -.1, z)); no = V(0, -1, 0)
                else: no = h[1] if h[1].y < 0 else -h[1]
                G[i, j] = np.array(h[0] + no.lerp(V(0, -1, 0), .5).normalized() * float(alza[i, j] if np.ndim(alza) else alza)); prev = G[i, j]
        for _ in range(recto if recto > 2 else 0): G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4
        for _ in range(2): G[1:-1, 1:-1] = (G[:-2, 1:-1] + G[2:, 1:-1] + G[1:-1, :-2] + G[1:-1, 2:] + 4 * G[1:-1, 1:-1]) / 8
        return G
    def anillo(s, z_de, na=160, de=None):   # contorno del cuello a la altura z_de(y)
        bv = de['bv'] if de else s.cuerpo; cy = s.n1[1] - .008 * s.K; A = np.linspace(0, 2 * np.pi, na, endpoint=False); R = np.zeros(na); Z = np.zeros(na)
        for i, a in enumerate(A):
            r = .06 * s.K
            for _ in range(4): y = cy - math.cos(a) * r; z = z_de(y) + .028 * s.K * sm(0, .056, abs(math.sin(a)) * r / s.K); d = V(math.sin(a), -math.cos(a), 0); h = bv.ray_cast(V(0, cy, z) + d * .16, -d, .16); r = min(.16 - h[3], .076 * s.K) if h[0] else r
            R[i], Z[i] = r, z
        for _ in range(8): R = (np.roll(R, 1) + 2 * R + np.roll(R, -1)) / 4; Z = (np.roll(Z, 1) + 2 * Z + np.roll(Z, -1)) / 4
        return A, R, Z, cy
    def torno(s, nombre, m, de, z_de, perfil, na=160, nr=14, cerrada=True, grosor=.002, angs=None, canal=True, arruga=.0, posa=None):   # pieza alrededor del cuello: perfil(a, u) -> (dr, dz)
        A, R, Z, cy = s.anillo(z_de, na); k = np.arange(na) if angs is None else np.nonzero(angs(A))[0]
        if angs is not None: k = np.array(sorted(k, key=lambda i: A[i]))
        G = np.zeros((len(k), nr, 3)); C = np.zeros((len(k), nr))
        for f, i in enumerate(k):
            a = A[i]
            for j in range(nr):
                t_ = perfil(a, j / (nr - 1)); dr, dz = t_[:2]; a = A[i] + (t_[2] if len(t_) > 2 else 0); w = arruga * noise.noise(V(math.sin(a) * 3.2, math.cos(a) * 3.2, j / (nr - 1) * 2.0 + 5)); r = R[i] + dr + w; G[f, j] = (math.sin(a) * r, cy - math.cos(a) * r, Z[i] + dz + w * .7); C[f, j] = a * .062 * s.K
        if posa:   # que se apoye en la prenda en vez de quedar en el aire
            for f, i in enumerate(k):
                for j in range(nr):
                    lim = posa(A[i], j / (nr - 1)); h = de['bv'].find_nearest(Vector(G[f, j]), .15)
                    if h[0] is not None: v = Vector(G[f, j]) - h[0]; no = h[1]; d = v.dot(no); su = lerp(.009, -.001, float(sm(.72, 1, j / (nr - 1)))); G[f, j] += np.array(no) * (max(su - d, 0) * float(sm(.30, .55, j / (nr - 1))) if d < su else min(lim - d, 0) * .9)
            for q_, pas in ((-1, 26), (-2, 18), (-3, 12), (-4, 7), (-5, 4)):   # el borde de abajo es una costura limpia, sin dientes
                for _ in range(pas): G[:, q_] = (np.roll(G[:, q_], 1, 0) + 2 * G[:, q_] + np.roll(G[:, q_], -1, 0)) / 4
            for _ in range(3): G[:, 1:-1] = (np.roll(G, 1, 0)[:, 1:-1] + np.roll(G, -1, 0)[:, 1:-1] + G[:, :-2] + G[:, 2:] + 2 * G[:, 1:-1]) / 6
        return s.malla(nombre, G, m, de, grosor, cerrada, C if canal else None)

    # ================= prendas =================
    def torso(s, nombre, m, m_can=None, largo=-.035, hol=.016, sobra=.07, manga=-.006, sube=0, rig=(18, .6), grosor=.003, puno=.055, bajo=.055, alisa=16, cuadros=20, abre=None, masa=.28, suelto=False, hombro=0.):
        H, K = s.H, s.K; zb = s.cad[2] + largo * H; pun, baj = puno * K, bajo * H; xs = s.hom[0] * (1.02 + hombro)
        region = lambda c: (c[:, 2] < s.escote(c, sube)) & np.where(s.brazo(c), s.puno(c) < manga + .03, c[:, 2] > zb - .06)
        esb = s.brazo; cortes = [(lambda c: ~s.brazo(c), (0, 0, zb), (0, 0, -1))] + [(lambda c, q=q: s.brazo(c) & (c[:, 0] * q > 0), tuple((s.mu + s.eje * manga) * [q, 1, 1]), tuple(s.eje * [q, 1, 1])) for q in (1, -1)]
        def dist(R): return np.where(esb(R), manga - s.puno(R), R[:, 2] - zb), s.escote(R, sube) - R[:, 2]
        def holgura(R, P):
            d, dc = dist(R); an = np.where(esb(R), pun, baj); k = sm(an * .75, an * 1.7, d) if m_can or not suelto else 1.; h = lerp(.0100, hol * np.where(esb(R), .62, 1.), k); return h * lerp(.35, 1, sm(0, .035 * K, dc)) + .0015
        def sujeta(R, P):
            d, dc = dist(R); an = np.where(esb(R), pun, baj); ho = .55 * sm(.045 * K, .0, np.abs(np.abs(R[:, 0]) - s.hom[0] * .62)) * (R[:, 2] > s.hom[2] - .01) * (P[:, 2] > s.hom[2] - .02 * K); p = np.maximum(sm(.022, .004, dc), ho); return np.maximum(p, sm(an * 1.02, an * .7, d)) if not suelto else np.maximum(p, (esb(R) * sm(.02, .004, d)))
        cost = lambda R: np.where(R[:, 2] > s.hom[2] - .16 * H, np.abs(R[:, 0]) - xs, 1.)
        zona = (lambda R, P: (dist(R)[0] < np.where(esb(R), pun, baj)).astype(float)) if m_can else None
        def cos2(R):
            c = cost(R)
            if m_can: d = dist(R)[0] - np.where(esb(R), pun, baj); c = np.where(np.abs(d) < np.abs(c), d, c)
            else: d = dist(R)[0] - .022; c = np.where(np.abs(d) < np.abs(c), d * 1.0, c)
            return c
        return s.prenda(nombre, region, holgura, sujeta, [m] + ([m_can] if m_can else []), zona, cos2, None, alisa, 2, sobra, cuadros, rig, grosor, masa, abre, cortes, lambda R: np.where(esb(R), 0, sm(s.hom[2] - .045 * H, s.hom[2] - .115 * H, R[:, 2]) * sm(s.hom[0] * 1.08, s.hom[0] * .92, np.abs(R[:, 0]) - .06 * sm(s.hom[2] - .17 * H, s.hom[2] - .24 * H, R[:, 2]))))
    def pantalon(s, m, hol=.012, sobra=.05, rig=(25, 1.5), alto=.0, pinza=False, largo=.0):
        H = s.H; zt = s.tob[2] + (.012 + largo) * H; zc = s.cad[2] + (-.010 + alto) * H; ej = lambda R: lerp(s.cad[0], s.tob[0], np.clip((s.cad[2] - R[:, 2]) / (s.cad[2] - s.tob[2]), 0, 1))
        region = lambda c: (c[:, 2] < zc + .05) & (c[:, 2] > zt - .05) & ~s.brazo(c) & (s.puno(c) < -.02 + 9 * (np.abs(c[:, 0]) < .27 * H)); todo = lambda c: np.ones(len(c), bool)
        gasto = lambda R: np.exp(-((np.abs(R[:, 0]) - ej(R)) / .034) ** 2) * (R[:, 1] < s.rod[1] - .01) * (np.exp(-((R[:, 2] - lerp(s.cad[2], s.rod[2], .45)) / (.13 * H)) ** 2) + .8 * np.exp(-((R[:, 2] - s.rod[2]) / (.05 * H)) ** 2)) + .25 * sm(zt + .03, zt, R[:, 2])
        def costura(R):
            ax, z = np.abs(R[:, 0]), R[:, 2]; ate = R[:, 1] > s.cad[1] + .02; men = lambda a, b: np.where(np.abs(a) < np.abs(b), a, b)
            A, B = np.array([.052 * H, zc]), np.array([.112 * H, zc - .100 * H]); v = (B - A) / np.linalg.norm(B - A); w = np.stack([ax, z], 1) - A; la = w @ v; bol = np.where((la > -.02) & (la < np.linalg.norm(B - A)) & ~ate, w @ np.array([-v[1], v[0]]), 1.)   # bolsillo de delante
            dx, dz = np.abs(ax - .060 * H) - .041 * H, np.abs(z - (zc - .115 * H)) - .050 * H; det = np.where(ate, np.where((dx > 0) & (dz > 0), np.hypot(dx, dz), np.maximum(dx, dz)), 1.)   # bolsillo de detrás
            brag = np.where((z > s.cad[2] - .055 * H) & ~ate & (R[:, 0] > 0), R[:, 0] - .022 * H, 1.); cint = z - (zc - .026 * H)
            y0 = lerp(s.cad[1], s.tob[1], np.clip((s.cad[2] - R[:, 2]) / (s.cad[2] - s.tob[2]), 0, 1)); c = (R[:, 1] - y0) * 1.; d = R[:, 2] - zt - .018; e = R[:, 0]; f = np.where((R[:, 2] > s.cad[2] - .02) & (np.abs(R[:, 0]) < .03), R[:, 0], 1.); q = np.where(np.abs(d) < np.abs(c), d, c); return men(men(men(np.where(np.abs(f) < np.abs(q), f, q), bol), men(det, brag)), cint)
        def raya(R): return np.where(R[:, 1] < s.rod[1], (np.abs(R[:, 0]) - ej(R)) * 1.6, 1.)
        ancho = lambda R, P: (hol * lerp(1, 1.5, sm(s.rod[2], zt, R[:, 2])) * sm(zc + .01, zc - .11 * H, R[:, 2]) + .0015)
        return s.prenda('pantalon', region, ancho, lambda R, P: np.maximum(sm(zc - .075 * H, zc - .040 * H, R[:, 2]), sm(zt + .012 * H, zt + .002, R[:, 2]) * .9), [m], None, costura if not pinza else raya, gasto, 9, 2, sobra, 20, rig, .0022, .35, None, [(todo, (0, 0, zc), (0, 0, 1)), (todo, (0, 0, zt), (0, 0, -1))])
    def zapatos(s, m, m_suela, suela=.026, cordon=None):
        H = s.H; zt = s.tob[2] + .030 * H
        for sg, l in ((1, 'L'), (-1, 'R')):
            k = (s.co[:, 0] * sg > 0) & (s.co[:, 2] < zt); f = [c for c in s.caras if all(k[i] for i in c)]; us = sorted({i for c in f for i in c}); q = s.po[us]; cx = q[q[:, 2] < s.tob[2] * .7]; from_ = np.linspace(cx[:, 1].min(), cx[:, 1].max(), 26); na = 40; G = []
            pie = BVHTree.FromPolygons([Vector(c) for c in s.po], f); A = np.linspace(0, 2 * np.pi, na, endpoint=False)
            # contorno de la suela: casco convexo del pie visto desde arriba, redondeado
            xy = cx[:, :2]; cen = (xy.min(0) + xy.max(0)) / 2; rad = np.array([max(np.max((xy - cen) @ np.array([math.sin(a), -math.cos(a)])), .01) for a in np.linspace(0, 2 * np.pi, 180, endpoint=False)]); aa = np.linspace(0, 2 * np.pi, 180, endpoint=False); n2 = 96; th = np.linspace(0, 2 * np.pi, n2, endpoint=False); cont = []
            for t in th:   # punto del casco convexo en la dirección t (mínimo de los semiplanos)
                d = np.array([math.sin(t), -math.cos(t)]); den = np.cos(aa - t); ok = den > .05; cont.append((rad[ok] / den[ok]).min())
            cont = np.array(cont) + .004
            for _ in range(3): cont = (np.roll(cont, 1) + 2 * cont + np.roll(cont, -1)) / 4
            so = np.zeros((n2, 9, 3)); suelo_z = s.po[us][:, 2].min() - suela * .55
            for i, t in enumerate(th):
                for j, (e, z) in enumerate(((-.030, 0), (-.004, 0), (.003, .004), (.005, .010), (.005, suela * .8), (.003, suela), (-.002, suela + .001), (-.010, suela), (-.030, suela))): r = max(.004, cont[i] + e); so[i, j] = (cen[0] + math.sin(t) * r, cen[1] - math.cos(t) * r, suelo_z + z)
            de = dict(q=s.po[us], W=np.tile(s.W[us].mean(0), (len(us), 1))); W1 = np.zeros((1, len(s.hs)), np.float32); W1[0, s.hs.index(f'foot.{l}')] = 1; de['W'] = np.repeat(W1, len(us), 0); s.malla(f'suela_{l}', so, m_suela, de, 0, True, None, None, 1)
            # empeine: del borde de la suela hasta el tobillo
            nr = 16; G = np.zeros((n2, nr, 3)); tb = np.array(s.rig.pose.bones[f'foot.{l}'].head); arriba = zt - .004
            for i, t in enumerate(th):
                for j in range(nr):
                    u = j / (nr - 1); r0 = cont[i] - .001; p0 = np.array([cen[0] + math.sin(t) * r0, cen[1] - math.cos(t) * r0, suelo_z + suela * .7]); p1 = np.array([tb[0] + math.sin(t) * .040 * H, tb[1] + .010 - math.cos(t) * .046 * H, arriba]); p = p0 * (1 - u) + p1 * u; bul = math.sin(math.pi * min(1, u * 1.15)) ** .8; p[2] = suelo_z + suela * .7 + (arriba - suelo_z - suela * .7) * u ** .92; q3 = Vector(p); h = pie.find_nearest(q3, .2)
                    out = V(math.sin(t), -math.cos(t), .55).normalized(); hh = pie.ray_cast(q3 + out * .15, -out, .3); G[i, j] = np.array(hh[0] + out * (.0045 + .004 * bul)) if hh[0] is not None and u > .08 else p
            for _ in range(7): G[:, 1:-1] = (np.roll(G, 1, 0)[:, 1:-1] + np.roll(G, -1, 0)[:, 1:-1] + G[:, :-2] + G[:, 2:] + 2 * G[:, 1:-1]) / 6
            za = s.malla(f'zapato_{l}', G, m, de, .003, True, None, None, 2)
            if cordon:
                fi = []
                for k2 in range(6):
                    yb = lerp(cen[1] - (xy[:, 1].max() - xy[:, 1].min()) * .16, tb[1] - .035 * H, k2 / 5)
                    for c2 in (0, 1): L_ = []; [L_.append(za['bv'].ray_cast(V(lerp(-1, 1, w) * .017 * H * (1 if c2 else -1) + lerp(cen[0], tb[0], k2 / 5), yb - .011 * H * w, .5), V(0, 0, -1), 1.)[0]) for w in np.linspace(0, 1, 7)]; L_ = [x + V(0, 0, .0022 + .0010 * c2) for x in L_ if x]; fi.append(L_)
                s.cuerdas(f'cordones_{l}', fi, .0019 * H, cordon, de)
    def cuerdas(s, nombre, lineas, radio, m, de):   # tubos finos: cordones
        vs, fs = [], []; na = 8
        for li in lineas:
            if len(li) < 2: continue
            b0 = len(vs); li = [Vector(p) for p in li]
            for i, p in enumerate(li):
                t = (li[min(i + 1, len(li) - 1)] - li[max(i - 1, 0)]).normalized(); a = t.cross(V(.3, -1, .2)).normalized(); b = t.cross(a)
                for k in range(na): vs.append(p + (a * math.cos(k / na * 6.2832) + b * math.sin(k / na * 6.2832)) * radio)
            fs += [(b0 + i * na + k, b0 + i * na + (k + 1) % na, b0 + (i + 1) * na + (k + 1) % na, b0 + (i + 1) * na + k) for i in range(len(li) - 1) for k in range(na)]; fs.append(tuple(b0 + k for k in range(na))); fs.append(tuple(b0 + (len(li) - 1) * na + k for k in reversed(range(na))))
        q = np.array([tuple(v) for v in vs]); me = bpy.data.meshes.new(nombre); me.from_pydata([tuple(v) for v in q], [], fs); me.materials.append(m); return s.remata(nombre, me, q, s.pesos(q, de), dict(rest=q, canal=np.zeros(len(q)), costura=np.full(len(q), 1.), gasto=np.zeros(len(q))), 0, sub=1)
    def cajas(s, nombre, lista, m, de):   # piececitas: (centro, medio tamaño)
        vs, fs = [], []
        for c, h in lista: b = len(vs); vs += [tuple(np.array(c) + np.array(h) * [x, y, z]) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; fs += [tuple(b + i for i in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
        q = np.array(vs); me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], fs); me.materials.append(m); o = s.remata(nombre, me, q, s.pesos(q, de), dict(rest=q, canal=np.zeros(len(q)), costura=np.full(len(q), 1.), gasto=np.zeros(len(q))), 0, sub=0); [setattr(p, 'use_smooth', False) for p in me.polygons]; return o
    def disco(s, nombre, c, no, perfil, m, de):   # botones y ojales: perfil (radio, altura) girado alrededor de la normal
        no = Vector(no).normalized(); a = no.cross(V(.13, .2, 1)).normalized(); b = no.cross(a); c = Vector(c); G = np.array([[tuple(c + (a * math.cos(w) + b * math.sin(w)) * r_ + no * h_) for r_, h_ in perfil] for w in np.linspace(0, 2 * math.pi, 24, endpoint=False)]); return s.malla(nombre, G, m, de, 0, True, sub=1)
    # ---------- conjuntos ----------
    def sudadera(s, color, cuerda='#d8d4cc', oscuro=None, **k):
        K, H = s.K, s.H; m, mc = tela('duena_felpa', color, 'felpa', color2=oscuro), tela('duena_canale', color, 'felpa', True, oscuro); t = s.torso('sudadera', m, mc, hol=k.pop('hol', .020) * H, sobra=.085, sube=k.pop('sube', -.010) * K, **k); zd = lambda y: s.cuello(y, -.004 * K)
        def cap(a, u):   # capucha caída: por detrás hace bolsa, por delante cruza bajo la garganta
            at = .5 - .5 * math.cos(a); k_ = at ** 1.3; pts = [(.004, -.010), (.008, .016 + .016 * k_), (.015 + .009 * k_, .024 + .030 * k_), (.024 + .024 * k_, .019 + .031 * k_), (.029 + .046 * k_, .004 + .006 * k_), (.029 + .057 * k_, -.014 - .038 * k_), (.024 + .046 * k_, -.025 - .081 * k_), (.016 + .012 * k_, -.028 - .090 * k_)]; x = u * (len(pts) - 1); i = min(int(x), len(pts) - 2); f = x - i; P = [np.array(pts[max(0, min(len(pts) - 1, i + q))]) for q in (-1, 0, 1, 2)]; r = .5 * (2 * P[1] + (P[2] - P[0]) * f + (2 * P[0] - 5 * P[1] + 4 * P[2] - P[3]) * f * f + (3 * P[1] - P[0] - 3 * P[2] + P[3]) * f ** 3); pl = .0045 * math.sin(a * 5 + 1.3) * math.sin(math.pi * u) * k_; r[1] -= .016 * math.exp(-(min(a, 2 * math.pi - a) / .28) ** 2) * u; return (r[0] + pl) * K, r[1] * K
        c = s.torno('capucha', m, t, zd, cap, nr=30, na=200, grosor=.0045, canal=False, arruga=.008 * K, posa=lambda a, u: (.034 + .030 * (.5 - .5 * math.cos(a)) - .026 * sm(.45, 1, u) + 9 * (u < .15)) * K); capa = [t, c]
        zp0, zp1 = s.cad[2] + .050 * H, s.cad[2] + .215 * H; w0, w1 = .135 * H, .090 * H; v = np.linspace(0, 1, 22); u = np.linspace(-1, 1, 41); xz = np.zeros((22, 41, 2))
        for i, vi in enumerate(v): an = lerp(w0, w1, sm(.38, 1., vi)); xz[i, :, 0] = u * an; xz[i, :, 1] = lerp(zp0, zp1, vi)
        d = np.minimum.reduce([np.minimum(1 - np.abs(u)[None] + 0 * v[:, None], 1) * .12 * H, v[:, None] * (zp1 - zp0) + 0 * u[None], (1 - v)[:, None] * (zp1 - zp0) + 0 * u[None]]); G = s.sobre(xz, t, .0035 + .010 * sm(0, .05 * H, d)); s.malla('bolsillo', G, m, t, .003, costura=d - .007, rest=np.stack([xz[..., 0], G[..., 1], xz[..., 1]], -1).reshape(-1, 3))
        mm = tela('duena_cuerda', cuerda, 'trenza'); met = liso('duena_ojal', '#8c8c8c', .3, 1.); fi = []
        for sg in (-1, 1):
            z0 = s.cuello(s.n1[1] - .06 * K) - .030 * K; la = .165 * H * (1 + .12 * sg); L_ = []
            for w in np.linspace(0, 1, 18): x = sg * (.030 * K + .012 * math.sin(w * 2.2 + sg)); z = z0 - la * w; hs = [b['bv'].ray_cast(V(x, -1, z), V(0, 1, 0), 1.2) for b in capa]; hs = [h for h in hs if h[0] is not None]; y = min(h[0].y for h in hs) if hs else -.1; L_.append(V(x, y - .0042, z))
            for _ in range(2): L_ = [L_[0]] + [(L_[i - 1] + 2 * L_[i] + L_[i + 1]) / 4 for i in range(1, len(L_) - 1)] + [L_[-1]]
            fi.append(L_)
        for L_ in fi: h = c['bv'].find_nearest(L_[0], .05); s.disco('ojete', L_[0] + V(0, .0030, 0), (0, -1, .15), [(.0026 * K, .0002), (.0030 * K, .0016), (.0046 * K, .0020), (.0060 * K, .0010), (.0062 * K, -.0010)], met, t)
        s.cuerdas('cordon', fi, .0024 * K, mm, t); s.cuerdas('herrete', [[L_[-1], L_[-1] + V(0, 0, -.016 * K)] for L_ in fi], .0029 * K, met, t); s.capas += [t['bv'], c['bv']]; return t
    def camiseta(s, color):   # solo se ve el cuello
        m = tela('duena_camiseta', color, 'algodon'); K = s.K; region = lambda c: (c[:, 2] < s.escote(c, .004 * K)) & (c[:, 2] > s.cla - .12 * K) & (np.abs(c[:, 0]) < .12 * K); t = s.prenda('camiseta', region, lambda R, P: np.full(len(R), .0045), None, [m], cuadros=0, alisa=3); mc = tela('duena_camiseta_c', color, 'algodon', True); s.torno('cuello_camiseta', mc, t, lambda y: s.cuello(y, .002 * K), lambda a, u: ((.0050 - .002 * u) * K, (-.006 + .022 * u) * K), nr=6, grosor=.0018); return t
    def cazadora(s, color, canale, interior='#b9b6ae'):
        K, H = s.K, s.H; s.camiseta(interior); m, mc = tela('duena_nailon', color, 'nailon'), tela('duena_canale', canale, 'felpa', True); t = s.torso('cazadora', m, mc, hol=.026 * H, sobra=.10, sube=-.012 * K, rig=(22, 1.2), grosor=.004, puno=.06, bajo=.06, masa=.3); zd = lambda y: s.cuello(y, -.018 * K)
        hueco = lambda A: np.minimum(A, 2 * np.pi - A) > .20
        s.torno('cuello_canale', mc, t, zd, lambda a, u: ((.018 + .010 * math.sin(math.pi * u * .9) - .004 * u) * K, (-.006 + .044 * u) * K), nr=12, grosor=.004, cerrada=False, angs=hueco)
        z1 = zd(s.n1[1] - .06 * K) + .004 * K; z0 = s.cad[2] - .018 * H; v = np.linspace(0, 1, 70); tapeta = np.stack([np.stack([np.linspace(-.017, .017, 7) * K, np.full(7, lerp(z0, z1, q))], -1) for q in v]); G = s.sobre(tapeta, t, np.array([.001, .004, .005, .005, .005, .004, .001])[None].repeat(70, 0), 30); s.malla('tapeta', G, m, t, .002, costura=np.abs(np.linspace(-.017, .017, 7))[None].repeat(70, 0) * K - .013 * K)
        cre = np.stack([np.stack([np.linspace(-.0042, .0042, 5) * K, np.full(5, lerp(z0, z1, q))], -1) for q in v]); gz = s.sobre(cre * [1.7, 1], t, .0088, 30); s.malla('cinta_cremallera', gz, tela('duena_cinta', '#141614', 'algodon'), t, .0008); met = liso('duena_cremallera', '#8d877a', .30, 1.); zs = gz[:, 2, 2]; oz = np.argsort(zs); paso = .0031 * K; di = []
        for i, z in enumerate(np.arange(zs.min() + .004, zs.max() - .002, paso)): y = float(np.interp(z, zs[oz], gz[oz, 2, 1])); di.append(((.0011 * K * (1 if i % 2 else -1), y - .0011, z), (.0021 * K, .0010, paso * .34)))
        s.cajas('dientes', di, met, t); z = zs.max() - .030 * K; y = float(np.interp(z, zs[oz], gz[oz, 2, 1])); s.cajas('tirador', [((0, y - .0034, z), (.0044 * K, .0022, .0062 * K)), ((0, y - .0062, z - .004 * K), (.0014 * K, .0010, .0040 * K)), ((0, y - .0058, z - .020 * K), (.0030 * K, .0007, .0130 * K))], met, t)
        for sg in (-1, 1):   # bolsillos al bies
            a, b = np.array([sg * .085 * H, s.cad[2] + .175 * H]), np.array([sg * .125 * H, s.cad[2] + .070 * H]); d = (b - a) / np.linalg.norm(b - a); p = np.array([-d[1], d[0]]); xz = np.array([[a + (b - a) * w + p * e * .009 * H for e in np.linspace(-1, 1, 6)] for w in np.linspace(0, 1, 16)]); s.malla(f'vivo_{sg}', s.sobre(xz, t, .0035), m, t, .002, costura=np.abs(np.linspace(-1, 1, 6))[None].repeat(16, 0) * .009 * H - .0002)
        s.capas.append(t['bv']); return t
    def cuello_camisa(s, m, de, sube=.0, r0=.004, caida=.036, pico=.030, abre=.10):
        K = s.K; zd = lambda y: s.cuello(y, (.010 + sube) * K); hueco = lambda A: np.minimum(A, 2 * np.pi - A) > .02
        def per(a, u):
            f = min(a, 2 * math.pi - a); fr = math.exp(-(f / .62) ** 2); alto = .033 - .006 * fr; cae = caida + pico * math.exp(-((f - .30) / .26) ** 2) - .012 * math.exp(-(f / .12) ** 2)
            sg = (1 if a < math.pi else -1) * math.exp(-(f / .55) ** 2)   # la tirilla cierra delante; las puntas se abren
            if u < .42: k = u / .42; return (r0 + .0015 + .002 * k + .0008 * (a < math.pi)) * K, (-.008 + (alto + .008) * k) * K, -.034 * sg
            k = (u - .42) / .58; return (r0 + .0035 + .0075 * math.sin(min(1, k * 2.4) * math.pi / 2) + (.006 + .010 * fr) * k) * K, (alto + .0022 * math.sin(min(1, k * 4) * math.pi) - cae * k) * K, sg * (-.034 + (.034 + abre) * float(sm(0, .75, k)))
        return s.torno('cuello_camisa', m, de, zd, per, na=220, nr=22, cerrada=False, angs=hueco, grosor=.0011, canal=False)
    def jersey(s, color, camisa='#c9cfd6', oscuro=None):
        K, H = s.K, s.H; m, mc = tela('duena_punto', color, 'punto', color2=oscuro), tela('duena_punto_c', color, 'punto', True, oscuro); mb = tela('duena_camisa', camisa, 'algodon'); t = s.torso('jersey', m, mc, hol=.018 * H, sobra=.075, sube=-.006 * K, grosor=.0045)
        region = lambda c: (c[:, 2] < s.escote(c, .012 * K)) & (c[:, 2] > s.cla - .06 * K) & (np.abs(c[:, 0]) < .11 * K); b = s.prenda('camisa', region, lambda R, P: np.full(len(R), .004), None, [mb], cuadros=0, alisa=3); s.torno('cuello_jersey', mc, t, lambda y: s.cuello(y, -.010 * K), lambda a, u: ((.0125 - .003 * u) * K, (-.006 + .022 * u) * K), nr=8, grosor=.004); s.cuello_camisa(mb, b, r0=.003, caida=.026, pico=.016); s.capas.append(t['bv']); return t
    def traje(s, color='#23262c', camisa='#e4e4e2', corbata='#14151a'):
        K, H = s.K, s.H; m = tela('duena_lana', color, 'lana'); mb = tela('duena_camisa', camisa, 'algodon'); mk = tela('duena_corbata', corbata, 'seda'); zb = lerp(s.cad[2], s.cla, .46); zn = s.cla + .03 * K
        region = lambda c: (c[:, 2] < s.escote(c, .012 * K)) & (c[:, 2] > zb - .06 * H) & (np.abs(c[:, 0]) < .13 * K) & (((c[:, 1] < s.n1[1] - .030 * K) & (np.abs(c[:, 0]) < .095 * K * sm(zb - .10 * H, zn, c[:, 2]) + .012)) | (c[:, 2] > s.escote(c, -.016 * K))); b = s.prenda('camisa', region, lambda R, P: np.full(len(R), .0045), None, [mb], cuadros=0, alisa=9); cu = s.cuello_camisa(mb, b, caida=.034, pico=.022, abre=.24)
        pc = lambda c: s.brazo(c) & (s.puno(c) < .045 * K) & (s.puno(c) > -.05 * K); s.prenda('puno_camisa', pc, lambda R, P: np.full(len(R), .0055), None, [mb], cuadros=0, alisa=6, costura=lambda R: .012 * K - s.puno(R) - .008, cortes=[(lambda c, q=q: c[:, 0] * q > 0, tuple((s.mu + s.eje * .012 * K) * [q, 1, 1]), tuple(s.eje * [q, 1, 1])) for q in (1, -1)], entero=False)
        rol = lambda z: lerp(.004 * K, .062 * K, np.clip((z - zb) / (zn + .02 * K - zb), 0, 1) ** .85)   # línea por la que dobla la solapa
        t = s.torso('chaqueta', m, None, largo=-.075, hol=.021 * H, sobra=.018, manga=-.012 * K, sube=-.004 * K, rig=(45, 9), grosor=.0045, cuadros=18, alisa=18, masa=.4, suelto=True, hombro=.05, abre=lambda R, q: (np.abs(q[:, 0]) < rol(q[:, 2]) + K * (.002 + .022 * sm(.10, .32, (q[:, 2] - zb) / (zn - zb)) * sm(1.02, .84, (q[:, 2] - zb) / (zn - zb)))) & (q[:, 1] < s.n1[1]) & (q[:, 2] > zb + .004) & (np.abs(R[:, 0]) < .12 * K))
        for sg in (-1, 1):
            nv, nu = 46, 14; xz = np.zeros((nv, nu, 2)); al = np.zeros((nv, nu)); ztop = lerp(zb, zn, .90)   # solapa
            for i, v in enumerate(np.linspace(0, 1, nv)):
                z = lerp(zb, ztop, v); an = .083 * K * math.sin(min(1, v * 1.02) * math.pi / 2) ** .80
                for j, u in enumerate(np.linspace(0, 1, nu)): xz[i, j] = (sg * (rol(z) + u * an), z + u * (.020 * K * v ** 3)); al[i, j] = (.0095 * (1 - u) ** 2 + .0050 + .003 * math.sin(math.pi * u)) * (1 if v > .05 else v / .05 * .6 + .4)
            G = s.sobre(xz, dict(bv=t['bv0']), al, 30); G[..., 0] = xz[..., 0]; G[..., 2] = xz[..., 1]; s.malla(f'solapa_{sg}', G, m, t, .0026, costura=(1 - np.linspace(0, 1, nu))[None].repeat(nv, 0) * .083 * K - .005)
            xz = np.array([[(sg * lerp(.095, .150, w) * H, lerp(s.cad[2], s.cla, .30) + e * .022 * H - w * .006 * H) for e in np.linspace(-1, 1, 6)] for w in np.linspace(0, 1, 14)]); s.malla(f'cartera_{sg}', s.sobre(xz, t, .0045), m, t, .0025)
        zd = lambda y: s.cuello(y, .006 * K)   # cuello de la chaqueta: rodea la nuca y baja hasta la muesca
        def per(a, u): f = min(a, 2 * math.pi - a); fr = sm(1.5, .55, f); return (.0125 + .004 * math.sin(math.pi * u) + (.017 + .012 * fr) * u) * K, (.020 - .012 * fr - (.040 + .012 * fr) * u) * K
        s.torno('cuello_chaqueta', m, t, zd, per, na=200, nr=14, cerrada=False, angs=lambda A: np.minimum(A, 2 * np.pi - A) > .62, grosor=.003, canal=False)
        zh = s.cad[2] - .060 * H; xz = np.array([[(lerp(-.014, .075, e) * K + (.045 * K * sm(.22, 0, w) * (1 - e)), lerp(zh, zb + .012, w)) for e in np.linspace(0, 1, 14)] for w in np.linspace(0, 1, 44)]); al = np.array([[.0052 * (1 - e) ** .6 - .0015 * e for e in np.linspace(0, 1, 14)]] * 44); s.malla('delantero', s.sobre(xz, t, al), m, t, .002)
        bot = liso('duena_boton', '#0e0f12', .35)
        for z in (zb - .004, zb - .105 * H):
            h = t['bv'].ray_cast(V(.002, -1, z), V(0, 1, 0), 1.2); c = h[0] + V(0, -.0062, 0); G = np.array([[(c.x + math.sin(a) * r * K, c.y - y, c.z + math.cos(a) * r * K) for r, y in ((.0005, .0012), (.004, .0012), (.0062, .0026), (.0085, .0026), (.0092, .0008), (.0088, -.002))] for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)]); s.malla('boton', G, bot, t, 0, True, sub=1)
        zk = s.cuello(s.n1[1] - .06 * K, .010 * K) + .013 * K; h = [cu['bv'].ray_cast(V(q * .016 * K, -1, zk + .004 * K), V(0, 1, 0), 1.2)[0] for q in (-1, 1)]; y0 = min([q.y for q in h if q] or [-.09]) + .0035 * K; G = []   # el nudo llena el hueco del cuello y mete los lados debajo de las puntas
        for a in np.linspace(0, 2 * math.pi, 28, endpoint=False): G.append([(math.sin(a) * rx * K, y0 - math.cos(a) * ry * K, zk + z * K) for rx, ry, z in ((.002, .002, .014), (.0128, .0070, .0135), (.0150, .0100, .009), (.0150, .0112, .000), (.0135, .0104, -.010), (.0108, .0086, -.019), (.0098, .0070, -.0225), (.002, .002, -.023))])
        s.malla('nudo', np.array(G), mk, b, 0, True, sub=2)
        nv, nu = 40, 13; xz = np.zeros((nv, nu, 2)); al = np.zeros((nv, nu)); zc0 = zk - .016 * K
        for i, v in enumerate(np.linspace(0, 1, nv)):
            an = lerp(.0125, .040, v ** .7) * K
            for j, u in enumerate(np.linspace(-1, 1, nu)): xz[i, j] = (u * an, lerp(zc0 - .002 * K, zb - .05 * H, v)); al[i, j] = .0065 + .0035 * (1 - u * u) + .0025 * math.exp(-(u / .22) ** 2) * math.exp(-v * 5) * -1.5
        s.malla('corbata', s.sobre(xz, b, al), mk, b, .0015)
        xz = np.array([[(lerp(.072, .152, w) * H, lerp(s.cad[2], s.cla, .62) + e * .0105 * H + w * .008 * H) for e in np.linspace(-1, 1, 6)] for w in np.linspace(0, 1, 14)]); s.malla('bolsillo_pecho', s.sobre(xz, t, .0040), m, t, .0022, costura=np.abs(np.linspace(-1, 1, 6))[None].repeat(14, 0) * .0105 * H - .0105 * H + .002)
        ve = np.array([tuple(v.co) for v in t['me'].vertices])   # tres botones en cada bocamanga
        for q in (1, -1):
            for i in range(3): ob = (s.mu - s.eje * (.030 + .0165 * i) * K) * [q, 1, 1] + np.array([0, .06, 0]); k = int(np.argmin(np.linalg.norm(ve - ob, axis=1))); h = t['bv'].find_nearest(Vector(t['q'][k]), .05); s.disco('boton_manga', h[0], h[1], [(.0005, .0030), (.0030 * K, .0030), (.0046 * K, .0042), (.0066 * K, .0040), (.0070 * K, .0018), (.0066 * K, -.0010)], bot, t)
        s.capas.append(t['bv']); return t

CONJUNTOS = {
 'vecino': lambda s: (s.cazadora('#2a3128', '#191d19', '#8d8f90'), s.pantalon(tela('duena_vaquero', '#1d2b40', 'vaquero', hilo='#a8783c')), s.zapatos(tela('duena_cuero', '#33241a', 'cuero'), tela('duena_goma', '#1c1a18', 'goma'), .024, tela('duena_cordon', '#2a211a', 'algodon'))),
 'joven': lambda s: (s.sudadera('#5a1e26', '#cfc8bd'), s.pantalon(tela('duena_vaquero', '#12161f', 'vaquero', hilo='#3a4250'), hol=.006, sobra=.03), s.zapatos(tela('duena_lona', '#c9c5bb', 'algodon'), tela('duena_goma', '#d8d5cc', 'goma'), .030, tela('duena_cordon', '#dedbd2', 'algodon'))),
 'abuelo': lambda s: (s.jersey('#4a3c30', '#b4bfcb'), s.pantalon(tela('duena_pana', '#3a3631', 'lana'), hol=.017, pinza=True, sobra=.04), s.zapatos(tela('duena_cuero', '#2b1d15', 'cuero'), tela('duena_goma', '#15120f', 'goma'), .022, tela('duena_cordon', '#1d1510', 'algodon'))),
 'nina': lambda s: (s.sudadera('#a87a2a', '#e6dfd0', hol=.022), s.pantalon(tela('duena_vaquero', '#33475f', 'vaquero', hilo='#b0824a'), hol=.009, sobra=.04), s.zapatos(tela('duena_lona', '#b9b9b6', 'algodon'), tela('duena_goma', '#dcdad3', 'goma'), .026, tela('duena_cordon', '#dedbd2', 'algodon'))),
 'trajeado': lambda s: (s.traje(), s.pantalon(tela('duena_lana_p', '#23262c', 'lana'), alto=-.025, hol=.015, pinza=True, sobra=.02, rig=(40, 6)), s.zapatos(tela('duena_cuero', '#0c0b0b', 'cuero'), tela('duena_goma', '#0a0a0a', 'goma'), .018, tela('duena_cordon', '#0a0a0a', 'algodon'))),
 'amigo': lambda s: (s.sudadera('#8b8c8e', '#e4e2dc', '#4c4d50'), s.pantalon(tela('duena_vaquero', '#14161b', 'vaquero', hilo='#3c3f46'), hol=.011), s.zapatos(tela('duena_lona', '#d2d2d0', 'cuero'), tela('duena_goma', '#e2e0da', 'goma'), .032, tela('duena_cordon', '#e8e6e0', 'algodon'))),
}
def viste(per, nombre):
    s = Sastre(per); CONJUNTOS[nombre](s); per.capas += s.capas; return s.prendas
