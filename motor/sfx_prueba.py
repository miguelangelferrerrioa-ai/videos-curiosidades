# Mezcla los efectos de un vídeo de prueba: whoosh en cada corte de plano + los SFX del json (ms, id del banco CC0, ganancia).
# Uso: python motor/sfx_prueba.py anim/src/pruebas/<nombre>.json salida.wav
import json, sys, glob, numpy as np, soundfile as sf, soxr
D = json.load(open(sys.argv[1])); SR = 48000; tot = D['planos'][-1] / 1000 + 1
mix = np.zeros(int(tot * SR))
def load(n):
    f = sorted(glob.glob(f'motor/sfx/cc0/sfx-kit/sounds/{n}.*'))[0]; x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1)
    return soxr.resample(x, sr, SR) if sr != SR else x
def at(n, ms, g, pico=True):
    x = load(n); x = x / (np.abs(x).max() + 1e-9) * g
    s = max(0, int((ms / 1000 - (np.argmax(np.abs(x)) / SR if pico else 0)) * SR)); mix[s:s + len(x)] += x[:len(mix) - s]
W = ['whooshes/whoosh-fast-soft', 'swipes/swipe-fast-soft', 'whooshes/whoosh-fast-medium', 'swishes-and-zips/swish-soft']
W = D.get('corte', W)
for i, p in enumerate(D['planos'][1:-1]): at(W[i % len(W)], p, .28)
for ms, n, g in D['sfx']: at(n, ms, g, pico=False)
mix = mix[:int(D['planos'][-1] / 1000 * SR)]; mix *= .9 / max(.9, np.abs(mix).max())
sf.write(sys.argv[2], mix, SR); print('ok', round(len(mix) / SR, 1), 's')
