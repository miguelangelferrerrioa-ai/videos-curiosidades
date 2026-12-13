# Escribe videos/34-20-datos/publicar.md (título, descripción con capítulos, fuentes, créditos de fotos y textos de los cortes).
# Los capítulos salen de anim/src/datos20.json: volver a ejecutarlo tras meter las voces reales (tiempos.py).
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(RAIZ)
D = 'videos/34-20-datos'; T = json.load(open('anim/src/datos20.json', encoding='utf-8'))
tsx = open('anim/src/Datos20.tsx', encoding='utf-8').read()
TEMA = {m.group(1): m.group(2) for m in re.finditer(r"'(\d\d)': \{tema: '([^']+)'", tsx)}
CORTES = re.findall(r"\{id: '(Corte20\w)', ids: \['(\d+)', '(\d+)'\], titulo: '([^']+)'\}", open('anim/src/Corte20.tsx', encoding='utf-8').read())
mmss = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
cap = ['0:00 Intro']
for p in T['partes']:
    if p['id'].isdigit(): cap.append(f"{mmss(max(0, p['ini'] - 1.3))} #{p['id']} {TEMA[p['id'].zfill(2)]}")
cap.append(f"{mmss([p for p in T['partes'] if p['id'] == 'cierre'][0]['ini'])} ¿Cuál no te habrías creído?")
fuentes = open(D + '/guion.md', encoding='utf-8').read().split('## Fuentes')[1].strip()
fotos = []
for l in open(D + '/fotos_lista.tsv', encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    if len(c) >= 5: fotos.append(f'- {c[4].strip()} — {c[3].strip()} ({c[2].strip()}), Wikimedia Commons')
real = all(p['real'] for p in T['partes'])
md = f"""# Vídeo 34 · 20 datos que no sabías — publicar
{'' if real else '> ⚠️ Capítulos con tiempos PROVISIONALES: se recalculan al meter las voces (motor/d20/tiempos.py + motor/d20/publicar.py).'}

## YouTube (vídeo largo, 16:9, {mmss(T['total'])})
**Título:** 20 datos que no sabías (el nº 1 convierte animales en piedra)
**Título B:** 20 curiosidades reales que parecen inventadas
**Portada:** «20 DATOS QUE NO SABÍAS» + lago rojo / pájaro de piedra (portada.jpg)

**Descripción:**
Un pueblo entero dentro de un edificio, un pollo que vivió 18 meses sin cabeza, un bosque que es un solo ser vivo y un lago que deja a los pájaros como estatuas. 20 datos reales, comprobados, que parecen mentira. ¿Cuál no te habrías creído? Te leo en los comentarios.

Capítulos:
{chr(10).join(cap)}

Fuentes:
{fuentes}

Fotos (licencias libres; en el vídeo aparece el autor y la licencia de cada una):
{chr(10).join(fotos)}
- Texturas de la Tierra: «Whole world – land and oceans» y «The Earth at night» (NASA, dominio público, Wikimedia Commons).
- Modelos, texturas y cielos 3D: Poly Haven (CC0). Tipografía: Montserrat (OFL).
Escenas 3D hechas por el canal en Blender. Voz generada con IA (ElevenLabs). Música generada con IA (ACE-Step).

#curiosidades #datoscuriosos #sabíasque #ciencia #historia

**Comentario fijado:** ¿Cuál de los 20 no te habrías creído? Yo voto por el pollo 🐔
**Marcar:** contenido alterado o sintético = SÍ (voz e imágenes con IA/3D).

## Cortes verticales (Shorts / TikTok)
"""
for cid, a, b, tit in CORTES:
    md += f"\n### {cid} — {tit.capitalize()}\n- Datos: #{a} {TEMA[a.zfill(2)]} + #{b} {TEMA[b.zfill(2)]}\n- Título: {tit.capitalize()} 🤯\n- Descripción: 2 de los 20 datos del vídeo completo del canal. ¿Cuál te ha sorprendido más? #curiosidades #datoscuriosos #shorts\n"
open(D + '/publicar.md', 'w', encoding='utf-8').write(md)
print('ok', D + '/publicar.md'); print('\n'.join(cap))
