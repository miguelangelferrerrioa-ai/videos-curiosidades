# Corrige los tiempos de palabra de anim/src/datos35.json donde whisper (offsets) se va 0,3–1 s:
# compara con los tiempos DTW de whisper.cpp (-dtw medium -ojf, guardados en motor/d35/dtw_bN.json, del wav de 16 kHz de voz_bN)
# y, en las rachas de 2+ palabras seguidas que discrepan en el mismo sentido, usa DTW; luego ajusta cada palabra
# que empieza tras un silencio al arranque real de la voz (perfil de energía del audio).
# Uso: python motor/d35/realinear.py  (hace copia datos35.json.bak la primera vez)
import json, re, os, wave, difflib, shutil
import numpy as np
F = 'anim/src/datos35.json'
if not os.path.exists(F + '.bak'): shutil.copy(F, F + '.bak')
T = json.load(open(F + '.bak', encoding='utf-8'))
nz = lambda w: re.sub(r'[^\wñáéíóú]', '', w.lower())
def dtw(b):
    J = json.load(open(f'motor/d35/dtw_b{b}.json', encoding='utf-8')); out = []
    for sg in J['transcription']:
        for t in sg['tokens']:
            if t['text'].startswith('[_'): continue
            if t['text'].startswith(' ') or not out: out.append([t['text'].strip(), t['offsets']['from'] / 1000, t['t_dtw'] / 100])
            else: out[-1][0] += t['text']
    return out
def energia(b):
    w = wave.open(f'anim/public/datos20/v35/voz_b{b}.wav'); sr = w.getframerate(); ch = w.getnchannels()
    a = np.abs(np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32).reshape(-1, ch).mean(1))
    h = int(0.02 * sr); e = a[:len(a) // h * h].reshape(-1, h).mean(1); return e / np.median(e[e > 0]), 0.02
cambios = 0
for b in sorted(set(p['bloque'] for p in T['partes'])):
    if not os.path.exists(f'motor/d35/dtw_b{b}.json'): continue
    D = dtw(b); med = float(np.median([d[2] - d[1] for d in D])); E, dt = energia(b)
    ref = [(p, w) for p in T['partes'] if p['bloque'] == b for w in p['words']]
    ref.sort(key=lambda x: x[0]['a0'] + x[1]['a'] - x[0]['ini'])
    sm = difflib.SequenceMatcher(None, [nz(w['w']) for _, w in ref], [nz(d[0]) for d in D], autojunk=False)
    par = {}
    for a, c, n in sm.get_matching_blocks():
        for k in range(n): par[a + k] = c + k
    src = [x[0]['a0'] + x[1]['a'] - x[0]['ini'] for x in ref]
    est = [D[par[i]][2] - med if i in par else None for i in range(len(ref))]
    dif = [(e - s) if e is not None else 0 for e, s in zip(est, src)]
    nuevo = list(src)
    for i in range(len(ref)):   # rachas de 2+ palabras que discrepan > 0,3 s en el mismo sentido
        vec = [j for j in (i - 1, i + 1) if 0 <= j < len(ref)]
        if abs(dif[i]) > 0.3 and any(abs(dif[j]) > 0.3 and dif[j] * dif[i] > 0 for j in vec): nuevo[i] = est[i]
    for i, x in enumerate(nuevo):   # tras un silencio, al arranque real
        k = int(x / dt); lo, hi = max(0, k - 12), min(len(E) - 1, k + 8)
        for j in range(lo + 3, hi):
            if E[j - 3:j].max() < 0.12 and E[j] > 0.25: x = j * dt; break
        nuevo[i] = x
    for i, (p, w) in enumerate(ref):
        g = nuevo[i] - p['a0'] + p['ini']
        if abs(g - w['a']) > 0.12: cambios += 1
        dur = w['b'] - w['a']; w['a'] = round(g, 3); w['b'] = round(g + dur, 3)
    for p in T['partes']:   # que no se pisen: b <= a de la siguiente
        ws = p['words']
        for i in range(len(ws) - 1): ws[i]['b'] = round(min(ws[i]['b'], ws[i + 1]['a'] - 0.01), 3)
json.dump(T, open(F, 'w', encoding='utf-8'), ensure_ascii=False)
print('palabras movidas >0,12 s:', cambios)
