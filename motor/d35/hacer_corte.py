# Genera anim/src/Corte35.tsx (Shorts/TikTok del vídeo 35) a partir de Corte20.tsx, con las reglas de retención del 15-dic:
# UN invento por Short (su nombre en el titular y en el título), escena + titular grande en el fotograma 0, sin intro ni cuenta,
# un cambio de plano cada ~6 s (encuadres distintos de las escenas + fotos reales), 35–45 s.
import re
s = open('anim/src/Corte20.tsx', encoding='utf-8').read()
CORTES = r"""export const CORTES = [
  {id: 'Corte35a', ids: ['5'], titulo: 'LA CHOCOLATINA QUE INVENTÓ EL MICROONDAS'},
  {id: 'Corte35b', ids: ['2'], titulo: 'LA PENICILINA NACIÓ DE UN DESCUIDO'},
  {id: 'Corte35c', ids: ['4'], titulo: 'LOS RAYOS X SE DESCUBRIERON POR ERROR'},
  {id: 'Corte35d', ids: ['9'], titulo: 'EL SUPER GLUE ERA UN FRACASO'},
  {id: 'Corte35e', ids: ['1'], titulo: 'UNAS PALOMAS Y EL ECO DEL BIG BANG'},
  {id: 'Corte35f', ids: ['8'], titulo: 'UN PERRO Y UNOS CARDOS INVENTARON EL VELCRO'},
  {id: 'Corte35g', ids: ['6'], titulo: 'EL PÓSIT ERA UN PEGAMENTO FALLIDO'},
];"""
a = s.index('export const CORTES = ['); b = s.index('];', a) + 2
s = s[:a] + CORTES + s[b:]
# planos de ~6 s: cada escena del invento en varios encuadres (zoom y centro distintos) → un cambio visual cada 5–7 s
PLANOS_OLD = "const esc = D.esc; const dd = r.d / esc.length;"
PLANOS_NEW = """const nP = Math.max(D.esc.length, Math.round(r.d / 6)); const esc = Array.from({length: nP}, (_, k) => D.esc[k % D.esc.length]); const dd = r.d / nP;
  const ENC = [['50% 50%', 1.0, 1.1], ['30% 40%', 1.35, 1.22], ['70% 60%', 1.25, 1.4], ['50% 30%', 1.5, 1.35], ['40% 70%', 1.15, 1.3]];"""
R = [("const s0 = p.words[2].a - 0.12, s1 = p.fin;", "const s0 = p.words[2].a - 0.12; const kT = p.words.findIndex((w, k) => k > p.words.length - 25 && limpio(w.w) === 'Y' && /[.…]$/.test(p.words[k - 1].w) && p.words.slice(k, k + 3).some(x => /atenci|siguiente/i.test(x.w))); const s1 = kT > 0 ? p.words[kT - 1].b + 0.35 : p.fin;   // sin el avance del siguiente invento"),
     ("import {DATOS} from './Datos20';", "import {DATOS} from './Inventos35';"),
     ("import T from './datos20.json';", "import T from './datos35.json';"),
     ("// Vídeo 34 · cortes verticales (Shorts/TikTok, 1080×1920, ~60 s): 2 datos del vídeo largo con su voz (sin «Número X»),",
      "// Vídeo 35 · cortes verticales (Shorts/TikTok, 1080×1920, ~40 s). Generado con motor/d35/hacer_corte.py. 1 invento del largo con su voz (sin «Número X»),"),
     (PLANOS_OLD, PLANOS_NEW),
     ("const o = interpolate(v, [-0.4, 0, dd, dd + 0.4], [0, 1, 1, 0], cl), z = interpolate(v, [0, dd], k % 2 ? [1.12, 1.02] : [1.02, 1.12], cl);",
      "const o = k === 0 ? interpolate(v, [dd, dd + 0.25], [1, 0], cl) : interpolate(v, [-0.25, 0, dd, dd + 0.25], [0, 1, 1, 0], cl); const en = ENC[k % ENC.length]; const z = interpolate(v, [0, dd], [en[1], en[2]], cl);"),
     ("<AbsoluteFill key={k} style={{opacity: o, transform: `scale(${z})`}}><Img src={staticFile(`datos20/esc/${id2(r.p.id)}_${s}_v.jpg`)}",
      "<AbsoluteFill key={k} style={{opacity: o, transform: `scale(${z})`, transformOrigin: en[0]}}><Img src={staticFile(`datos20/v35/esc/${id2(r.p.id)}_${s}_v.jpg`)}"),
     ("opacity: interpolate(u, [-0.3, 0, r.d, r.d + 0.3], [0, 1, 1, 0], cl)", "opacity: interpolate(u, [r.d, r.d + 0.3], [1, 0], cl)"),
     (">DATO {n}/2</div>", ">INVENTO POR ERROR</div>"),
     ("{D.fotos.slice(0, 1).map((f, k) => {const a = r.d * 0.42, v = u - a, du = 5.0;", "{D.fotos.slice(0, 2).map((f, k) => {const a = r.d * (k ? 0.7 : 0.4), v = u - a, du = 4.5;"),
     ("const tit = interpolate(t, [0, 0.3, 2.6, 3.0], [1, 1, 1, 0], cl);", "const tit = interpolate(t, [0, 2.8, 3.2], [1, 1, 0], cl);"),
     (">LOS <span style={{color: AMAR}}>20 DATOS</span><br />EN EL VÍDEO COMPLETO</div>", ">LOS <span style={{color: AMAR}}>16 INVENTOS</span><br />EN EL VÍDEO COMPLETO</div>"),
     ("staticFile(`datos20/voz_b${r.p.bloque}.wav`)", "staticFile(`datos20/v35/voz_b${r.p.bloque}.wav`)"),
     ("staticFile('datos20/musica_v2.wav')", "staticFile('datos20/v35/musica.wav')"),
     ("export const Corte20: React.FC", "export const Corte35: React.FC"),
     ("export const durCorte =", "export const durCorte35 =")]
for x, y in R:
    assert x in s, x; s = s.replace(x, y)
s = s.replace('durCorte(', 'durCorte35(')
open('anim/src/Corte35.tsx', 'w', encoding='utf-8').write(s); print('ok')
