# Arregla las uniones de voz de anim/src/largo35.json que caen a mitad de palabra (la pausa de 0,45 s antes de una
# revelación se metió donde Whisper creía que empezaba la palabra, y a veces ya había empezado: «E… l primer»).
# Para cada par de trozos seguidos del mismo bloque (el 2.º empieza justo donde acaba el 1.º en el audio) mueve la unión
# al centro del tramo callado (≥40 ms) más cercano, entre −0,6 y +0,25 s. La línea de tiempo no cambia: el 2.º trozo se mueve lo mismo
# en el audio y en el largo, así que cada palabra sigue sonando en el mismo instante.
import json, wave, re, numpy as np
CORTAS = {'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas', 'de', 'del', 'a', 'al', 'en', 'y', 'que', 'su', 'sus', 'con', 'por', 'para', 'lo'}
P = json.load(open('anim/src/largo35.json', encoding='utf-8')); E = {}
for b in range(1, 6):
    w = wave.open(f'videos/35-inventos-error/voz_eleven/b{b}_16.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    if w.getnchannels() == 2: x = x[::2]
    h = w.getframerate() // 100; n = len(x) // h; E[b] = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
pico = max(e.max() for e in E.values()); U = pico - 38
C = P['clips']; hechos = 0
for i in range(len(C) - 1):
    c1, c2 = C[i], C[i + 1]
    if c1['b'] != c2['b'] or abs(c2['src'] - (c1['src'] + c1['d'])) > 0.02: continue
    cut = c2['src']; e = E[c1['b']]
    # la pausa nunca justo después de un artículo o preposición («los… pósits» suena trabado): pasa a antes de esa palabra
    fin1 = c1['t'] + c1['d']; prev = [w for w in P['words'] if w['a'] < fin1 - 0.03 and w['a'] > c1['t']]
    if prev and re.sub(r'[^\wáéíóúñ]', '', prev[-1]['w'].lower()) in CORTAS:
        cut = c1['src'] + prev[-1]['a'] - c1['t']; print(f'  pausa movida antes de «{prev[-1]["w"]}» en {fin1:.2f}')
        k0, k1 = int((cut - 0.25) * 100), int((cut + 0.12) * 100)
    else: k0, k1 = int((cut - 0.6) * 100), int((cut + 0.25) * 100)
    runs, ini = [], None
    for k in range(k0, k1 + 1):
        q = e[k] < U
        if q and ini is None: ini = k
        if not q and ini is not None: runs.append((ini, k)); ini = None
    if ini is not None: runs.append((ini, k1))
    runs = [r for r in runs if r[1] - r[0] >= 4]
    if not runs and prev and k1 - k0 < 50:   # antes del artículo no hay silencio largo: el punto más bajo entre palabras
        m = k0 + int(np.argmin(e[k0:k1])); runs = [(m - 1, m + 1)]
    if not runs: print(f'  ¡sin silencio cerca de {c1["t"] + c1["d"]:.2f}!'); continue
    r = min(runs, key=lambda r: abs((r[0] + r[1]) / 2 - cut * 100) - min(r[1] - r[0], 30) * 0.2)   # el silencio más cercano
    # la unión, 90 ms antes de que vuelva la voz: el fundido de entrada del trozo (2 fotogramas) acaba antes de la palabra
    # (con la unión pegada a la palabra se comía la «p» de «pósits» y sonaba trabado)
    nuevo = round((r[0] if r[1] - r[0] <= 2 else max(r[0] - 5, r[1] - 9)) / 100, 3); dl = round(nuevo - c2['src'], 3)
    if abs(dl) < 0.02: continue
    hueco_ = c2['t'] - (c1['t'] + c1['d'])   # palabras que pasan al otro lado de la pausa: sus subtítulos se mueven con ellas
    for w in P['words']:
        if dl < 0 and c1['t'] + c1['d'] + dl - 0.06 <= w['a'] < c1['t'] + c1['d']: w['a'] = round(w['a'] + hueco_, 3); w['b'] = round(w['b'] + hueco_, 3)
        elif dl > 0 and c2['t'] <= w['a'] < c2['t'] + dl + 0.02: w['a'] = round(w['a'] - hueco_, 3); w['b'] = round(w['b'] - hueco_, 3)
    c1['d'] = round(c1['d'] + dl, 3); c2['src'] = nuevo; c2['t'] = round(c2['t'] + dl, 3); c2['d'] = round(c2['d'] - dl, 3); hechos += 1
    print(f'  unión en {c1["t"] + c1["d"] - dl:.2f} s del largo: {dl:+.2f} s → silencio de {(r[1] - r[0]) * 10} ms')
json.dump(P, open('anim/src/largo35.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(hechos, 'uniones movidas')

# Efectos en los Shorts (altavoz del móvil): volumen propio «vs» para que no tapen la voz.
# Si la voz está sonando en los 0,4 s siguientes al efecto, baja al 40 %; la «cámara» pegada a un golpe (≤0,8 s) se quita.
def voz_db(T):
    for c in P['clips']:
        if c['t'] <= T < c['t'] + c['d']:
            i = int((c['src'] + T - c['t']) * 100); e = E[c['b']]; return e[i] if 0 <= i < len(e) else -120
    return -120
golpes = [s['t'] for s in P['sfx'] if s['n'] in ('px_impact1', 'px_subdrop', 'boom-hit-soft')]
for s in P['sfx']:
    habla = sum(voz_db(s['t'] + k / 100) > U for k in range(40)) > 8
    s['vs'] = 0.4 if habla else 1.0
    if s['n'] == 'px_camara' and any(abs(s['t'] - g) <= 0.8 for g in golpes): s['vs'] = 0.0
json.dump(P, open('anim/src/largo35.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('efectos bajo la voz:', sum(s['vs'] == 0.4 for s in P['sfx']), '· cámaras quitadas:', sum(s['vs'] == 0 for s in P['sfx']))
