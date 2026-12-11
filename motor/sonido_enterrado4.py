# Sonido de fondo del vídeo 28 «Enterrado vivo · Parte 4» (copia de sonido_enterrado3.py): paladas sobre tu cabeza, la tapa que cruje y se raja, aire de la noche por el hueco. Antes: vídeo 27 «Parte 3» (copia de sonido_enterrado2.py). Antes: vídeo 26 «Parte 2» (sin música, como la Parte 1): zumbido, latido y respiración que
# siguen al miedo, tierra que cae en cada golpe en la pared izquierda, pitido de oídos con el CO₂ y silencios absolutos
# en «Silencio.» y al apagarse el móvil. Sale como videos/NN/musica/m_0.wav para anim_audio.py.
# Uso: python motor/sonido_enterrado2.py videos/26-enterrado-2
import json, os, sys, unicodedata, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8'))
F = J['frases']; TOT = J['total'] + 1.5; SR = 44100; N = int(TOT * SR); t = np.arange(N) / SR
rng = np.random.default_rng(28)
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return F[i]['words'][0]['a'] if i < len(F) else J['total']
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return T(i)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)

GOL = json.load(open(D + '/golpes.json')); CRAC = GOL[-1][0]
m = 0.6 + 0.3 * sm(T(3), T(4), t) + 0.5 * sm(CRAC, CRAC + 0.3, t) - 0.3 * sm(T(4), T(5), t) * (1 - sm(T(6), T(7), t))
m = np.clip(m, 0.05, 1.3)
vieja = (t >= T(4)) & (t < T(6))   # película vieja de los ladrones de cuerpos
abre = sm(CRAC, CRAC + 0.2, t)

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

# paladas: golpe sordo a través de la madera + raspado de la pala + tierra que cae (más apagadas en el grabado)
pal = np.zeros(N); tie = np.zeros(N)
for g, f in GOL[:-1]:
    s_ = int(g * SR); L = int(0.9 * SR)
    if s_ + L >= N: continue
    tt = np.arange(L) / SR; e = np.exp(-tt / 0.09)
    golpe = np.sin(2 * np.pi * (70 + 40 * e) * tt) * e + lo(rng.standard_normal(L), 400) * e * 0.6
    ras = bp(rng.standard_normal(L), 1200, 5000) * np.exp(-((tt - 0.25) / 0.12) ** 2) * 0.5
    k = 0.35 if vieja[s_] else 1.0
    pal[s_:s_ + L] += f * k * (golpe + ras)
    e2 = np.exp(-tt / 0.35); tie[s_:s_ + L] += f * k * bp((rng.random(L) < 0.006 * e2) * rng.standard_normal(L), 1500, 9000)
pal = lo(pal, 3000)
# la tapa se raja: crujido largo + chasquido + tierra a chorro
cr = np.zeros(N); s0 = int((CRAC - 0.35) * SR); L = int(1.6 * SR); tt = np.arange(L) / SR
cru = bp(rng.standard_normal(L) * (rng.random(L) < 0.03 + 0.2 * np.clip(tt / 0.35, 0, 1)), 300, 3500) * np.clip(tt / 0.35, 0, 1) * np.exp(-np.clip(tt - 0.35, 0, None) / 0.2)
sn = np.zeros(L); i0 = int(0.35 * SR); e = np.exp(-np.arange(L - i0) / (0.05 * SR)); sn[i0:] = (lo(rng.standard_normal(L - i0), 2500) + np.sin(2 * np.pi * 90 * np.arange(L - i0) / SR)) * e
cr[s0:s0 + L] = cru * 0.8 + sn * 1.6
tie += bp(rng.standard_normal(N), 800, 7000) * sm(CRAC, CRAC + 0.05, t) * np.exp(-np.clip(t - CRAC, 0, None) / 1.2) * 0.6
# aire de la noche por el hueco (abierto, sin la sordina de la tapa) y la cuerda que roza
noche = bp(rng.standard_normal(N), 200, 1600) * (0.6 + 0.4 * np.sin(t * 0.7)) * abre * ~vieja
cu = np.zeros(N); ca = kw(7, 'cuerda'); s0 = int(ca * SR); L = int(1.6 * SR)
if s0 + L < N: cu[s0:s0 + L] = bp(rng.standard_normal(L) * (rng.random(L) < 0.05), 600, 4000) * np.hanning(L)
vi = bp(rng.standard_normal(N), 250, 900) * (0.5 + 0.5 * np.sin(t * 0.9)) * vieja

def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
mix = nrm(dr, -20) + nrm(lat, -21) + nrm(resp, -27) + nrm(pal, -17) + nrm(tie, -26) + nrm(cr, -14) + nrm(noche, -28) + nrm(cu, -26) + nrm(vi, -28)
# medio segundo de silencio absoluto justo después de «Crac»
mix *= 1 - sm(CRAC + 0.55, CRAC + 0.6, t) * (1 - sm(CRAC + 1.0, CRAC + 1.1, t)) * 0.9
mix = mix / np.abs(mix).max() * 0.9
os.makedirs(D + '/musica', exist_ok=True); sf.write(D + '/musica/m_0.wav', np.stack([mix, mix], 1).astype(np.float32), SR)
print('ok', D + '/musica/m_0.wav', round(TOT, 1), 's')
