# Duración de cada plano de Blender según los tiempos reales de la voz (skill elevenlabs-remotion-sync).
# Uso: python motor/duraciones_planos.py videos/NN-tema
# Lee plan.json -> "planos": {"gancho": [0, 1], "iran": [2, 2], ...}  (frase primera y última que cubre cada plano, en orden)
# y anim/src/<nombre>.json (de alinear_whisper.py). Escribe videos/NN/duraciones.json {plano: segundos}.
# Mismo corte que el montaje de Remotion: cada plano empieza 0,3 s antes de su primera palabra; el último llega al final.
# Después: DURACIONES=videos/NN/duraciones.json PLANO=<p> blender -b -P motor/blender_<escena>.py -- ...  (renderiza solo lo que dura)
import json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = sys.argv[1].rstrip('/'); P = json.load(open(D + '/plan.json', encoding='utf-8'))
J = json.load(open(f'anim/src/{P["nombre"]}.json', encoding='utf-8')); F = J['frases']; total = J['total']
PL = P.get('planos')
if not PL: sys.exit('plan.json no tiene "planos": {"nombre": [frase_ini, frase_fin], ...}')
S = lambda i: 0.0 if i == 0 else total if i >= len(F) else F[i]['words'][0]['a'] - 0.3
out, cola = {}, 0.4  # cola: margen para el fundido/corte
nombres = list(PL)
for k, n in enumerate(nombres):
    i0, i1 = PL[n]
    a, b = S(i0), (S(i1 + 1) if k < len(nombres) - 1 else total)
    out[n] = round(b - a + cola, 2)
    print(f'{n:14s} frases {i0}-{i1}  {a:6.2f} -> {b:6.2f}  = {out[n]:5.2f} s')
json.dump(out, open(D + '/duraciones.json', 'w', encoding='utf-8'), indent=1)
print('total', round(total, 2), 's ->', D + '/duraciones.json')
