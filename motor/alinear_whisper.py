# Tiempos palabra a palabra de la voz de ElevenLabs con whisper.cpp (PC Windows), alineados 1:1 con las palabras de `show`.
# Uso: python motor/alinear_whisper.py videos/NN-tema [audio.mp3]
#   sin audio: escribe tiempos PROVISIONALES (2,5 palabras/s) para montar la escena antes de tener la voz.
# Escribe anim/src/<nombre>.json {fps, total, audio, frases: [{a, b, show, clave, color, words: [{w, a, b, oido}]}]}
# y videos/NN/voz_unida.wav (voz a 44,1 kHz para anim_audio.py).
import json, os, re, subprocess, sys, unicodedata, difflib
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # rutas relativas a la raíz del repo
FF = os.path.abspath('anim/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe')
D = sys.argv[1].rstrip('/'); P = json.load(open(D + '/plan.json', encoding='utf-8')); F = P['frases']; N = P['nombre']
W = 'C:/Users/migue/whisper.cpp'
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
toks = lambda s: [w for w in s.split() if nz(w)]

def repartir(show, say, ts):
    """show: palabras a mostrar; say: palabras dichas; ts: [(a, b)] de cada palabra dicha -> [(w, a, b)] por palabra de show"""
    A, B = [nz(w) for w in show], [nz(w) for w in say]; out = [None] * len(show)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): out[i1 + k] = (show[i1 + k], *ts[j1 + k])
        elif i2 > i1:  # p. ej. «1944.» <-> «mil novecientos cuarenta y cuatro.»: se reparte el tramo dicho
            a = ts[j1][0] if j2 > j1 else (ts[j1 - 1][1] if j1 > 0 else 0); b = ts[j2 - 1][1] if j2 > j1 else a + 0.2
            for k in range(i2 - i1): out[i1 + k] = (show[i1 + k], a + (b - a) * k / (i2 - i1), a + (b - a) * (k + 1) / (i2 - i1))
    return out

say = [toks(f['say']) for f in F]; show = [toks(f['show']) for f in F]
if len(sys.argv) < 3:  # provisional
    t = 0.3; ts = []
    for ws in say:
        cur = []
        for w in ws:
            d = 0.1 + 0.043 * len(nz(w)); cur.append((t, t + d)); t += d + (0.35 if re.search(r'[….:;?]$', w) else 0.1 if w.endswith(',') else 0.02)
        ts.append(cur); t += 0.25
    total = t + 1.5; audio = ''
else:
    mp3 = sys.argv[2]; wav16 = D + '/voz_eleven/voz16.wav'; os.makedirs(D + '/voz_eleven', exist_ok=True)
    subprocess.run([FF, '-v', 'error', '-y', '-i', mp3, '-ar', '16000', '-ac', '1', wav16], check=True)
    subprocess.run([FF, '-v', 'error', '-y', '-i', mp3, '-ar', '44100', '-ac', '1', D + '/voz_unida.wav'], check=True)
    subprocess.run([W + '/main.exe', '-m', W + '/ggml-medium.bin', '-l', 'es', '-ml', '1', '-sow', '-oj', '-of', D + '/voz_eleven/whisper', wav16], check=True, capture_output=True)
    J = json.load(open(D + '/voz_eleven/whisper.json', encoding='utf-8'))
    hw = [(x['text'].strip(), x['offsets']['from'] / 1000, x['offsets']['to'] / 1000) for x in J['transcription'] if nz(x['text'])]
    # palabras dichas (todas las frases seguidas) <-> palabras oídas por whisper
    flat = [w for ws in say for w in ws]; A, B = [nz(w) for w in flat], [nz(w[0]) for w in hw]
    got = [None] * len(flat)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): got[i1 + k] = (hw[j1 + k][1], hw[j1 + k][2], hw[j1 + k][0])
        elif tag == 'replace' and j2 > j1:  # se reparte el tramo oído entre las palabras dichas
            a, b = hw[j1][1], hw[j2 - 1][2]
            for k in range(i2 - i1): got[i1 + k] = (a + (b - a) * k / (i2 - i1), a + (b - a) * (k + 1) / (i2 - i1), '~' + ' '.join(h[0] for h in hw[j1:j2]))
    for k in range(len(got)):  # huecos: interpolar entre vecinos
        if got[k] is None:
            p = next((got[j] for j in range(k - 1, -1, -1) if got[j]), (0, 0, '')); n = next((got[j] for j in range(k + 1, len(got)) if got[j]), (p[1] + 0.3, p[1] + 0.3, ''))
            got[k] = (p[1], max(p[1] + 0.05, min(n[0], p[1] + 0.3)), '?')
    ts, k = [], 0
    for ws in say: ts.append([g[:2] for g in got[k:k + len(ws)]]); k += len(ws)
    oido = [g[2] for g in got]
    dur = float(subprocess.run([FF.replace('ffmpeg.exe', 'ffprobe.exe'), '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', D + '/voz_unida.wav'], capture_output=True, text=True).stdout or 0)
    total = round(max(dur, ts[-1][-1][1]) + 1.6, 2); audio = f'{N}/mezcla.wav'
    malos = [(flat[i], oido[i]) for i in range(len(flat)) if oido[i].startswith(('~', '?'))]
    print('palabras no oídas igual:', len(malos), malos[:30])

frases = []
for i, f in enumerate(F):
    ws = repartir(show[i], say[i], ts[i])
    frases.append({'a': round(ws[0][1], 3), 'b': round(ws[-1][2], 3), 'show': f['show'], 'clave': f['clave'], 'color': f.get('color', 'amarillo'),
                   'words': [{'w': w, 'a': round(a, 3), 'b': round(b, 3)} for w, a, b in ws]})
json.dump({'fps': 30, 'total': round(total, 2), 'audio': audio, 'frases': frases}, open(f'anim/src/{N}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', f'anim/src/{N}.json', 'total', round(total, 2), 's')
