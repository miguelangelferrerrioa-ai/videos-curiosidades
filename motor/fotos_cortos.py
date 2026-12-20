# Fotos reales y libres (Wikimedia Commons: dominio público, CC0, CC BY, CC BY-SA) para los Shorts 45–51.
# Uso: python motor/fotos_cortos.py [nombre]  → anim/public/<nombre>/fotos/k.jpg + videos/NN/fotos_lista.tsv (id, url, licencia, autor, título)
import json, os, re, sys, time, urllib.request, urllib.parse, urllib.error
UA = {'User-Agent': 'curiosidades-video-bot/1.0 (educational video)'}
Q = {
 'kodak': ('45-reactor-kodak', ['Kodak Park Rochester', 'Kodak Tower Rochester', 'Eastman Kodak Rochester building', 'Kodak film 1970s']),
 'kongo': ('46-kongo-gumi', ['Shitennoji five-storied pagoda', 'Shitenno-ji Osaka pagoda', 'Shitennoji Chumon', 'miyadaiku carpenter']),
 'mattoon': ('47-burger-king-mattoon', ['Mattoon Illinois', 'Burger King Mattoon', 'Mattoon Illinois downtown']),
 'bitcoin': ('48-bitcoin-vertedero', ['Newport Wales', 'Bitcoin coin', 'Hard disk drive platter', 'landfill site Wales']),
 'ryugyong': ('49-hotel-ryugyong', ['Ryugyong Hotel', 'Ryugyong Hotel 2012', 'Ryugyong Hotel construction', 'Pyongyang skyline']),
 'balloonfest': ('50-balloonfest', ['Balloonfest 86', 'Cleveland Public Square Terminal Tower', 'Lake Erie Cleveland shore', 'Burke Lakefront Airport']),
 'diferencial': ('51-diferencial', ['Differential (mechanical device)', 'Differential gear cutaway', 'Car rear axle differential', 'Pecqueur']),
}
OK = re.compile(r'public domain|^pd|cc0|cc[ -]by', re.I); NO = re.compile(r'\.svg|logo', re.I)
def bajar(u, intentos=6):
    for i in range(intentos):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == intentos - 1: raise
            time.sleep(20 * (i + 1))
def api(**p):
    time.sleep(3); p.update(format='json'); return json.loads(bajar('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)))
for nom, (vid, qs) in Q.items():
    if len(sys.argv) > 1 and nom not in sys.argv[1:]: continue
    if os.path.exists(f'videos/{vid}/fotos_lista.tsv') and os.path.getsize(f'videos/{vid}/fotos_lista.tsv') > 10: continue
    D = f'anim/public/{nom}/fotos'; os.makedirs(D, exist_ok=True); T = f'videos/{vid}/fotos_lista.tsv'; filas = []; vistos = set()
    for q in qs:
        r = api(action='query', generator='search', gsrsearch=f'filetype:bitmap {q}', gsrnamespace=6, gsrlimit=8, prop='imageinfo', iiprop='url|extmetadata|size', iiurlwidth=1600)
        n = 0
        for pg in sorted(r.get('query', {}).get('pages', {}).values(), key=lambda x: x.get('index', 99)):
            if n >= 2: break
            ii = pg['imageinfo'][0]; md = ii.get('extmetadata', {}); lic = md.get('LicenseShortName', {}).get('value', '')
            if not OK.search(lic) or ii.get('width', 0) < 800 or NO.search(pg['title']) or pg['title'] in vistos: continue
            autor = re.sub('<[^>]+>', '', md.get('Artist', {}).get('value', '')).strip()[:80]; url = ii.get('thumburl') or ii['url']
            k = len(filas); dst = f'{D}/{k}.jpg'
            try: open(dst, 'wb').write(bajar(url))
            except Exception as e: print('fallo', nom, e); continue
            vistos.add(pg['title']); filas.append([str(k), url, lic, autor, pg['title'].replace('File:', ''), q]); n += 1; time.sleep(4)
    open(T, 'w', encoding='utf-8').write('\n'.join('\t'.join(f) for f in filas) + '\n'); print(nom, len(filas), 'fotos', flush=True)
