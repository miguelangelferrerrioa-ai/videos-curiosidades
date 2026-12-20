# Busca y descarga efectos de sonido de Openverse SOLO de dominio público (CC0 / Public Domain Mark):
# se pueden usar sin poner créditos en la descripción. Nunca baja CC-BY ni otras licencias.
# Uso:  python motor/openverse_sonidos.py "whoosh" <carpeta_salida> [cuantos=5] [max_seg=10]
# Deja los audios y un _licencias.txt (solo para nuestro control, no hay que publicarlo).
import sys, os, json, re, urllib.request, urllib.parse

API = 'https://api.openverse.org/v1/audio/'
UA = {'User-Agent': 'sfx-script/1.0'}
LIBRES = {'cc0', 'pdm'}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()

def buscar(q, cuantos=5, max_seg=10):
    params = {'q': q, 'license': 'cc0,pdm', 'page_size': 20}
    d = json.loads(get(API + '?' + urllib.parse.urlencode(params)))
    out = []
    for r in d.get('results', []):
        if r.get('license') not in LIBRES or not r.get('url'):   # doble comprobación de licencia
            continue
        dur = (r.get('duration') or 0) / 1000
        if max_seg and dur and dur > max_seg:
            continue
        out.append(r)
        if len(out) >= cuantos:
            break
    return out

def main():
    if len(sys.argv) < 3:
        print(__doc__ or 'uso: python motor/openverse_sonidos.py "consulta" carpeta [cuantos] [max_seg]'); sys.exit(1)
    q, sal = sys.argv[1], sys.argv[2]
    cuantos = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    max_seg = float(sys.argv[4]) if len(sys.argv) > 4 else 10
    os.makedirs(sal, exist_ok=True)
    res = buscar(q, cuantos, max_seg)
    if not res:
        print('Sin resultados CC0/PD para', q); return
    base = re.sub(r'[^a-z0-9]+', '_', q.lower()).strip('_')
    with open(os.path.join(sal, '_licencias.txt'), 'a', encoding='utf-8') as lic:
        for i, r in enumerate(res, 1):
            ext = (r.get('filetype') or r['url'].rsplit('.', 1)[-1] or 'mp3').lower()[:4]
            nombre = f'{base}_{i:02d}.{ext}'
            try:
                data = get(r['url'])
            except Exception as e:
                print('fallo', r['title'], e); continue
            open(os.path.join(sal, nombre), 'wb').write(data)
            lic.write(f"{nombre}\t{r['license'].upper()}\t{r.get('title')}\t{r.get('foreign_landing_url')}\n")
            print(f"ok {nombre}  {r['license'].upper()}  {(r.get('duration') or 0)/1000:.1f}s  {r.get('title')}")

if __name__ == '__main__':
    main()
