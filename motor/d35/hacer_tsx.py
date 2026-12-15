# Genera anim/src/Inventos35.tsx a partir de Datos20.tsx (mismo montaje del vídeo 34) con el contenido del vídeo 35.
import re
s = open('anim/src/Datos20.tsx', encoding='utf-8').read()
MODO = r'''const E = (id: string, s: string) => `v35/esc/${id}_${s}_h.jpg`;
// ambiente de fondo de cada invento (archivos public/datos20/sfx/px_*.wav)
const AMB: Record<string, string> = {'15': 'viento', '08': 'viento', '01': 'viento'};
const MODO: Record<string, any> = {
  '16': {m: 'A', foto: 0, anio: 1943, desde: 1850, marca: 'HOY'},
  '15': {m: 'L'},
  '14': {m: 'C', a: {src: E('14', 'a'), tit: 'ANTES', val: 'LIMPIAPAPEL'}, b: {src: 'v35/14_0.jpg', tit: '1956', val: 'PLAY-DOH'}},
  '13': {m: 'D', lupa: {esc: 'a', fx: 0.5, fy: 0.55, txt: 'NO SALTÓ EN PEDAZOS'}, ficha: ['VIDRIO LAMINADO', [['INVENTOR', 'É. BÉNÉDICTUS'], ['AÑO', '1903'], ['HOY', 'CASI TODOS LOS PARABRISAS']]]},
  '12': {m: 'C', a: {src: E('12', 'a'), tit: 'AZÚCAR', val: '×1'}, b: {src: 'v35/12_1.jpg', tit: 'SACARINA', val: '×300'}},
  '11': {m: 'L'},
  '10': {m: 'A', foto: 0, anio: 1856, desde: 1750, marca: 'HOY'},
  '09': {m: 'D', lupa: {esc: 'b', fx: 0.5, fy: 0.5, txt: 'PEGA EN SEGUNDOS'}, ficha: ['SUPER GLUE', [['INVENTOR', 'HARRY COOVER'], ['BUSCABA', 'MIRAS DE FUSIL'], ['DESCARTADO', '9 AÑOS']]]},
  '08': {m: 'C', a: {src: E('08', 'a'), tit: 'EL CARDO', val: 'GANCHOS'}, b: {src: E('08', 'b'), tit: 'EL VELCRO', val: 'GANCHO + BUCLE'}, vs: '='},
  '07': {m: 'A', foto: 0, anio: 1839, desde: 1750, marca: 'HOY'},
  '06': {m: 'D', lupa: {esc: 'a', fx: 0.34, fy: 0.38, txt: 'APENAS PEGA'}, ficha: ['PÓSIT', [['PEGAMENTO', '1968'], ['IDEA', 'UN CORO DE IGLESIA'], ['A LA VENTA', '1980']]]},
  '05': {m: 'L'},
  '04': {m: 'A', foto: 0, anio: 1895, desde: 1800, marca: '1901 · NOBEL'},
  '03': {m: 'D', lupa: {esc: 'a', fx: 0.42, fy: 0.42, txt: 'LA RESISTENCIA EQUIVOCADA'}, ficha: ['MARCAPASOS', [['INVENTOR', 'W. GREATBATCH'], ['ERROR', '100 VECES MÁS GRANDE'], ['PULSO', 'UNO POR SEGUNDO']]]},
  '02': {m: 'A', foto: 0, anio: 1928, desde: 1850, marca: 'HOY'},
  '01': {m: 'L'},
};
'''
DAT = r"""export const DATOS: Record<string, {tema: string; zona: string; lugar?: [number, number, string]; esc: string[]; fotos: Foto[]; cifras: Cf[]}> = {
  '16': {tema: 'El muelle que bajaba escaleras', zona: 'FILADELFIA · 1943', lugar: [-75.16, 39.95, 'FILADELFIA'], esc: ['a', 'b'],
    fotos: [{src: 'v35/16_0.jpg', pie: 'EL SLINKY', cred: 'R. McLassus · CC BY-SA 3.0'}, {src: 'v35/16_1.jpg', pie: 'UN SLINKY DE COLORES', cred: 'Fitrah 9131 · CC BY 4.0'}], cifras: [{w: '400', sub: 'VENDIDOS EN 90 MINUTOS', num: 400}]},
  '15': {tema: 'Los copos que salieron de un descuido', zona: 'BATTLE CREEK · MICHIGAN', lugar: [-85.18, 42.32, 'BATTLE CREEK · MICHIGAN'], esc: ['a', 'b'],
    fotos: [{src: 'v35/15_1.jpg', pie: 'EL BALNEARIO DE BATTLE CREEK', cred: 'Gage Printing Co. · dominio público'}, {src: 'v35/15_0.jpg', pie: 'EL EDIFICIO, HOY', cred: 'Battle Creek CVB · CC BY 2.0'}], cifras: []},
  '14': {tema: 'El limpiador que acabó en juguete', zona: 'CINCINNATI · OHIO', lugar: [-84.51, 39.10, 'CINCINNATI'], esc: ['a', 'b'],
    fotos: [{src: 'v35/14_0.jpg', pie: 'PLAY-DOH', cred: 'L. D. Moore · CC BY 4.0'}, {src: 'v35/14_1.jpg', pie: 'UN BOTE DE PLAY-DOH', cred: 'OliviaRigby · CC BY 4.0'}], cifras: [{w: '1956', sub: 'SALE A LA VENTA', txt: '1956'}]},
  '13': {tema: 'El cristal que no se deshace', zona: 'PARÍS · 1903', lugar: [2.35, 48.86, 'PARÍS'], esc: ['a', 'b'],
    fotos: [{src: 'v35/13_0.jpg', pie: 'VIDRIO LAMINADO ROTO', cred: 'Wolfmann · CC BY-SA 4.0'}], cifras: [{w: '1903', sub: 'EL MATRAZ QUE NO SE ROMPIÓ', txt: '1903'}]},
  '12': {tema: 'Las manos sin lavar más dulces', zona: 'BALTIMORE · EE. UU.', lugar: [-76.62, 39.29, 'BALTIMORE'], esc: ['a', 'b'],
    fotos: [{src: 'v35/12_1.jpg', pie: 'SACARINA DE LOS AÑOS 50', cred: 'R. H. Nilsson · CC BY 4.0'}], cifras: [{w: '300', sub: 'VECES MÁS DULCE QUE EL AZÚCAR', num: 300, pre: '×'}]},
  '11': {tema: 'El gas que se volvió sartén', zona: 'DELAWARE · EE. UU.', lugar: [-75.55, 39.74, 'DELAWARE'], esc: ['a', 'b'],
    fotos: [], cifras: [{w: '1938', sub: 'NACE EL TEFLÓN', txt: '1938'}]},
  '10': {tema: 'El color que buscaba una medicina', zona: 'LONDRES · 1856', lugar: [-0.13, 51.5, 'LONDRES'], esc: ['a', 'b'],
    fotos: [{src: 'v35/10_0.jpg', pie: 'WILLIAM HENRY PERKIN', cred: 'autor desconocido · dominio público'}, {src: 'v35/10_1.jpg', pie: 'PERKIN, AÑOS DESPUÉS', cred: 'Elliot & Fry · dominio público'}], cifras: [{w: '18', sub: 'AÑOS TENÍA PERKIN', txt: '18'}]},
  '09': {tema: 'El pegamento que nadie quería', zona: 'KODAK · 1942', esc: ['a', 'b'],
    fotos: [{src: 'v35/09_1.jpg', pie: 'CIANOACRILATO', cred: 'A. V. Schekinov · CC BY-SA 4.0'}], cifras: []},
  '08': {tema: 'Los cardos que inventaron el velcro', zona: 'SUIZA · 1941', lugar: [6.63, 46.52, 'SUIZA'], esc: ['a', 'b'],
    fotos: [], cifras: [{w: '10', sub: 'AÑOS PARA COPIARLO', txt: '10'}]},
  '07': {tema: 'La estufa que hizo los neumáticos', zona: 'MASSACHUSETTS · 1839', lugar: [-71.15, 42.48, 'WOBURN · MASSACHUSETTS'], esc: ['a', 'b'],
    fotos: [{src: 'v35/07_0.jpg', pie: 'CHARLES GOODYEAR', cred: 'M. B. Brady · dominio público'}], cifras: [{w: '1839', sub: 'NACE LA VULCANIZACIÓN', txt: '1839'}]},
  '06': {tema: 'El pegamento que no pegaba', zona: '3M · MINNESOTA', lugar: [-93.09, 44.95, 'SAINT PAUL · MINNESOTA'], esc: ['a', 'b'],
    fotos: [{src: 'v35/06_0.jpg', pie: 'UN PÓSIT', cred: 'Bladner32 · CC BY-SA 4.0'}], cifras: [{w: '1980', sub: 'SALEN A LA VENTA', txt: '1980'}]},
  '05': {tema: 'La chocolatina derretida', zona: 'RAYTHEON · 1945', esc: ['a', 'b'],
    fotos: [{src: 'v35/05_0.jpg', pie: 'UN RADARANGE DE LOS AÑOS 50', cred: 'Acroterion · CC BY-SA 4.0'}, {src: 'v35/05_1.jpg', pie: 'EN LA COCINA DE UN BARCO', cred: 'Acroterion · CC BY-SA 4.0'}], cifras: [{w: '1945', sub: 'PIDEN LA PATENTE', txt: '1945'}]},
  '04': {tema: 'La luz que atravesaba la piel', zona: 'WURZBURGO · ALEMANIA', lugar: [9.93, 49.79, 'WURZBURGO'], esc: ['a', 'b'],
    fotos: [{src: 'v35/04_0.jpg', pie: 'LA MANO DE ANNA BERTHA, 1895', cred: 'W. Röntgen · dominio público'}, {src: 'v35/04_1.jpg', pie: 'WILHELM RÖNTGEN', cred: 'E. Hanfstaengl · dominio público'}], cifras: [{w: '1895', sub: 'LOS RAYOS X', txt: '1895'}, {w: '1901', sub: 'PRIMER NOBEL DE FÍSICA', txt: '1901'}]},
  '03': {tema: 'La pieza equivocada que salva vidas', zona: 'BUFFALO · NUEVA YORK', lugar: [-78.88, 42.89, 'BUFFALO'], esc: ['a', 'b'],
    fotos: [], cifras: [{w: '1956', sub: 'LA RESISTENCIA EQUIVOCADA', txt: '1956'}]},
  '02': {tema: 'El moho de las vacaciones', zona: 'LONDRES · 1928', lugar: [-0.17, 51.52, 'LONDRES'], esc: ['a', 'b'],
    fotos: [{src: 'v35/02_0.jpg', pie: 'ALEXANDER FLEMING EN SU LABORATORIO', cred: 'fotógrafo oficial · dominio público'}], cifras: [{w: '1928', sub: 'NACE LA PENICILINA', txt: '1928'}]},
  '01': {tema: 'Las palomas y el Big Bang', zona: 'HOLMDEL · NUEVA JERSEY', lugar: [-74.18, 40.39, 'HOLMDEL · NUEVA JERSEY'], esc: ['a', 'b'],
    fotos: [{src: 'v35/01_1.jpg', pie: 'LA ANTENA DE HOLMDEL', cred: 'NASA · dominio público'}], cifras: [{w: '1964', sub: 'EL ECO DEL BIG BANG', txt: '1964'}]},
};
const GANCHO = ['05_b', '15_b', '02_a', '01_a'];
"""
a = s.index('const E = (id: string, s: string)'); b = s.index('const P = T.partes')
s = s[:a] + MODO + '\n' + s[b:]
MODO = None
a = s.index('export const DATOS'); b = s.index('// ---------- puesta en escena')
s = s[:a] + DAT + '\n' + s[b:]
R = [("import T from './datos20.json';", "import T from './datos35.json';"),
     ("// Vídeo 34 «20 datos que no sabías» — formato largo 16:9 (~9:40). Tiempos en datos20.json (motor/d20/tiempos.py:",
      "// Vídeo 35 «16 inventos descubiertos por error» — formato largo 16:9 (~10:00). Generado con motor/d35/hacer_tsx.py a partir de Datos20.tsx. Tiempos en datos35.json (motor/d35/tiempos.py:"),
     (">20 DATOS</div>", ">16 INVENTOS</div>"), (">QUE NO SABÍAS</div>", ">DESCUBIERTOS POR ERROR</div>"),
     ("staticFile(`datos20/esc/${sig}_h.jpg`)", "staticFile(`datos20/v35/esc/${sig}_h.jpg`)"),
     ("src={`esc/${GANCHO[Math.min(k, GANCHO.length - 1)]}_h.jpg`}", "src={`v35/esc/${GANCHO[Math.min(k, GANCHO.length - 1)]}_h.jpg`}"),
     ("staticFile(`datos20/voz_b${p.bloque}.wav`)", "staticFile(`datos20/v35/voz_b${p.bloque}.wav`)"),
     ("staticFile('datos20/musica_v2.wav')", "staticFile('datos20/v35/musica.wav')"),
     ("¿CUÁL NO TE HABRÍAS CREÍDO?", "¿CUÁL TE HA SORPRENDIDO MÁS?"),
     ("const prev = k ? parseInt(datos[k - 1].id) : 21;", "const prev = k ? parseInt(datos[k - 1].id) : 17;"),
     ("export const DUR20 = T.total;\nexport const Datos20: React.FC", "export const DUR35 = T.total;\nexport const Inventos35: React.FC"),
     ("/pero|murieron|perdió|broma|chiste/i", "/pero|error|nadie/i")]
for x, y in R:
    assert x in s, x; s = s.replace(x, y)
open('anim/src/Inventos35.tsx', 'w', encoding='utf-8').write(s); print('ok')
