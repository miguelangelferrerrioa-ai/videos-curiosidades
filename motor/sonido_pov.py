# Fondo sonoro sintetizado para las series POV (casa 41, ascensor 42–44), sin música. Lee "sonido" de plan.json:
#   "sonido": {"base": "casa"|"ascensor", "fx": [[tipo, frase, palabra_o_null, frase_fin_o_dur], ...]}
# tipos: latido (de frase a frase_fin), sirena (idem), hum (zumbido de ascensor hasta la palabra), zumbido (fluorescente que
# falla, idem), cruje, arrastre, golpe, pasos, clic, caida, freno, interfono, susurro.   Sale en videos/NN/musica/m_0.wav
# Uso: python motor/sonido_pov.py videos/NN
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(41)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    if w:
        for p in F[i]['words']:
            if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def R(n): return rng.standard_normal(n)
def tramo(a, b): return sm(a - 0.1, a + 0.1, t) * (1 - sm(b - 0.1, b + 0.1, t))
cap = {k: np.zeros(N) for k in ('amb', 'ev', 'lat', 'sir')}
def pon(x, a, g=1.0, c='ev'):
    s_ = int(max(0, a) * SR); n = min(len(x), N - s_)
    if n > 0: cap[c][s_:s_ + n] += g * x[:n]
S = P.get('sonido', {}); base = S.get('base', 'casa')
# ambiente y dron grave que crece hacia el final
dron = (np.sin(2 * np.pi * 41 * t) + 0.5 * np.sin(2 * np.pi * 61.5 * t + 1) + 0.3 * lo(R(N), 120) * 8) * (0.6 + 0.4 * sm(0, TOT, t))
amb = lo(R(N), 300 if base == 'casa' else 500) * 0.4 + dron
if base == 'casa':
    tic = np.zeros(N)
    for s_ in np.arange(0.5, TOT, 1.0): pon(bp(R(800), 2000, 5000) * np.exp(-np.arange(800) / 90), s_, 0.08, 'amb')
cap['amb'] += amb
for tipo, i, w, x in S.get('fx', []):
    a = kw(i, w)
    if tipo in ('latido', 'sirena', 'hum', 'zumbido'):
        b = T(x) if isinstance(x, int) else a + float(x or 0)
        if tipo == 'latido':
            nxt = a
            while nxt < b:
                for off, g in ((0, 1.0), (0.28, 0.6)):
                    L = int(0.16 * SR); e = np.exp(-np.arange(L) / (0.035 * SR)); pon(g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e, nxt + off, 1, 'lat')
                nxt += 60 / (80 + 40 * (nxt - a) / max(1, b - a))
        elif tipo == 'sirena':   # sirena lejana tras la ventana / la calle
            f0 = 700 + 250 * np.sin(2 * np.pi * 0.35 * t)
            cap['sir'] += lo(np.sin(2 * np.pi * np.cumsum(f0) / SR), 1800) * tramo(a, b)
        elif tipo == 'hum':
            cap['amb'] += (np.sin(2 * np.pi * 100 * t) * 0.3 + bp(R(N), 80, 400) * 1.5) * tramo(-1, a) * 0.8
        else:   # fluorescente que chisporrotea
            ch = (rng.random(N) < 0.0006).astype(float); ch = np.convolve(ch, np.ones(int(0.04 * SR)), 'same')
            cap['ev'] += (np.sin(2 * np.pi * 120 * t) * 0.2 + bp(R(N), 2000, 6000) * 0.4) * np.clip(ch, 0, 1) * tramo(a, b) * 0.5
        continue
    if tipo == 'cruje':
        L = int(1.4 * SR); tt = np.arange(L) / SR
        pon((bp(R(L) * (rng.random(L) < 0.06), 350, 2400) + 0.3 * np.sin(2 * np.pi * (260 + 140 * np.sin(tt * 4)) * tt)) * np.hanning(L), a)
    elif tipo == 'arrastre':
        L = int(2.2 * SR); pon(lo(bp(R(L), 80, 900) * (0.5 + 0.5 * np.sin(np.arange(L) / SR * 9) ** 2), 700) * np.hanning(L), a - 0.3, 1.2)
    elif tipo == 'golpe':
        L = int(0.9 * SR); tt = np.arange(L) / SR; pon(lo(R(L), 200) * np.exp(-tt / 0.08) * 2 + np.sin(2 * np.pi * 50 * tt) * np.exp(-tt / 0.25), a, 1.3)
    elif tipo == 'pasos':
        for k in range(int(x or 4)):
            L = int(0.25 * SR); tt = np.arange(L) / SR; pon(lo(R(L), 450) * np.exp(-tt / 0.025) + 0.6 * np.sin(2 * np.pi * 80 * tt) * np.exp(-tt / 0.04), a + 0.5 * k, 0.5 + 0.1 * k)
    elif tipo == 'clic':
        for k in range(int(x or 1)):
            L = int(0.05 * SR); pon(bp(R(L), 1500, 6000) * np.exp(-np.arange(L) / (0.006 * SR)), a + 0.35 * k, 0.6)
    elif tipo == 'caida':   # silbido que sube y estruendo
        L = int(2.0 * SR); tt = np.arange(L) / SR; pon(bp(R(L), 300, 3000) * sm(0, 1.8, tt) * (1 - sm(1.85, 2.0, tt)), a, 1.0)
    elif tipo == 'freno':   # chirrido metálico
        L = int(0.9 * SR); tt = np.arange(L) / SR; pon((np.sin(2 * np.pi * (2400 - 900 * tt) * tt) * 0.5 + bp(R(L), 2500, 7000) * 0.6) * np.exp(-tt / 0.4), a, 1.0)
    elif tipo == 'interfono':
        L = int((x or 1.5) * SR); pon(bp(R(L), 800, 3500) * (rng.random(L) < 0.3) * np.hanning(L), a - 0.4, 0.7)
    elif tipo == 'susurro':
        L = int(1.2 * SR); pon(bp(R(L), 2500, 7000) * np.hanning(L) ** 2, a, 0.6)
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20) if np.abs(x).max() > 0 else x
mix = nrm(cap['amb'], -30) + nrm(cap['ev'], -18) + nrm(cap['lat'], -22) + nrm(cap['sir'], -30)
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', round(TOT, 1), 's')
