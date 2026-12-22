# Sonido del plano secuencia «El traductor de casas · Parte 1» v2: estéreo, sincronizado con motor/blender_traductor2.py.
# Lluvia y viento (se amortiguan al entrar), reverberación de pasillo, crujidos, tubería, pasos, arañazos y portazo. Todo CC0 o sintetizado.
# Uso: python motor/sonido_traductor2.py   -> videos/52-traductor-1/mezcla_v2.wav
import os, numpy as np, soundfile as sf, soxr, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.ndimage import minimum_filter1d, uniform_filter1d
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = 'videos/52-traductor-1/'; K = 'motor/sfx/cc0/sfx-kit/sounds/'; SR = 44100; TOT = 52.2; N = int(TOT * SR); t = np.arange(N) / SR; rng = np.random.default_rng(52)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def f_(tipo, fc, x): return sosfilt(butter(2, fc, tipo, fs=SR, output='sos'), x)
def carga(n):
    p = D + 'sfx2/' + n + '.wav'; p = p if os.path.exists(p) else K + n + '.wav'; x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    x = soxr.resample(x, sr, SR) if sr != SR else x; return x / (np.abs(x).max() + 1e-9)
seco = np.zeros((N + SR * 8, 2)); humedo = np.zeros((N + SR * 8, 2))
def pon(x, a, g, pan=0.0, rev=0.35, tono=1.0, lp=None, hp=None, dur=None, ataque=False):
    """pan -1 izquierda … 1 derecha; rev = cuánto va a la reverberación; tono <1 = más grave y lento."""
    x = carga(x) if isinstance(x, str) else x
    if tono != 1: x = soxr.resample(x, SR * tono, SR)
    if lp: x = f_('low', lp, x)
    if hp: x = f_('high', hp, x)
    if dur: x = x[:int(dur * SR)].copy(); k = min(len(x), int(0.12 * SR)); x[-k:] *= np.linspace(1, 0, k)
    s = int(a * SR) - (int(np.argmax(np.abs(x))) if ataque else 0)
    if s < 0: x = x[-s:]; s = 0
    x = x[:len(seco) - s]; e = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * g * 1.2
    seco[s:s + len(x)] += e; humedo[s:s + len(x)] += e * rev
# ---------- ambiente ----------
def ruido2(): return rng.standard_normal((N, 2))
dentro = sm(5.4, 6.5, t); puerta_ab = sm(46.6, 47.3, t) * (1 - sm(51.05, 51.15, t))
r = ruido2(); fuerte = np.stack([f_('band', [900, 9000], r[:, c]) for c in (0, 1)], 1); sordo = np.stack([f_('low', 420, r[:, c]) for c in (0, 1)], 1)
gotas = np.zeros((N, 2))
for c in (0, 1):
    im = (rng.random(N) < 0.0011) * rng.random(N) ** 3; gotas[:, c] = fftconvolve(im, f_('band', [1500, 7000], rng.standard_normal(500)) * np.exp(-np.arange(500) / 70))[:N]
amb = (fuerte * 0.030 + gotas * 0.35) * np.maximum(1 - dentro, 0.55 * puerta_ab + 0.05)[:, None] + sordo * (0.05 + 0.10 * (1 - dentro) + 0.05 * puerta_ab)[:, None]
v_ = f_('band', [180, 520], rng.standard_normal(N)) * (0.5 + 0.5 * np.sin(t * 0.9) * np.sin(t * 0.37 + 1)); amb += v_[:, None] * (0.10 * (1 - 0.7 * dentro) + 0.06 * puerta_ab)[:, None]
dron = np.sin(2 * np.pi * 43 * t) + 0.55 * np.sin(2 * np.pi * 64.7 * t + 1) + 0.35 * np.sin(2 * np.pi * 86.3 * t + np.sin(t * 0.7))
nivel = 0.03 + 0.03 * dentro + 0.05 * sm(30, 40, t) - 0.045 * sm(25.0, 25.5, t) * (1 - sm(26.3, 26.8, t)) + 0.05 * sm(42, 51, t)
nivel *= 1 - 0.9 * ((t > 40.75) & (t < 41.2)); amb += (dron * nivel)[:, None]
silencio = 1 - 0.65 * sm(25.2, 25.5, t) * (1 - sm(26.3, 26.7, t)); amb *= silencio[:, None]
fin = 1 - sm(51.30, 51.36, t); amb *= fin[:, None]
for k, s in enumerate(np.arange(6.5, 51, 1.0)): pon('reloj', s, 0.10 + 0.10 * (25 < s < 27) , 0.15, 0.6, 1.0 if k % 2 else 0.92, dur=0.35)
# ---------- 0: la calle ----------
pon('trueno', 0.0, 0.85, 0.2, 0.2, ataque=False); pon('trueno2', 3.05, 0.35, -0.4, 0.2)
for k, s in enumerate(np.arange(0.35, 4.3, 0.53)): pon('grava', s, 0.17, -0.12 if k % 2 else 0.12, 0.05, 0.95 + 0.06 * (k % 3), dur=0.4)
pon('clic', 3.55, 0.35, 0.4, 0.3)
for k, s in enumerate((4.35, 4.8, 5.3)): pon(f'paso{k + 1}', s, 0.30, 0, 0.1)
pon('puerta', 3.85, 0.65, -0.1, 0.45, 0.85)
# ---------- 1: la casa habla ----------
for k, s in enumerate((5.85, 6.35, 7.25, 8.2, 9.3, 9.9)): pon(f'paso{k % 3 + 1}', s, 0.20, 0.1 * (-1) ** k, 0.35, lp=2500)
pon('cruje', 6.62, 0.8, 0, 0.4); pon('tubo2', 7.55, 0.5, -0.6, 0.6, 0.7); pon('tubo2', 7.85, 0.42, -0.6, 0.6, 0.66)
pon('salto', 8.55, 0.55, 0, 0.5, 0.7, lp=700); pon('salto2', 8.95, 0.6, 0.1, 0.5, 0.7, lp=700)
pon('foley/foley-fabric-slide', 10.0, 0.25, -0.4, 0.1); pon('impacts/impact-light-soft', 10.55, 0.25, -0.4, 0.1, lp=1500)
def latido(a, g=0.5):
    L = int(0.22 * SR); q = np.arange(L) / SR; e = np.exp(-q / 0.05)
    for off, h in ((0, 1.0), (0.24, 0.65)): pon(np.sin(2 * np.pi * (46 + 26 * e) * q) * e, a + off, g * h, 0, 0.05)
for k in range(2): latido(10.72 + k / 0.9, 0.75)            # lo que se oye por el fonendo: la casa late
# ---------- 2-3: el cuaderno ----------
def escribe(a, b, g=0.32):
    x = carga('writing-and-drawing/writing-pencil-write'); s = a
    while s < b: d = min(len(x) / SR, b - s); pon(x, s, g, 0.1, 0.08, 0.95 + 0.1 * rng.random(), dur=d); s += len(x) / SR * 0.92
pon('foley/foley-paper-slide', 12.35, 0.4, 0.1, 0.15)
for a, b in ((12.75, 13.7), (14.1, 17.2), (18.15, 18.7), (18.8, 22.2), (22.45, 23.35)): escribe(a, b)
pon('reverse-whooshes/reverse-whoosh-short-strong', 16.75, 0.35, 0, 0.4); pon('clic', 17.3, 0.5, 0, 0.5); pon('booms-and-bass/boom-hit-strong', 17.3, 0.75, 0, 0.5); pon('clic', 17.62, 0.35, 0, 0.5)
pon('salto2', 20.45, 0.16, 0.1, 0.9, 0.6, lp=500)
pon('cruje3', 15.6, 0.16, 0.5, 0.9, 0.8); pon('salto', 20.2, 0.18, -0.2, 0.9, 0.6, lp=500); pon('puerta2', 22.85, 0.5, 0.45, 0.8, 0.8)
# ---------- 4-5: escuchas ----------
pon('foley/foley-fabric-slide', 24.0, 0.35, 0, 0.1); pon('mechanical/mechanical-switch-light', 24.45, 0.4, 0.3, 0.15); pon('impacts/impact-medium-soft', 25.0, 0.25, 0, 0.2, lp=900); pon('clic', 25.32, 0.4, 0, 0.5)
for k in range(9):                                          # la ola: cada tabla cruje más cerca y más fuerte
    c = 26.45 + k * 0.135; pon(f'cruje{["", "2", "3", "4"][k % 4]}', c, 0.16 + 0.085 * k, (-1) ** k * 0.25, 0.75 - 0.06 * k, 1.0 + 0.05 * (k % 3) - 0.02 * k, dur=0.55 if k < 8 else 1.0); pon('foley/foley-wood-touch', c, 0.12 + 0.05 * k, 0, 0.4, 0.8)
for a, g in ((28.0, 0.9), (28.42, 1.0)): pon('tubo', a, g, -0.65, 0.7, 0.72); pon('tubo2', a, g * 0.6, -0.65, 0.6, 0.55); pon('impacts/impact-deep-soft', a, 0.45, -0.3, 0.3)
for k, (a, g) in enumerate(((30.0, 0.6), (30.5, 0.8), (31.0, 1.05))): pon('salto', a, g, 0, 0.55, 0.62, lp=850); pon('impacts/impact-deep-firm', a, g * 0.55, 0, 0.3, 0.8, lp=300); pon('cruje4', a + 0.05, 0.18 + 0.08 * k, 0.1, 0.5, 0.8, dur=0.5)
# ---------- 6-7: el lápiz y la pared ----------
pon('foley/foley-paper-touch', 31.45, 0.35, 0, 0.1); escribe(31.75, 32.15, 0.45)
for a in (32.25, 32.42, 32.65, 32.88, 33.12): pon('writing-and-drawing/writing-pencil-tick', a, 0.45, 0.05, 0.1)
for a, g in ((33.74, 0.6), (33.94, 0.4), (34.07, 0.25)): pon('foley/foley-wood-touch', a, g, 0, 0.35, 1.5)
L = int(0.95 * SR); q = np.arange(L) / SR; rod = f_('band', [500, 3200], rng.standard_normal(L)) * (np.abs(np.sin(q * 2 * np.pi * 15 * (1 - 0.35 * q))) ** 6) * np.exp(-q * 1.2); pon(rod / np.abs(rod).max(), 34.05, 0.28, -0.35, 0.4)
pon('nudillo', 34.9, 0.35, -0.5, 0.5, 1.2)
def arana(a, d, g, pan):
    L = int(d * SR); q = np.arange(L) / L; x = f_('band', [700, 5200], rng.standard_normal(L)) * (0.35 + 0.65 * rng.random(L // 60 + 1).repeat(60)[:L]) * np.sin(np.pi * q ** 0.6) + 0.5 * f_('low', 350, rng.standard_normal(L)) * np.sin(np.pi * q); pon(x / np.abs(x).max(), a, g, pan, 0.35)
for k in range(17): arana(34.98 + k * 0.037, 0.16, 0.42, -0.5 + 0.02 * k)
for k in range(22): arana(35.78 + k * 0.044, 0.17, 0.46, -0.4 + 0.02 * k)
pon('reverse-whooshes/reverse-whoosh-medium-soft', 34.15, 0.3, -0.3, 0.3); pon('booms-and-bass/boom-hit-medium', 35.05, 0.5, 0, 0.3); pon('booms-and-bass/boom-hit-soft', 35.86, 0.5, 0, 0.3)
# ---------- 8-9: las sombras y el golpe ----------
pon('puerta2', 36.95, 0.35, 0.6, 0.6, 0.9)
for k, a in enumerate((37.25, 37.7, 38.15)): pon(f'paso{k + 1}', a, 0.4, 0.6 - 0.1 * k, 0.55, 0.9)
pon('risers-and-fallers/riser-1s-strong', 39.62, 0.3, 0, 0.3); pon('cinematic-hits/cinematic-slam-massive', 40.62, 0.5, 0, 0.5, ataque=True); pon('impacts/impact-heavy-hard', 40.62, 0.45, 0, 0.4, 0.7, ataque=True); pon('salto', 40.62, 0.45, 0, 0.5, 0.5)
for k in range(16): pon('foley/foley-wood-touch' if k % 3 else 'dado', 41.38 + 0.6 * rng.random() ** 1.5, 0.10 + 0.14 * rng.random(), rng.uniform(-0.6, 0.6), 0.35, rng.uniform(0.8, 1.6), dur=0.3)
for a in (41.27, 41.42, 41.55): pon('clic', a, 0.22, 0.1, 0.4, 1.3)
L = int(3.4 * SR); q = np.arange(L) / SR; resp = f_('band', [220, 1300], rng.standard_normal(L)) * np.clip(np.sin(2 * np.pi * q / 1.7 - 0.6), 0, 1) ** 1.5; pon(resp / np.abs(resp).max(), 41.9, 0.22, 0.55, 0.7)   # algo respira detrás de ella
pon('cruje4', 42.95, 0.5, 0.3, 0.7, 0.7)
# ---------- 10-11: A o B ----------
lat = 43.6
while lat < 51.0: latido(lat, 0.42 + 0.03 * (lat - 43)); lat += 60 / (72 + 7 * (lat - 43.6))
pon('foley/foley-fabric-slide', 44.05, 0.3, 0.2, 0.1); pon('whooshes/whoosh-fast-soft', 46.75, 0.4, 0, 0.2); pon('trueno', 49.0, 0.5, 0.1, 0.3, 0.9); pon('puerta', 50.0, 0.45, 0.1, 0.5, 1.1, dur=1.1)
pon('portazo', 51.15, 1.1, 0, 0.5, 0.85, ataque=True); pon('cinematic-hits/cinematic-slam-big', 51.15, 0.8, 0, 0.5, ataque=True)
for a in (51.68, 51.93): pon('nudillo', a, 0.85, -0.2, 0.55, 0.8)     # y la casa llama dos veces: empalma con el principio
# ---------- reverberación de pasillo, voz y volumen ----------
L = int(1.1 * SR); q = np.arange(L) / SR; ir = rng.standard_normal((L, 2)) * np.exp(-q / 0.24)[:, None]; ir = np.stack([f_('low', 3800, ir[:, c]) for c in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0))
rev = np.stack([fftconvolve(humedo[:, c], ir[:, c])[:N] for c in (0, 1)], 1); sfx = seco[:N] + rev * 0.8 + amb
vo, sr = sf.read(D + 'voz_unida.wav'); vo = soxr.resample(vo, sr, SR) if sr != SR else vo; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = f_('high', 70, vo)
vo = vo / np.abs(vo).max(); env = uniform_filter1d((np.abs(vo) > 0.03).astype(float), int(0.25 * SR)).clip(0, 1)
vr = np.stack([fftconvolve(vo, ir[:, c])[:N] for c in (0, 1)], 1) * (0.05 * dentro)[:, None]
mix = vo[:, None] * 0.95 + vr + sfx * (0.62 - 0.24 * env)[:, None]
y = mix * 10 ** ((-14 - pyln.Meter(SR).integrated_loudness(mix)) / 20)
for _ in range(3):
    m = np.abs(y).max(1); n = int(0.005 * SR); g = np.minimum(1, 0.89 / np.maximum(m, 1e-9)); g = uniform_filter1d(minimum_filter1d(g, 2 * n + 1), n + 1); y = y * g[:, None]; y *= 10 ** ((-14 - pyln.Meter(SR).integrated_loudness(y)) / 20)
y = np.clip(y, -0.89, 0.89); k = int(0.04 * SR); y[-k:] *= np.linspace(1, 0, k)[:, None]
sf.write(D + 'mezcla_v2.wav', y, SR); os.makedirs('anim/public/traductor2', exist_ok=True); sf.write('anim/public/traductor2/mezcla.wav', y, SR)
rel = 20 * np.log10(np.sqrt(np.mean((vo[env > 0.8] * 0.95) ** 2)) / np.sqrt(np.mean((sfx[env > 0.8] * 0.38) ** 2))); print('LUFS', round(pyln.Meter(SR).integrated_loudness(y), 1), 'pico', round(20 * np.log10(np.abs(y).max()), 1), 'voz sobre efectos', round(rel, 1), 'dB')
for a in range(0, 52, 4): w = (t >= a) & (t < a + 4) & (env > 0.8); print(a, 'voz/efectos', round(20 * np.log10(np.sqrt(np.mean(vo[w] ** 2)) * 0.95 / (np.sqrt(np.mean(sfx[w] ** 2)) * 0.38)), 1), end=' | ')
