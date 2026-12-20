# Puntos de corte de los Shorts del vídeo 35 medidos en la VOZ REAL (energía de voz_eleven/bN_16.wav), no en las palabras:
# entrada = final del silencio tras «Número X.»; salida = inicio del silencio tras la última frase (antes del avance).
# Escribe anim/src/short35_tiempos.json  {n: {a, b}} con a = inicio del Short y b = fin de la voz (en tiempo del largo).
import json, wave, numpy as np, re
P = json.load(open('anim/src/largo35.json', encoding='utf-8'))
E = {}
for b in range(1, 6):
    w = wave.open(f'videos/35-inventos-error/voz_eleven/b{b}_16.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    if w.getnchannels() == 2: x = x[::2]
    sr = w.getframerate(); h = sr // 100; n = len(x) // h
    E[b] = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)   # dB por cada 10 ms
def nivel(T):  # dB de la voz en el instante T del largo (-120 si no hay voz)
    for c in P['clips']:
        if c['t'] <= T < c['t'] + c['d']:
            i = int((c['src'] + T - c['t']) * 100); e = E[c['b']]; return e[i] if 0 <= i < len(e) else -120
    return -120
pico = max(e.max() for e in E.values()); U = pico - 38   # umbral de silencio: 38 dB bajo el pico
def callado(t0, t1):
    return [t0 + k / 100 for k in range(int((t1 - t0) * 100)) if nivel(t0 + k / 100) < U]
limpio = lambda w: re.sub(r'[^\wÁÉÍÓÚÑáéíóúñ]', '', w).upper()
out = {}
for n in (5, 2, 4, 9, 1, 8, 6):
    bd = next(x for x in P['badges'] if x['n'] == n); ws = [w for w in P['words'] if bd['t'] <= w['a'] < bd['t'] + bd['d']]
    kT = next((k for k, w in enumerate(ws) if k > len(ws) - 25 and limpio(w['w']) == 'Y' and re.search(r'[.…]$', ws[k - 1]['w'])
               and any(re.search('atenci|siguiente', z['w'], re.I) for z in ws[k:k + 3])), None)
    # entrada: final de la PRIMERA pausa (≥120 ms) tras empezar «X.» (las cifras largas como «1945» Whisper las marca tarde:
    # buscar la última pausa antes de la 3.ª palabra cortaba «mil novecientos…»)
    s = callado(ws[1]['a'], ws[2]['a'] + 1.2); runs = []
    for t in s:
        if runs and t - runs[-1][1] < 0.015: runs[-1][1] = t
        else: runs.append([t, t])
    r = next((x for x in runs if x[1] - x[0] >= 0.12), None); a = (r[1] - 0.05) if r else ws[2]['a'] - 0.12
    # salida: el primer tramo callado de ≥120 ms tras la última palabra que se queda
    ult = ws[kT - 1] if kT else ws[-1]; fin_busca = ws[kT]['a'] + 0.2 if kT else ult['b'] + 1.5
    s = callado(ult['b'] - 0.25, fin_busca); fin = None
    for k in range(len(s) - 12):
        if s[k + 12] - s[k] < 0.13: fin = s[k]; break
    fin = fin or ult['b'] + 0.1
    out[n] = {'a': round(a, 3), 'b': round(fin + 0.06, 3), 'primera': ws[2]['w'], 'ultima': ult['w'], 'sig': ws[kT]['w'] if kT else None, 'sig_a': ws[kT]['a'] if kT else None}
    print(n, out[n])
json.dump(out, open('anim/src/short35_tiempos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
