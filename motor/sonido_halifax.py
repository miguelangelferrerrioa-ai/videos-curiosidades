# Sonido sintetizado de la prueba de 15 s «Halifax 1917»: viento de puerto y fuego (0–5 s), destello y estallido en el 5,
# la onda que llega a la cámara (~0,9 s después), retumbo largo y escombros. Sale en anim/public/halifax/sonido.wav (-14 LUFS aprox.).
import numpy as np, soundfile as sf, os
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 44100; TOT = 15.0; TB = 5.0; N = int(TOT * SR); t = np.arange(N) / SR; rng = np.random.default_rng(1917)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lo(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def nrm(x, db): return x / (np.sqrt(np.mean(x[np.abs(x) > 1e-6] ** 2)) + 1e-9) * 10 ** (db / 20)
pre = 1 - sm(TB - 0.02, TB, t)
viento = bp(rng.standard_normal(N), 150, 900) * (0.6 + 0.4 * np.sin(t * 0.6)) * (pre + 0.5 * sm(TB + 3, TOT, t))
fuego = bp(rng.standard_normal(N) * (rng.random(N) < 0.02), 800, 6000) + lo(rng.standard_normal(N), 200) * 0.4
fuego *= pre
# estallido: subgrave que cae de tono + ruido grave, con cola larga
e = np.clip(t - TB, 0, None); on = (t >= TB)
bum = (np.sin(2 * np.pi * np.cumsum(30 + 60 * np.exp(-e / 0.25)) / SR) * np.exp(-e / 2.2) + lo(rng.standard_normal(N), 160) * np.exp(-e / 1.5) * 1.4) * on
# la onda de choque llega a la cámara: chasquido seco
ec = np.clip(t - TB - 0.9, 0, None); onc = (t >= TB + 0.9)
crack = (bp(rng.standard_normal(N), 300, 7000) * np.exp(-ec / 0.12) * 1.5 + lo(rng.standard_normal(N), 90) * np.exp(-ec / 0.8)) * onc
retumbo = lo(rng.standard_normal(N), 70) * sm(TB, TB + 0.5, t) * np.exp(-e / 6) * on
escombros = bp(rng.standard_normal(N) * (rng.random(N) < 0.01), 1500, 8000) * sm(TB + 1.2, TB + 2, t) * np.exp(-np.clip(t - TB - 2, 0, None) / 3) * on
silencio = 1 - 0.85 * sm(TB - 0.35, TB - 0.05, t) * (1 - sm(TB - 0.02, TB, t))   # un instante de silencio justo antes
mix = (nrm(viento, -26) + nrm(fuego, -28) + nrm(bum, -10) + nrm(crack, -14) + nrm(retumbo, -18) + nrm(escombros, -26)) * silencio
mix = np.tanh(mix / np.abs(mix).max() * 1.6) * 0.89
sf.write('anim/public/halifax/sonido.wav', np.stack([mix, mix], 1).astype(np.float32), SR); print('ok')
