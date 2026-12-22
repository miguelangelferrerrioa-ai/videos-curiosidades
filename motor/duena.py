# La dueña de la casa (serie «El traductor de casas»): anciana realista para Cycles. MPFB (CC0) + arrugas talladas en un mapa de altura propio,
# piel con dispersión, poros y manchas, ojos húmedos con córnea, pelo de verdad (curvas) recogido en moño y rebeca de punto con pelusa.
# Uso:  from duena import Duena;  D = Duena()   ->  D.rig, D.mirar(x, z), D.parpado(k), D.boca(k), D.cabeza(x, y, z) …
import bpy, bmesh, math, os, sys, random
import numpy as np
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.locationservice import LocationService
V = lambda *a: Vector(a)
AQUI = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.abspath(os.path.join(AQUI, '..', 'videos', '54-traductor-2', 'duena')); os.makedirs(CACHE, exist_ok=True)
RASGOS = {'head-age-incr': 1.0, 'head-fat-decr': 0.5, 'head-oval': 0.45, 'head-scale-horiz-decr': 0.15,
          'l-cheek-volume-decr': 0.85, 'r-cheek-volume-decr': 0.7, 'l-cheek-inner-decr': 0.45, 'r-cheek-inner-decr': 0.55, 'l-cheek-bones-incr': 0.7, 'r-cheek-bones-incr': 0.7, 'l-cheek-trans-down': 0.3, 'r-cheek-trans-down': 0.2,
          'l-eye-bag-incr': 0.7, 'r-eye-bag-incr': 0.8, 'l-eye-bag-height-incr': 0.3, 'r-eye-bag-height-incr': 0.3, 'l-eye-eyefold-down': 0.55, 'r-eye-eyefold-down': 0.7, 'l-eye-corner2-down': 0.4, 'r-eye-corner2-down': 0.45, 'l-eye-push1-in': 0.3, 'r-eye-push1-in': 0.3, 'l-eye-scale-incr': 0.25, 'r-eye-scale-incr': 0.25,
          'mouth-angles-down': 0.4, 'mouth-upperlip-volume-decr': 0.45, 'mouth-lowerlip-volume-decr': 0.4, 'mouth-upperlip-height-decr': 0.2, 'mouth-scale-horiz-decr': 0.2, 'mouth-laugh-lines-in': 0.6,
          'nose-hump-incr': 0.2, 'nose-point-down': 0.2, 'nose-scale-horiz-decr': 0.6, 'nose-scale-depth-decr': 0.2, 'chin-prominent-incr': 0.2, 'chin-jaw-drop-incr': 0.25, 'chin-width-decr': 0.95, 'chin-triangle': 0.6, 'chin-height-decr': 0.3,
          'neck-double-incr': 0.3, 'neck-scale-horiz-decr': 0.85, 'neck-scale-depth-decr': 0.45, 'forehead-temple-decr': 0.6, 'eyebrows-trans-up': 0.25, 'l-ear-scale-decr': 0.35, 'r-ear-scale-decr': 0.35}
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def lerp(a, b, k): return a + (b - a) * k

# ================= malla base =================
def cuerpo(brazos=1.0):
    info = HumanService._create_default_human_info_dict(); info['phenotype'].update(gender=0.0, age=0.93, weight=0.34, muscle=0.3, height=0.42, cupsize=0.12, firmness=0.3)
    info['targets'] = [dict(target=k, value=v) for k, v in RASGOS.items()]
    info['eyes'] = 'high-poly.mhclo'; info['eyelashes'] = 'eyelashes01.mhclo'; info['teeth'] = 'teeth_base.mhclo'; info['tongue'] = 'tongue01.mhclo'
    info['skin_mhmat'] = 'old_caucasian_female.mhmat'; info['skin_material_type'] = 'ENHANCED_SSS'; info['eyes_material_type'] = 'PROCEDURAL_EYES'; info['eyes_material_settings'] = {}
    info['alternative_materials'] = {}; info['rig'] = 'default'
    aj = HumanService.get_default_deserialization_settings(); aj['subdiv_levels'] = 1; antes = set(bpy.data.objects)
    base = HumanService.deserialize_from_dict(info, aj); nuevos = [o for o in bpy.data.objects if o not in antes]; rig = next(o for o in nuevos if o.type == 'ARMATURE')
    for pb in rig.pose.bones: pb.rotation_mode = 'XYZ'
    for lado, s in (('L', 1), ('R', -1)): rig.pose.bones[f'upperarm01.{lado}'].rotation_euler = (math.radians(-40 * brazos), math.radians(60 * s * brazos), math.radians(-50 * s * brazos))
    P = {n: next((o for o in nuevos if n in o.name), None) for n in ('eyelashes', 'high-poly', 'teeth', 'tongue')}
    for o in nuevos: o['persona'] = 'duena'
    return rig, base, P

def coords(base):
    """Posiciones de la malla con los rasgos aplicados y sin pose."""
    n = len(base.data.vertices); a = np.empty(n * 3, np.float32); base.data.shape_keys.key_blocks[0].data.foreach_get('co', a); b0 = a.reshape(-1, 3).copy(); out = b0.copy()
    for k in base.data.shape_keys.key_blocks[1:]:
        if abs(k.value) > 1e-5 and not k.mute: c = np.empty(n * 3, np.float32); k.data.foreach_get('co', c); out += k.value * (c.reshape(-1, 3) - b0)
    return out

# ================= mapas (altura, color, brillo) en el espacio UV de la cara =================
RES = 4096; FUERZA = .56
AJ = dict(manchas=110, ojeras=1.0, labio=(.50, .33, .30), k_labio=.55, rojez=1.0, venas=1.0, bulto=1.0, satura=.78, tinte=(1.00, .965, .93), brillo=0.0, moteado=1.0, ceja=0.0, barba=0.0, cuero=0.0, tono=(.03, .02, .015), iris_rel=False, pecas=0, tonos=0.0, poros=1.0, fino=1.0, celda=1.0, rel_labio=0.0, forma_labio=None, cj=(.0118, .0038, .0034))   # lo que cambia de una persona a otra (motor/reparto.py); estos valores son la dueña
def rasteriza(base, co, zmin):
    uv = base.data.uv_layers.active.data; g = base.vertex_groups['body'].index
    cuerpo_v = np.zeros(len(co), bool)
    for v in base.data.vertices:
        if any(q.group == g for q in v.groups): cuerpo_v[v.index] = True
    pos = np.zeros((RES, RES, 3), np.float32); hay = np.zeros((RES, RES), bool)
    for p in base.data.polygons:
        vs = list(p.vertices)
        if not all(cuerpo_v[i] for i in vs) or min(co[i][2] for i in vs) < zmin or max(abs(co[i][0]) for i in vs) > 0.16: continue
        q = [np.array(uv[l].uv) * RES for l in p.loop_indices]
        for tri in ((0, 1, 2), (0, 2, 3))[:len(vs) - 2]:
            A, B, C = (q[i] for i in tri); PA, PB, PC = (co[vs[i]] for i in tri)
            x0, y0 = np.floor(np.minimum(np.minimum(A, B), C)).astype(int) - 1; x1, y1 = np.ceil(np.maximum(np.maximum(A, B), C)).astype(int) + 2
            x0, y0, x1, y1 = max(0, x0), max(0, y0), min(RES, x1), min(RES, y1); d = (B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])
            if abs(d) < 1e-9 or x1 <= x0 or y1 <= y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
            w1 = ((X - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (Y - A[1])) / d; w2 = ((B[0] - A[0]) * (Y - A[1]) - (X - A[0]) * (B[1] - A[1])) / d; w0 = 1 - w1 - w2
            m = (w0 > -0.06) & (w1 > -0.06) & (w2 > -0.06); s = pos[y0:y1, x0:x1]; s[m] = (w0[..., None] * PA + w1[..., None] * PB + w2[..., None] * PC)[m]; hay[y0:y1, x0:x1] |= m
    return pos, hay
def ruido2(n, celda, rng):   # ruido suave 2D (interpolación cúbica de una rejilla aleatoria)
    k = max(4, int(n / celda) + 3); g = rng.random((k, k)).astype(np.float32); x = np.linspace(0, k - 2.001, n); i = x.astype(int); f = x - i; f = (f * f * (3 - 2 * f)).astype(np.float32)
    a = g[i][:, i] * (1 - f)[None] + g[i][:, i + 1] * f[None]; b = g[i + 1][:, i] * (1 - f)[None] + g[i + 1][:, i + 1] * f[None]; return a * (1 - f)[:, None] + b * f[:, None]
def borroso(a, r):   # desenfoque de caja x3
    for _ in range(3):
        for eje in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if e == eje else (0, 0) for e in range(a.ndim)], mode='edge'), axis=eje, dtype=np.float64); n = a.shape[eje]
            a = ((np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), eje) - np.take(c, np.arange(0, n), eje)) / (2 * r + 1)).astype(np.float32)
    return a
def curva(pts, n=26):   # polilínea suave (Catmull-Rom)
    P = [np.array(p, float) for p in pts]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        for u in np.linspace(0, 1, max(3, n // (len(P) - 3)), endpoint=i == len(P) - 3): a, b, c, d = P[i - 1:i + 3]; out.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out)
def clave_rasgos(): import hashlib; return hashlib.md5(repr(sorted(RASGOS.items())).encode()).hexdigest()[:8]
def mapas(base, L):
    import time; t_ = time.time()
    fs = [os.path.join(CACHE, f) for f in ('altura.exr', 'color.png', 'datos.png', 'pelo_mask.npy')]
    if all(os.path.exists(f) for f in fs) and not os.environ.get('REMAPAS'): return fs
    rng = np.random.default_rng(7); co = coords(base); fp = os.path.join(CACHE, 'pos_%s.npz' % clave_rasgos())
    if os.path.exists(fp): z_ = np.load(fp); pos, hay = z_['pos'].astype(np.float32), z_['hay']
    else: pos, hay = rasteriza(base, co, 1.17 * L['esc']); np.savez(fp, pos=pos, hay=hay)
    print('RASTER', round(time.time() - t_, 1)); ys, xs = np.nonzero(hay); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    X, Y, Z = (pos[y0:y1, x0:x1, i] for i in range(3)); H_ = hay[y0:y1, x0:x1]; h = np.zeros(X.shape, np.float32); ex, ez = L['ojo'][0], L['ojo'][2]; mz, mx, nz_ = L['boca_z'], L['boca_x'], L['nariz_z']
    delante = Y < L['oreja_y'] + 0.012
    tem = [(ruido2(RES, c, rng)[y0:y1, x0:x1] - 0.5) for c in (26, 60, 150, 420)]
    Xg, Zg, Dg = X[::8, ::8], Z[::8, ::8], (delante & H_)[::8, ::8]
    def zona(xa, xb, za, zb):   # recorte del mapa que contiene esa zona de la cara (rejilla gruesa: no recorre los 16 M de píxeles)
        g = Dg & (Xg > xa - .002) & (Xg < xb + .002) & (Zg > za - .002) & (Zg < zb + .002); fy, fx = np.nonzero(g.any(1))[0], np.nonzero(g.any(0))[0]
        return (slice(max(0, fy[0] * 8 - 16), fy[-1] * 8 + 24), slice(max(0, fx[0] * 8 - 16), fx[-1] * 8 + 24)) if len(fy) else None
    def surco(pts, ancho, hondo, filo=0.32, tiembla=0.0006, puntas=True, solo=None):
        nonlocal h; hondo *= FUERZA; ancho *= .82
        c = curva(pts); b = 5 * ancho + 0.002; lim = (c[:, 0].min() - b, c[:, 0].max() + b, c[:, 1].min() - b, c[:, 1].max() + b); W = zona(*lim)
        if W is None: return
        Xw, Zw = X[W], Z[W]; m = delante[W] & H_[W] & (Xw > lim[0]) & (Xw < lim[1]) & (Zw > lim[2]) & (Zw < lim[3])
        if not m.any(): return
        tw = [t[W][m] for t in tem]; hw = h[W]
        px = Xw[m] + tiembla * 2 * tw[1]; pz = Zw[m] + tiembla * 2 * tw[2]; best = np.full(px.shape, 1e9, np.float32); u_ = np.zeros(px.shape, np.float32); N = len(c) - 1
        for i in range(N):
            a, d = c[i], c[i + 1] - c[i]; t = np.clip(((px - a[0]) * d[0] + (pz - a[1]) * d[1]) / (d @ d + 1e-12), 0, 1); r = np.hypot(px - a[0] - t * d[0], pz - a[1] - t * d[1]); k = r < best; best[k] = r[k]; u_[k] = (i + t[k]) / N
        f = np.sin(np.pi * np.clip(u_ * 0.92 + 0.04, 0, 1)) ** 0.6 if puntas else 1.0; f = f * (1 + 0.9 * tw[1]); a = ancho * (1 + 0.6 * tw[2])
        f = f * sm(.074, .056, np.abs(Xw[m])) * (.55 + .9 * np.clip(tw[2] + .5, 0, 1))
        hw[m] += -hondo * f * np.exp(-(best / a) ** 1.15) + filo * hondo * f * np.exp(-((best - 2.4 * a) / (1.5 * a)) ** 2)
    j = lambda s: rng.normal(0, s)
    # frente
    for i, z in enumerate((ez + .036, ez + .0435, ez + .0505, ez + .058, ez + .066)):
        for a, b in ((-.046, -.006 + j(.004)), (-.012 + j(.004), .045)): surco([(a, z - .005 + j(.001)), ((a * .7 + b * .3), z + .0012 + j(.0012)), ((a * .35 + b * .65), z + .0008 + j(.0012)), (b, z - .0035 + j(.001))], .0009, .00085 - .0001 * i)
        for q in range(4): a = rng.uniform(-.045, .02); surco([(a, z + j(.003)), (a + .012, z + j(.003)), (a + .024, z + j(.003))], .00045, .0003)
    for s in (-1, 1):
        surco([(s * .0072, ez + .011), (s * (.0082 + .0012 * (s > 0)), ez + .019), (s * .0088 + j(.001), ez + .026 + .004 * (s > 0))], .0009, .0010 if s > 0 else .0007); surco([(s * .0125, ez + .016), (s * .0140, ez + .023)], .0007, .0004)
        surco([(s * .001, ez + .006 + j(.001)), (s * .0065, ez + .0045)], .0007, .0005); surco([(s * .000, ez + .001), (s * .006, ez - .0005)], .0006, .0004)
        ox = ex + .0165                                          # patas de gallo
        for q in range(8): an = math.radians(-58 + 14 * q + j(4)); l = .013 + .011 * rng.random(); surco([(s * (ox + .002 * math.cos(an)), ez + .001 + .002 * math.sin(an)), (s * (ox + l * .5 * math.cos(an)), ez + .001 + l * .5 * math.sin(an) - .0008), (s * (ox + l * math.cos(an)), ez + .001 + l * math.sin(an) - .0032)], .00055 + .0002 * rng.random(), .0005 + .0002 * rng.random())
        for q in range(7):                                       # ojeras: arcos bajo el párpado
            d = .0078 + .0024 * q; surco([(s * (ex - .015 + .001 * q), ez - .003 - d * .45 + j(.0004)), (s * (ex - .006), ez - d - .0015 + j(.0004)), (s * (ex + .005), ez - d - .0012 + j(.0004)), (s * (ex + .017 + .0008 * q), ez - .003 - d * .5 + j(.0005))], .0005 + .00012 * (q == 5), .00036 + (.00055 if q == 5 else 0))
        for q in range(12): a = rng.uniform(ex - .012, ex + .016); surco([(s * a, ez - .009 + j(.001)), (s * (a + .0035 + j(.001)), ez - .017 + j(.002))], .0003, .00018)
        for q in range(4): d = .0085 + .0021 * q; surco([(s * (ex - .013), ez + d * .55), (s * ex, ez + d), (s * (ex + .013), ez + d * .72), (s * (ex + .019), ez + d * .2)], .00045, .00038)
        surco([(s * .0155, nz_ + .014), (s * .0235, nz_ + .006), (s * .0305, mz + .008), (s * (mx + .0105), mz - .004), (s * (mx + .011), mz - .016)], .0017, .0019, .45)     # surco nasogeniano
        surco([(s * .0215, nz_ + .016), (s * .0300, nz_ + .008), (s * .0365, mz + .008), (s * .0395, mz - .010)], .0009, .0007)
        surco([(s * (mx + .0005), mz - .001), (s * (mx + .0045), mz - .010), (s * (mx + .0050), mz - .021), (s * (mx + .002), mz - .032)], .0013, .0015)                    # marioneta
        surco([(s * (mx + .0055), mz - .003), (s * (mx + .0095), mz - .016), (s * (mx + .0085), mz - .030)], .0008, .0006)
        for q in range(15):                                      # mejilla: pliegues finos en diagonal
            a, z = rng.uniform(.034, .049), rng.uniform(mz - .022, ez - .024); l = rng.uniform(.010, .022); surco([(s * a, z), (s * (a - .0015 + j(.0015)), z - l * .5), (s * (a - .0045 + j(.002)), z - l)], .0005, .00028 + .0002 * rng.random())
        for q in range(8): a = .003 + .0031 * q + j(.0004); surco([(s * a, mz + .0025), (s * (a * 1.05), mz + .007), (s * (a * 1.12 + j(.0006)), mz + .0125 + j(.001))], .00042, .00052); surco([(s * a, mz - .003), (s * (a * 1.02), mz - .008), (s * (a * 1.03 + j(.0006)), mz - .0125 + j(.001))], .0004, .00042)
        for q in range(4): surco([(s * (.011 + .009 * q), L['ment_z'] - .010), (s * (.012 + .008 * q + j(.002)), L['ment_z'] - .035), (s * (.009 + .006 * q), L['ment_z'] - .062)], .0024, .0009, .5)
    surco([(-.013, L['ment_z'] + .0165), (0, L['ment_z'] + .0205), (.012, L['ment_z'] + .0170)], .0016, .0008)
    for i in range(5): z = L['ment_z'] - .014 - .0125 * i + j(.002); surco([(-.050, z + .010 + j(.002)), (-.02, z + j(.002)), (.015, z + j(.002)), (.050, z + .010 + j(.002))], .0009, .0008)
    cara = delante & (Z > L['ment_z'] - .01)
    h += AJ['bulto'] * (tem[0] * .00010 + tem[1] * .00022 + tem[2] * .00028) * (0.5 + 0.5 * cara)
    barb = np.exp(-(((X / .014) ** 2 + ((Z - L['ment_z'] - .010) / .010) ** 2))) * delante; h += AJ['bulto'] * barb * tem[0] * .0006
    print('TALLADO', round(time.time() - t_, 1))
    # color
    def lee(ruta): im = bpy.data.images.load(ruta); w = im.size[0]; a = np.empty(w * w * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(w, w, 4)[..., :3]; r = RES // w; return a, r, borroso(np.repeat(np.repeat(a, r, 0), r, 1)[y0:y1, x0:x1], 1)
    a, r, c = lee(L['tex'])
    lum = (lee(L['tex_pelo'])[2] if L.get('tex_pelo') else c) @ np.array([.3, .59, .11], np.float32);   # tex_pelo: piel de la que sale la zona de pelo (todas comparten UV)
    pelo = sm(.62, .50, borroso(lum, 26)) * (~(delante & (Z < ez + .045) & (np.abs(X) < .05))); piel_m = np.median(c[H_ & cara & (pelo < .05)], 0)
    np.save(fs[3], dict(m=pelo[::4, ::4].astype(np.float32), y0=y0, x0=x0), allow_pickle=True)
    liso = piel_m[None, None] * (1 + AJ['moteado'] * (.10 * tem[2][..., None] + .05 * tem[1][..., None])); c = c * (1 - pelo[..., None]) + liso * .96 * pelo[..., None]
    g = (c @ np.array([.3, .59, .11], np.float32))[..., None]; c = g + (c - g) * AJ['satura']; c *= np.array(AJ['tinte'], np.float32)
    dist = lambda x, z, sx, sz: np.exp(-(((np.abs(X) - x) / sx) ** 2 + ((Z - z) / sz) ** 2)) * delante
    roj = .55 * dist(0, nz_ + .004, .012, .010) + .35 * dist(.034, ez - .030, .016, .013) + .30 * dist(0, L['ment_z'] + .008, .014, .009) + .5 * dist(ex, ez - .006, .017, .0045); c *= 1 - AJ['rojez'] * roj[..., None] * np.array([.02, .20, .20], np.float32)
    ojer = .75 * dist(ex - .003, ez - .012, .017, .008) + .55 * dist(ex, ez + .008, .017, .007) + .45 * dist(ex - .014, ez + .001, .006, .008); c *= 1 - AJ['ojeras'] * ojer[..., None] * np.array([.34, .38, .26], np.float32)
    ven = np.abs(tem[1] + .4 * tem[0]); ven = np.exp(-(ven / .012) ** 2) * (dist(.032, ez - .028, .016, .014) + dist(0, nz_ + .004, .012, .009)); c *= 1 - AJ['venas'] * .22 * ven[..., None] * np.array([.1, 1, .9], np.float32)
    for q in range(AJ['manchas']):                                         # manchas de la edad
        lado = rng.choice((-1, 1)); x, z = rng.uniform(.004, .066) * lado, rng.choice((rng.uniform(ez + .03, ez + .085), rng.uniform(mz - .02, ez - .015), rng.uniform(ez - .03, ez + .04)))
        if abs(x) < .024 and z < ez + .03: continue
        ra = .0007 + .0028 * rng.random() ** 3; W = zona(x - ra * 3, x + ra * 3, z - ra * 3, z + ra * 3)
        if W is None: continue
        Xw, Zw = X[W], Z[W]; m = delante[W] & (np.abs(Xw - x) < ra * 3) & (np.abs(Zw - z) < ra * 3); cw = c[W]
        if m.any(): d = np.hypot(Xw[m] - x, (Zw[m] - z) * rng.uniform(.8, 1.3)) / ra + 1.1 * tem[0][W][m] + .8 * tem[1][W][m]; k = sm(1.15, .75, d) * rng.uniform(.10, .38); cw[m] *= 1 - k[:, None] * np.array([.30, .46, .58], np.float32)
    for q in range(AJ['pecas']):                                 # pecas: muchas, pequeñas y casi todas en nariz y pómulos
        x, z = rng.normal(0, .026), rng.normal(ez - .022, .015); ra = rng.uniform(.0003, .0009); W = zona(x - ra * 3, x + ra * 3, z - ra * 3, z + ra * 3)
        if W is None: continue
        Xw, Zw = X[W], Z[W]; m = delante[W] & (np.abs(Xw - x) < ra * 3) & (np.abs(Zw - z) < ra * 3)
        if m.any(): d = np.hypot(Xw[m] - x, Zw[m] - z) / ra + .7 * tem[0][W][m]; cw = c[W]; cw[m] *= 1 - (sm(1.2, .3, d) * rng.uniform(.08, .34))[:, None] * np.array([.30, .52, .62], np.float32)
    if AJ['tonos']:   # la piel nunca es de un solo color: manchas rojizas, amarillas y pálidas a varias escalas
        t1, t2, t3 = (borroso(ruido2(RES, e_, rng)[y0:y1, x0:x1] - .5, 2) for e_ in (46, 110, 260)); a1 = (t1 * .7 + t2 + t3 * .8)[..., None] * AJ['tonos']; c *= 1 + a1 * np.array([.10, -.22, -.26], np.float32); c *= 1 + AJ['tonos'] * (.16 * tem[0] + .10 * tem[1])[..., None]
    labio = np.exp(-((X / (mx * .95)) ** 6)) * np.exp(-(((Z - mz + .0005) / .0062) ** 4)) * delante
    if AJ['forma_labio']:   # forma de labio de verdad: (ancho, alto de arriba, alto de abajo) en metros, con el arco de Cupido y afinando hacia las comisuras
        ax, au, ad = AJ['forma_labio']; u_ = np.clip(1 - (X / ax) ** 2, 0, 1); al_ = np.where(Z > mz, au * u_ ** .75 * (1 - .20 * np.exp(-(X / .0032) ** 2)), ad * u_ ** .60) + .0009 * tem[2]; labio = sm(1.12, .80, np.abs(Z - mz) / (al_ + 1e-5)) * sm(0, .12, u_) * delante
    c = c * (1 - AJ['k_labio'] * labio[..., None]) + np.array(AJ['labio'], np.float32) * AJ['k_labio'] * labio[..., None]
    if AJ['rel_labio']: lin = ruido2(RES, 9, rng)[y0:y1, x0:x1]; est = np.abs(np.sin(X * 2600 + 5 * tem[2] + 3 * tem[1])) ** .5; h -= AJ['rel_labio'] * labio * (1 - est) * .00032; c *= 1 - AJ['rel_labio'] * (labio * (.30 * (1 - est) + .14 * lin))[..., None]   # estrías de los labios
    cav = np.clip(-h / .0011, 0, 1); c *= 1 - cav[..., None] * np.array([.28, .40, .42], np.float32); c *= 1 + .10 * np.clip(h / .0006, 0, 1)[..., None]; c *= (1 + AJ['moteado'] * (.10 * tem[0] + .08 * tem[2]))[..., None]
    if AJ['ceja'] or AJ['barba'] or AJ['cuero']:   # sombra del pelo en la piel: lo que hay debajo de cejas, barba y cuero cabelludo
        K = (ez - L['ment_z']) / .1089; u = np.clip((np.abs(X) / K - .0105) / .036, -.3, 1.3); zc = ez + K * (AJ['cj'][0] + AJ['cj'][1] * np.sin(np.pi / 2 * np.clip(u / .66, 0, 1)) - AJ['cj'][2] * np.clip((u - .66) / .34, 0, 2) ** 2); ce = np.exp(-((Z - zc) / (.0042 * K * (1.1 - .5 * np.clip(u, 0, 1)))) ** 2) * sm(-.10, .10, u) * sm(1.12, .75, u) * delante
        a_ = np.abs(X) / K; techo = mz + K * (-.004 + .034 * sm(.036, .066, a_)); ba = sm(.006, -.006, Z - techo) * sm(L['ment_z'] - .035 * K, L['ment_z'] - .010 * K, Z) * (Y < L['oreja_y'] + .004) + sm(.029, .022, a_) * sm(mz + .004 * K, mz + .009 * K, Z) * sm(nz_ - .001, nz_ - .008, Z) * delante; ba = np.clip(borroso(ba.astype(np.float32), 24), 0, 1) * (1 - labio)
        for k_, q_ in ((AJ['ceja'], ce), (AJ['barba'], ba), (AJ['cuero'], np.clip(borroso(pelo.astype(np.float32), 30), 0, 1))): q_ = (k_ * q_ * (1 + .5 * tem[0]))[..., None]; c = c * (1 - q_) + np.array(AJ['tono'], np.float32) * q_
    print('COLOR', round(time.time() - t_, 1))
    # datos: R = brillo (rugosidad), G = tamaño de poro, B = pelo
    rug = .47 + AJ['brillo'] - .13 * dist(0, ez + .045, .035, .02) - .15 * dist(0, nz_ + .006, .011, .016) - .10 * dist(.036, ez - .022, .013, .009) - .16 * labio - .10 * dist(ex, ez - .004, .016, .005) + .10 * cav + .12 * tem[1]
    poro = .35 + .65 * (dist(0, nz_ + .006, .017, .018) + dist(.025, ez - .028, .015, .014)) + .4 * barb; poro = poro * AJ['poros']
    def guarda(ruta, datos, flot=False, color=True):
        im2 = bpy.data.images.new(os.path.basename(ruta), RES, RES, alpha=False, float_buffer=flot); im2.colorspace_settings.name = 'sRGB' if color else 'Non-Color'; full = np.ones((RES, RES, 4), np.float32); full[..., :3] = datos; im2.pixels.foreach_set(full.ravel()); im2.filepath_raw = ruta; im2.file_format = 'OPEN_EXR' if flot else 'PNG'; im2.save(); bpy.data.images.remove(im2)
    todo = np.zeros((RES, RES, 3), np.float32); todo[y0:y1, x0:x1] = np.where(H_, h, 0)[..., None] / .002 * .5 + .5; todo[~hay] = .5; guarda(fs[0], todo, True, False)
    base_c = np.repeat(np.repeat(a, r, 0), r, 1); g = (base_c @ np.array([.3, .59, .11], np.float32))[..., None]; base_c = (g + (base_c - g) * AJ['satura']) * np.array(AJ['tinte'], np.float32); base_c[y0:y1, x0:x1] = np.where(H_[..., None], c, base_c[y0:y1, x0:x1]); guarda(fs[1], np.clip(base_c, 0, 1))
    todo[:] = (.47, .35, 0); todo[y0:y1, x0:x1] = np.where(H_[..., None], np.stack([rug, poro, pelo], -1), todo[y0:y1, x0:x1]); guarda(fs[2], np.clip(todo, 0, 1), color=False)
    print('MAPAS', round(time.time() - t_, 1)); return fs

# ================= materiales =================
def nodo(N, t, **k):
    n = N.new(t)
    for a, b in k.items():
        if a in n.inputs: n.inputs[a].default_value = b
        else: setattr(n, a, b)
    return n
def nuevo(nombre):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; m.use_fake_user = True; return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
def mat_piel(fs):
    m, N, L, b = nuevo('duena_piel'); uv = nodo(N, 'ShaderNodeUVMap')
    def tex(f, color): t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f, check_existing=True); t.image.colorspace_settings.name = 'sRGB' if color else 'Non-Color'; t.interpolation = 'Cubic'; L.new(uv.outputs[0], t.inputs[0]); return t
    col, alt, dat = tex(fs[1], True), tex(fs[0], False), tex(fs[2], False); sep = N.new('ShaderNodeSeparateColor'); L.new(dat.outputs[0], sep.inputs[0])
    # microrrelieve: poros y celdillas de la piel, en UV para que siga a la cara al moverse
    def vor(esc, modo): v = nodo(N, 'ShaderNodeTexVoronoi', feature=modo); v.inputs['Scale'].default_value = esc; L.new(dis.outputs[0], v.inputs['Vector']); return v
    nz = nodo(N, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 260; nz.inputs['Detail'].default_value = 4; L.new(uv.outputs[0], nz.inputs['Vector'])
    dis = nodo(N, 'ShaderNodeMixRGB', blend_type='LINEAR_LIGHT'); dis.inputs[0].default_value = .0016; L.new(uv.outputs[0], dis.inputs[1]); L.new(nz.outputs['Color'], dis.inputs[2])
    def mate(op, a, b_=None, c=None):
        n = nodo(N, 'ShaderNodeMath', operation=op)
        for i, x in enumerate((a, b_, c)):
            if x is None: continue
            if hasattr(x, 'links'): L.new(x, n.inputs[i])
            else: n.inputs[i].default_value = x
        return n.outputs[0]
    por = vor(620 * AJ['fino'], 'F1'); por = mate('SMOOTH_MIN' if False else 'MULTIPLY', mate('SUBTRACT', 1.0, mate('MINIMUM', mate('MULTIPLY', por.outputs['Distance'], 2.6), 1.0)), sep.outputs['Green'])
    cel = mate('MINIMUM', mate('MULTIPLY', vor(480 * AJ['fino'], 'DISTANCE_TO_EDGE').outputs['Distance'], 5.0), 1.0); cel2 = mate('MINIMUM', mate('MULTIPLY', vor(1250 * AJ['fino'], 'DISTANCE_TO_EDGE').outputs['Distance'], 5.0), 1.0)
    micro = mate('ADD', mate('MULTIPLY', cel, .000060 * AJ['celda']), mate('ADD', mate('MULTIPLY', cel2, .000028), mate('MULTIPLY', por, -.00016))); micro = mate('ADD', micro, mate('MULTIPLY', nz.outputs[0], .00006))
    b1 = nodo(N, 'ShaderNodeBump'); b1.inputs['Strength'].default_value = 1; b1.inputs['Distance'].default_value = 1.0; L.new(micro, b1.inputs['Height'])
    b2 = nodo(N, 'ShaderNodeBump'); b2.inputs['Strength'].default_value = .75; b2.inputs['Distance'].default_value = 1.0; L.new(mate('MULTIPLY', mate('SUBTRACT', alt.outputs[0], .5), .004), b2.inputs['Height']); L.new(b1.outputs[0], b2.inputs['Normal'])
    L.new(b2.outputs[0], b.inputs['Normal'])
    mc = nodo(N, 'ShaderNodeMixRGB', blend_type='MULTIPLY'); mc.inputs[0].default_value = .35 * AJ['celda']; L.new(col.outputs[0], mc.inputs[1]); cr = N.new('ShaderNodeCombineColor'); q = mate('ADD', mate('MULTIPLY', cel, .35), .65); L.new(q, cr.inputs[0]); L.new(mate('ADD', mate('MULTIPLY', cel, .5), .5), cr.inputs[1]); L.new(mate('ADD', mate('MULTIPLY', cel, .5), .5), cr.inputs[2]); L.new(cr.outputs[0], mc.inputs[2])
    at = nodo(N, 'ShaderNodeAttribute', attribute_name='dentro'); osc = nodo(N, 'ShaderNodeMixRGB'); osc.inputs[2].default_value = (.11, .028, .024, 1); L.new(at.outputs['Fac'], osc.inputs[0]); L.new(mc.outputs[0], osc.inputs[1])   # interior de la boca: carne oscura
    am = nodo(N, 'ShaderNodeAttribute', attribute_name='mano'); mu = am.outputs['Fac']
    def rui(esc, det=3, dis_=0.0): n = nodo(N, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = dis_; L.new(uv.outputs[0], n.inputs['Vector']); return n.outputs[0]
    ven = mate('MAXIMUM', mate('SUBTRACT', 1.0, mate('MULTIPLY', mate('ABSOLUTE', mate('SUBTRACT', rui(26, 1, .8), .5)), 16.0)), 0.0); man = mate('MINIMUM', mate('MAXIMUM', mate('MULTIPLY', mate('SUBTRACT', rui(75, 3), .60), 14.0), 0.0), 1.0); pli = rui(330, 5, 1.2)
    cm = nodo(N, 'ShaderNodeMixRGB', blend_type='MULTIPLY'); L.new(mu, cm.inputs[0]); L.new(osc.outputs[0], cm.inputs[1]); cc = N.new('ShaderNodeCombineColor')
    for q, (v_, m_) in enumerate(((.30, .30), (.20, .42), (.10, .52))): L.new(mate('MULTIPLY', mate('SUBTRACT', 1.0, mate('MULTIPLY', ven, v_)), mate('SUBTRACT', 1.0, mate('MULTIPLY', man, m_))), cc.inputs[q])
    L.new(cc.outputs[0], cm.inputs[2]); osc = cm; bm_ = nodo(N, 'ShaderNodeBump'); bm_.inputs['Distance'].default_value = 1.0; L.new(mate('MULTIPLY', mu, mate('ADD', mate('MULTIPLY', ven, .0011), mate('MULTIPLY', pli, .0014))), bm_.inputs['Height']); L.new(b2.outputs[0], bm_.inputs['Normal']); L.new(bm_.outputs[0], b.inputs['Normal'])
    L.new(osc.outputs[0], b.inputs['Base Color']); L.new(mate('SUBTRACT', 1.0, at.outputs['Fac']), b.inputs['Subsurface Weight']); L.new(mate('ADD', sep.outputs['Red'], mate('MULTIPLY', mate('SUBTRACT', 1.0, cel2), .10)), b.inputs['Roughness'])
    b.subsurface_method = 'RANDOM_WALK_SKIN'; b.inputs['Subsurface Radius'].default_value = (1.0, .33, .18); b.inputs['Subsurface Scale'].default_value = .0042; b.inputs['Subsurface Anisotropy'].default_value = .8; b.inputs['Subsurface IOR'].default_value = 1.4
    b.inputs['Specular IOR Level'].default_value = .45; b.inputs['Coat Weight'].default_value = .06; b.inputs['Coat Roughness'].default_value = .28
    return m
def mat_pelo(nombre='duena_pelo', claro=(.80, .78, .74), oscuro=(.30, .28, .26), mezcla=.30):
    m, N, L, b = nuevo(nombre); N.remove(b); h = nodo(N, 'ShaderNodeBsdfHairPrincipled'); h.parametrization = 'COLOR'; inf = N.new('ShaderNodeHairInfo'); rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (*oscuro, 1); rp.color_ramp.elements[1].color = (*claro, 1); rp.color_ramp.elements[1].position = mezcla
    L.new(inf.outputs['Random'], rp.inputs[0]); L.new(rp.outputs[0], h.inputs['Color']); h.inputs['Roughness'].default_value = .32; h.inputs['Radial Roughness'].default_value = .4; h.inputs['Random Roughness'].default_value = .3
    L.new(h.outputs[0], next(n for n in N if n.type == 'OUTPUT_MATERIAL').inputs[0]); return m

# ================= curvas (pelo, cejas, pelusa) =================
def curvas(nombre, H, radio, m, padre=None, punta=.15):
    """H: lista de arrays (n, 3) en metros."""
    c = bpy.data.hair_curves.new(nombre); c.add_curves([len(h) for h in H]); c.points.foreach_set('position', np.concatenate(H).astype(np.float32).ravel())
    ra = np.concatenate([(radio if np.isscalar(radio) else radio[i]) * (1 - (1 - punta) * np.linspace(0, 1, len(h)) ** 3) for i, h in enumerate(H)]).astype(np.float32)
    at = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', ra); c.materials.append(m); o = bpy.data.objects.new(nombre, c); bpy.context.scene.collection.objects.link(o); o['persona'] = 'duena'; return o

class Duena:
    def __init__(s, ropa=True, vello=True, chal=True):
        s.rig, s.base, s.P = cuerpo(); rb = s.rig.data.bones; co = coords(s.base); s.co = co
        g = s.base.vertex_groups['body'].index; s.enc = np.array([any(q.group == g for q in v.groups) for v in s.base.data.vertices]); cab = s.enc & (co[:, 2] > rb['jaw'].tail_local.z - .02)
        s.L = L = dict(esc=1.0, ojo=tuple(rb['eye.L'].head_local), boca_z=(rb['oris05'].tail_local.z + rb['oris05'].head_local.z) / 2 - .0005, nariz_z=rb['levator06.L'].head_local.z + .002, ment_z=rb['jaw'].tail_local.z, oreja_y=rb['jaw'].head_local.y + .0)
        L['boca_x'] = .0245; L['tex'] = os.path.join(LocationService.get_user_data(), 'skins', 'old_caucasian_female', 'old_lightskinned_female_diffuse.png')
        print('MARCAS', {k: v for k, v in L.items()}, 'alto', co[s.enc][:, 2].max())
        s.fs = mapas(s.base, L); s.piel = mat_piel(s.fs); s.base.data.materials.clear(); s.base.data.materials.append(s.piel)
        for p in s.base.data.polygons: p.use_smooth = True
        bv = BVHTree.FromPolygons([Vector(map(float, c)) for c in co], [tuple(p.vertices) for p in s.base.data.polygons if all(s.enc[i] and co[i][2] > L['ment_z'] - .02 for i in p.vertices)]); den = np.zeros(len(co), np.float32); lab = float(min(co[s.enc & (np.abs(co[:, 0]) < .004) & (np.abs(co[:, 2] - L['boca_z']) < .012)][:, 1]))
        for i in np.nonzero(s.enc & (np.abs(co[:, 0]) < .036) & (np.abs(co[:, 2] - L['boca_z']) < .034) & (co[:, 1] > lab + .003))[0]:   # dentro = tapado por los labios vistos de frente
            q = Vector(map(float, co[i])); den[i] = float(bv.ray_cast(q - V(0, .0012, 0), V(0, -1, 0), .08)[0] is not None and abs(q.z - L['boca_z']) < .030 and q.z < L['nariz_z'] + .002)
        d_ = s.base.data.attributes.new('dentro', 'FLOAT', 'POINT'); d_.data.foreach_set('value', den); d_ = s.base.data.attributes.new('mano', 'FLOAT', 'POINT'); d_.data.foreach_set('value', sm(.30, .36, np.abs(co[:, 0])).astype(np.float32)); print('DENTRO', int(den.sum()))
        s._malla(); s._ojos(); s._pelo(); s._cejas()
        if vello: s._vello()
        s._pendientes()
        if ropa: s._ropa()
        if ropa and chal: s._chal()
    # ---------- subdivisión y relieve reales de la cara ----------
    def _malla(s):
        b = s.base; me = b.data; su = next(m for m in b.modifiers if m.type == 'SUBSURF'); su.levels = 0; su.render_levels = 4
        g = b.vertex_groups.new(name='visible'); idx = [int(i) for i in np.nonzero(s.enc & ((s.co[:, 2] > 1.19) & (np.abs(s.co[:, 0]) < .15) | (np.abs(s.co[:, 0]) > .42)))[0]]; g.add(idx, 1, 'REPLACE'); s.visible = set(idx)
        mk = b.modifiers.new('solo_visible', 'MASK'); mk.vertex_group = 'visible'; mk.threshold = .5; b.modifiers.move(len(b.modifiers) - 1, 1)
        t = bpy.data.textures.new('altura', 'IMAGE'); t.image = bpy.data.images.load(s.fs[0], check_existing=True); t.image.colorspace_settings.name = 'Non-Color'; t.extension = 'EXTEND'
        d = b.modifiers.new('arrugas', 'DISPLACE'); d.texture = t; d.texture_coords = 'UV'; d.mid_level = .5; d.strength = .004 * .75
    def hueso(s, o, n):   # cuelga un objeto del hueso sin moverlo de su sitio en reposo
        o.parent = s.rig; o.parent_type = 'BONE'; o.parent_bone = n; b = s.rig.data.bones[n]; o.matrix_parent_inverse = (b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted(); return o
    # ---------- ojos: globo con iris hundido y córnea aparte ----------
    def _ojos(s):
        v = np.array([tuple(q.co) for q in s.P['high-poly'].data.vertices]); s.P['high-poly'].hide_render = True; s.P['high-poly'].hide_set(True); s.ojo = {}
        m, N, L, b = nuevo('duena_globo'); tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0]); cb = N.new('ShaderNodeCombineXYZ'); L.new(sep.outputs[0], cb.inputs[0]); L.new(sep.outputs[2], cb.inputs[1]); le = nodo(N, 'ShaderNodeVectorMath', operation='LENGTH'); L.new(cb.outputs[0], le.inputs[0])
        def mate(op, a, c=None):
            n = nodo(N, 'ShaderNodeMath', operation=op)
            for i, x in enumerate((a, c)):
                if x is None: continue
                if hasattr(x, 'links'): L.new(x, n.inputs[i])
                else: n.inputs[i].default_value = x
            return n.outputs[0]
        ang = mate('ARCTAN2', sep.outputs[2], sep.outputs[0]); pol = N.new('ShaderNodeCombineXYZ'); L.new(mate('MULTIPLY', ang, 9.0), pol.inputs[0]); L.new(mate('MULTIPLY', le.outputs['Value'], 260.0), pol.inputs[1]); fib = nodo(N, 'ShaderNodeTexNoise'); fib.inputs['Scale'].default_value = 1.6; fib.inputs['Detail'].default_value = 6; L.new(pol.outputs[0], fib.inputs['Vector'])
        r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; R0 = .0128
        for i, (p, c) in enumerate(((0, (.004, .004, .005)), (.0021, (.004, .004, .005)), (.0024, (.16, .15, .12)), (.0036, (.30, .34, .36)), (.0050, (.24, .30, .35)), (.0056, (.30, .34, .37)), (.0061, (.46, .47, .46)), (.0070, (.70, .64, .57)), (R0, (.62, .42, .36)))):
            x = e[i] if i < 2 else e.new(min(1, p / R0)); x.position = min(1, p / R0); x.color = (*c, 1)
        L.new(mate('DIVIDE', mate('ADD', le.outputs['Value'], mate('MULTIPLY', mate('SUBTRACT', fib.outputs[0], .5), .0009)), R0), r.inputs[0])
        ve = nodo(N, 'ShaderNodeTexNoise'); ve.inputs['Scale'].default_value = 330; ve.inputs['Detail'].default_value = 5; ve.inputs['Distortion'].default_value = 1.6; L.new(tc.outputs['Object'], ve.inputs['Vector']); hil = mate('SUBTRACT', 1.0, mate('MINIMUM', mate('MULTIPLY', mate('ABSOLUTE', mate('SUBTRACT', ve.outputs[0], .5)), 34.0), 1.0))
        fuera = mate('MINIMUM', mate('MAXIMUM', mate('MULTIPLY', mate('SUBTRACT', le.outputs['Value'], .0068), 260.0), 0.0), 1.0); mx = nodo(N, 'ShaderNodeMixRGB'); mx.inputs[2].default_value = (.42, .06, .04, 1); L.new(mate('MULTIPLY', mate('MULTIPLY', hil, fuera), .75), mx.inputs[0]); L.new(r.outputs[0], mx.inputs[1])
        fm = nodo(N, 'ShaderNodeMixRGB', blend_type='MULTIPLY'); L.new(mate('MULTIPLY', mate('SUBTRACT', 1.0, fuera), .8), fm.inputs[0]); L.new(mx.outputs[0], fm.inputs[1]); fr = N.new('ShaderNodeValToRGB'); fr.color_ramp.elements[0].position = .32; fr.color_ramp.elements[0].color = (.32, .32, .32, 1); fr.color_ramp.elements[1].position = .68; fr.color_ramp.elements[1].color = (1.35, 1.35, 1.35, 1); L.new(fib.outputs[0], fr.inputs[0]); L.new(fr.outputs[0], fm.inputs[2])
        L.new(fm.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .5; b.inputs['Subsurface Weight'].default_value = .35; b.inputs['Subsurface Scale'].default_value = .0015; m_globo = m
        m, N, L, b = nuevo('duena_cornea'); b.inputs['Transmission Weight'].default_value = 1; b.inputs['IOR'].default_value = 1.34; b.inputs['Roughness'].default_value = .015; b.inputs['Base Color'].default_value = (1, 1, 1, 1); tr = N.new('ShaderNodeBsdfTransparent'); lp = N.new('ShaderNodeLightPath'); mi = N.new('ShaderNodeMixShader'); L.new(mate2(N, L, lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray']), mi.inputs[0]); L.new(b.outputs[0], mi.inputs[1]); L.new(tr.outputs[0], mi.inputs[2]); L.new(mi.outputs[0], next(n for n in N if n.type == 'OUTPUT_MATERIAL').inputs[0]); m_cor = m
        nb = nodo(N, 'ShaderNodeTexNoise'); nb.inputs['Scale'].default_value = 420; bu = nodo(N, 'ShaderNodeBump'); bu.inputs['Distance'].default_value = .00004; L.new(nb.outputs[0], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal'])
        for l, sg in (('L', 1), ('R', -1)):
            w = v[v[:, 0] * sg > 0]; lo, hi = w.min(0), w.max(0); c = Vector(((lo[0] + hi[0]) / 2, (hi[1] + lo[1]) / 2, (lo[2] + hi[2]) / 2)); R = float((hi[0] - lo[0] + hi[2] - lo[2]) / 4); c.y = float(lo[1]) + R + .0009; ctrl = bpy.data.objects.new(f'ojo_{l}', None); bpy.context.scene.collection.objects.link(ctrl); ctrl.location = c; s.hueso(ctrl, 'head'); s.ojo[l] = ctrl; ke = R / .014365 if AJ['iris_rel'] else 1.; R /= ke; ctrl.scale = (ke,) * 3; print('OJO', l, c[:], 'R', R, 'dy', hi[1] - lo[1])
            for tipo, mm in (('globo', m_globo), ('cornea', m_cor)):
                bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=64, radius=1.0)
                for q in bm.verts:
                    d = Vector((q.co.x, -q.co.z, q.co.y)); rr = math.hypot(d.x, d.z) * R   # polo hacia -Y
                    if tipo == 'globo': p = d * R; p.y = p.y if d.y > 0 or rr > .0062 else -math.sqrt(max(0, R * R - .0062 ** 2)) + .0011 * (1 - (rr / .0062) ** 2) * (1 if rr < .0062 else 0) + (.0002 if rr < .0022 else 0)
                    else: p = d * (R + .00012); p.y -= .0011 * math.exp(-(rr / .0052) ** 4) if d.y < 0 else 0
                    q.co = p
                me = bpy.data.meshes.new(tipo); bm.to_mesh(me); bm.free(); me.materials.append(mm); o = bpy.data.objects.new(f'{tipo}_{l}', me); bpy.context.scene.collection.objects.link(o); o.parent = ctrl; o['persona'] = 'duena'
                for q in me.polygons: q.use_smooth = True
        m, N, L, b = nuevo('duena_pestana'); p = s.P['eyelashes']; im = next((n.image for n in p.data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE'), None)
        if im: t = N.new('ShaderNodeTexImage'); t.image = im; L.new(mate2(N, L, t.outputs['Alpha'], .55, 'MULTIPLY'), b.inputs['Alpha'])
        b.inputs['Base Color'].default_value = (.10, .08, .065, 1); b.inputs['Roughness'].default_value = .5; p.data.materials.clear(); p.data.materials.append(m)
        m, N, L, b = nuevo('duena_lengua'); b.inputs['Base Color'].default_value = (.085, .022, .020, 1); b.inputs['Roughness'].default_value = .22; b.inputs['Coat Weight'].default_value = .5; s.P['tongue'].data.materials.clear(); s.P['tongue'].data.materials.append(m)
        m, N, L, b = nuevo('duena_diente'); nz = nodo(N, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 160; rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (.24, .15, .07, 1); rp.color_ramp.elements[1].color = (.50, .40, .24, 1); L.new(nz.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .28; b.inputs['Subsurface Weight'].default_value = .3; b.inputs['Subsurface Scale'].default_value = .002; s.P['teeth'].data.materials.clear(); s.P['teeth'].data.materials.append(m)
    # ---------- pelo cano recogido en un moño bajo, con mechones sueltos ----------
    def raices(s, n, rng, prueba):
        me = s.base.data; me.calc_loop_triangles(); uv = me.uv_layers.active.data; T = [t for t in me.loop_triangles if all(s.enc[i] for i in t.vertices) and min(s.co[i][2] for i in t.vertices) > s.L['ment_z'] - .03]
        A = np.array([[s.co[i] for i in t.vertices] for t in T]); U = np.array([[tuple(uv[l].uv) for l in t.loops] for t in T]); ar = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1); nn = np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-12
        i = rng.choice(len(T), n, p=ar / ar.sum()); a, b = rng.random((2, n)); k = a + b > 1; a[k], b[k] = 1 - a[k], 1 - b[k]; P = A[i, 0] + a[:, None] * (A[i, 1] - A[i, 0]) + b[:, None] * (A[i, 2] - A[i, 0]); u = U[i, 0] + a[:, None] * (U[i, 1] - U[i, 0]) + b[:, None] * (U[i, 2] - U[i, 0]); ok = prueba(P, u, nn[i], rng); return P[ok], nn[i][ok]
    def _pelo(s):
        rng = np.random.default_rng(3); D = np.load(s.fs[3], allow_pickle=True).item(); M = D['m']
        def en_pelo(P, u, n, r):
            y = np.clip(((u[:, 1] * RES - D['y0']) / 4).astype(int), 0, M.shape[0] - 1); x = np.clip(((u[:, 0] * RES - D['x0']) / 4).astype(int), 0, M.shape[1] - 1)
            a = np.abs(P[:, 0]); lin = s.L['ojo'][2] + .073 - .020 * sm(.022, .062, a) + .004 * r.normal(0, 1, len(P)); sien = (a > .058) & (P[:, 2] > s.L['ojo'][2] + .004 * r.normal(0, 1, len(P))) & (P[:, 1] > s.L['oreja_y'] - .030 + .006 * r.normal(0, 1, len(P))) & (P[:, 1] < s.L['oreja_y'] + .01)
            return (M[y, x] > .25 + .6 * r.random(len(P))) | (P[:, 2] > lin) | sien
        P, Nn = s.raices(90000, rng, en_pelo); P = P[:30000]; Nn = Nn[:30000]; print('PELO', len(P), 'x', np.abs(P[:, 0]).max(), 'y', P[:, 1].min(), P[:, 1].max(), 'z', P[:, 2].min(), P[:, 2].max())
        cab = s.enc & (s.co[:, 2] > s.L['ment_z'] - .06); faces = [tuple(p.vertices) for p in s.base.data.polygons if all(cab[i] for i in p.vertices)]; bvh = BVHTree.FromPolygons([Vector(map(float, c)) for c in s.co], faces); s.bvh = bvh
        ez = s.L['ojo'][2]; C = np.array([0, P[:, 1].mean() + .0, ez + .022]); moño_d = np.array([0, 1, -.10]); moño_d /= np.linalg.norm(moño_d)
        def radio(d): h = bvh.ray_cast(Vector(C) + Vector(d) * .14, Vector(-d), .14); return .14 - h[3] if h[0] else .09
        Rb = radio(moño_d); Bc = C + moño_d * (Rb + .016); s.moño = Bc
        cl = P[rng.choice(len(P), 420, replace=False)]; kd = KDTree(len(cl)); [kd.insert(c, i) for i, c in enumerate(cl)]; kd.balance(); H = []; nu = 15
        cn = rng.normal(0, 1, (len(cl), 4))
        fh = os.path.join(CACHE, 'pelo_%s.npy' % clave_rasgos()); hecho = os.path.exists(fh) and not os.environ.get('REPELO')
        for p in (() if hecho else P):
            ci = kd.find(p)[1]; q = p + (cl[ci] - p) * .0; d0 = q - C; d0 /= np.linalg.norm(d0); dc = cl[ci] - C; dc /= np.linalg.norm(dc); cap = rng.random() ** 1.5; w = rng.normal(0, 1, 3); L_ = []
            om = math.acos(np.clip(d0 @ moño_d, -1, 1)); omc = math.acos(np.clip(dc @ moño_d, -1, 1))
            for j in range(nu):
                u = j / (nu - 1); u2 = u * .97; a = (math.sin((1 - u2) * om) * d0 + math.sin(u2 * om) * moño_d) / max(1e-4, math.sin(om)); b = (math.sin((1 - u2) * omc) * dc + math.sin(u2 * omc) * moño_d) / max(1e-4, math.sin(omc)); k = .62 * sm(0, .35, u); d = a * (1 - k) + b * k; d[2] -= .10 * math.sin(math.pi * u) * abs(d0[0]) * 1.4; d /= np.linalg.norm(d)
                if j == 0: L_.append(p - Nn[0] * 0); continue
                r = radio(d) + .0012 + (.0035 + .0105 * cap + .0016 * cn[ci][0]) * math.sin(math.pi * min(1, u * 1.05 + .06)) ** .6; L_.append(C + d * r + (w * .0009 + cn[ci][1:] * .0012) * math.sin(math.pi * u))
            # vuelta del moño
            f0 = rng.uniform(0, 2 * math.pi); mi = .0115 * math.sqrt(rng.random()); fm = rng.uniform(0, 2 * math.pi); vueltas = rng.uniform(.8, 1.5); ex_ = np.array([1, 0, 0]); ez_ = np.cross(ex_, moño_d); prev = L_[-1]; f0 = math.atan2((prev - C) @ ez_, (prev - C) @ ex_ + 1e-9)
            for j in range(1, 15): u = j / 14; f = f0 + u * vueltas * 2 * math.pi; mr = .0165 - .004 * u; L_.append(Bc + (ex_ * math.cos(f) + ez_ * math.sin(f)) * (mr + mi * math.cos(fm + 3 * u)) + moño_d * mi * math.sin(fm + 3 * u) * 1.1 + rng.normal(0, .0003, 3))
            H.append(np.array(L_))
        if hecho: H = list(np.load(fh))
        else: np.save(fh, np.array(H, np.float32))
        m = mat_pelo(); s.pelo = [s.hueso(curvas('duena_pelo', H, .000050, m), 'head')]
        # pelos sueltos: electrizados sobre la cabeza y mechones en sienes y nuca
        S = []
        for i in rng.choice(len(P), 900, replace=False):
            p = P[i]; d0 = (p - C) / np.linalg.norm(p - C); l = rng.uniform(.012, .055); t = moño_d * .8 + rng.normal(0, .5, 3) + d0 * rng.uniform(.25, .9); t /= np.linalg.norm(t); q = p + d0 * .004; g = [p]
            for j in range(1, 9): t = t + rng.normal(0, .16, 3) + np.array([0, 0, -.05 * j]) * .7; t /= np.linalg.norm(t); q = q + t * l / 8; g.append(q.copy())
            S.append(np.array(g))
        borde = P[(np.abs(P[:, 0]) > .045) & (P[:, 1] < np.percentile(P[:, 1], 22))]
        for k in range(26):
            c = borde[rng.integers(len(borde))]; l = rng.uniform(.05, .17); ph = rng.uniform(0, 6.28); amp = rng.uniform(.003, .010); fr = rng.uniform(1.0, 2.4); sg = np.sign(c[0]); sal = rng.uniform(.004, .014)
            for w in range(int(rng.integers(3, 16))):
                p = c + rng.normal(0, .0028, 3); a = rng.normal(0, .0016, 3); g = []; le = l * rng.uniform(.75, 1.05)
                for j in range(16): u = j / 15; g.append(p + np.array([sg * (sal * math.sin(min(1, u * 2.5) * math.pi / 2)) + amp * math.sin(ph + fr * u * 6.28) * u, -.006 * math.sin(u * 2.2) + amp * .8 * math.cos(ph + fr * u * 6.28) * u, -le * u ** 1.15 + .004 * math.sin(u * 3.1)]) + a * (.4 + 1.8 * u))
                S.append(np.array(g))
        s.pelo.append(s.hueso(curvas('duena_sueltos', S, .000036, m), 'head'))
    def _cejas(s):
        rng = np.random.default_rng(5); ex, _, ez = s.L['ojo']; H = []
        for sg in (-1, 1):
            for k in range(170):
                u = rng.random(); x = sg * (.0105 + .036 * u); z = ez + .0165 + .0055 * math.sin(math.pi * min(1, u * 1.15)) - .006 * u ** 2 + rng.normal(0, .0016 * (1 - .5 * u)); h = s.bvh.ray_cast(V(x, -.4, z), V(0, 1, 0), .5)
                if not h[0]: continue
                p, n = np.array(h[0]), np.array(h[1]); n = n if n[1] < 0 else -n; t = np.array([sg * (.35 + .8 * u), 0, .75 - 1.25 * u]) + rng.normal(0, .22, 3); t -= n * (t @ n); t /= np.linalg.norm(t); l = rng.uniform(.0045, .0105); g = [p + t * l * w + n * (.0009 * math.sin(w * 2.6) + .0011 * w) - np.array([0, 0, .0016 * w * w]) for w in np.linspace(0, 1, 7)]; H.append(np.array(g))
        s.cejas = s.hueso(curvas('duena_cejas', H, .000045, mat_pelo('duena_ceja', (.50, .47, .43), (.05, .04, .035), .8), punta=.1), 'head')
    def _vello(s):
        rng = np.random.default_rng(6); D = np.load(s.fs[3], allow_pickle=True).item(); mz, ez = s.L['boca_z'], s.L['ojo'][2]
        for nom, cond in (('head', lambda P: P[:, 2] > mz + .004), ('jaw', lambda P: P[:, 2] <= mz - .008)):
            P, n = s.raices(26000, rng, lambda P, u, n, r: cond(P) & (P[:, 1] < s.L['oreja_y'] + .01) & (P[:, 2] > s.L['ment_z'] - .012) & ((np.abs(np.abs(P[:, 0]) - s.L['ojo'][0]) > .019) | (np.abs(P[:, 2] - ez) > .013)) & (np.abs(P[:, 0]) + 0 * u[:, 0] < .09) & ((np.abs(P[:, 0]) > .034) | (P[:, 2] > s.L['nariz_z'] + .004) | (P[:, 2] < mz - .020))); H = []
            for p, q in zip(P, n):
                q = q if q @ (p - np.array([0, -.06, ez])) > 0 else -q; t = np.array([.25 * np.sign(p[0]), .25, -1.0]) + rng.normal(0, .25, 3); t -= q * (t @ q); t /= np.linalg.norm(t); l = rng.uniform(.0010, .0028); H.append(np.array([p + t * l * w * .8 + q * l * .55 * math.sin(w * 1.9) for w in (0, .35, .7, 1)]))
            s.hueso(curvas('duena_vello', H, .0000085, mat_pelo('duena_vello', (.85, .82, .76), (.7, .66, .6), .5), punta=.2), nom)
    def _pendientes(s):
        m, N, L, b = nuevo('duena_oro'); b.inputs['Base Color'].default_value = (.62, .42, .18, 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .28; n, N2, L2, b2 = nuevo('duena_perla'); b2.inputs['Base Color'].default_value = (.72, .68, .60, 1); b2.inputs['Roughness'].default_value = .18; b2.inputs['Coat Weight'].default_value = .6
        for sg in (-1, 1):
            q = s.co[s.enc & (s.co[:, 0] * sg > .055) & (s.co[:, 2] > s.L['nariz_z'] - .03) & (s.co[:, 2] < s.L['ojo'][2]) & (np.abs(s.co[:, 1] - s.L['oreja_y']) < .03)]; fu = q[np.abs(q[:, 0]) > np.abs(q[:, 0]).max() - .012]; lo = fu[np.argmin(fu[:, 2])]; print('LOBULO', sg, lo)
            for r_, z, mm, nom in ((.0016, .0035, m, 'aro'), (.0034, -.0035, n, 'perla')):
                bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r_, location=(float(lo[0]) + sg * .0012, float(lo[1]) - .001, float(lo[2]) + z)); o = bpy.context.object; o.name = f'duena_{nom}_{sg}'; o.data.materials.append(mm); o['persona'] = 'duena'; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; s.hueso(o, 'head')
    # ---------- rebeca de punto ----------
    def _ropa(s):
        b = s.base; me = b.data; cz = s.L['ment_z']; co = s.co; ca = [p for p in me.polygons if all(s.enc[i] for i in p.vertices)]
        def cuello(x, y, sube=0): return cz - .036 + sube + .030 * float(sm(-.10, .02, y)) - .012 * math.exp(-(x / .03) ** 2) * (y < -.05)
        wb = s.rig.data.bones['wrist.L'].head_local; eb = (wb - s.rig.data.bones['lowerarm01.L'].head_local).normalized(); fuera = lambda c: (abs(c[0]) - wb.x) * eb.x + (c[1] - wb.y) * eb.y + (c[2] - wb.z) * eb.z; caras = [p for p in ca if all(co[i][2] < cuello(co[i][0], co[i][1], .012) and (abs(co[i][0]) < .25 or fuera(co[i]) < .004) and co[i][2] > .55 for i in p.vertices)]
        us = sorted({i for p in caras for i in p.vertices}); mp = {v: k for k, v in enumerate(us)}; m2 = bpy.data.meshes.new('duena_rebeca'); m2.from_pydata([tuple(map(float, co[i])) for i in us], [], [[mp[i] for i in p.vertices] for p in caras]); m2.update(); o = bpy.data.objects.new('duena_rebeca', m2); bpy.context.scene.collection.objects.link(o); o['persona'] = 'duena'
        nom = {g.index: g.name for g in b.vertex_groups if g.name in s.rig.data.bones}; gs = {}
        for v, k in mp.items():
            for q in me.vertices[v].groups:
                if q.group not in nom: continue
                n_ = nom[q.group]; n_ = 'lowerarm02.' + n_[-1] if n_.startswith(('wrist', 'metacarpal', 'finger')) else n_
                if n_ not in gs: gs[n_] = o.vertex_groups.new(name=n_)
                gs[n_].add([k], q.weight, 'ADD')
        bm = bmesh.new(); bm.from_mesh(m2)
        for _ in range(9): bmesh.ops.smooth_vert(bm, verts=[v for v in bm.verts if not v.is_boundary], factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        bm.normal_update()
        for v in bm.verts: pu_ = float(sm(-.05, -.01, fuera(v.co))) if abs(v.co.x) > .25 else 0; h = (1 - pu_) * noise.noise(v.co * 9) * .006 + noise.noise(V(v.co.x * 16, v.co.y * 16, v.co.z * 5)) * .006; k = float(sm(-.004, -.055, v.co.z - cuello(v.co.x, v.co.y, .012))) if abs(v.co.x) < .12 else 1.0; v.co += v.normal * (lerp(lerp(.0015, .013, k) + h * k, .0075, pu_))
        bm.to_mesh(m2); bm.free()
        for p in m2.polygons: p.use_smooth = True
        o.parent = s.rig; a = o.modifiers.new('arm', 'ARMATURE'); a.object = s.rig; so = o.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = .0055; so.offset = -1; so.use_rim = True; su = o.modifiers.new('sub', 'SUBSURF'); su.levels = 0; su.render_levels = 3
        m, N, L, bs = nuevo('duena_punto'); tc = N.new('ShaderNodeTexCoord'); mp_ = N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp_.inputs[0])
        def onda(eje, esc, dist=0): w = nodo(N, 'ShaderNodeTexWave', bands_direction=eje, wave_profile='SIN'); w.inputs['Scale'].default_value = esc; w.inputs['Distortion'].default_value = dist; w.inputs['Detail'].default_value = 1; L.new(mp_.outputs[0], w.inputs[0]); return w.outputs['Fac']
        col, fil = onda('X', 88, .7), onda('Z', 135, 1.1); mu = nodo(N, 'ShaderNodeMath', operation='MULTIPLY'); L.new(col, mu.inputs[0]); L.new(fil, mu.inputs[1]); nz = nodo(N, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 700; nz.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], nz.inputs[0]); ad = nodo(N, 'ShaderNodeMath', operation='MULTIPLY_ADD'); L.new(nz.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .35; L.new(mu.outputs[0], ad.inputs[2])
        bu = nodo(N, 'ShaderNodeBump'); bu.inputs['Strength'].default_value = 1; bu.inputs['Distance'].default_value = .0009; L.new(ad.outputs[0], bu.inputs['Height']); L.new(bu.outputs[0], bs.inputs['Normal']); rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (.012, .011, .013, 1); rp.color_ramp.elements[1].color = (.075, .066, .066, 1); L.new(ad.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .95; bs.inputs['Sheen Weight'].default_value = .35; bs.inputs['Sheen Roughness'].default_value = .5; m2.materials.append(m); s.rebeca = o
        na, nr, tubo = 240, 14, []; eje = V(0, s.rig.data.bones['neck02'].head_local.y, 0); piel = BVHTree.FromPolygons([Vector(map(float, c)) for c in co], [tuple(p.vertices) for p in ca if all(co[i][2] > cz - .14 for i in p.vertices)])
        cm = bpy.data.meshes.new('duena_cuello'); pts = []
        for i in range(na):
            a_ = 2 * math.pi * i / na; d = V(math.sin(a_), -math.cos(a_), 0); y = eje.y - .05 * math.cos(a_); z0 = cuello(.05 * math.sin(a_), y) - .012
            for k in range(nr):
                u = k / (nr - 1); z = z0 + .034 * u; h = piel.ray_cast(V(0, eje.y, z) + d * .16, -d, .16); rr = min(.075, .16 - h[3]) if h[0] else .06; pts.append((d, z, rr, u))
        R_ = np.array([q[2] for q in pts]).reshape(na, nr)
        for _ in range(10): R_ = (np.roll(R_, 1, 0) + 2 * R_ + np.roll(R_, -1, 0)) / 4
        vs = []
        for i in range(na):
            for k in range(nr): d, z, _, u = pts[i * nr + k]; q = V(0, eje.y, z) + d * (float(R_[i, k]) + .0045 + .0035 * math.sin(math.pi * u) + .0011 * math.cos(2 * math.pi * i / 4) + .0015 * noise.noise(V(i * .05, u * 2, 3))); q.z += .002 * noise.noise(V(i * .04, 7, 0)); vs.append(q)
        cm.from_pydata([tuple(q) for q in vs], [], [(i * nr + k, ((i + 1) % na) * nr + k, ((i + 1) % na) * nr + k + 1, i * nr + k + 1) for i in range(na) for k in range(nr - 1)]); cm.materials.append(m)
        for q in cm.polygons: q.use_smooth = True
        cu = bpy.data.objects.new('duena_cuello', cm); bpy.context.scene.collection.objects.link(cu); cu['persona'] = 'duena'; so = cu.modifiers.new('g', 'SOLIDIFY'); so.thickness = .004; so.offset = 0; su = cu.modifiers.new('s', 'SUBSURF'); su.levels = 0; su.render_levels = 1; s.hueso(cu, 'spine01')
    # ---------- falda larga y chal de lana, ajustados al cuerpo ya posado ----------
    def _chal(s):
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bv = BVHTree.FromObject(s.rebeca, dg); ye = -.02; cz = s.L['ment_z']; na = 180; ax = [2 * math.pi * i / na for i in range(na)]
        def perfil(zs, holgura, vuelo):
            R = np.zeros((len(zs), na))
            for j, z in enumerate(zs):
                for i, a in enumerate(ax):
                    d = V(math.sin(a), -math.cos(a), 0); h = bv.ray_cast(V(0, ye, z) + d * .6, -d, .6); R[j, i] = .6 - h[3] if h[0] else 0
                k = R[j].copy()
                for q in range(-9, 10): k = np.maximum(k, np.roll(R[j], q) * math.cos(abs(q) * math.pi / na * 1.2))   # tela tensa: no se mete en los huecos
                for _ in range(14): k = (np.roll(k, 1) + 2 * k + np.roll(k, -1)) / 4
                R[j] = k + holgura
                if j: R[j] = np.maximum(R[j], R[j - 1] + vuelo * (zs[j - 1] - z))
            return R
        def malla(nombre, zs, R, pl, amp, m, grosor, cae=None):
            vs = []; fs = []; n = len(zs)
            for j, z in enumerate(zs):
                u = j / (n - 1)
                for i, a in enumerate(ax): f = amp * u ** 1.3 * (math.sin(a * pl + 2.2 * math.sin(a * 2 + 1)) + .6 * noise.noise(V(math.sin(a) * 3, math.cos(a) * 3, z * 2.2))); r_ = R[j, i] + f + amp * .6 * u; vs.append((math.sin(a) * r_, ye - math.cos(a) * r_, z + (cae(a, u) if cae else 0)))
            for j in range(n - 1): fs += [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for i in range(na)]
            me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(nombre, me); bpy.context.scene.collection.objects.link(o); o['persona'] = 'duena'
            for q in me.polygons: q.use_smooth = True
            so = o.modifiers.new('g', 'SOLIDIFY'); so.thickness = grosor; so.offset = 1; su = o.modifiers.new('s', 'SUBSURF'); su.levels = 0; su.render_levels = 1; return o
        def tela(nombre, c1, c2, esc, prof, urdimbre=True):
            m, N, L, b = nuevo(nombre); tc = N.new('ShaderNodeTexCoord'); wa = nodo(N, 'ShaderNodeTexNoise'); wa.inputs['Scale'].default_value = esc; wa.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], wa.inputs[0]); w2 = nodo(N, 'ShaderNodeTexWave', bands_direction='DIAGONAL'); w2.inputs['Scale'].default_value = esc * .28; w2.inputs['Distortion'].default_value = 2.5; L.new(tc.outputs['Object'], w2.inputs[0]); mu = mate2(N, L, wa.outputs[0], w2.outputs['Fac'], 'MULTIPLY')
            r_ = N.new('ShaderNodeValToRGB'); r_.color_ramp.elements[0].color = (*c1, 1); r_.color_ramp.elements[1].color = (*c2, 1); r_.color_ramp.elements[1].position = .6; L.new(mu, r_.inputs[0]); L.new(r_.outputs[0], b.inputs['Base Color']); bu = nodo(N, 'ShaderNodeBump'); bu.inputs['Distance'].default_value = prof; L.new(mu, bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .95; b.inputs['Sheen Weight'].default_value = .4; return m
        z1 = [cz - .315 - .035 * j for j in range(27)]; el = np.array([1 / math.hypot(math.sin(a) / .205, math.cos(a) / .165) for a in ax]); Rf = np.minimum(perfil(z1, .012, .02), el[None]) + np.linspace(0, .055, len(z1))[:, None]; fa = malla('duena_falda', z1, Rf, 13, .022, tela('duena_tela', (.012, .011, .012), (.045, .040, .040), 900, .0004), .003); s.hueso(fa, 'spine05')
        z2 = [cz - .125 - .018 * j for j in range(17)]; R = perfil(z2, .010, .0); e2 = np.array([1 / math.hypot(math.sin(a) / .186, math.cos(a) / .180) for a in ax]); R = np.minimum(R, e2[None] + np.linspace(0, .045, len(z2))[:, None])   # hombros caídos de anciana: los brazos no ensanchan el chal
        for o_ in (s.base, s.rebeca):   # lo que quedaría fuera (brazos y mangas, siempre tapados) no se dibuja
            ap = [m_ for m_ in o_.modifiers if m_.type != 'ARMATURE' and m_.show_viewport]; [setattr(m_, 'show_viewport', False) for m_ in ap]; bpy.context.view_layer.update(); d2 = bpy.context.evaluated_depsgraph_get(); ev = o_.evaluated_get(d2).to_mesh(); P_ = np.array([tuple(o_.matrix_world @ v.co) for v in ev.vertices]); vale = len(P_) == len(o_.data.vertices); [setattr(m_, 'show_viewport', True) for m_ in ap]; print('CHAL', o_.name, len(P_), len(o_.data.vertices), vale, flush=True)
            if not vale: continue
            an = np.arctan2(P_[:, 0], -(P_[:, 1] - ye)); ix = np.round((an % (2 * math.pi)) / (2 * math.pi) * na).astype(int) % na; jz = np.clip(((cz - .125 - P_[:, 2]) / .018), 0, len(z2) - 1).astype(int); fuera = (np.hypot(P_[:, 0], P_[:, 1] - ye) > R[jz, ix] - .006) & (P_[:, 2] < cz - .06); g = o_.vertex_groups.new(name='oculta'); g.add(np.nonzero(fuera)[0].tolist(), 1, 'REPLACE'); mk = o_.modifiers.new('oculta', 'MASK'); mk.vertex_group = 'oculta'; mk.invert_vertex_group = True; o_.modifiers.move(len(o_.modifiers) - 1, 0); print('  ocultos', int(fuera.sum()), flush=True)
        mc = tela('duena_lana', (.050, .040, .033), (.17, .138, .11), 900, .0008); pico = lambda a, u: -.09 * u * math.cos(a) ** 4 - .012 * math.sin(a * 5) * u
        ch = malla('duena_chal', z2, R, 9, .016, mc, .005, pico); me = ch.data; ns = 12; nb = len(z2) * na      # hombros: la lana se apoya sobre el jersey desde el cuello
        cu = np.zeros((ns, na, 3)); piel = BVHTree.FromObject(s.base, dg)
        for k in range(ns):
            u = k / ns
            for i, a in enumerate(ax):
                rk = lerp(.090 - .028 * math.cos(a) * (math.cos(a) > 0), R[0, i], u ** .8); x, y = math.sin(a) * rk, ye - .012 - math.cos(a) * rk + .012 * u; h = bv.ray_cast(V(x, y, cz + .02), V(0, 0, -1), .5); cu[k, i] = (x, y, max(h[0].z if h[0] else -9, z2[0]) + .013)
        zc = cu[:, :, 2]; alto = zc.copy()
        for q in range(-7, 8): alto = np.maximum(alto, np.roll(zc, q, 1) - .0010 * abs(q))
        zc = alto; zc[:-1] = np.maximum(zc[:-1], zc[1:]); zc[2:] = np.maximum(zc[2:], .5 * (zc[1:-1] + zc[2:]))
        for _ in range(12): zc = (np.roll(zc, 1, 1) + 2 * zc + np.roll(zc, -1, 1)) / 4; zc[1:-1] = (zc[:-2] + 2 * zc[1:-1] + zc[2:]) / 4
        cu[:, :, 2] = zc + .004 * np.sin(np.array(ax) * 7 + 1)[None] * np.linspace(.3, 1, ns)[:, None]; abajo = np.array([tuple(q.co) for q in me.vertices]).reshape(len(z2), na, 3); T = np.concatenate([cu, abajo])
        for _ in range(3): T[ns - 3:ns + 3] = (T[ns - 4:ns + 2] + 2 * T[ns - 3:ns + 3] + T[ns - 2:ns + 4]) / 4
        T[:ns, :, 2] += .004
        nf = len(T); m2 = bpy.data.meshes.new('chal'); m2.from_pydata([tuple(map(float, q)) for q in T.reshape(-1, 3)], [], [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(nf - 1) for i in range(na)]); m2.materials.append(mc); ch.data = m2
        for q in m2.polygons: q.use_smooth = True
        s.hueso(ch, 'spine02'); z2 = list(range(nf))
        rng = np.random.default_rng(9); F = []; n = len(z2) - 1; k = 260                                      # flecos
        for i in range(k):
            a = 2 * math.pi * i / k; j = int(a / (2 * math.pi) * na) % na; q = np.array(ch.data.vertices[n * na + j].co)
            for _ in range(5): w = rng.normal(0, .0022, 3); l = rng.uniform(.045, .065); F.append(np.array([q + w * (.3 + u * 1.5) + np.array([0, 0, -l * u]) for u in np.linspace(0, 1, 6)]))
        fm, N, L, b = nuevo('duena_fleco'); b.inputs['Base Color'].default_value = (.11, .09, .072, 1); b.inputs['Roughness'].default_value = .95; s.hueso(curvas('duena_flecos', F, .0007, fm, punta=.6), 'spine02')
    # ---------- gestos ----------
    def pose(s, hueso, x=0, y=0, z=0): s.rig.pose.bones[hueso].rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
    def mirar(s, lado=0, arriba=0):
        for l in 'LR': s.ojo[l].rotation_euler = (math.radians(-arriba), 0, math.radians(lado))
def mate2(N, L, a, c, op='MAXIMUM'):
    n = nodo(N, 'ShaderNodeMath', operation=op)
    for i, x in enumerate((a, c)):
        if hasattr(x, 'links'): L.new(x, n.inputs[i])
        else: n.inputs[i].default_value = x
    return n.outputs[0]
