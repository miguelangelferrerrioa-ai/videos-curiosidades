# Mezcla de audio para la animación Remotion: voz unida + música (con ducking) + efectos CC0 reales.
# Uso: python motor/anim_audio.py videos/NN-tema   (eventos en plan.json -> "anim_sfx": {"golpes": [[frase, "palabra"], ...], "etiquetas": [...],
#   "transiciones": [frases con barrido], "musica": volumen sin voz (.30), "duck": cuánto baja al hablar (.20), "eventos": [[frase, "palabra", "categoria/sonido", ganancia, desfase, duración máx. opcional]],
#   "series": [[frase, "palabra", "categoria/sonido", ganancia, [desfases]]], "silencios": [[frase, "palabra", segundos]]})
# La mezcla dura lo que el vídeo (total de anim/src/<nombre>.json): la música sigue tras la última palabra y se funde al final.
import json, glob, os, subprocess, sys, unicodedata, re, numpy as np, soundfile as sf, soxr
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FF = os.path.abspath('anim/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe') if os.name == 'nt' else 'ffmpeg'
D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf-8')); J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8')); F = J['frases']
vo, SR = sf.read(D + '/voz_unida.wav'); vo = vo if vo.ndim == 1 else vo.mean(1)
def load(f):
    x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1)
    return soxr.resample(x, sr, SR) if sr != SR else x
def cc0(n):
    f = sorted(glob.glob(f'motor/sfx/cc0/{n}.*')); assert f, n
    w = f[0][:-4] + '.wav'
    if f[0].endswith('.mp3') and not os.path.exists(w): subprocess.run([FF, '-v', 'error', '-y', '-i', f[0], w], check=True)
    return load(w if f[0].endswith('.mp3') else f[0])
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def kw(i, w):
    for p in F[i]['words']:
        if nz(w) in nz(p['w']): return p['a']
    return F[i]['a']
L = max(len(vo), int(J['total'] * SR)); sfx = np.zeros(L + SR * 3); C = P.get('anim_sfx', {})
def at(n, t, g, dur=None):
    x = cc0('sfx-kit/sounds/' + n); x = x / np.abs(x).max() * g; s = max(0, int((t - np.argmax(np.abs(x)) / SR) * SR))
    if dur: x = x[:int(dur * SR)].copy(); f = min(len(x), int(0.08 * SR)); x[-f:] *= np.linspace(1, 0, f)  # corta el sonido (p. ej. el timbre al descolgar)
    sfx[s:s + len(x)] += x[:len(sfx) - s]
for i in C.get('transiciones', range(1, len(F))): at(['whooshes/whoosh-medium-soft', 'swipes/swipe-fast-soft', 'whooshes/whoosh-fast-soft'][i % 3], F[i]['a'] - .12, .35)
for k, (i, w) in enumerate(C.get('golpes', [])): at(['booms-and-bass/boom-hit-soft', 'cinematic-hits/cinematic-drum-big', 'booms-and-bass/bass-808-short'][k % 3], kw(i, w), .55)
for i, w in C.get('etiquetas', []): at('interface/click-tap-soft', kw(i, w), .4)
for ev in C.get('eventos', []):
    i, w, n, g = ev[:4]; at(n, kw(i, w) + (ev[4] if len(ev) > 4 else 0), g, ev[5] if len(ev) > 5 else None)
for i, w, n, g, offs in C.get('series', []):
    for o in offs: at(n, kw(i, w) + o, g)
for i, w, n, d in C.get('ticks', []):
    t0 = kw(i, w)
    for k in range(n): at('interface/click-hover-soft', t0 + k * d / n, .25)
m = load(f'{D}/musica/{P["musica"]["elegida"]}.wav'); xf = int(2 * SR)
while len(m) < len(sfx):  # música más corta que el vídeo: se repite con fundido cruzado de 2 s
    m = np.concatenate([m[:-xf], m[-xf:] * np.linspace(1, 0, xf) + m[:xf] * np.linspace(0, 1, xf), m[xf:]])
bed = m[:len(sfx)].copy()
fo = int(1.5 * SR); bed[L - fo:L] *= np.linspace(1, 0, fo); bed[L:] = 0
for i, w, dur in C.get('silencios', []):  # la música baja justo antes de un golpe (p. ej. un sello)
    t = kw(i, w); a, b, r = int((t - dur) * SR), int(t * SR), int(.2 * SR); g = np.ones(len(bed))
    g[a:b] = .12; g[a - r:a] = np.linspace(1, .12, r); g[b:b + r] = np.linspace(.12, 1, r); bed *= g
def suave(x, n):  # media móvil centrada (rápida, con suma acumulada)
    c = np.concatenate([[0], np.cumsum(x)]); h = n // 2; i = np.arange(len(x))
    return (c[np.minimum(i + n - h, len(x))] - c[np.maximum(i - h, 0)]) / n
env = suave((np.abs(np.pad(vo, (0, len(sfx) - len(vo)))) > .02).astype(float), int(.3 * SR)).clip(0, 1)
mix = np.pad(vo, (0, len(sfx) - len(vo))) + bed / np.abs(bed).max() * (C.get('musica', .30) - C.get('duck', .20) * env) + sfx * .7
mix = mix[:L]; mix /= max(1, np.abs(mix).max() / .95)
try:  # volumen de redes (-14 LUFS) con limitador de picos a -1 dBFS (mira 5 ms por delante, sin clics)
    import pyloudnorm as pyln
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    meta = C.get('lufs', -14); antes = pyln.Meter(SR).integrated_loudness(mix)
    for _ in range(3):
        y = mix * 10 ** ((meta - pyln.Meter(SR).integrated_loudness(mix)) / 20) if _ == 0 else y * 10 ** ((meta - pyln.Meter(SR).integrated_loudness(y)) / 20)
        n = int(.005 * SR); g = np.minimum(1, .89 / np.maximum(np.abs(y), 1e-9)); g = uniform_filter1d(minimum_filter1d(g, 2 * n + 1), n + 1); y = y * g
    mix = np.clip(y, -.89, .89); print('volumen', round(antes, 1), '->', round(pyln.Meter(SR).integrated_loudness(mix), 1), 'LUFS; pico', round(20 * np.log10(np.abs(mix).max()), 1), 'dBFS')
except ImportError:
    print('sin pyloudnorm/scipy: volumen sin normalizar (pip install pyloudnorm)')
sf.write(D + '/mezcla_anim.wav', mix, SR); print('mezcla ok', round(len(mix) / SR, 1), 's')
