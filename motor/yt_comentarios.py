"""Comentarios de YouTube con la API oficial (sin navegador). Solo biblioteca estándar.

Variables de entorno (NUNCA en el repositorio): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.

  python motor/yt_comentarios.py pendientes            -> JSON con los comentarios de espectadores sin respuesta del canal
  python motor/yt_comentarios.py responder <id> "<texto>"  -> responde a ese comentario
  python motor/yt_comentarios.py permiso <client_secret.json>  -> (en el PC, una vez) abre el navegador y saca el refresh token
"""
import json, os, sys, urllib.parse, urllib.request

CANAL = 'UCOcWQ_oD4XsQ1S1vjjstsVA'
API = 'https://www.googleapis.com/youtube/v3/'
SCOPE = 'https://www.googleapis.com/auth/youtube.force-ssl'


def _post(url, datos, cab=None):
    req = urllib.request.Request(url, data=datos, headers=cab or {}, method='POST')
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def token():
    d = urllib.parse.urlencode({'client_id': os.environ['YT_CLIENT_ID'], 'client_secret': os.environ['YT_CLIENT_SECRET'],
                                'refresh_token': os.environ['YT_REFRESH_TOKEN'], 'grant_type': 'refresh_token'}).encode()
    return _post('https://oauth2.googleapis.com/token', d)['access_token']


def _get(ruta, params, tk):
    url = API + ruta + '?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + tk})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def pendientes(max_paginas=4):
    tk, out, pag = token(), [], None
    for _ in range(max_paginas):
        p = {'part': 'snippet,replies', 'allThreadsRelatedToChannelId': CANAL, 'maxResults': 100, 'order': 'time',
             'moderationStatus': 'published'}
        if pag:
            p['pageToken'] = pag
        r = _get('commentThreads', p, tk)
        for h in r.get('items', []):
            top = h['snippet']['topLevelComment']['snippet']
            if top.get('authorChannelId', {}).get('value') == CANAL:
                continue  # comentario nuestro
            respuestas = h.get('replies', {}).get('comments', [])
            if any(c['snippet'].get('authorChannelId', {}).get('value') == CANAL for c in respuestas):
                continue  # ya respondido
            out.append({'id': h['snippet']['topLevelComment']['id'], 'video': h['snippet'].get('videoId'),
                        'autor': top.get('authorDisplayName'), 'texto': top.get('textOriginal'), 'fecha': top.get('publishedAt')})
        pag = r.get('nextPageToken')
        if not pag:
            break
    # títulos de los vídeos, para responder con datos ciertos
    ids = sorted({c['video'] for c in out if c['video']})
    titulos = {}
    for i in range(0, len(ids), 50):
        for v in _get('videos', {'part': 'snippet', 'id': ','.join(ids[i:i + 50])}, tk).get('items', []):
            titulos[v['id']] = v['snippet']['title']
    for c in out:
        c['titulo_video'] = titulos.get(c['video'], '')
    return out


def responder(padre, texto):
    tk = token()
    cuerpo = json.dumps({'snippet': {'parentId': padre, 'textOriginal': texto}}).encode()
    r = _post(API + 'comments?part=snippet', cuerpo, {'Authorization': 'Bearer ' + tk, 'Content-Type': 'application/json'})
    return r.get('id')


def permiso(ruta_json):
    """Flujo OAuth de escritorio: el dueño inicia sesión él mismo en el navegador; se imprime el refresh token."""
    import http.server, webbrowser
    c = json.load(open(ruta_json, encoding='utf-8'))
    c = c.get('installed') or c.get('web')
    redir = 'http://127.0.0.1:8765/'
    url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({
        'client_id': c['client_id'], 'redirect_uri': redir, 'response_type': 'code', 'scope': SCOPE,
        'access_type': 'offline', 'prompt': 'consent'})
    codigo = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            codigo.update(urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query))
            self.send_response(200); self.end_headers()
            self.wfile.write('Listo, ya puedes cerrar esta pestaña.'.encode('utf-8'))

        def log_message(self, *a):
            pass

    print('Abre esta dirección e inicia sesión con la cuenta del canal:\n' + url, flush=True)
    if not os.environ.get('NO_ABRIR'):
        webbrowser.open(url)
    http.server.HTTPServer(('127.0.0.1', 8765), H).handle_request()
    d = urllib.parse.urlencode({'code': codigo['code'][0], 'client_id': c['client_id'], 'client_secret': c['client_secret'],
                                'redirect_uri': redir, 'grant_type': 'authorization_code'}).encode()
    t = _post('https://oauth2.googleapis.com/token', d)
    with open(os.path.expanduser('~/.yt_token.json'), 'w', encoding='utf-8') as f:
        json.dump({'YT_CLIENT_ID': c['client_id'], 'YT_CLIENT_SECRET': c['client_secret'], 'YT_REFRESH_TOKEN': t['refresh_token']}, f)
    print('Guardado en ~/.yt_token.json (fuera del repositorio).')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    if a[:1] == ['pendientes']:
        print(json.dumps(pendientes(), ensure_ascii=False, indent=1))
    elif a[:1] == ['responder'] and len(a) == 3:
        print(responder(a[1], a[2]))
    elif a[:1] == ['permiso'] and len(a) == 2:
        permiso(a[1])
    else:
        print(__doc__)
