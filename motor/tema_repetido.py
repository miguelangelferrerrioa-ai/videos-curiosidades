# NORMA OBLIGATORIA (2026-12-14): antes de proponer o escribir una curiosidad, comprobar que no está ya hecha en
# ningún vídeo (largos, Shorts, cortes, series). Busca cada palabra clave en canal/temas.md y en los guiones,
# listas, textos de voz y publicar*.md de todos los vídeos. Uso: python motor/tema_repetido.py whittier "torre de 14"
# Para revisar un vídeo ya empezado sin que se encuentre a sí mismo: --menos 39-wojtek
import sys, glob, os, re
sys.stdout.reconfigure(encoding='utf-8')
args = sys.argv[1:]; menos = []
while '--menos' in args:
    i = args.index('--menos'); menos.append(args[i + 1]); del args[i:i + 2]
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ficheros = [os.path.join(raiz, 'canal', 'temas.md')]
for pat in ('guion.md', 'guion.json', 'lista.md', 'publicar*.md', 'voz*.txt', 'plan.json', 'shorts_entregar/*texto*.txt'):
    ficheros += glob.glob(os.path.join(raiz, 'videos', '*', pat))
hay = False
ficheros = [f for f in ficheros if not any(m in f for m in menos)]
for clave in args:
    for f in ficheros:
        try: txt = open(f, encoding='utf-8', errors='ignore').read()
        except OSError: continue
        for n, l in enumerate(txt.splitlines(), 1):
            if re.search(re.escape(clave), l, re.I):
                hay = True; print(f'REPETIDO «{clave}»: {os.path.relpath(f, raiz)}:{n}: {l.strip()[:140]}'); break
print('HAY COINCIDENCIAS: elegir otro tema' if hay else 'OK: no está en ningún vídeo')
