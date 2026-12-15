# Sonido de fondo del vídeo 40 «Alguien vive en tu casa · Parte 2» (sin música, como la Parte 1): bajo el edredón todo suena
# apagado; la respiración que sale del armario; los toques al marcar, el tono de llamada y una voz lejana de la operadora;
# dron grave en el dato; los dos tonos del «5»; la respiración SE PARA (silencio + latido); la puerta cruje, pasos en la
# tarima; el móvil vibra. Sale como videos/NN/musica/m_0.wav para anim_audio.py.   Uso: python motor/sonido_casa2.py videos/40-casa-2
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(40)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def R(n): return rng.standard_normal(n)
S = lambda k: 0 if k == 0 else T(k) - 0.15
def tramo(a, b): return sm(a - 0.1, a + 0.1, t) * (1 - sm(b - 0.1, b + 0.1, t))
ev = np.zeros(N)
def pon(x, a, g=1.0):
    s_ = int(max(0, a) * SR); n = min(len(x), N - s_)
    if n > 0: ev[s_:s_ + n] += g * x[:n]
PARA = kw(7, 'para'); P1, P2 = F[5]['words'][1]['a'], F[5]['words'][2]['a']

# habitación de noche (bajo el edredón: apagada) + reloj de la mesilla
_c = bp(R(N), 60, 500); _k = sm(S(6) - 0.3, S(6), t); casa = (lo(_c, 300) * (1 - _k) + lo(_c, 1200) * _k) * (1 - 0.7 * sm(PARA - 0.05, PARA + 0.05, t) * (1 - sm(S(8), S(8) + 0.3, t)))
tic = np.zeros(N)
for a in np.arange(0.4, TOT - 0.2, 1.0):
    L = int(0.03 * SR); tt = np.arange(L) / SR; s_ = int(a * SR); tic[s_:s_ + L] += bp(R(L), 2500, 6000) * np.exp(-tt / 0.005)
tic *= 0.35 + 0.65 * sm(PARA - 0.1, PARA, t)   # en el silencio se oye más
# la respiración del armario: lenta, ronca, apagada; se corta de golpe en «se para»
fr = 2 * np.pi * np.cumsum(np.full(N, 0.26)) / SR
env = np.clip(np.sin(fr), 0, 1) ** 1.5 + 0.6 * np.clip(-np.sin(fr), 0, 1) ** 2
resp = lo(bp(R(N), 220, 1300) * env, 1000) * (1 - sm(PARA - 0.02, PARA + 0.03, t)) * (0.7 + 0.3 * sm(S(5), S(6), t))
resp *= 1 - 0.6 * tramo(S(3), S(5))   # baja mientras hablamos del dato
# marcar: tres toques en la pantalla; tono de llamada (doble timbre británico) hasta que contestan; voz lejana de la operadora
for k in range(3):
    L = int(0.05 * SR); tt = np.arange(L) / SR; pon(bp(R(L), 1500, 5000) * np.exp(-tt / 0.006), S(1) + 0.55 + 0.22 * k, 0.5)
ring = (np.sin(2 * np.pi * 400 * t) + np.sin(2 * np.pi * 450 * t)) * ((t % 3.0 < 0.4) | ((t % 3.0 > 0.6) & (t % 3.0 < 1.0))) * tramo(S(1) + 1.2, kw(2, 'contestan'))
ope = bp(R(N), 300, 2600) * (0.5 + 0.5 * np.sin(2 * np.pi * 4.3 * t) * np.sin(2 * np.pi * 1.7 * t + 1)) ** 2 * tramo(kw(2, 'contestan'), S(3) + 0.3)
ope = bp(ope, 400, 2400)   # sale por el auricular: delgada
# el dato: dron grave que sube
dron = (np.sin(2 * np.pi * 41 * t) + 0.6 * np.sin(2 * np.pi * 61.5 * t) + 0.4 * np.sin(2 * np.pi * 82.4 * t)) * tramo(S(3), S(5) + 0.4) * (0.6 + 0.4 * sm(S(3), S(5), t))
# «Pulsas. 5. 5.»: tonos DTMF del 5 (770 + 1336 Hz)
for a in (P1, P2):
    L = int(0.14 * SR); tt = np.arange(L) / SR; pon((np.sin(2 * np.pi * 770 * tt) + np.sin(2 * np.pi * 1336 * tt)) * np.hanning(L), a, 0.35)
# silencio + latido desde «se para» hasta el final, cada vez más rápido
lat = np.zeros(N); nxt = PARA + 0.5
while nxt < TOT - 0.5:
    for off, g in ((0, 1.0), (0.13, 0.7)):
        s_ = int((nxt + off) * SR); L = int(0.16 * SR)
        if s_ + L < N: e = np.exp(-np.arange(L) / (0.035 * SR)); lat[s_:s_ + L] += g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e
    nxt += 60 / (72 + 48 * sm(PARA, S(10), nxt))
# la puerta del armario cruje (larga) y pasos descalzos sobre la tarima, cada vez más cerca
a = S(8) + 0.05; L = int(1.6 * SR); tt = np.arange(L) / SR
cru = bp(R(L) * (rng.random(L) < 0.02 + 0.06 * np.sin(np.pi * tt / 1.6) ** 2), 350, 2400) + np.sin(2 * np.pi * (260 + 140 * np.sin(tt * 4)) * tt) * 0.3 * np.sin(np.pi * tt / 1.6)
pon(cru * np.hanning(L), a, 1.0)
for k, g in enumerate((0.45, 0.6, 0.8, 1.0)):
    L = int(0.25 * SR); tt = np.arange(L) / SR
    pon(lo(R(L), 450) * np.exp(-tt / 0.025) + 0.6 * np.sin(2 * np.pi * 80 * tt) * np.exp(-tt / 0.04) + 0.3 * bp(R(L), 1500, 3000) * np.exp(-tt / 0.01), kw(8, 'pasos') + 0.05 + 0.5 * k, g)
# el móvil vibra (dos zumbidos) bajo la almohada
for k in range(2):
    L = int(0.45 * SR); tt = np.arange(L) / SR; pon(lo(np.sign(np.sin(2 * np.pi * 165 * tt)) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * tt)), 900) * np.hanning(L), kw(9, 'vibra') - 0.1 + 0.6 * k, 0.8)
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(casa, -36) + nrm(tic, -32) + nrm(resp, -21) + nrm(ring, -30) + nrm(ope, -33) + nrm(dron, -25) + nrm(ev, -17) + nrm(lat, -21)
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', round(TOT, 1), 's')
