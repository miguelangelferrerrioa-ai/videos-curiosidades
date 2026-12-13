# Fotos reales y libres (Wikimedia Commons: dominio público, CC0, CC BY, CC BY-SA) de los 16 inventos del vídeo 35.
# Uso: python motor/d35/fotos.py  → videos/35-inventos-error/fotos/NN_k.jpg + fotos_lista.tsv (id, url, licencia, autor, título)
import json, os, re, sys, time, urllib.request, urllib.parse
D = 'videos/35-inventos-error/fotos'; os.makedirs(D, exist_ok=True)
UA = {'User-Agent': 'curiosidades-video-bot/1.0 (educational video; contact via project)'}
Q = {
 '16': ['Slinky toy', 'Slinky stairs'], '15': ['Kellogg Corn Flakes box 1900s', 'Battle Creek Sanitarium'], '14': ['Play-Doh'],
 '13': ['Laminated glass broken windshield', 'Edouard Benedictus'], '12': ['Saccharin crystals', 'Saccharin'],
 '11': ['PTFE Teflon', 'Teflon frying pan'], '10': ['William Henry Perkin', 'Mauveine dyed silk'], '09': ['Harry Coover', 'Cyanoacrylate glue'],
 '08': ['George de Mestral', 'Arctium burr hooks'], '07': ['Charles Goodyear', 'Charles Goodyear portrait'], '06': ['Post-it notes', 'Post-it note'],
 '05': ['Raytheon Radarange', 'Percy Spencer'], '04': ['Hand mit Ringen', 'Wilhelm Röntgen'], '03': ['Wilson Greatbatch', 'Artificial pacemaker 1958'],
 '02': ['Alexander Fleming', 'Penicillin culture Fleming'], '01': ['Holmdel Horn Antenna', 'Penzias Wilson Horn antenna'],
}
OK = re.compile(r'public domain|^pd|cc0|cc[ -]by', re.I)
def api(**p):
    time.sleep(2); p.update(format='json'); u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
T = 'videos/35-inventos-error/fotos_lista.tsv'
filas = [l.split('\t') for l in open(T, encoding='utf-8').read().splitlines()] if os.path.exists(T) else []
filas = [f for f in filas if not re.search('Betrothal|Enumeration', f[4])]
NO = re.compile('Betrothal|Enumeration|Census', re.I)
for k, qs in Q.items():
    n = sum(1 for f in filas if f[0].startswith(k + '_'))
    for q in qs:
        if n >= 2: break
        r = api(action='query', generator='search', gsrsearch=f'filetype:bitmap {q}', gsrnamespace=6, gsrlimit=6, prop='imageinfo',
                iiprop='url|extmetadata|size', iiurlwidth=1920)
        for pg in sorted(r.get('query', {}).get('pages', {}).values(), key=lambda x: x.get('index', 99)):
            if n >= 2: break
            ii = pg['imageinfo'][0]; md = ii.get('extmetadata', {}); lic = md.get('LicenseShortName', {}).get('value', '')
            if not OK.search(lic) or ii.get('width', 0) < 600 or NO.search(pg['title']) or any(f[4] == pg['title'].replace('File:', '') for f in filas): continue
            autor = re.sub('<[^>]+>', '', md.get('Artist', {}).get('value', '')).strip()[:80]
            url = ii.get('thumburl') or ii['url']; dst = f'{D}/{k}_{n}.jpg'; time.sleep(3)
            try:
                data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read(); open(dst, 'wb').write(data)
            except Exception as e:
                print('fallo', k, e); continue
            filas.append([f'{k}_{n}', url, lic, autor, pg['title'].replace('File:', '')]); n += 1
            open(T, 'w', encoding='utf-8').write('\n'.join('\t'.join(f) for f in filas) + '\n')
            print(k, n, lic, pg['title'][:70], flush=True)
open('videos/35-inventos-error/fotos_lista.tsv', 'w', encoding='utf-8').write('\n'.join('\t'.join(f) for f in filas) + '\n')
