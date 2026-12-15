# Render híbrido de un vídeo entero con techo de fotogramas (2026-12-14):
#   planos fijos -> 1 fotograma Cycles 16 muestras + denoiser a 2K; planos animados -> EEVEE 2K con el paso del presupuesto.
# Mientras la GPU renderiza el plano siguiente, la CPU interpola el anterior (montar_planos.py en segundo plano).
# Uso: python motor/render_hibrido.py motor/blender_<escena>.py videos/NN <nombre> [h2k|v2k]
#   antes: duraciones.json (duraciones_planos.py) y presupuesto.json (presupuesto.py). Después: render de Remotion a 2K.
import json, os, sys, subprocess, time
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'
ESCENA, D, N = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]
FMT = sys.argv[4] if len(sys.argv) > 4 else 'h2k'
W, H = {'h2k': (2560, 1440), 'v': (1080, 1920)}.get(FMT, (1440, 2560))   # v = Short vertical 1080p
PRES = os.path.join(D, 'presupuesto.json'); P = json.load(open(PRES, encoding='utf-8'))
OUT = os.path.join(D, 'blender_hibrido'); os.makedirs(OUT, exist_ok=True)
env0 = dict(os.environ, PRESUPUESTO=PRES, FORMATO=FMT, CALIDAD='final', DURACIONES=os.path.join(D, 'duraciones.json'))
t0 = time.time(); fondo = []
# primero los animados (EEVEE) para que su interpolación vaya a la vez que los fijos (Cycles)
orden = [p for p in P if P[p]['tipo'] == 'anim'] + [p for p in P if P[p]['tipo'] != 'anim']
for k, p in enumerate(orden):
    if os.environ.get('CONTINUAR') == '1' and os.path.exists(os.path.join(OUT, p, 'plano.json')):   # retomar: no repetir lo hecho
        print(f'[{k + 1}/{len(orden)}] {p:14s} ya hecho'); continue
    t1 = time.time(); sal = os.path.join(OUT, p); log = open(os.path.join(OUT, f'log_{p}.txt'), 'w')
    subprocess.run([B, '-b', '-P', os.path.join(RAIZ, ESCENA), '--', sal, 'todos', '1.0'], env=dict(env0, PLANO=p), stdout=log, stderr=subprocess.STDOUT)
    if not os.path.exists(os.path.join(sal, 'plano.json')): print('FALLO', p, '(ver log)'); continue
    fondo.append(subprocess.Popen([sys.executable, os.path.join(RAIZ, 'motor/montar_planos.py'), OUT, N, str(W), str(H), p],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    print(f'[{k + 1}/{len(orden)}] {p:14s} {P[p]["tipo"]:5s} {time.time() - t1:6.1f} s   total {(time.time() - t0) / 60:5.1f} min', flush=True)
for f in fondo: f.wait()
man = {}   # manifiesto completo (los montajes en paralelo no lo escriben de forma fiable a la vez)
for p in orden:
    f = os.path.join(OUT, p, 'plano.json')
    if os.path.exists(f):
        m = json.load(open(f, encoding='utf-8')); man[p] = {k: m[k] for k in ('tipo', 'dur', 'fotogramas') if k in m}
        if m.get('dur_anim'): man[p]['dur_anim'] = m['dur_anim']
json.dump(man, open(os.path.join(RAIZ, 'anim/public', N, 'planos.json'), 'w', encoding='utf-8'), indent=1)
print('FOTOGRAMAS de Blender:', sum(v['fotogramas'] for v in man.values()))
print(f'BLENDER + INTERPOLACIÓN: {(time.time() - t0) / 60:.1f} min -> anim/public/{N}/ (planos.json). Ahora: npx remotion render … a {W}x{H}')
