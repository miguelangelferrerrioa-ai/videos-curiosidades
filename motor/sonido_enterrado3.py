# Sonido de fondo del vídeo 27 «Enterrado vivo · Parte 3» (copia de sonido_enterrado2.py). Antes: vídeo 26 «Parte 2» (sin música, como la Parte 1): zumbido, latido y respiración que
# siguen al miedo, tierra que cae en cada golpe en la pared izquierda, pitido de oídos con el CO₂ y silencios absolutos
# en «Silencio.» y al apagarse el móvil. Sale como videos/NN/musica/m_0.wav para anim_audio.py.
# Uso: python motor/sonido_enterrado2.py videos/26-enterrado-2
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(27)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)

m = 0.5 + 0.3 * sm(T(7), kw(7, 'vivo'), t) + 0.4 * sm(T(8), kw(8, 'golpear'), t) - 0.2 * sm(T(4), T(5), t) * (1 - sm(T(6), T(7), t))
m = np.clip(m, 0.05, 1.2)
vieja = (t >= T(4)) & (t < T(6))   # foto vieja de 1897: sin cuerpo, sin respiración

br = np.cumsum(rng.standard_normal(N)); br = br - lo(br, 0.5); br = lo(br, 110); br /= np.abs(br).max()
dr = (0.6 * br + 0.25 * np.sin(2 * np.pi * 55 * t) + 0.25 * np.sin(2 * np.pi * 55.6 * t) + 0.12 * np.sin(2 * np.pi * 82.5 * t)) * (0.25 + 0.55 * m)

lat = np.zeros(N); nxt = 0.3
while nxt < TOT - 0.5:
    mm = m[int(nxt * SR)]
    for off, g in ((0, 1.0), (0.13, 0.7)):
        s_ = int((nxt + off) * SR); L = int(0.16 * SR)
        if s_ + L < N:
            e = np.exp(-np.arange(L) / (0.035 * SR)); lat[s_:s_ + L] += g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e
    nxt += 60 / (62 + 55 * mm)
lat *= (0.35 + 0.65 * np.clip(m, 0, 1)) * ~vieja

fr = 0.22 + 0.4 * m
fase = 2 * np.pi * np.cumsum(fr) / SR
env = np.clip(np.sin(fase), 0, 1) ** 1.5 * 0.8 + np.clip(-np.sin(fase), 0, 1) ** 2 * 0.5
resp = bp(rng.standard_normal(N), 350, 1800) * env * (0.25 + 0.5 * np.clip(m, 0, 1)) * ~vieja
resp *= 1 - 0.9 * sm(kw(8, 'deja'), kw(8, 'deja') + 0.2, t)   # contienes el aire al dejar de oír los golpes

# aire que silba por el tubo (desde el fotograma 0) y viento de cementerio en la foto vieja
sil = bp(rng.standard_normal(N), 1800, 4200) * (0.6 + 0.4 * np.sin(t * 0.8) * np.sin(t * 0.33)) * ~vieja
vi = bp(rng.standard_normal(N), 250, 900) * (0.5 + 0.5 * np.sin(t * 0.9)) * vieja
# campana lejana en «sonaba una campana»
cam = np.zeros(N); s0 = int(kw(5, 'campana') * SR); L = int(2.5 * SR); tt = np.arange(L) / SR
if s0 + L < N:
    for fq, g, d in ((523, 1, 1.6), (1250, 0.5, 0.9), (1890, 0.3, 0.6), (2620, 0.15, 0.4)):
        cam[s0:s0 + L] += g * np.sin(2 * np.pi * fq * tt) * np.exp(-tt / d)
cam = bp(cam, 300, 4000)

# golpes del de la izquierda (tierra) que paran
G = [(T(8) - 1.6, 0.5), (T(8) - 1.0, 0.5), (T(8) - 0.4, 0.6), (kw(8, 'izquierda'), 0.6)]
tie = np.zeros(N)
for g, f in G:
    s_ = int(g * SR); L = int(1.2 * SR)
    if s_ + L >= N: continue
    e = np.exp(-np.arange(L) / (0.4 * SR))
    tie[s_:s_ + L] += f * (bp(rng.standard_normal(L), 900, 6000) * e * 0.25 + bp((rng.random(L) < 0.004 * e) * rng.standard_normal(L) * 1.2, 1500, 9000))
# tierra que cae por el tubo, a ratos
tie += bp((rng.random(N) < 0.0006) * rng.standard_normal(N), 2000, 8000) * 0.3 * ~vieja

def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(dr, -20) + nrm(lat, -21) + nrm(resp, -27) + nrm(tie, -24) + nrm(sil, -33) + nrm(vi, -27) + nrm(cam, -24)
# silencio absoluto tras «deja de golpear»
a0, b0 = F[8]['words'][-1]['b'] + 0.05, T(9) - 0.05
if b0 > a0: mix *= 1 - sm(a0, a0 + 0.08, t) * (1 - sm(b0 - 0.05, b0, t))
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', D + '/musica/m_0.wav', round(TOT, 1), 's')
