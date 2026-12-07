# Sonido de fondo del vídeo 25 «Enterrado vivo» (estilo grabación encontrada: SIN música, solo lo que grabaría el móvil):
# zumbido grave que sube con el miedo, latido, respiración, tierra que cae en cada golpe y, en la tumba del siglo XIX,
# viento y una campana lejana. Sale como «música» (videos/NN/musica/m_0.wav) para que anim_audio.py la mezcle y la baje bajo la voz.
# Uso: python motor/sonido_enterrado.py videos/25-enterrado-1
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(25)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def lp(x, fc):  # paso bajo de un polo, aplicado dos veces
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); z = 0.0
    for _ in range(2):
        from scipy.signal import lfilter
        x = lfilter([1 - a], [1, -a], x)
    return x
from scipy.signal import butter, sosfilt
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)

# curva de miedo (la misma idea que en Blender)
m = 0.35 + 0.4 * sm(T(2), T(3), t) + 0.25 * sm(T(4), kw(4, 'nadie'), t) - 0.55 * sm(T(7), T(7) + 1.2, t) \
    + 0.35 * sm(T(8), kw(8, 'toneladas'), t) + 0.25 * sm(T(13), T(14), t) + 0.3 * sm(T(14), T(15), t)
m = np.clip(m, 0.05, 1.2)
tumba = (t >= T(12)) & (t < T(13))
dentro = 1 - sm(T(12) - 0.05, T(12) + 0.05, t) + sm(T(13) - 0.05, T(13) + 0.05, t)

# 1) zumbido grave (ruido marrón filtrado + dos senos que baten)
br = np.cumsum(rng.standard_normal(N)); br -= lp(br, 0.5); br = lp(br, 110); br /= np.abs(br).max()
dr = 0.6 * br + 0.25 * np.sin(2 * np.pi * 55 * t) + 0.25 * np.sin(2 * np.pi * 55.6 * t) + 0.12 * np.sin(2 * np.pi * 82.5 * t + np.sin(t * 0.3))
dr *= (0.25 + 0.55 * m) * dentro

# 2) latido: lub-dub cuyo ritmo sigue al miedo
lat = np.zeros(N); ph = 0.0; k = 0; nxt = 0.4
while nxt < TOT - 0.5:
    i0 = int(nxt * SR); mm = m[i0]
    for off, g in ((0, 1.0), (0.13, 0.7)):
        s = int((nxt + off) * SR); L = int(0.16 * SR)
        if s + L < N:
            e = np.exp(-np.arange(L) / (0.035 * SR)); lat[s:s + L] += g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e
    bpm = 62 + 55 * mm
    nxt += 60 / bpm
lat *= (0.35 + 0.65 * np.clip(m, 0, 1)) * dentro

# 3) respiración (ruido en banda, inspira/espira), lenta al «respiras despacio», contenida un momento
fr = 0.22 + 0.4 * m
fr = np.where((t >= T(7)) & (t < T(8)), 0.16, fr)
fase = 2 * np.pi * np.cumsum(fr) / SR
env = np.clip(np.sin(fase), 0, 1) ** 1.5 * 0.8 + np.clip(-np.sin(fase), 0, 1) ** 2 * 0.5
resp = bp(rng.standard_normal(N), 350, 1800) * env * (0.25 + 0.5 * np.clip(m, 0, 1)) * dentro
resp *= 1 - 0.9 * sm(kw(7, 'tres') + 0.3, kw(7, 'tres') + 0.5, t) * (1 - sm(T(8) - 0.3, T(8), t))  # contiene el aire

# 4) tierra que cae en cada golpe (crepitar de granos + siseo)
G = [(kw(2, 'tierra'), 1.0), (kw(2, 'tierra') + 0.6, 0.6), (kw(2, 'cayendo') + 0.3, 0.8), (kw(3, 'enterrado'), 1.2),
     (kw(4, 'golpeas'), 0.7), (kw(4, 'golpeas') + 0.25, 0.7), (kw(4, 'tapa'), 0.8),
     (kw(8, 'tierra'), 0.5), (kw(8, 'toneladas'), 1.3), (kw(8, 'empujar') + 0.1, 0.9), (kw(8, 'sirve'), 0.5)]
o = F[14]['words'][-1]['b'] + 0.5; G += [(o, 1.0), (o + 0.45, 1.0), (o + 0.9, 1.2)]
tie = np.zeros(N)
for g, f in G:
    s = int(g * SR); L = int(1.4 * SR)
    if s + L >= N: continue
    e = np.exp(-np.arange(L) / (0.45 * SR))
    sis = bp(rng.standard_normal(L), 900, 6000) * e * 0.25
    cr = (rng.random(L) < 0.004 * e) * rng.standard_normal(L) * 1.2
    tie[s:s + L] += f * (sis + bp(cr, 1500, 9000))
# goteo de tierra suave y constante
tie += bp((rng.random(N) < 0.0004) * rng.standard_normal(N), 2000, 8000) * 0.25 * dentro

# 5) tumba del siglo XIX: viento + campana lejana
vi = bp(rng.standard_normal(N), 250, 900) * (0.5 + 0.5 * np.sin(t * 0.9) * np.sin(t * 0.37)) * tumba * 0.9
cam = np.zeros(N); s = int(kw(12, 'campana') * SR); L = int(3.0 * SR); tt = np.arange(L) / SR
if s + L < N:
    for fq, g, d in ((523, 1, 1.6), (1250, 0.5, 0.9), (1890, 0.3, 0.6), (2620, 0.15, 0.4)):
        cam[s:s + L] += g * np.sin(2 * np.pi * fq * tt) * np.exp(-tt / d)
    cam[s + int(0.9 * SR):s + int(0.9 * SR) + L] += 0.6 * cam[s:s + L][:N - s - int(0.9 * SR)]
cam = bp(cam, 300, 4000) * 0.35

def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(dr, -20) + nrm(lat, -21) + nrm(resp, -27) + nrm(tie, -24) + nrm(vi, -26) + cam
# silencios (cero digital): tras «Nadie responde» y antes de los golpes de arriba
for a, b in ((F[4]['words'][-1]['b'] + 0.15, T(5) - 0.1), (F[14]['words'][-1]['b'] + 0.05, o - 0.02)):
    if b > a: g = 1 - sm(a, a + 0.08, t) * (1 - sm(b - 0.05, b, t)); mix *= g
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', D + '/musica/m_0.wav', round(TOT, 1), 's')
