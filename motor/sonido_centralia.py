# Sonido del vídeo 30 «Centralia»: pad grave y oscuro, viento de otoño, retumbo grave del fuego bajo tierra y siseo de las
# grietas, el crujido del suelo al abrirse (en «abre»), golpes de derribo, golpes en las cifras y la voz por delante.
# Tiempos desde anim/src/centralia.json (los mismos que anim/src/Centralia.tsx). Sale en anim/public/centralia/mezcla.wav.
import numpy as np, soundfile as sf, os, json, subprocess, glob, unicodedata, re
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open('anim/src/centralia.json', encoding='utf-8')); F = D['frases']
SR = 44100; TOT = D['total'] + 0.3; N = int(TOT * SR); t = np.arange(N) / SR; rng = np.random.default_rng(1962)
def nz(s): return re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', s).lower())
def kw(i, w): return next((p['a'] for p in F[i]['words'] if nz(w) in nz(p['w'])), F[i]['words'][0]['a'])
def T(i): return F[i]['words'][0]['a'] if i < len(F) else D['total']
def S(i): return 0 if i == 0 else (D['total'] if i >= len(F) else T(i) - 0.3)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
ABRE = kw(6, 'abre')
def pad(f0s): return sum(np.sin(2 * np.pi * f * t + 2 * np.sin(2 * np.pi * 0.06 * t * (k + 1))) * (0.6 if k else 1) for k, f in enumerate(f0s))
fondo = lo(pad([65.4, 98, 130.8, 155.6]) + 0.3 * rng.standard_normal(N), 800) * (0.7 + 0.3 * np.sin(2 * np.pi * t / 8))
fondo *= 1 - 0.7 * sm(ABRE - 0.5, ABRE - 0.05, t) * (1 - sm(ABRE + 1, ABRE + 3, t))
viento = bp(rng.standard_normal(N), 200, 1200) * (0.6 + 0.4 * np.sin(t * 0.5))
calor = np.ones(N) - sm(S(2) - 0.2, S(2), t) * (1 - sm(S(3), S(3) + 1, t))   # en 1962 (pueblo) todavía no arde
retumbo = lo(rng.standard_normal(N), 60) * calor
siseo = bp(rng.standard_normal(N), 2500, 9000) * (0.5 + 0.5 * np.sin(t * 0.7 + 1)) * calor
e = np.clip(t - ABRE, 0, None); on = t >= ABRE
crujido = (bp(rng.standard_normal(N) * (rng.random(N) < 0.05), 300, 4000) * np.exp(-e / 0.6) + lo(rng.standard_normal(N), 120) * np.exp(-e / 1.2) * 1.5) * on
def golpe(tb, db=-22):
    e = np.clip(t - tb, 0, None); return nrm((np.sin(2 * np.pi * np.cumsum(45 + 80 * np.exp(-e / 0.05)) / SR) * np.exp(-e / 0.5)) * (t >= tb), db)
def derribo(tb):
    e = np.clip(t - tb, 0, None); return (lo(rng.standard_normal(N), 250) * np.exp(-e / 0.35) + bp(rng.standard_normal(N), 800, 5000) * np.exp(-e / 0.15) * 0.4) * (t >= tb)
cifras = [kw(2, '1.000'), kw(3, '1962'), kw(6, '1981'), kw(7, '46'), kw(10, '5'), kw(10, '250')]
efectos = nrm(crujido, -16) + sum(golpe(c - 0.1) for c in cifras) + nrm(sum(derribo(S(9) + 0.6 + k * 0.7) for k in range(6)), -26)
fondo_m = nrm(fondo, -29) + nrm(lo(viento, 700), -38) + nrm(retumbo, -30) + nrm(siseo, -44)
voz = np.zeros(N); mp3 = 'videos/30-centralia/voz_eleven/narracion.mp3'
if os.path.exists(mp3):
    ff = glob.glob(os.path.expanduser('~/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))[0]
    raw = subprocess.run([ff, '-v', 'error', '-i', mp3, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32)[:N]; voz[:len(v)] = v; voz = nrm(voz, -16)
    env = np.convolve(np.abs(voz), np.ones(4410) / 4410, 'same'); duck = 1 - 0.45 * np.clip(env / (env.max() * 0.3), 0, 1)
    fondo_m *= duck; efectos *= 0.4 + 0.6 * duck
mix = fondo_m + efectos + voz
habla = np.abs(voz) > 1e-4
g = 10 ** (-15 / 20) / (np.sqrt(np.mean(voz[habla] ** 2)) + 1e-9) if habla.any() else 0.5 / np.abs(mix).max()
mix = np.tanh(mix * g / 0.9) * 0.9
os.makedirs('anim/public/centralia', exist_ok=True)
sf.write('anim/public/centralia/mezcla.wav', np.stack([mix, mix], 1).astype(np.float32), SR); print('ok', round(TOT, 2), 's, voz:', os.path.exists(mp3))
