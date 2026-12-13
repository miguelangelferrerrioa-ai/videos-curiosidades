# Sonido de fondo del vídeo 33 «Alguien vive en tu casa · Parte 1» (sin música, como «Enterrado vivo»): zumbido de la nevera y
# su puerta, gotas en la ducha, pitido de la cámara al instalarla, zumbido digital de la grabación, la puerta del armario que
# cruje y pasos; tensión grave en el dato; de noche, reloj, latido y una respiración que sale del armario.
# Sale como videos/NN/musica/m_0.wav para anim_audio.py.   Uso: python motor/sonido_casa1.py videos/33-casa-1
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(33)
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
ev = np.zeros(N)
def pon(x, a, g=1.0):
    s_ = int(max(0, a) * SR); n = min(len(x), N - s_)
    if n > 0: ev[s_:s_ + n] += g * x[:n]
def tramo(a, b): return sm(a - 0.1, a + 0.1, t) * (1 - sm(b - 0.1, b + 0.1, t))

# casa de día: tono de habitación + nevera (zumbido 50 Hz y armónicos) mientras está abierta
casa = bp(R(N), 80, 600) * 0.5 * tramo(0, S(9))
nev = (np.sin(2 * np.pi * 50 * t) * 0.5 + np.sin(2 * np.pi * 100 * t) * 0.3 + bp(R(N), 150, 400) * 0.3) * tramo(0, S(2))
L = int(0.5 * SR); tt = np.arange(L) / SR; pon(lo(R(L), 900) * np.exp(-tt / 0.08) + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.06), 0.15, 1.0)   # la puerta de la nevera se despega
# ducha: gotas
for k in range(14):
    a = S(2) + rng.uniform(0, T(3) - S(2)); L = int(0.08 * SR); tt = np.arange(L) / SR
    pon(np.sin(2 * np.pi * (900 + 1500 * rng.random()) * tt * (1 + 3 * tt)) * np.exp(-tt / 0.012), a, 0.6)
# la cámara: clic + pitido doble al emparejarla
a = kw(3, 'camara'); L = int(0.1 * SR); tt = np.arange(L) / SR
for k in range(2): pon(np.sin(2 * np.pi * 2400 * tt) * np.hanning(L), a + 0.5 + 0.15 * k, 0.5)
# grabación de la cámara: zumbido digital; crujido de la puerta del armario; pasos sobre la tarima
cam = (bp(R(N), 2000, 7000) * 0.3 + np.sin(2 * np.pi * 15750 * t) * 0.05 + np.sin(2 * np.pi * 120 * t) * 0.2) * tramo(S(5), S(8))
a = kw(5, 'abre'); L = int(2.0 * SR); tt = np.arange(L) / SR
cru = bp(R(L) * (rng.random(L) < 0.02 + 0.05 * np.sin(np.pi * tt / 2) ** 2), 400, 2500) + np.sin(2 * np.pi * (300 + 120 * np.sin(tt * 5)) * tt) * 0.25 * np.sin(np.pi * tt / 2)
pon(cru * np.hanning(L), a, 0.9)
for k in range(4):
    L = int(0.25 * SR); tt = np.arange(L) / SR; pon(lo(R(L), 500) * np.exp(-tt / 0.03) + np.sin(2 * np.pi * 85 * tt) * np.exp(-tt / 0.05), kw(6, 'alguien') + 0.1 + 0.55 * k, 0.9)
# el dato: dron grave de tensión que sube
dron = (np.sin(2 * np.pi * 41 * t) + 0.6 * np.sin(2 * np.pi * 61.5 * t) + 0.4 * np.sin(2 * np.pi * 82.4 * t * (1 + 0.002 * np.sin(t)))) * tramo(S(7), S(9)) * (0.6 + 0.4 * sm(S(7), S(9), t))
# noche: reloj, grillos lejos, latido y la respiración del armario
noche = tramo(S(9), TOT)
tic = np.zeros(N)
for a in np.arange(S(9), TOT - 0.2, 1.0):
    L = int(0.03 * SR); tt = np.arange(L) / SR; s_ = int(a * SR); tic[s_:s_ + L] += bp(R(L), 2500, 6000) * np.exp(-tt / 0.005)
gri = np.sin(2 * np.pi * 4200 * t) * (np.sin(2 * np.pi * 26 * t) > 0.3) * (np.sin(2 * np.pi * 1.2 * t) > 0) * noche * 0.3
lat = np.zeros(N); nxt = S(10)
while nxt < TOT - 0.5:
    for off, g in ((0, 1.0), (0.13, 0.7)):
        s_ = int((nxt + off) * SR); L = int(0.16 * SR)
        if s_ + L < N: e = np.exp(-np.arange(L) / (0.035 * SR)); lat[s_:s_ + L] += g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e
    nxt += 60 / (70 + 40 * sm(S(10), S(11), nxt))
ra = kw(10, 'respiracion') - 0.6; fr = 2 * np.pi * np.cumsum(np.full(N, 0.24)) / SR
env = np.clip(np.sin(fr), 0, 1) ** 1.5 + 0.6 * np.clip(-np.sin(fr), 0, 1) ** 2
resp = lo(bp(R(N), 250, 1400) * env, 1200) * sm(ra, ra + 1.0, t)   # apagada: viene de dentro del armario
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(casa, -34) + nrm(nev, -30) + nrm(ev, -18) + nrm(cam, -32) + nrm(dron, -24) + nrm(tic, -30) + nrm(gri, -40) + nrm(lat, -22) + nrm(resp, -22)
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', round(TOT, 1), 's')
