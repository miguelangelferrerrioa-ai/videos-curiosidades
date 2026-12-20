# Junta las etiquetas.json de cada plano (blender_hibrido/<plano>/) en anim/src/etq/<nombre>.json para Remotion.
# Uso: python motor/etiquetas_remotion.py videos/NN <nombre>
import json, os, sys
D, N = sys.argv[1], sys.argv[2]; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
B = os.path.join(D, 'blender_hibrido')
for p in sorted(os.listdir(B)):
    f = os.path.join(B, p, 'etiquetas.json')
    if os.path.exists(f): out[p] = json.load(open(f))
json.dump(out, open(os.path.join(R, 'anim/src/etq', N + '.json'), 'w')); print('etiquetas:', list(out))
