# Descarga recursos CC0 de Poly Haven (polyhaven.com, dominio público CC0) a una caché fuera del repo.
# Uso: python motor/d20/ph.py hdri <id> [2k] | tex <id> [2k] | model <id> [1k]   (varios: ph.py tex a,b,c)
import sys, os, json, urllib.request, time
CACHE = os.path.expanduser('~/ph_cache')
UA = {'User-Agent': 'videos-curiosidades/1.0'}

def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0: return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(dest + '.part', 'wb') as f: f.write(r.read())
            os.replace(dest + '.part', dest); return
        except Exception as e:
            print('reintento', url, e); time.sleep(3)
    raise SystemExit('no se pudo bajar ' + url)

def files(i):
    with urllib.request.urlopen(urllib.request.Request(f'https://api.polyhaven.com/files/{i}', headers=UA), timeout=60) as r: return json.load(r)

def hdri(i, res='2k'):
    f = files(i)['hdri'][res]['hdr']; get(f['url'], os.path.join(CACHE, 'hdri', f'{i}_{res}.hdr'))

def tex(i, res='2k'):
    f = files(i)
    for k, cl in (('Diffuse', 'diff'), ('Rough', 'rough'), ('nor_gl', 'nor'), ('Displacement', 'disp'), ('AO', 'ao')):
        if k in f and res in f[k]:
            d = f[k][res]; fmt = 'jpg' if 'jpg' in d else 'png'
            get(d[fmt]['url'], os.path.join(CACHE, 'tex', i, f'{cl}.{fmt}'))

def model(i, res='1k'):
    f = files(i)['gltf'][res]['gltf']; base = os.path.join(CACHE, 'model', i)
    get(f['url'], os.path.join(base, os.path.basename(f['url'])))
    for rel, d in f.get('include', {}).items(): get(d['url'], os.path.join(base, rel))

if __name__ == '__main__':
    tipo, ids = sys.argv[1], sys.argv[2].split(','); res = sys.argv[3] if len(sys.argv) > 3 else None
    for i in ids:
        {'hdri': hdri, 'tex': tex, 'model': model}[tipo](i, *( [res] if res else [])); print('ok', tipo, i, flush=True)
