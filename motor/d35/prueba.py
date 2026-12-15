# PRUEBA de 2 min del vídeo 35 con edición «estilo grandes canales de curiosidades» (encargo del 15-dic, 8 ideas aprobadas):
# gancho en frío con el dato más fuerte, bucles abiertos, un corte cada 2–4 s, notas de humor con efecto, mapa y escala visual,
# música que cambia con cada dato y silencio antes de cada revelación, minigancho al final de cada invento.
# Escribe anim/src/prueba35.json (línea de tiempo ya resuelta) que pinta anim/src/Prueba35.tsx.
# Uso: python motor/d35/prueba.py
import json, re, os, wave, math, struct, random
import numpy as np
_W = {}
def hueco(b, x0, x1):
    """Instante más silencioso (ventanas de 20 ms) del audio del bloque b entre x0 y x1 (segundos del archivo)."""
    if b not in _W:
        w = wave.open(f'anim/public/datos20/v35/voz_b{b}.wav'); sr = w.getframerate(); ch = w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32).reshape(-1, ch).mean(1); _W[b] = (a, sr)
    a, sr = _W[b]; h = int(0.02 * sr); i0, i1 = max(0, int(x0 * sr)), min(len(a) - h, int(x1 * sr))
    if i1 <= i0: return (x0 + x1) / 2
    e = [np.abs(a[i:i + h]).mean() for i in range(i0, i1, h // 2)]
    return (i0 + int(np.argmin(e)) * (h // 2) + h / 2) / sr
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
    # en el audio original las partes van pegadas: no pasar del final de la palabra anterior ni del inicio de la siguiente
    S = lambda g: p['a0'] + g - p['ini']; G = lambda x: x - p['a0'] + p['ini']
    todas = sorted(((q['a0'] + w['a'] - q['ini'], q['a0'] + w['b'] - q['ini']) for q in T['partes'] if q['bloque'] == p['bloque'] for w in q['words']))
    s0, s1 = S(ws[0]['a']), S(ws[-1]['b'])
    ant = [b for a, b in todas if a < s0 - 0.01]; sig = [a for a, b in todas if a > s1 - 0.01 and a > S(ws[-1]['a']) + 0.01]
    if ant: g0 = G(hueco(p['bloque'], min(max(ant), s0) - 0.35, s0 + 0.05))
    if sig: g1 = G(hueco(p['bloque'], min(sig) - 0.45, min(sig) + 0.12))
    # whisper va ~0,5 s tarde al final del 15: cortes medidos a mano en el perfil de silencios del audio (bloque 1)
    OVR = {('15', 'fin'): 81.9, ('14', 'ini'): 82.05}
    if (pid, 'ini') in OVR: g0 = G(OVR[(pid, 'ini')])
    if (pid, 'fin') in OVR: g1 = G(OVR[(pid, 'fin')])
    cortes = []   # (tiempo del largo, hueco): corte entre palabras, sin comerse ninguna
    for i, w in enumerate(ws):
        if i and nz(w['w']) in gap_antes: cortes.append((G(80.5) if pid == '15' else G(hueco(p['bloque'], S(w['a']) - 0.4, S(w['a']) + 0.08)), 0.75))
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
    # planos ORDENADOS: cada frase empieza con un plano; las anclas fijan un plano a una palabra y lo mantienen hasta la frase siguiente
    fr = [M(ws[0]['a'])] + [M(ws[i]['a']) for i in range(1, len(ws)) if re.search(r'[.:?!…]$', ws[i - 1]['w'])]
    fijos = sorted([(M(busca(pal)['a']) - 0.15, sh) for pal, sh in anclas], key=lambda x: x[0])
    cortes = sorted(set([round(seg0, 3)] + [round(x - 0.1, 3) for x in fr if seg0 + 1.5 < x - 0.1 < seg1 - 1.5]) | set(round(f, 3) for f, _ in fijos))
    lim = []   # quita cortes que dejarían planos de menos de 2,4 s (las anclas mandan)
    anc = set(round(f, 3) for f, _ in fijos)
    for c in cortes:
        if lim and c - lim[-1] < 2.4 and not (c in anc and lim[-1] in anc and c - lim[-1] >= 1.4):
            if c in anc and lim[-1] not in anc: lim[-1] = c
            continue
        lim.append(c)
    trozos = []
    for i, c in enumerate(lim):
        e = lim[i + 1] if i + 1 < len(lim) else seg1
        if e - c > 6.5: trozos += [(c, (c + e) / 2), ((c + e) / 2, e)]   # nada quieto más de ~6 s
        else: trozos.append((c, e))
    if trozos and trozos[0][0] > seg0 + 0.01: trozos[0] = (seg0, trozos[0][1])   # el primer plano (aunque sea un ancla) empieza con la voz
    while len(trozos) > 1 and trozos[-1][1] - trozos[-1][0] < 2.0 and round(trozos[-1][0], 3) not in anc: trozos[-2:] = [(trozos[-2][0], trozos[-1][1])]
    fx = {round(f, 3): sh for f, sh in fijos}; k = 0
    if fijos and round(fijos[0][0], 3) not in [round(c, 3) for c, _ in trozos] and abs(fijos[0][0] - seg0) < 2.4: fx[round(seg0, 3)] = fijos[0][1]
    for c, e in trozos:
        sh = fx.get(round(c, 3))
        if sh is None: sh = pool[k % len(pool)]; k += 1
        out['shots'].append({**{x: y for x, y in sh.items() if x != 'dur'}, 't': round(c, 3), 'd': round(e - c, 3)})
    # rótulos: uno cada vez, por prioridad (revelación > cifra > nombre > humor > palabra clave)
    ocup = [(seg0, seg0 + 1.4)] if badge else []
    def libre(t0, d):
        if any(t0 < y + 0.4 and t0 + d > x - 0.4 for x, y in ocup): return False
        ocup.append((t0, t0 + d)); return True
    for pal, txt, d in textos:
        at = M(busca(pal)['a']); libre(at, d); out['textos'].append({'t': round(at, 3), 'd': d, 'txt': txt}); sfx(at - 0.05, 'px_impact1', 0.5); sfx(at, 'px_subdrop', 0.35)
    for pal, txt, sub in cifras:
        at = M(busca(pal)['a']) - 0.1
        if libre(at, 3.0): out['cifras'].append({'t': round(at, 3), 'txt': txt, 'sub': sub}); sfx(at - 0.02, 'boom-hit-soft', 0.45)
    for pal, txt in etiquetas:
        at = M(busca(pal)['a'])
        if libre(at, 3.2): out['etiquetas'].append({'t': round(at, 3), 'txt': txt}); sfx(at, 'px_clic', 0.3)
    for pal, txt in notas:
        at = M(busca(pal)['a'])
        if libre(at, 2.8): out['notas'].append({'t': round(at, 3), 'txt': txt}); sfx(at + 0.05, 'syn_boing', 0.45)
    for pal, l1, cl in pops:
        at = M(busca(pal)['a']) - 0.05
        if libre(at, 2.4): out['pops'].append({'t': round(at, 3), 'l1': l1, 'cl': cl}); sfx(at - 0.03, 'px_whoosh2', 0.25)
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
    pool=[V(4458665), V(855397), V(34496323, fr=1.0), F('v35/01_1.jpg', 'LA ANTENA DE HOLMDEL'), E('01', 'a', '50% 50%', (1.0, 1.12)), E('01', 'b', '40% 40%', (1.0, 1.2))],
    notas=[('caca', '(SÍ, CACA DE PALOMA)')], pops=[('chocolatina', 'UNA CHOCOLATINA', 'DERRETIDA'), ('manos', 'SIN LAVARSE', 'LAS MANOS'), ('error', 'CAMBIARON EL MUNDO', 'POR ERROR')], mus={'n': 'suspense_doc', 'from': 0, 'v': 0.07})
# 3 · tres inventos, de menos a más, cada uno con su música, mapa, fotos, escala y minigancho
DAT = [
  ('16', 'EL MUELLE QUE BAJABA ESCALERAS', 'slinky', {'n': 'detective_doc', 'from': 8, 'v': 0.08},
   [V(37166074), E('16', 'b', '50% 50%', (1.0, 1.15)), E('16', 'a', '70% 40%', (1.3, 1.15)), V(34735827)],
   [('filadelfia', {'k': 'mapa', 'lon': -75.16, 'lat': 39.95, 'nombre': 'FILADELFIA', 'dur': 2.8}), ('oleaje', V(35230426) | {'dur': 3.0}), ('cae', E('16', 'b', '65% 55%', (1.5, 1.3)) | {'dur': 2.6}), ('escal', E('16', 'a', '35% 60%', (1.15, 1.45)) | {'dur': 4.0}), ('slinky', F('v35/16_1.jpg', 'SLINKY') | {'dur': 3.0}), ('vendieron', {'k': 'escala', 'n': 400, 'txt': '400 VENDIDOS', 'sub': 'EN 90 MINUTOS', 'dur': 3.6})],
   [('baja', 'BAJA LAS ESCALERAS MEJOR QUE YO')], [('slinky', 'SLINKY', 2.6)], [('1943', '1943', 'FILADELFIA')],
   'Y EL SIGUIENTE EMPEZÓ CON UN DESAYUNO OLVIDADO…',
   [('muelle', 'UN MUELLE PARA', 'BARCOS'), ('escal', 'BAJA', 'ESCALÓN A ESCALÓN')], [('richard', 'RICHARD JAMES · INGENIERO NAVAL'), ('betty', 'BETTY JAMES')]),
  ('15', 'LOS COPOS QUE SALIERON DE UN DESCUIDO', 'corn', {'n': 'science_doc', 'from': 20, 'v': 0.08},
   [F('v35/15_1.jpg', 'EL BALNEARIO DE BATTLE CREEK'), F('v35/15_0.jpg', 'EL EDIFICIO, HOY'), E('15', 'a', '50% 50%', (1.0, 1.15)), V(28552795)],
   [('battle', {'k': 'mapa', 'lon': -85.18, 'lat': 42.32, 'nombre': 'BATTLE CREEK', 'dur': 2.8}), ('trigo', V(5538178) | {'dur': 3.4}), ('rodillos', E('15', 'a', '30% 60%', (1.0, 1.3)) | {'dur': 2.6}), ('copos', E('15', 'b', '60% 40%', (1.05, 1.25)) | {'dur': 3.0}), ('corn', V(9011537) | {'dur': 3.4})],
   [('tirarlo', 'REGLA DE LOS 5 SEGUNDOS, VERSIÓN SIGLO XIX')], [('corn', 'CORN FLAKES', 2.6)], [],
   'PERO LO MÁS RARO ESTÁ POR LLEGAR (Y EL Nº1 TAMBIÉN)',
   [('trigo', 'TRIGO COCIDO', 'OLVIDADO'), ('copos', 'EN VEZ DE MASA…', 'COPOS')], [('hermanos', 'HERMANOS KELLOGG')]),
  ('14', 'EL LIMPIADOR QUE ACABÓ EN JUGUETE', 'play-doh', {'n': 'cinematic_doc', 'from': 30, 'v': 0.08},
   [E('14', 'a', '50% 50%', (1.0, 1.15)), V(3769207, fr=4.5), E('14', 'a', '30% 60%', (1.4, 1.2))],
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
# whisper va tarde al final del 15: la revelación CORN FLAKES (rótulo, plano y efectos) se pega al inicio real de «los Corn Flakes»
c15 = next(c for c in out['clips'] if c['b'] == 1 and abs(c['src'] - 80.5) < 0.01); r = c15['t'] + 0.45
tx = next(x for x in out['textos'] if x['txt'] == 'CORN FLAKES'); t_old = tx['t']; dlt = t_old - r
for lst in (out['textos'], out['sfx'], out['shots']):
    for x in lst:
        if abs(x['t'] - t_old) < 0.35 or (lst is out['shots'] and x.get('src', '').endswith('9011537.mp4')): x['t'] = round(x['t'] - dlt, 3)
sh = sorted(out['shots'], key=lambda x: x['t'])
for i in range(len(sh) - 1):
    g = sh[i + 1]['t'] - sh[i]['t']
    if g > 0 and (g < sh[i]['d'] or g - sh[i]['d'] < 1.0): sh[i]['d'] = round(g, 3)   # sin huecos ni solapes entre planos
# los rótulos no cruzan un corte de plano (si no, queda un rastro medio transparente sobre la imagen siguiente)
cuts = sorted(x['t'] for x in out['shots'])
for lst, dd in ((out['notas'], 2.8), (out['pops'], 2.4), (out['etiquetas'], 3.2)):
    for x in lst:
        nxt = [c for c in cuts if c > x['t'] + 0.05]
        if nxt and nxt[0] - x['t'] >= 1.3: x['d'] = round(min(dd, nxt[0] - x['t']), 3)
out['total'] = round(t + 0.3, 2)
json.dump(out, open('anim/src/prueba35.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# efecto de humor sintetizado (propio, sin derechos): «boing» con vibrato y caída
sr = 48000; n = int(0.55 * sr); fase = 0; fr = []
for i in range(n):
    x = i / sr; f = 180 + 260 * math.exp(-x * 5) + 35 * math.sin(2 * math.pi * 16 * x); fase += 2 * math.pi * f / sr
    v = math.sin(fase) * math.exp(-x * 4.5) * min(1, x * 200) * 0.6; fr.append(struct.pack('<hh', int(v * 32767), int(v * 32767)))
w = wave.open('anim/public/datos20/sfx/syn_boing.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(b''.join(fr)); w.close()
print('ok', out['total'], 's ·', len(out['shots']), 'planos · media', round(sum(s['d'] for s in out['shots']) / len(out['shots']), 2), 's')
