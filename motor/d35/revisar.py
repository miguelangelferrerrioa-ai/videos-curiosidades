# Revisión automática de la línea de tiempo de un vídeo largo con la edición nueva (anim/src/largo35.json):
# planos con hueco o solapados, rótulos que se pisan o cruzan un corte, voces solapadas, músicas encima unas de otras,
# efectos demasiado juntos y duración mínima de 10 min. Uso: python motor/d35/revisar.py [ruta.json]
import json, sys
P = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'anim/src/largo35.json', encoding='utf-8'))
err = []
DUR = json.load(open('anim/public/datos20/v35/real_dur.json'))
sh = sorted(P['shots'], key=lambda s: s['t'])
for a, b in zip(sh, sh[1:]):
    g = b['t'] - (a['t'] + a['d'])
    if abs(g) > 0.05 and not any(c['t'] - 0.1 <= a['t'] + a['d'] and b['t'] <= c['t'] + c['d'] + 0.1 for c in P['cartas']):
        err.append(f'plano {a["t"]:.1f}: {"hueco" if g > 0 else "solape"} de {abs(g):.2f} s')
for a, b in zip(sh, sh[1:]):
    if a.get('src') and a.get('src') == b.get('src') and a.get('o') == b.get('o'): err.append(f'plano {b["t"]:.1f}: repite la misma imagen que el anterior ({b["src"]})')
for s in sh:
    if s['k'] == 'vid' and s.get('from', 0) + s['d'] * s.get('rate', 1) > DUR[s['src']] - 0.1: err.append(f'plano {s["t"]:.1f}: el vídeo real se acaba antes que el plano ({s["src"]}, {s["d"]:.1f} s)')
    if s['d'] < 1.4: err.append(f'plano {s["t"]:.1f}: muy corto ({s["d"]:.2f} s)')
    if s['d'] > 8.0: err.append(f'plano {s["t"]:.1f}: muy largo ({s["d"]:.2f} s)')
dur = {'textos': None, 'cifras': 3.0, 'etiquetas': 3.2, 'notas': 2.8, 'pops': 2.4}
ov = []
for k, d in dur.items():
    for x in P[k]: ov.append((x['t'], x['t'] + (x.get('d') or d or 3.0), k, x.get('txt') or x.get('cl')))
for c in P['cartas']: ov.append((c['t'], c['t'] + c['d'], 'carta', c['tipo']))
for b in P['badges']: ov.append((b['t'], b['t'] + 1.4, 'badge', b['n']))
ov.sort()
for a, b in zip(ov, ov[1:]):
    if b[0] < a[1] - 0.05: err.append(f'rótulos que se pisan {a[0]:.1f}: {a[2]} «{a[3]}» y {b[2]} «{b[3]}»')
cuts = [s['t'] for s in sh]
for x0, x1, k, txt in ov:
    if k in ('notas', 'pops', 'etiquetas') and any(x0 + 0.1 < c < x1 - 0.1 for c in cuts): err.append(f'{k} «{txt}» en {x0:.1f} cruza un corte')
for x in P['textos']:
    if any(x['t'] + 0.3 < c < x['t'] + x['d'] - 0.05 for c in cuts): err.append(f'texto «{x["txt"]}» en {x["t"]:.1f} cruza un corte')
for x in P['cifras']:
    for s in sh:
        if s['k'] in ('comp', 'escala') and x['t'] < s['t'] + s['d'] and x['t'] + x.get('d', 3) > s['t']: err.append(f'cifra {x["txt"]} encima de {s["k"]} en {x["t"]:.1f}')
cl = sorted(P['clips'], key=lambda c: c['t'])
err += [f'voz con inicio negativo en {c["t"]:.1f}' for c in cl if c['src'] < 0] + [f'música con inicio negativo en {m["t"]:.1f}' for m in P['musica'] if m['from'] < 0]
for a, b in zip(cl, cl[1:]):
    if b['t'] < a['t'] + a['d'] - 0.02: err.append(f'voces solapadas en {b["t"]:.1f}')
mu = sorted(P['musica'], key=lambda m: m['t'])
for a, b in zip(mu, mu[1:]):
    if b['t'] < a['t'] + a['d'] - 0.05: err.append(f'músicas solapadas en {b["t"]:.1f}')
sf = sorted(P['sfx'], key=lambda s: s['t'])
for a, b in zip(sf, sf[1:]):
    if b['t'] - a['t'] < 0.08 and a['n'] == b['n']: err.append(f'efecto {a["n"]} repetido en {a["t"]:.1f}')
for x in P['textos']:   # la revelación sale cuando vuelve la voz, no dentro del silencio
    for s in P['silencios']:
        if s['t'] + 0.3 < x['t'] < s['t'] + s['d'] - 0.05: err.append(f'texto «{x["txt"]}» en {x["t"]:.1f} sale dentro del silencio')
LM = {'cinematic_doc': 172.0, 'dark_doc': 255.3, 'detective_doc': 110.0, 'science_doc': 156.0, 'suspense_doc': 236.9}
for k, m in enumerate(mu):   # cada música suena hasta la siguiente (o hasta el final): el archivo tiene que dar para tanto
    fin = mu[k + 1]['t'] + 0.6 if k + 1 < len(mu) else P['total']
    if m['from'] + fin - (m['t'] - 0.3) > LM[m['n']] - 0.2: err.append(f'la música {m["n"]} de {m["t"]:.1f} se acaba antes de tiempo')
if P['total'] < 600: err.append(f'dura {P["total"]:.1f} s: menos de 10 min')
print(f'{P["total"]:.1f} s · {len(sh)} planos · {len(ov)} rótulos · {len(cl)} trozos de voz')
print('\n'.join(err) if err else 'SIN ERRORES')
