# Sonido de fondo del vídeo 32 «Enterrado vivo · Parte 5» (FINAL). Copia adaptada de sonido_enterrado4.py: dentro del ataúd
# zumbido, latido y respiración; la cuerda que sube, paladas que se alejan a la izquierda, madera que se rompe y silencio
# absoluto en «nada»; el móvil que zumba en la tumba vacía; fuera, viento de noche, grillos, pasos que corren; proyector
# viejo en el dato de 1832 y un golpe grave en «Fin». Sale como videos/NN/musica/m_0.wav para anim_audio.py.
# Uso: python motor/sonido_enterrado5.py videos/32-enterrado-5
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(32)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def bp(x, lo_, hi): return sosfilt(butter(2, [lo_, hi], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def ruido(n): return rng.standard_normal(n)

ataud = (t < T(4) - 0.15) | ((t >= T(6) - 0.15) & (t < T(8) - 0.15))
fuera = ((t >= T(4) - 0.15) & (t < T(6) - 0.15)) | ((t >= T(8) - 0.15) & (t < T(9) - 0.15)) | (t >= T(10) - 0.15)
vieja = (t >= T(9) - 0.15) & (t < T(10) - 0.15)
MADERA = kw(3, 'romperse') + 0.35; NADA = kw(3, 'nada'); CORRE = kw(8, 'corres')
silencio = sm(NADA - 0.1, NADA, t) * (1 - sm(T(4) - 0.4, T(4) - 0.15, t))
m = np.clip(0.7 + 0.4 * sm(MADERA - 0.5, MADERA, t) - 0.3 * sm(T(6), T(7), t) + 0.5 * sm(T(8), CORRE, t), 0.1, 1.3)

br = np.cumsum(ruido(N)); br = br - lo(br, 0.5); br = lo(br, 110); br /= np.abs(br).max()
dr = (0.6 * br + 0.25 * np.sin(2 * np.pi * 55 * t) + 0.25 * np.sin(2 * np.pi * 55.6 * t) + 0.12 * np.sin(2 * np.pi * 82.5 * t)) * (0.3 + 0.5 * m) * ~vieja
lat = np.zeros(N); nxt = 0.3
while nxt < TOT - 0.5:
    mm = m[int(nxt * SR)]
    for off, g in ((0, 1.0), (0.13, 0.7)):
        s_ = int((nxt + off) * SR); L = int(0.16 * SR)
        if s_ + L < N:
            e = np.exp(-np.arange(L) / (0.035 * SR)); lat[s_:s_ + L] += g * np.sin(2 * np.pi * (48 + 10 * e) * np.arange(L) / SR) * e
    nxt += 60 / (62 + 60 * mm)
lat *= ~vieja
fr = 0.22 + 0.45 * m; fase = 2 * np.pi * np.cumsum(fr) / SR
env = np.clip(np.sin(fase), 0, 1) ** 1.5 * 0.8 + np.clip(-np.sin(fase), 0, 1) ** 2 * 0.5
resp = bp(ruido(N), 350, 1800) * env * (0.3 + 0.5 * np.clip(m, 0, 1)) * (ataud | ((t >= T(8)) & (t < T(9))))

# la cuerda que sube rozando la madera + tierra que cae
ev = np.zeros(N)
def pon(x, a, g=1.0):
    s_ = int(a * SR); n = min(len(x), N - s_)
    if n > 0: ev[s_:s_ + n] += g * x[:n]
L = int(1.8 * SR); pon(bp(ruido(L) * (rng.random(L) < 0.06), 600, 4000) * np.hanning(L), kw(2, 'cuerda'), 0.8)
L = int(1.5 * SR); tt = np.arange(L) / SR; pon(bp((rng.random(L) < 0.01 * np.exp(-tt / 0.6)) * ruido(L), 1500, 9000), kw(2, 'cuerda') + 0.4, 1.0)
# paladas que se alejan (cada vez más sordas y bajas)
g = kw(2, 'paladas'); k = 0
while g < MADERA - 0.6:
    L = int(0.8 * SR); tt = np.arange(L) / SR; e = np.exp(-tt / 0.09); dist = 1 / (1 + 0.5 * k)
    x = np.sin(2 * np.pi * (70 + 40 * e) * tt) * e + lo(ruido(L), 600 * dist + 150) * e * 0.6 + bp(ruido(L), 1200, 5000) * np.exp(-((tt - 0.25) / 0.12) ** 2) * 0.4 * dist
    pon(lo(x, 2500 * dist + 300), g, 0.9 * dist); g += 1.1; k += 1
# madera que se rompe (lejos, a la izquierda)
L = int(1.3 * SR); tt = np.arange(L) / SR
cru = bp(ruido(L) * (rng.random(L) < 0.04 + 0.25 * np.clip(tt / 0.3, 0, 1)), 250, 3000) * np.clip(tt / 0.3, 0, 1) * np.exp(-np.clip(tt - 0.3, 0, None) / 0.18)
sn = np.zeros(L); i0 = int(0.3 * SR); e = np.exp(-np.arange(L - i0) / (0.06 * SR)); sn[i0:] = (lo(ruido(L - i0), 2000) + np.sin(2 * np.pi * 85 * np.arange(L - i0) / SR)) * e
pon(lo(cru * 0.8 + sn * 1.4, 2200), MADERA - 0.3, 1.2)
# el móvil que vibra en la tumba vacía
a = kw(4, 'movil')
for q in range(3):
    L = int(0.35 * SR); tt = np.arange(L) / SR; pon(np.sign(np.sin(2 * np.pi * 160 * tt)) * lo(np.ones(L), 50) * np.hanning(L) * 0.5 + bp(ruido(L), 150, 400) * np.hanning(L) * 0.4, a + 0.1 + 0.6 * q, 0.8)
# la cuerda que vuelve a colgar (crujido de cuerda)
L = int(2.0 * SR); pon(bp(ruido(L) * (rng.random(L) < 0.03), 300, 2500) * np.hanning(L), kw(7, 'cuerda'), 0.7)
# subes: esfuerzo, tierra; luego pasos corriendo sobre hierba
L = int(2.5 * SR); tt = np.arange(L) / SR; pon(bp((rng.random(L) < 0.02) * ruido(L), 800, 7000) + bp(ruido(L), 200, 1200) * 0.3 * np.hanning(L), T(8), 0.9)
p = CORRE - 0.3
while p < T(9) - 0.3:
    L = int(0.18 * SR); tt = np.arange(L) / SR; pon(bp(ruido(L), 300, 3500) * np.exp(-tt / 0.04) + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.03) * 0.8, p, 0.9); p += 0.29 + 0.02 * rng.random()
# noche fuera: viento + grillos
viento = bp(ruido(N), 150, 900) * (0.6 + 0.4 * np.sin(t * 0.37) * np.sin(t * 0.21)) * fuera
gri = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0.3) * (np.sin(2 * np.pi * 1.4 * t) > 0) * fuera
# proyector viejo en el dato
proy = (bp(ruido(N), 250, 900) * 0.5 + (np.sin(2 * np.pi * 18 * t) > 0.92) * bp(ruido(N), 1500, 6000)) * vieja
# golpe grave en «Fin»
L = int(3.0 * SR); tt = np.arange(L) / SR; fin = np.zeros(N); s_ = int(T(10) * SR); n = min(L, N - s_)
fin[s_:s_ + n] = (np.sin(2 * np.pi * (38 + 25 * np.exp(-tt / 0.15)) * tt) * np.exp(-tt / 1.0) + lo(ruido(L), 200) * np.exp(-tt / 0.3) * 0.5)[:n]

def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(dr, -20) + nrm(lat, -21) + nrm(resp, -27) + nrm(ev, -16) + nrm(viento, -27) + nrm(gri, -38) + nrm(proy, -28) + nrm(fin, -14)
mix *= 1 - 0.92 * silencio
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', D + '/musica/m_0.wav', round(TOT, 1), 's')
