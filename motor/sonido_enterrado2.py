# Sonido de fondo del vídeo 26 «Enterrado vivo · Parte 2» (sin música, como la Parte 1): zumbido, latido y respiración que
# siguen al miedo, tierra que cae en cada golpe en la pared izquierda, pitido de oídos con el CO₂ y silencios absolutos
# en «Silencio.» y al apagarse el móvil. Sale como videos/NN/musica/m_0.wav para anim_audio.py.
# Uso: python motor/sonido_enterrado2.py videos/26-enterrado-2
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(26)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)

m = 0.45 + 0.3 * sm(T(5), T(7), t) - 0.3 * sm(T(8), kw(8, 'silencio'), t) + 0.6 * sm(T(9), kw(9, 'contestan'), t) \
    + 0.2 * sm(T(10), T(11), t) + 0.3 * sm(T(12), T(13), t)
m = np.clip(m, 0.05, 1.2)

br = np.cumsum(rng.standard_normal(N)); br = br - lo(br, 0.5); br = lo(br, 110); br /= np.abs(br).max()
dr = (0.6 * br + 0.25 * np.sin(2 * np.pi * 55 * t) + 0.25 * np.sin(2 * np.pi * 55.6 * t) + 0.12 * np.sin(2 * np.pi * 82.5 * t)) * (0.25 + 0.55 * m)

lat = np.zeros(N); nxt = 0.3
while nxt < TOT - 0.5:
    mm = m[int(nxt * SR)]
    for off, g in ((0, 1.0), (0.13, 0.7)):
        s = int((nxt + off) * SR); L = int(0.16 * SR)
        if s + L < N:
            e = np.exp(-np.arange(L) / (0.035 * SR)); lat[s:s + L] += g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e
    nxt += 60 / (62 + 55 * mm)
lat *= 0.35 + 0.65 * np.clip(m, 0, 1)

fr = 0.22 + 0.4 * m
fase = 2 * np.pi * np.cumsum(fr) / SR
env = np.clip(np.sin(fase), 0, 1) ** 1.5 * 0.8 + np.clip(-np.sin(fase), 0, 1) ** 2 * 0.5
resp = bp(rng.standard_normal(N), 350, 1800) * env * (0.25 + 0.5 * np.clip(m, 0, 1))

c = kw(9, 'golpes'); G = [(kw(8, 'una'), 0.8), (kw(8, 'dos'), 0.8), (c - 0.55, 1.1), (c + 0.05, 1.3)]
tie = np.zeros(N)
for g, f in G:
    s = int(g * SR); L = int(1.4 * SR)
    if s + L >= N: continue
    e = np.exp(-np.arange(L) / (0.45 * SR))
    tie[s:s + L] += f * (bp(rng.standard_normal(L), 900, 6000) * e * 0.25 + bp((rng.random(L) < 0.004 * e) * rng.standard_normal(L) * 1.2, 1500, 9000))
tie += bp((rng.random(N) < 0.0004) * rng.standard_normal(N), 2000, 8000) * 0.25

# pitido de oídos del CO₂ (frase 10), sube y se va
pit = np.sin(2 * np.pi * 5200 * t) * sm(T(10), kw(10, 'desmayas'), t) * (1 - sm(T(11), T(11) + 0.6, t))

def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(dr, -20) + nrm(lat, -21) + nrm(resp, -27) + nrm(tie, -24) + nrm(pit, -34)
# silencios absolutos: tras «Silencio.» hasta los golpes de respuesta; y tras «Oscuridad.» un instante
sil = F[8]['words'][-1]['b'] + 0.05
for a, b in ((sil, c - 0.57), (F[12]['words'][-1]['b'] + 0.05, T(13) - 0.05)):
    if b > a: mix *= 1 - sm(a, a + 0.08, t) * (1 - sm(b - 0.05, b, t))
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', D + '/musica/m_0.wav', round(TOT, 1), 's')
