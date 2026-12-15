# PRUEBA de 2 min del vídeo 35 con edición «estilo grandes canales de curiosidades» (encargo del 15-dic, 8 ideas aprobadas):
# gancho en frío con el dato más fuerte, bucles abiertos, un corte cada 2–4 s, notas de humor con efecto, mapa y escala visual,
# música que cambia con cada dato y silencio antes de cada revelación, minigancho al final de cada invento.
# Escribe anim/src/prueba35.json (línea de tiempo ya resuelta) que pinta anim/src/Prueba35.tsx.
# Uso: python motor/d35/prueba.py
import json, re, os, wave, math, struct, random
T = json.load(open('anim/src/datos35.json', encoding='utf-8'))
PART = {p['id']: p for p in T['partes']}
nz = lambda w: re.sub(r'[^\wñáéíóú-]', '', w.lower())

out = {'clips': [], 'shots': [], 'words': [], 'notas': [], 'textos': [], 'cartas': [], 'cifras': [], 'musica': [], 'sfx': [], 'silencios': [], 'pops': [], 'etiquetas': [], 'badges': []}
t = 0.0
def sfx(at, n, v=0.5): out['sfx'].append({'t': round(at, 3), 'n': n, 'v': v})

def voz(pid, g0, g1, gap_antes=(), pool=(), anclas=(), notas=(), textos=(), cifras=(), mus=None, pops=(), etiquetas=(), badge=None):
    """Coloca la voz de la parte pid entre g0 y g1 (tiempo del largo) a partir de t, con huecos de silencio antes de
    las palabras de gap_antes; reparte planos del pool cada ~3 s; anclas = [(palabra, plano)] fijan un plano a una palabra."""
    global t
    p = PART[pid]; ws = [w for w in p['words'] if g0 - 0.05 <= w['a'] < g1]
    cortes = []   # (tiempo del largo, hueco)
    for w in ws:
        if nz(w['w']) in gap_antes: cortes.append((w['a'] - 0.08, 0.75))
    tramos = []; a = g0
    for c, h in cortes: tramos.append((a, c, 0)); a = c; tramos[-1] = tramos[-1][:2] + (h,)
    tramos.append((a, g1, 0))
    mapa = []   # (g_ini, g_fin, out_ini)
    seg0 = t
    for (x, y, h) in tramos:
        out['clips'].append({'t': round(t, 3), 'b': p['bloque'], 'src': round(p['a0'] + (x - p['ini']), 3), 'd': round(y - x, 3)})
        mapa.append((x, y, t)); t += y - x
        if h: out['silencios'].append({'t': round(t - 0.3, 3), 'd': round(h + 0.3, 3)}); t += h
    seg1 = t
    def M(g):
        for x, y, o in mapa:
            if x - 0.01 <= g <= y + 0.01: return o + (g - x)
        return mapa[-1][2] + (g - mapa[-1][0])
    for w in ws: out['words'].append({'w': w['w'], 'a': round(M(w['a']), 3), 'b': round(M(w['b']), 3)})
    busca = lambda pal: next(w for w in ws if nz(w['w']).startswith(pal))
    # planos: anclas fijas y el resto del pool cada ~3 s
    fijos = sorted([(M(busca(pal)['a']) - 0.15, sh) for pal, sh in anclas], key=lambda x: x[0])
    bordes = [seg0] + [f for f, _ in fijos] + [seg1]
    k = 0; alt = 0
    for i in range(len(bordes) - 1):
        a, b = bordes[i], bordes[i + 1]
        if i > 0:   # empieza con el plano anclado (dura hasta 3,4 s y luego sigue el pool)
            sh = fijos[i - 1][1]; d = min(b - a, sh.get('dur', 3.4)); out['shots'].append({**sh, 't': round(a, 3), 'd': round(d, 3)}); a += d
        n = max(1, round((b - a) / 4.2)) if b - a > 0.6 else 0
        for j in range(n):
            x = a + (b - a) * j / n; d = (b - a) / n
            out['shots'].append({**pool[k % len(pool)], 't': round(x, 3), 'd': round(d, 3)}); k += 1
    for pal, txt in notas:
        at = M(busca(pal)['a']); out['notas'].append({'t': round(at, 3), 'txt': txt}); sfx(at + 0.05, 'syn_boing', 0.45)
    for pal, txt, d in textos:
        at = M(busca(pal)['a']); out['textos'].append({'t': round(at, 3), 'd': d, 'txt': txt}); sfx(at - 0.05, 'px_impact1', 0.5); sfx(at, 'px_subdrop', 0.35)
    for pal, txt, sub in cifras:
        at = M(busca(pal)['a']); out['cifras'].append({'t': round(at - 0.1, 3), 'txt': txt, 'sub': sub}); sfx(at - 0.12, 'boom-hit-soft', 0.45)
    for pal, l1, cl in pops:
        at = M(busca(pal)['a']); out['pops'].append({'t': round(at - 0.05, 3), 'l1': l1, 'cl': cl}); sfx(at - 0.08, 'px_whoosh2', 0.25)
    for pal, txt in etiquetas:
        at = M(busca(pal)['a']); out['etiquetas'].append({'t': round(at, 3), 'txt': txt}); sfx(at, 'px_clic', 0.3)
    if badge: out['badges'].append({'t': round(seg0, 3), 'd': round(seg1 - seg0, 3), 'n': badge})
    if mus: out['musica'].append({'t': round(seg0, 3), 'd': round(seg1 - seg0, 3), **mus})
    for s in out['shots']:
        if s['t'] >= seg0 - 0.01 and s.get('k') == 'foto' and s['t'] < seg1: sfx(s['t'], 'px_camara', 0.25)
        elif s['t'] >= seg0 - 0.01 and s.get('k') == 'mapa' and s['t'] < seg1: sfx(s['t'] - 0.2, 'px_whoosh2', 0.35)

def carta(tipo, d, **kw):
    global t
    out['cartas'].append({'t': round(t, 3), 'd': d, 'tipo': tipo, **kw}); t += d

E = lambda id, s, o='50% 50%', z=(1.0, 1.12): {'k': 'esc', 'src': f'v35/esc/{id}_{s}_h.jpg', 'o': o, 'z': list(z)}
V = lambda id, o='50% 50%', z=(1.0, 1.08), fr=0.3: {'k': 'vid', 'src': f'v35/real/{id}.mp4', 'o': o, 'z': list(z), 'from': fr}   # vídeo real libre (Pexels)
F = lambda src, pie: {'k': 'foto', 'src': src, 'pie': pie}

# 1 · gancho en frío: el nº1 (palomas → eco del Big Bang), con silencio antes de la revelación
voz('1', 549.85, 563.6, gap_antes={'no'},
    pool=[V(37965341), E('01', 'a', '50% 45%', (1.0, 1.15)), E('01', 'b', '40% 60%', (1.35, 1.2))],
    anclas=[('era', V(27680151, z=(1.0, 1.15)) | {'dur': 4.5})],
    notas=[('dejan', '(Y LO DEJAN TODO PERDIDO)')], pops=[('zumbido', 'Y EL ZUMBIDO…', 'SIGUE')], textos=[('eco', 'EL ECO DEL BIG BANG', 3.5)],
    mus={'n': 'dark_doc', 'from': 40, 'v': 0.07})
sfx(t - 0.4, 'px_riser', 0.3)
carta('titulo', 2.4, l1='16 INVENTOS', l2='POR ERROR', loop='¿CÓMO LLEGARON AHÍ? LO VERÁS EN EL Nº1')
sfx(out['cartas'][-1]['t'], 'px_braam', 0.5); sfx(out['cartas'][-1]['t'] + 1.6, 'px_whoosh1', 0.4)
# 2 · el gancho del guion
voz('gancho', 0.0, 21.75,
    pool=[V(4458665), V(855397), V(34496323, fr=1.0), F('v35/01_1.jpg', 'LA ANTENA DE HOLMDEL'), E('01', 'b', '40% 40%', (1.0, 1.2))],
    notas=[('caca', '(SÍ, CACA DE PALOMA)')], pops=[('chocolatina', 'UNA CHOCOLATINA', 'DERRETIDA'), ('manos', 'SIN LAVARSE', 'LAS MANOS'), ('error', 'CAMBIARON EL MUNDO', 'POR ERROR')], mus={'n': 'suspense_doc', 'from': 0, 'v': 0.07})
# 3 · tres inventos, de menos a más, cada uno con su música, mapa, fotos, escala y minigancho
DAT = [
  ('16', 'EL MUELLE QUE BAJABA ESCALERAS', 'slinky', {'n': 'detective_doc', 'from': 8, 'v': 0.08},
   [V(37166074), E('16', 'b', '50% 50%', (1.0, 1.15)), E('16', 'a', '70% 40%', (1.3, 1.15))],
   [('filadelfia', {'k': 'mapa', 'lon': -75.16, 'lat': 39.95, 'nombre': 'FILADELFIA', 'dur': 2.8}), ('oleaje', V(35230426) | {'dur': 3.0}), ('cae', E('16', 'b', '65% 55%', (1.5, 1.3)) | {'dur': 2.6}), ('escal', E('16', 'a', '35% 60%', (1.15, 1.45)) | {'dur': 4.0}), ('almacenes', V(34735827) | {'dur': 2.6}), ('slinky', F('v35/16_1.jpg', 'SLINKY') | {'dur': 3.0}), ('vendieron', {'k': 'escala', 'n': 400, 'txt': '400 VENDIDOS', 'sub': 'EN 90 MINUTOS', 'dur': 3.6})],
   [('baja', 'BAJA LAS ESCALERAS MEJOR QUE YO')], [('slinky', 'SLINKY', 2.6)], [('1943', '1943', 'FILADELFIA')],
   'Y EL SIGUIENTE EMPEZÓ CON UN DESAYUNO OLVIDADO…',
   [('muelle', 'UN MUELLE PARA', 'BARCOS'), ('escal', 'BAJA', 'ESCALÓN A ESCALÓN')], [('richard', 'RICHARD JAMES · INGENIERO NAVAL'), ('betty', 'BETTY JAMES')]),
  ('15', 'LOS COPOS QUE SALIERON DE UN DESCUIDO', 'corn', {'n': 'science_doc', 'from': 20, 'v': 0.08},
   [F('v35/15_1.jpg', 'EL BALNEARIO DE BATTLE CREEK'), F('v35/15_0.jpg', 'EL EDIFICIO, HOY'), E('15', 'a', '50% 50%', (1.0, 1.15))],
   [('battle', {'k': 'mapa', 'lon': -85.18, 'lat': 42.32, 'nombre': 'BATTLE CREEK', 'dur': 2.8}), ('trigo', V(5538178) | {'dur': 3.4}), ('rodillos', E('15', 'a', '30% 60%', (1.0, 1.3)) | {'dur': 2.6}), ('copos', E('15', 'b', '60% 40%', (1.05, 1.25)) | {'dur': 3.0}), ('maíz', V(28552795) | {'dur': 2.6}), ('corn', V(9011537) | {'dur': 3.4})],
   [('tirarlo', 'REGLA DE LOS 5 SEGUNDOS, VERSIÓN SIGLO XIX')], [('corn', 'CORN FLAKES', 2.6)], [],
   'PERO LO MÁS RARO ESTÁ POR LLEGAR (Y EL Nº1 TAMBIÉN)',
   [('trigo', 'TRIGO COCIDO', 'OLVIDADO'), ('copos', 'EN VEZ DE MASA…', 'COPOS')], [('hermanos', 'HERMANOS KELLOGG')]),
  ('14', 'EL LIMPIADOR QUE ACABÓ EN JUGUETE', 'play-doh', {'n': 'cinematic_doc', 'from': 30, 'v': 0.08},
   [E('14', 'a', '50% 50%', (1.0, 1.15)), E('14', 'a', '30% 60%', (1.4, 1.2))],
   [('cincinnati', {'k': 'mapa', 'lon': -84.51, 'lat': 39.10, 'nombre': 'CINCINNATI', 'dur': 2.8}), ('carbón', V(3769207) | {'dur': 3.0}), ('hunden', E('14', 'a', '70% 40%', (1.0, 1.3)) | {'dur': 2.6}), ('alumnos', V(8014402) | {'dur': 3.0}), ('colores', E('14', 'b', '35% 60%', (1.0, 1.3)) | {'dur': 2.6}),
    ('1956', F('v35/14_1.jpg', 'UN BOTE DE PLAY-DOH') | {'dur': 2.6}), ('play-doh', {'k': 'comp', 'a': {'src': 'v35/esc/14_a_h.jpg', 'tit': 'ANTES', 'val': 'LIMPIAPAPEL'}, 'b': {'src': 'v35/14_0.jpg', 'tit': 'DESPUÉS', 'val': 'PLAY-DOH'}, 'dur': 4.0})],
   [('modelar', 'NIÑOS 1 · QUÍMICOS 0')], [], [('1956', '1956', 'SALE A LA VENTA')],
   'CONTINUARÁ… QUEDAN 13 INVENTOS',
   [('holl', 'LIMPIABA', 'HOLLÍN'), ('hunden', 'LAS VENTAS', 'SE HUNDEN')], [('kutol', 'KUTOL · FÁBRICA DE LIMPIADORES'), ('kay', 'KAY ZUFALL · MAESTRA')]),
]
for pid, tema, gap, mus, pool, anclas, notas, textos, cifras, mini, pops, etiq in DAT:
    p = PART[pid]
    sfx(t - 0.1, 'px_whoosh1', 0.45); sfx(t + 0.2, 'px_impact1', 0.35)
    voz(pid, p['words'][0]['a'] - 0.1, p['words'][-1]['b'] + 0.3, gap_antes={gap}, pool=pool, anclas=anclas, notas=notas, textos=textos, cifras=cifras, mus=mus, pops=pops, etiquetas=etiq, badge=int(pid))
    out['badges'][-1]['tema'] = tema
    carta('mini', 1.8, txt=mini); sfx(out['cartas'][-1]['t'], 'px_glitch', 0.35)
out['total'] = round(t + 0.3, 2)
json.dump(out, open('anim/src/prueba35.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# efecto de humor sintetizado (propio, sin derechos): «boing» con vibrato y caída
sr = 48000; n = int(0.55 * sr); fase = 0; fr = []
for i in range(n):
    x = i / sr; f = 180 + 260 * math.exp(-x * 5) + 35 * math.sin(2 * math.pi * 16 * x); fase += 2 * math.pi * f / sr
    v = math.sin(fase) * math.exp(-x * 4.5) * min(1, x * 200) * 0.6; fr.append(struct.pack('<hh', int(v * 32767), int(v * 32767)))
w = wave.open('anim/public/datos20/sfx/syn_boing.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(b''.join(fr)); w.close()
print('ok', out['total'], 's ·', len(out['shots']), 'planos · media', round(sum(s['d'] for s in out['shots']) / len(out['shots']), 2), 's')
