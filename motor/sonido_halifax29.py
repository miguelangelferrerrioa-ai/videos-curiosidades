# Sonido del vídeo 29 «La explosión de Halifax»: fondo oscuro sintetizado (pad grave), viento y fuego, el golpe del choque,
# dos estallidos (gancho y «estalla»), la onda, retumbos, golpes en las cifras y la voz (si ya está en voz_eleven/) por encima.
# Tiempos desde anim/src/halifax.json (los mismos cálculos que anim/src/Halifax.tsx). Sale en anim/public/halifax29/mezcla.wav.
import numpy as np, soundfile as sf, os, json, subprocess, glob, unicodedata, re
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open('anim/src/halifax.json', encoding='utf-8')); F = D['frases']
SR = 44100; TOT = D['total'] + 0.3; N = int(TOT * SR); t = np.arange(N) / SR; rng = np.random.default_rng(1917)
def nz(s): return re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', s).lower())
def kw(i, w): return next((p['a'] for p in F[i]['words'] if nz(w) in nz(p['w'])), F[i]['words'][0]['a'])
def T(i): return F[i]['words'][0]['a'] if i < len(F) else D['total']
def S(i): return 0 if i == 0 else (D['total'] if i >= len(F) else T(i) - 0.3)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
EX = kw(5, 'estalla'); G = 0.45 / min(1.6, max(0.55, 4.8 / S(1)))       # destellos (como en Halifax.tsx)
CHOQUE = S(1) + 2.6 / min(1.6, max(0.55, 4.2 / (S(2) - S(1))))
# fondo: pad grave en re menor que respira, se corta en seco en los estallidos
def pad(f0s):
    return sum(np.sin(2 * np.pi * f * t + 2 * np.sin(2 * np.pi * 0.07 * t * (k + 1))) * (0.6 if k else 1) for k, f in enumerate(f0s))
fondo = lo(pad([73.4, 110, 146.8, 174.6]) + 0.3 * rng.standard_normal(N), 900) * (0.7 + 0.3 * np.sin(2 * np.pi * t / 7))
fondo *= sm(G + 1.5, G + 4, t) * (1 - sm(EX - 0.6, EX - 0.05, t)) + sm(EX + 3, EX + 7, t)
viento = bp(rng.standard_normal(N), 150, 900) * (0.6 + 0.4 * np.sin(t * 0.6))
fuego = (bp(rng.standard_normal(N) * (rng.random(N) < 0.02), 800, 6000) + lo(rng.standard_normal(N), 200) * 0.4) * sm(CHOQUE, CHOQUE + 1, t) * (1 - sm(EX - 0.02, EX, t))
def estallido(tb, k=1.0):
    e = np.clip(t - tb, 0, None); on = t >= tb
    bum = (np.sin(2 * np.pi * np.cumsum(30 + 60 * np.exp(-e / 0.25)) / SR) * np.exp(-e / 2.2) + lo(rng.standard_normal(N), 160) * np.exp(-e / 1.5) * 1.4) * on
    ec = np.clip(t - tb - 0.8, 0, None)
    crack = (bp(rng.standard_normal(N), 300, 7000) * np.exp(-ec / 0.12) * 1.5 + lo(rng.standard_normal(N), 90) * np.exp(-ec / 0.8)) * (t >= tb + 0.8)
    ret = lo(rng.standard_normal(N), 70) * sm(tb, tb + 0.5, t) * np.exp(-e / 5) * on
    esc = bp(rng.standard_normal(N) * (rng.random(N) < 0.01), 1500, 8000) * sm(tb + 1.2, tb + 2, t) * np.exp(-np.clip(t - tb - 2, 0, None) / 3) * on
    return (nrm(bum, -17) + nrm(crack, -22) + nrm(ret, -26) + nrm(lo(esc, 2500), -40)) * k
def golpe(tb, db=-22):   # golpe grave en las cifras
    e = np.clip(t - tb, 0, None); return nrm((np.sin(2 * np.pi * np.cumsum(45 + 80 * np.exp(-e / 0.05)) / SR) * np.exp(-e / 0.5)) * (t >= tb), db)
def metal(tb):           # el choque de los cascos: chirrido metálico grave
    e = np.clip(t - tb, 0, None); on = t >= tb
    x = sum(np.sin(2 * np.pi * f * t) * np.exp(-e / d) for f, d in ((97, 1.2), (163, 0.9), (241, 0.7), (389, 0.5))) * on
    return nrm(x + 0.5 * bp(rng.standard_normal(N), 200, 1500) * np.exp(-e / 0.6) * on, -22)
cifras = [kw(2, '1917'), kw(3, '3.000'), kw(5, '9:04'), kw(6, 'ancla'), kw(7, '2.000'), kw(8, '1.000')]
efectos = estallido(G, 0.8) + estallido(EX) + metal(CHOQUE) + sum(golpe(c - 0.1) for c in cifras) + nrm(lo(fuego, 1200), -42)
silencio = 1 - 0.85 * sm(EX - 0.35, EX - 0.05, t) * (1 - sm(EX - 0.02, EX, t))
fondo_m = (nrm(fondo, -28) + nrm(lo(viento, 500), -40)) * silencio
# voz
voz = np.zeros(N); mp3 = 'videos/29-halifax/voz_eleven/narracion.mp3'
if os.path.exists(mp3):
    ff = glob.glob(os.path.expanduser('~/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))[0]
    raw = subprocess.run([ff, '-v', 'error', '-i', mp3, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32)[:N]; voz[:len(v)] = v; voz = nrm(voz, -16)
    env = np.convolve(np.abs(voz), np.ones(4410) / 4410, 'same'); duck = 1 - 0.45 * np.clip(env / (env.max() * 0.3), 0, 1)
    fondo_m *= duck; efectos *= 0.4 + 0.6 * duck
# nivel: la voz manda (≈ -15 dBFS RMS mientras habla) y un limitador suave para los estallidos
mix = fondo_m + efectos + voz
habla = np.abs(voz) > 1e-4
g = 10 ** (-15 / 20) / (np.sqrt(np.mean(voz[habla] ** 2)) + 1e-9) if habla.any() else 0.5 / np.abs(mix).max()
mix = np.tanh(mix * g / 0.9) * 0.9
os.makedirs('anim/public/halifax29', exist_ok=True)
sf.write('anim/public/halifax29/mezcla.wav', np.stack([mix, mix], 1).astype(np.float32), SR); print('ok', round(TOT, 2), 's, voz:', os.path.exists(mp3))
