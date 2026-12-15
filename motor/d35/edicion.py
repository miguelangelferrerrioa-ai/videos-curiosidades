# MOTOR de la edición nueva del vídeo 35 (lo usan prueba.py y largo.py). Antes: PRUEBA de 2 min del vídeo 35 con edición «estilo grandes canales de curiosidades» (encargo del 15-dic, 8 ideas aprobadas):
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
    ult = {g: max([i for i, w in enumerate(ws) if nz(w['w']) == g] or [-1]) for g in gap_antes}
    for i, w in enumerate(ws):
        if i and nz(w['w']) in gap_antes and ult[nz(w['w'])] == i: cortes.append((G(80.5) if pid == '15' else G(hueco(p['bloque'], S(w['a']) - 0.4, S(w['a']) + 0.08)), 0.45))
    tramos = []; a = g0
    for c, h in cortes: tramos.append((a, c, 0)); a = c; tramos[-1] = tramos[-1][:2] + (h,)
    tramos.append((a, g1, 0))
    mapa = []   # (g_ini, g_fin, out_ini)
    seg0 = t
    for (x, y, h) in tramos:
        s0 = p['a0'] + (x - p['ini']); cut0 = max(0.0, -s0)   # el audio del bloque no tiene nada antes de 0
        out['clips'].append({'t': round(t + cut0, 3), 'b': p['bloque'], 'src': round(s0 + cut0, 3), 'd': round(y - x - cut0, 3)})
        mapa.append((x, y, t)); t += y - x
        if h: out['silencios'].append({'t': round(t - 0.3, 3), 'd': round(h + 0.3, 3)}); sfx(t - 0.15, 'reverse-whoosh-medium-soft', 0.3); t += h
    seg1 = t
    def M(g):
        for x, y, o in mapa:   # una palabra justo en un corte va al tramo siguiente (después del silencio), no al final del anterior
            if x - 0.01 <= g < y - 0.02: return o + (g - x)
        for x, y, o in mapa:
            if x - 0.01 <= g <= y + 0.01: return o + (g - x)
        return mapa[-1][2] + (g - mapa[-1][0])
    for w in ws: out['words'].append({'w': w['w'], 'a': round(M(w['a']), 3), 'b': round(M(w['b']), 3)})
    def busca(pal):
        c = [w for w in ws if nz(w['w']).startswith(pal.rstrip('$'))]
        if not c: raise SystemExit(f'parte {pid}: no encuentro la palabra «{pal}»')
        return c[-1] if pal.endswith('$') else c[0]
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
    def libre(t0, d, mover=0.0):
        """Reserva [t0, t0+d] si no pisa otro rótulo; si mover > 0 prueba a retrasarlo hasta mover s. Devuelve el instante o None."""
        x0 = t0
        while x0 <= t0 + mover + 1e-6:
            if not any(x0 < y + 0.4 and x0 + d > x - 0.4 for x, y in ocup) and x0 + d <= seg1 + 0.5:
                ocup.append((x0, x0 + d)); return x0
            x0 += 0.25
        return None
    for pal, txt, d in textos:
        at = M(busca(pal)['a']); libre(at, d); out['textos'].append({'t': round(at, 3), 'd': d, 'txt': txt}); sfx(at - 0.05, 'px_impact1', 0.5); sfx(at, 'px_subdrop', 0.35)
    for pal, txt, sub in cifras:
        at = libre(M(busca(pal)['a']) - 0.1, 3.0)
        if at is not None: out['cifras'].append({'t': round(at, 3), 'txt': txt, 'sub': sub}); sfx(at - 0.02, 'boom-hit-soft', 0.45)
    for pal, txt in etiquetas:
        at = libre(M(busca(pal)['a']), 3.2, 4.0)
        if at is not None: out['etiquetas'].append({'t': round(at, 3), 'txt': txt}); sfx(at, 'px_clic', 0.3)
    for pal, txt in notas:
        at = libre(M(busca(pal)['a']), 2.8, 2.5)
        if at is not None: out['notas'].append({'t': round(at, 3), 'txt': txt}); sfx(at + 0.05, 'syn_boing', 0.45)
    for pal, l1, cl in pops:
        at = libre(M(busca(pal)['a']) - 0.05, 2.4)
        if at is not None: out['pops'].append({'t': round(at, 3), 'l1': l1, 'cl': cl}); sfx(at - 0.03, 'px_whoosh2', 0.25)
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
F = lambda src, pie, cred='': {'k': 'foto', 'src': src, 'pie': pie, 'cred': cred}



def fin_edicion(ruta):
    """Remata la línea de tiempo (planos sin huecos, rótulos que no cruzan cortes), la guarda y sintetiza el «boing»."""
    global t
    sh = sorted(out['shots'], key=lambda x: x['t'])
    for i in range(len(sh) - 1):
        g = sh[i + 1]['t'] - sh[i]['t']
        if g > 0 and (g < sh[i]['d'] or g - sh[i]['d'] < 1.0): sh[i]['d'] = round(g, 3)   # sin huecos ni solapes entre planos
    # los rótulos no cruzan un corte de plano (si no, queda un rastro medio transparente sobre la imagen siguiente)
    cuts = sorted(x['t'] for x in out['shots'])
    # dos planos seguidos con la misma imagen son un corte que no se ve: se unen (si no pasan de 8 s)
    i = 0
    while i < len(sh) - 1:
        a, b = sh[i], sh[i + 1]
        if a.get('src') and a.get('src') == b.get('src') and abs(a['t'] + a['d'] - b['t']) < 0.06 and a['d'] + b['d'] <= 8.0:
            a['d'] = round(a['d'] + b['d'], 3); out['shots'].remove(b); sh.pop(i + 1)
            out['sfx'] = [f for f in out['sfx'] if not (f['n'] == 'px_camara' and abs(f['t'] - b['t']) < 0.05)]
        else: i += 1
    cuts = sorted(x['t'] for x in out['shots'])
    # un texto grande de revelación se queda sobre UN plano: el corte siguiente se retrasa hasta que acaba
    for x in out['textos']:
        for i, s in enumerate(sh[:-1]):
            c = sh[i + 1]['t']
            if x['t'] + 0.3 < c < x['t'] + x['d'] and sh[i + 1]['t'] + sh[i + 1]['d'] - (x['t'] + x['d'] + 0.05) >= 1.4:
                nv = round(x['t'] + x['d'] + 0.05, 3); sh[i + 1]['d'] = round(sh[i + 1]['d'] - (nv - c), 3); sh[i + 1]['t'] = nv; s['d'] = round(nv - s['t'], 3)
            elif x['t'] + 0.3 < c < x['t'] + x['d']:   # el plano siguiente es corto: el de la revelación se lo come
                s['d'] = round(sh[i + 1]['t'] + sh[i + 1]['d'] - s['t'], 3); out['shots'].remove(sh[i + 1]); sh.pop(i + 1); break
    cuts = sorted(x['t'] for x in out['shots'])
    # una cifra no va encima de una comparación o una escala (tienen sus propios textos): pasa detrás o se quita
    for x in list(out['cifras']):
        for s in sh:
            if s['k'] in ('comp', 'escala') and x['t'] < s['t'] + s['d'] and x['t'] + 3.0 > s['t']:
                n0 = round(s['t'] + s['d'] + 0.05, 3)
                otros = [(o['t'], o['t'] + o.get('d', 3.0)) for o in out['textos'] + out['cifras'] if o is not x] + [(c['t'], c['t'] + c['d']) for c in out['cartas']]
                if not any(n0 < b + 0.3 and n0 + 3.0 > a - 0.3 for a, b in otros):
                    for f in out['sfx']:
                        if f['n'] == 'boom-hit-soft' and abs(f['t'] - (x['t'] - 0.02)) < 0.05: f['t'] = round(n0 - 0.02, 3)
                    x['t'] = n0
                else:
                    out['cifras'].remove(x); print('  quito cifra', x['txt'], '(encima de', s['k'] + ')')
                break
    # un vídeo real dura 9 s: el plano empieza lo bastante pronto en el clip para no quedarse en negro
    DUR = json.load(open('anim/public/datos20/v35/real_dur.json'))   # duración real de cada clip (ffprobe)
    for s in out['shots']:
        if s['k'] == 'vid':
            L = DUR[s['src']] - 0.2
            if s.get('from', 0) + s['d'] > L: s['from'] = round(max(0.0, L - s['d']), 2)
            if s['d'] > L: s['rate'] = round(L / s['d'], 3)   # clip más corto que el plano: se ralentiza un poco
    cartas = [c['t'] for c in out['cartas']]
    for x in out['textos'] + out['cifras']:   # nada se mete debajo de la carta siguiente
        nx = [c for c in cartas if c > x['t']]
        if nx: x['d'] = round(min(x.get('d', 3.0), nx[0] - x['t'] - 0.1), 3)
    ocup = sorted([(x['t'], x['t'] + x.get('d', 3.0)) for x in out['textos'] + out['cifras']] + [(c['t'], c['t'] + c['d']) for c in out['cartas']] + [(b['t'], b['t'] + 1.4) for b in out['badges']])
    for lst, dd, sn in ((out['notas'], 2.8, 'syn_boing'), (out['pops'], 2.4, 'px_whoosh2'), (out['etiquetas'], 3.2, 'px_clic')):
        quita = []
        for x in lst:
            nxt = [c for c in cuts if c > x['t'] + 0.05]
            if not nxt or nxt[0] - x['t'] >= 1.3:
                x['d'] = round(min(dd, nxt[0] - x['t']) if nxt else dd, 3)
            elif sn == 'px_whoosh2' and (lambda j: j is not None and sh[j]['t'] + sh[j]['d'] - (x['t'] + dd + 0.05) >= 1.4)(next((j for j, s in enumerate(sh) if abs(s['t'] - nxt[0]) < 0.01), None)):
                # la palabra clave habla de la imagen de ahora: se retrasa el corte hasta que acaba
                j = next(j for j, s in enumerate(sh) if abs(s['t'] - nxt[0]) < 0.01); nv = round(x['t'] + dd + 0.05, 3)
                sh[j]['d'] = round(sh[j]['d'] - (nv - sh[j]['t']), 3); sh[j]['t'] = nv; sh[j - 1]['d'] = round(nv - sh[j - 1]['t'], 3)
                cuts[:] = sorted(s['t'] for s in out['shots']); x['d'] = dd
            elif sn == 'px_whoosh2':
                quita.append(x); out['sfx'] = [s for s in out['sfx'] if not (s['n'] == sn and abs(s['t'] - x['t']) < 0.12)]
            else:   # el corte llega demasiado pronto: pasa el rótulo justo detrás del corte, si cabe sin pisar nada
                n0 = nxt[0] + 0.05; n2 = [c for c in cuts if c > n0 + 0.05]; d2 = min(dd, (n2[0] - n0) if n2 else dd)
                otros = [o for o in ocup if not (abs(o[0] - x['t']) < 0.01)]
                if d2 >= 1.3 and not any(n0 < b + 0.3 and n0 + d2 > a - 0.3 for a, b in otros):
                    for s in out['sfx']:
                        if s['n'] == sn and abs(s['t'] - x['t']) < 0.12: s['t'] = round(s['t'] + n0 - x['t'], 3)
                    x['t'], x['d'] = round(n0, 3), round(d2, 3)
                else:
                    quita.append(x); out['sfx'] = [s for s in out['sfx'] if not (s['n'] == sn and abs(s['t'] - x['t']) < 0.12)]
            ocup.append((x['t'], x['t'] + x.get('d', dd)))
        for x in quita: lst.remove(x); print('  quito', x.get('txt') or x.get('cl'), 'en', x['t'], '(no cabe sin cruzar un corte)')
    out['total'] = round(t + 0.3, 2)
    json.dump(out, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

    # efecto de humor sintetizado (propio, sin derechos): «boing» con vibrato y caída
    sr = 48000; n = int(0.55 * sr); fase = 0; fr = []
    for i in range(n):
        x = i / sr; f = 180 + 260 * math.exp(-x * 5) + 35 * math.sin(2 * math.pi * 16 * x); fase += 2 * math.pi * f / sr
        v = math.sin(fase) * math.exp(-x * 4.5) * min(1, x * 200) * 0.6; fr.append(struct.pack('<hh', int(v * 32767), int(v * 32767)))
    w = wave.open('anim/public/datos20/sfx/syn_boing.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(b''.join(fr)); w.close()
    print('ok', out['total'], 's ·', len(out['shots']), 'planos · media', round(sum(s['d'] for s in out['shots']) / len(out['shots']), 2), 's')
