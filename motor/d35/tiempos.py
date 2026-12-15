# Tiempos del vídeo 35 (formato largo, voz en 5 bloques de ~2 min).
# Uso: python motor/d35/tiempos.py            → anim/src/datos35.json
# Si existe videos/35-inventos-error/voz_eleven/bloqueN.mp3 usa whisper.cpp (tiempos reales); si no, tiempos PROVISIONALES.
# Cada parte (gancho, 20…1, retenciones, cierre) se coloca por separado: cortinilla antes de cada dato, intro tras el gancho.
import json, os, re, subprocess, sys, unicodedata, difflib
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(RAIZ)
D = 'videos/35-inventos-error'; G = json.load(open(D + '/guion.json', encoding='utf-8'))
FF = os.path.abspath('anim/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe'); W = 'C:/Users/migue/whisper.cpp'
PUB = 'anim/public/datos20/v35'
nz = lambda s: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', s.lower()).replace('n\u0303', 'ñ').encode('ascii', 'ignore').decode())
toks = lambda s: [w for w in s.split() if nz(w)]
INTRO, CORT, PAUSA, FINAL = 6.5, 1.2, 1.0, 15.0   # FINAL: pantalla final (tarjetas de YouTube); el vídeo debe pasar de 10:00

# ---------- números en letra → cifras (para los subtítulos) ----------
U = {'cero': 0, 'un': 1, 'uno': 1, 'una': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9, 'diez': 10, 'once': 11, 'doce': 12,
     'trece': 13, 'catorce': 14, 'quince': 15, 'dieciseis': 16, 'diecisiete': 17, 'dieciocho': 18, 'diecinueve': 19, 'veinte': 20, 'veintiun': 21, 'veintiuno': 21, 'veintiuna': 21,
     'veintidos': 22, 'veintitres': 23, 'veinticuatro': 24, 'veinticinco': 25, 'veintiseis': 26, 'veintisiete': 27, 'veintiocho': 28, 'veintinueve': 29, 'treinta': 30, 'cuarenta': 40,
     'cincuenta': 50, 'sesenta': 60, 'setenta': 70, 'ochenta': 80, 'noventa': 90, 'cien': 100, 'ciento': 100, 'doscientos': 200, 'doscientas': 200, 'trescientos': 300, 'trescientas': 300,
     'cuatrocientos': 400, 'cuatrocientas': 400, 'quinientos': 500, 'quinientas': 500, 'seiscientos': 600, 'seiscientas': 600, 'setecientos': 700, 'setecientas': 700,
     'ochocientos': 800, 'ochocientas': 800, 'novecientos': 900, 'novecientas': 900}
def es_num(w): return nz(w) in U or nz(w) in ('mil', 'millon', 'millones')
def valor(ws):
    tot, cur = 0, 0
    for w in ws:
        n = nz(w)
        if n == 'y': continue
        if n == 'mil': cur = (cur or 1) * 1000; tot += cur; cur = 0
        elif n in ('millon', 'millones'): tot = (tot + cur) * 1_000_000; cur = 0
        else: cur += U[n]
    return tot + cur
def fmt(n, contexto):
    if 1000 <= n <= 2100 and not contexto: return str(n)          # años
    return f'{n:,}'.replace(',', '.')
def cifras(words):
    """words: [(w, a, b)] → agrupa números en letra en una sola palabra con cifras (no toca «un/una» sueltos)."""
    out, i = [], 0
    while i < len(words):
        if es_num(words[i][0]) and nz(words[i][0]) not in ('millon', 'millones'):   # «millones de personas» sin cifra delante: se deja en letra
            j = i
            while not re.search(r'[.,:;…?!]$', words[j][0]) and j + 1 < len(words) and (es_num(words[j + 1][0]) or (nz(words[j + 1][0]) == 'y' and j + 2 < len(words) and es_num(words[j + 2][0]) and nz(words[j][0]) in U and U[nz(words[j][0])] >= 30 and U[nz(words[j][0])] < 100)):
                j += 1
            grupo = words[i:j + 1]
            tras_numero = i > 0 and nz(words[i - 1][0]) == 'numero'
            if len(grupo) == 1 and (nz(grupo[0][0]) in ('un', 'una', 'uno') or (U.get(nz(grupo[0][0]), 99) < 10 and not tras_numero)): out.append(grupo[0]); i += 1; continue
            punt = re.sub(r'^.*?([.,:;…?!]*)$', r'\1', grupo[-1][0]); n = valor([g[0] for g in grupo])
            sig = nz(words[j + 1][0]) if j + 1 < len(words) else ''
            out.append((fmt(n, sig in ('kilometros', 'km', 'toneladas', 'personas', 'troncos', 'anos', 'metros', 'litros', 'millones', 'veces')) + punt, grupo[0][1], grupo[-1][2])); i = j + 1
        else: out.append(words[i]); i += 1
    return out

# ---------- tiempos de cada bloque ----------
def provisional(partes):
    t = 0.2; res = []
    for p in partes:
        cur = []
        for w in toks(p['say']):
            d = 0.1 + 0.043 * len(nz(w)); cur.append((w, t, t + d)); t += d + (0.35 if re.search(r'[….:;?]$', w) else 0.1 if w.endswith(',') else 0.02)
        res.append(cur); t += 0.3
    return res, t + 0.3

def whisper(nb, partes):
    mp3 = f'{D}/voz_eleven/bloque{nb}.mp3'; w16 = f'{D}/voz_eleven/b{nb}_16.wav'
    subprocess.run([FF, '-v', 'error', '-y', '-i', mp3, '-ar', '16000', '-ac', '1', w16], check=True)
    subprocess.run([FF, '-v', 'error', '-y', '-i', mp3, '-ar', '44100', '-ac', '2', f'{PUB}/voz_b{nb}.wav'], check=True)
    if not os.path.exists(f'{D}/voz_eleven/b{nb}.json'): subprocess.run([W + '/main.exe', '-m', W + '/ggml-medium.bin', '-l', 'es', '-ml', '1', '-sow', '-oj', '-of', f'{D}/voz_eleven/b{nb}', w16], check=True, capture_output=True)
    J = json.load(open(f'{D}/voz_eleven/b{nb}.json', encoding='utf-8'))
    hw = [(x['text'].strip(), x['offsets']['from'] / 1000, x['offsets']['to'] / 1000) for x in J['transcription'] if nz(x['text'])]
    flat = [w for p in partes for w in toks(p['say'])]; A, B = [nz(w) for w in flat], [nz(h[0]) for h in hw]; got = [None] * len(flat)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): got[i1 + k] = hw[j1 + k][1:]
        elif tag == 'replace' and j2 > j1:
            a, b = hw[j1][1], hw[j2 - 1][2]
            for k in range(i2 - i1): got[i1 + k] = (a + (b - a) * k / (i2 - i1), a + (b - a) * (k + 1) / (i2 - i1))
    for k in range(len(got)):
        if got[k] is None:
            p = next((got[j] for j in range(k - 1, -1, -1) if got[j]), (0, 0)); got[k] = (p[1], p[1] + 0.25)
    res, k = [], 0
    for p in partes:
        ws = toks(p['say']); res.append([(w, *got[k + i]) for i, w in enumerate(ws)]); k += len(ws)
    dur = float(subprocess.run([FF.replace('ffmpeg.exe', 'ffprobe.exe'), '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], capture_output=True, text=True).stdout)
    print(f'bloque {nb}: whisper, {dur:.1f} s, {sum(1 for g in got if g is None)} huecos')
    return res, dur

partes_out, t, audios = [], 0.0, []
for b in G:
    nb = b['bloque']; real = os.path.exists(f'{D}/voz_eleven/bloque{nb}.mp3')
    ws_partes, dur = whisper(nb, b['partes']) if real else provisional(b['partes'])
    if real: audios.append(f'datos20/v35/voz_b{nb}.wav')
    # cortes entre partes: en el punto más silencioso del hueco entre la última palabra de una y la primera de la siguiente
    # (si no, el tramo de un dato se lleva el «Número…» del siguiente y suena cortado)
    cortes = []
    if real:
        import wave, array, math
        wv = wave.open(f'{PUB}/voz_b{nb}.wav'); sr = wv.getframerate(); ch = wv.getnchannels(); x = array.array('h', wv.readframes(wv.getnframes()))
        hop = int(sr * 0.01); rms = [math.sqrt(sum(v * v for v in x[i * ch:(i + hop) * ch:ch * 4]) / max(1, len(x[i * ch:(i + hop) * ch:ch * 4]))) for i in range(0, len(x) // ch - hop, hop)]
        for k in range(len(ws_partes) - 1):
            lo, hi = ws_partes[k][-1][1] - 0.2, ws_partes[k + 1][0][2] + 0.4
            i0, i1 = int(lo * 100), int(hi * 100)
            # ventana de 80 ms más silenciosa entre el final de una parte y el principio de la siguiente
            best = min(range(i0, max(i0 + 1, i1 - 8)), key=lambda i: sum(rms[i:i + 8]))
            cortes.append((best + 4) / 100)
    for j, (p, ws) in enumerate(zip(b['partes'], ws_partes)):
        es_dato = p['id'].isdigit()
        if es_dato: t += CORT                                   # cortinilla (la voz «Número X» entra al final de la cortinilla)
        a0 = cortes[j - 1] if real and j > 0 else max(0.0, ws[0][1] - 0.12)
        a1 = cortes[j] if real and j < len(cortes) else ws[-1][2] + 0.35     # tramo de la voz del bloque
        off = t - a0
        words = [(w, round(a + off, 3), round(bb + off, 3)) for w, a, bb in ws]
        partes_out.append({'id': p['id'], 'bloque': nb, 'ini': round(t, 3), 'fin': round(t + a1 - a0, 3), 'a0': round(a0, 3), 'a1': round(a1, 3), 'real': real,
                           'words': [{'w': w, 'a': a, 'b': bb} for w, a, bb in cifras(words)]})
        t += a1 - a0 + PAUSA
        if p['id'] == 'gancho': t += INTRO
total = round(t + FINAL, 2)
json.dump({'fps': 30, 'total': total, 'intro': INTRO, 'cort': CORT, 'audios': audios, 'partes': partes_out}, open('anim/src/datos35.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok anim/src/datos35.json total', total, 's =', f'{int(total // 60)}:{int(total % 60):02d}')
for p in partes_out: print(f"{p['id']:>10} {p['ini']:7.1f} {p['fin']:7.1f}  {' '.join(w['w'] for w in p['words'])[:90]}")
