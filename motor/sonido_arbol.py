# Sonido del vídeo 31 «El árbol que es dueño de sí mismo»: pad cálido, hojas y pájaros, papel al aparecer la escritura y el
# periódico, la tormenta de 1942 (lluvia, truenos, crujido y el golpe al caer en «cayó»), golpes en las cifras y la voz delante.
import numpy as np, soundfile as sf, os, json, subprocess, glob, unicodedata, re
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open('anim/src/arbol.json', encoding='utf-8')); F = D['frases']
SR = 44100; TOT = D['total'] + 0.3; N = int(TOT * SR); t = np.arange(N) / SR; rng = np.random.default_rng(1890)
def nz(s): return re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', s).lower())
def kw(i, w): return next((p['a'] for p in F[i]['words'] if nz(w) in nz(p['w'])), F[i]['words'][0]['a'])
def T(i): return F[i]['words'][0]['a'] if i < len(F) else D['total']
def S(i): return 0 if i == 0 else (D['total'] if i >= len(F) else T(i) - 0.3)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
CAE = kw(6, 'cayó'); TS0, TS1 = S(6), S(7)
tormenta = sm(TS0 - 0.1, TS0 + 0.3, t) * (1 - sm(TS1 - 0.3, TS1, t))
def pad(f0s): return sum(np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * 0.05 * t * (k + 1))) * (0.6 if k else 1) for k, f in enumerate(f0s))
fondo = lo(pad([130.8, 164.8, 196, 261.6]) + 0.2 * rng.standard_normal(N), 1500) * (0.75 + 0.25 * np.sin(2 * np.pi * t / 9)) * (1 - 0.8 * tormenta)
hojas = bp(rng.standard_normal(N), 1500, 7000) * (0.5 + 0.5 * np.sin(t * 0.6) ** 2) * (1 - tormenta)
pajaros = np.zeros(N)
for k in range(int(TOT * 0.8)):
    t0 = rng.uniform(0, TOT); 
    if TS0 - 0.5 < t0 < TS1 + 0.5: continue
    f0 = rng.uniform(2500, 4200); e = np.clip(t - t0, 0, None); on = (t >= t0) & (t < t0 + 0.35)
    pajaros += np.sin(2 * np.pi * (f0 * e + 900 * np.sin(2 * np.pi * 9 * e) / (2 * np.pi * 9))) * np.exp(-e / 0.08) * on * rng.uniform(0.3, 1)
lluvia = bp(rng.standard_normal(N), 800, 9000) * tormenta
def trueno(tb, db):
    e = np.clip(t - tb, 0, None); return nrm(lo(rng.standard_normal(N), 180) * (np.exp(-e / 1.6) * (1 - np.exp(-e / 0.05))) * (t >= tb), db)
CR = CAE + 0.55   # el golpe va justo después de «cayó» para no taparla
e = np.clip(t - CR, 0, None)
crash = nrm((lo(rng.standard_normal(N), 200) * np.exp(-e / 0.5) * 1.5 + bp(rng.standard_normal(N) * (rng.random(N) < 0.06), 400, 5000) * np.exp(-e / 0.9)) * (t >= CR), -21)
crujido = nrm(bp(rng.standard_normal(N) * (rng.random(N) < 0.02), 200, 2500) * sm(CAE - 1.6, CAE - 0.1, t) * (t < CAE), -24)
def golpe(tb, db=-22):
    e = np.clip(t - tb, 0, None); return nrm((np.sin(2 * np.pi * np.cumsum(45 + 80 * np.exp(-e / 0.05)) / SR) * np.exp(-e / 0.5)) * (t >= tb), db)
def papel(tb):
    e = np.clip(t - tb, 0, None); return nrm(bp(rng.standard_normal(N), 1500, 8000) * np.exp(-e / 0.18) * (1 - np.exp(-e / 0.03)) * (t >= tb), -26)
cifras = [kw(3, '8'), kw(6, '1942'), kw(7, 'bellotas') - 0.2, kw(8, 'heredado') - 0.1]
efectos = crash + crujido + trueno(TS0 + 0.9, -20) + trueno(CAE - 1.2, -22) + trueno(TS0 + 5.0, -24) + sum(golpe(c - 0.1) for c in cifras) + papel(kw(2, 'escritura') - 0.25) + papel(kw(5, '1890') - 0.25)
fondo_m = nrm(fondo, -30) + nrm(hojas, -42) + nrm(pajaros + 1e-9 * rng.standard_normal(N), -40) + nrm(lluvia + 1e-9 * rng.standard_normal(N), -30)
voz = np.zeros(N); mp3 = 'videos/31-arbol/voz_eleven/narracion.mp3'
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
os.makedirs('anim/public/arbol', exist_ok=True)
sf.write('anim/public/arbol/mezcla.wav', np.stack([mix, mix], 1).astype(np.float32), SR); print('ok', round(TOT, 2), 's, voz:', os.path.exists(mp3))
