# VÍDEO 35 COMPLETO con la edición nueva (aprobada por él el 15-dic tras 7 pruebas): gancho en frío, título con bucle abierto,
# gancho, 16 inventos (número → mapa → historia → silencio + revelación → cifra → minigancho), cierre y pantalla final.
# Reglas aplicadas (canal/aprendizajes.md): un plano por frase (3–6 s), un rótulo cada vez, vídeo real libre (Pexels) o Blender
# según cuál sea mejor en cada plano, nada de caras de desconocidos ni nombres encima de ellas, fotos con su crédito,
# voz cortada en silencios reales, efectos y músicas sin solaparse.
# Escribe anim/src/largo35.json, que pinta anim/src/Edicion35.tsx.   Uso: python motor/d35/largo.py
import sys, os, wave
sys.path.insert(0, os.path.dirname(__file__))
from edicion import *
import edicion as ED

def mus(n, d):   # cada pista avanza por su archivo para no repetir el mismo trozo
    L = {'cinematic_doc': 172.0, 'dark_doc': 255.3, 'detective_doc': 110.0, 'science_doc': 156.0, 'suspense_doc': 236.9}[n]
    c = CUR.get(n, 0.0)
    if c + d + 4 > L: c = 0.0
    CUR[n] = c + d + 2; return {'n': n, 'from': round(c, 2), 'v': 0.08}
CUR = {}
MAPA = lambda lon, lat, nom, dur=3.0: {'k': 'mapa', 'lon': lon, 'lat': lat, 'nombre': nom, 'dur': dur}
COMP = lambda a, b, dur=4.0: {'k': 'comp', 'a': a, 'b': b, 'dur': dur}

# ---------- 1 · gancho en frío (el nº1) + título ----------
voz('1', 549.85, 563.6, gap_antes={'no'},
    pool=[V(37965341), E('01', 'a', '50% 45%', (1.0, 1.15)), E('01', 'b', '40% 60%', (1.35, 1.2))],
    anclas=[('era', V(27680151, z=(1.0, 1.15)) | {'dur': 4.5})],
    notas=[('dejan', '(Y LO DEJAN TODO PERDIDO)')], pops=[('zumbido', 'Y EL ZUMBIDO…', 'SIGUE')], textos=[('eco', 'EL ECO DEL BIG BANG', 3.5)],
    mus={'n': 'dark_doc', 'from': 40, 'v': 0.07})
sfx(ED.t - 0.4, 'px_riser', 0.3)
carta('titulo', 2.4, l1='16 INVENTOS', l2='POR ERROR', loop='¿CÓMO LLEGARON AHÍ? LO VERÁS EN EL Nº1')
sfx(out['cartas'][-1]['t'], 'px_braam', 0.5); sfx(out['cartas'][-1]['t'] + 1.6, 'px_whoosh1', 0.4)
# ---------- 2 · gancho ----------
voz('gancho', 0.0, 21.75,
    pool=[V(4458665), V(855397), V(34496323, fr=1.0), F('v35/01_1.jpg', 'LA ANTENA DE HOLMDEL', 'NASA · DOMINIO PÚBLICO'), E('01', 'a', '50% 50%', (1.0, 1.12)), E('01', 'b', '40% 40%', (1.0, 1.2))],
    notas=[('caca', '(SÍ, CACA DE PALOMA)')], pops=[('chocolatina', 'UNA CHOCOLATINA', 'DERRETIDA'), ('manos', 'SIN LAVARSE', 'LAS MANOS'), ('error', 'CAMBIARON EL MUNDO', 'POR ERROR')],
    mus={'n': 'suspense_doc', 'from': 0, 'v': 0.07})
CUR['suspense_doc'] = 30

# ---------- 3 · los 16 inventos ----------
# (id, tema, palabra de la revelación (silencio antes), música, pool, anclas, notas, textos, cifras, minigancho, pops, etiquetas)
DAT = [
 ('16', 'EL MUELLE QUE BAJABA ESCALERAS', 'slinky', 'detective_doc',
  [V(37166074), E('16', 'b', '50% 50%', (1.0, 1.15)), E('16', 'a', '70% 40%', (1.3, 1.15)), V(34735827)],
  [('filadelfia', MAPA(-75.16, 39.95, 'FILADELFIA')), ('oleaje', V(35230426)), ('cae', E('16', 'b', '65% 55%', (1.5, 1.3))), ('escal', E('16', 'a', '35% 60%', (1.15, 1.45))),
   ('slinky', F('v35/16_1.jpg', 'SLINKY', 'FITRAH 9131 · CC BY 4.0')), ('vendieron', {'k': 'escala', 'n': 400, 'txt': '400 VENDIDOS', 'sub': 'EN 90 MINUTOS'})],
  [('baja', 'BAJA LAS ESCALERAS MEJOR QUE YO')], [('slinky', 'SLINKY', 2.6)], [('1943', '1943', 'FILADELFIA')],
  'Y EL SIGUIENTE EMPEZÓ CON UN DESAYUNO OLVIDADO…',
  [('muelle', 'UN MUELLE PARA', 'BARCOS'), ('escal', 'BAJA', 'ESCALÓN A ESCALÓN')], [('richard', 'RICHARD JAMES · INGENIERO NAVAL'), ('betty', 'BETTY JAMES')]),
 ('15', 'LOS COPOS QUE SALIERON DE UN DESCUIDO', 'corn', 'science_doc',
  [F('v35/15_1.jpg', 'EL BALNEARIO DE BATTLE CREEK', 'GAGE PRINTING CO. · DOMINIO PÚBLICO'), F('v35/15_0.jpg', 'EL EDIFICIO, HOY', 'BATTLE CREEK CVB · CC BY 2.0'), E('15', 'a', '50% 50%', (1.0, 1.15)), V(28552795)],
  [('battle', MAPA(-85.18, 42.32, 'BATTLE CREEK · MICHIGAN')), ('trigo', V(5538178)), ('rodillos', E('15', 'a', '30% 60%', (1.0, 1.3))), ('copos', E('15', 'b', '60% 40%', (1.05, 1.25))), ('corn', V(9011537))],
  [('tirarlo', 'REGLA DE LOS 5 SEGUNDOS, VERSIÓN SIGLO XIX')], [('corn', 'CORN FLAKES', 2.6)], [],
  'PERO LO MÁS RARO ESTÁ POR LLEGAR (Y EL Nº1 TAMBIÉN)',
  [('trigo', 'TRIGO COCIDO', 'OLVIDADO'), ('copos', 'EN VEZ DE MASA…', 'COPOS')], [('hermanos', 'HERMANOS KELLOGG')]),
 ('14', 'EL LIMPIADOR QUE ACABÓ EN JUGUETE', 'play-doh', 'cinematic_doc',
  [E('14', 'a', '50% 50%', (1.0, 1.15)), V(3769207, fr=4.5), E('14', 'a', '30% 60%', (1.4, 1.2))],
  [('cincinnati', MAPA(-84.51, 39.10, 'CINCINNATI · OHIO')), ('carbón', V(3769207)), ('hunden', E('14', 'a', '70% 40%', (1.0, 1.3))), ('alumnos', V(8014402)), ('colores', E('14', 'b', '35% 60%', (1.0, 1.3))),
   ('1956', F('v35/14_1.jpg', 'UN BOTE DE PLAY-DOH', 'OLIVIARIGBY · CC BY 4.0')), ('otro', COMP({'src': 'v35/esc/14_a_h.jpg', 'tit': 'ANTES', 'val': 'LIMPIAPAPEL'}, {'src': 'v35/14_0.jpg', 'tit': 'DESPUÉS', 'val': 'PLAY-DOH'}))],
  [('modelar', 'NIÑOS 1 · QUÍMICOS 0')], [], [('1956', '1956', 'SALE A LA VENTA')],
  'Y EL SIGUIENTE EMPIEZA CON UN CRISTAL ROTO…',
  [('holl', 'LIMPIABA', 'HOLLÍN'), ('hunden', 'LAS VENTAS', 'SE HUNDEN')], [('kutol', 'KUTOL · FÁBRICA DE LIMPIADORES'), ('kay', 'KAY ZUFALL · MAESTRA')]),
 ('13', 'EL CRISTAL QUE NO SE DESHACE', 'vidrio', 'suspense_doc',
  [V(34320654), E('13', 'a', '50% 50%', (1.0, 1.15)), E('13', 'b', '50% 50%', (1.0, 1.12))],
  [('parís', MAPA(2.35, 48.86, 'PARÍS')), ('matraz', E('13', 'a', '50% 60%', (1.0, 1.25))), ('rompe', V(12442139)), ('pegados', E('13', 'a', '50% 55%', (1.35, 1.5))),
   ('nitrato', E('13', 'b', '40% 50%', (1.2, 1.35))), ('vidrio$', F('v35/13_0.jpg', 'VIDRIO LAMINADO ROTO', 'WOLFMANN · CC BY-SA 4.0')), ('parabrisas', V(30911642, fr=4.5))],
  [('querer', '(TODOS HEMOS ROTO ALGO ASÍ)')], [('vidrio$', 'VIDRIO LAMINADO', 2.8)], [('1903', '1903', 'PARÍS')],
  'EL SIGUIENTE: UNAS MANOS SIN LAVAR… Y MUY DULCES',
  [('pegados', 'SE QUEDAN', 'PEGADOS')], [('édouard', 'ÉDOUARD BÉNÉDICTUS · QUÍMICO')]),
 ('12', 'LAS MANOS SIN LAVAR MÁS DULCES', 'sacarina', 'science_doc',
  [E('12', 'b', '50% 50%', (1.0, 1.12)), V(10415566), E('12', 'a', '50% 50%', (1.0, 1.15))],
  [('universidad', MAPA(-76.62, 39.29, 'BALTIMORE')), ('cenar', E('12', 'a', '50% 60%', (1.0, 1.25))), ('pan', V(5962127)), ('laboratorio', E('12', 'b', '60% 50%', (1.2, 1.35))),
   ('productos', V(10415566, fr=4.0)), ('300', COMP({'src': 'v35/real/5987685.jpg', 'tit': 'AZÚCAR', 'val': '×1'}, {'src': 'v35/12_1.jpg', 'tit': 'SACARINA', 'val': '×300'})), ('sacarina', F('v35/12_1.jpg', 'SACARINA DE LOS AÑOS 50', 'R. H. NILSSON · CC BY 4.0'))],
  [('lavarse', '(LÁVATE LAS MANOS. O NO.)')], [('sacarina', 'SACARINA', 2.6)], [('1878', '1878', 'UNIVERSIDAD JOHNS HOPKINS')],
  'EL SIGUIENTE: UNA BOMBONA QUE SE QUEDÓ VACÍA… O NO',
  [('dulce', 'TODO LE SABE', 'DULCE')], [('constantin', 'CONSTANTIN FAHLBERG · QUÍMICO')]),
 ('11', 'EL GAS QUE SE VOLVIÓ SARTÉN', 'teflón', 'detective_doc',
  [E('11', 'a', '50% 50%', (1.0, 1.12)), E('11', 'b', '50% 50%', (1.0, 1.12))],
  [('delaware', MAPA(-75.55, 39.74, 'DELAWARE')), ('bombona', E('11', 'a', '45% 50%', (1.1, 1.3))), ('pesa', E('11', 'a', '60% 40%', (1.4, 1.2))), ('corta', E('11', 'b', '50% 50%', (1.0, 1.2))),
   ('polvo', E('11', 'b', '40% 70%', (1.4, 1.6))), ('teflón', V(5542077))],
  [('nada', '(¿HOLA? ¿HAY ALGUIEN?)')], [('teflón', 'TEFLÓN', 2.6)], [('1938', '1938', '6 DE ABRIL')],
  'EL SIGUIENTE BUSCABA UNA MEDICINA… Y ENCONTRÓ UN COLOR',
  [('pesa', 'PESA', 'LO MISMO')], [('roy', 'ROY PLUNKETT · QUÍMICO DE DUPONT')]),
 ('10', 'EL COLOR QUE BUSCABA UNA MEDICINA', 'perkin$', 'cinematic_doc',
  [V(6099374), E('10', 'a', '50% 50%', (1.0, 1.12)), E('10', 'b', '50% 50%', (1.0, 1.12))],
  [('londres', MAPA(-0.13, 51.5, 'LONDRES')), ('william', V(6099374, fr=4.5)), ('malaria', V(15598425)), ('lodo', E('10', 'a', '40% 50%', (1.2, 1.4))),
   ('alcohol', V(4508060)), ('caracoles', E('10', 'b', '50% 50%', (1.0, 1.2))), ('fortuna', V(7677185)), ('patentó', F('v35/10_1.jpg', 'PERKIN, AÑOS DESPUÉS', 'ELLIOT & FRY · DOMINIO PÚBLICO'))],
  [('vacaciones', '(EN VACACIONES. COMO TODOS.)')], [('tinte', 'EL PRIMER TINTE ARTIFICIAL', 3.0)], [('18', '18', 'AÑOS TENÍA PERKIN')],
  'EL SIGUIENTE ERA TAN PEGAJOSO QUE LO TIRARON',
  [('morado', 'UN MORADO', 'INTENSO')], []),
 ('9', 'EL PEGAMENTO QUE NADIE QUERÍA', 'super', 'dark_doc',
  [E('09', 'a', '50% 50%', (1.0, 1.12)), E('09', 'b', '50% 50%', (1.0, 1.12)), V(40885596)],
  [('fusiles', E('09', 'a', '40% 50%', (1.1, 1.3))), ('inútil', E('09', 'a', '70% 60%', (1.4, 1.2))), ('cabinas', V(40885596)), ('segundos', V(5004211)),
   ('super', F('v35/09_1.jpg', 'CIANOACRILATO', 'A. V. SCHEKINOV · CC BY-SA 4.0')), ('vietnam', E('09', 'b', '50% 50%', (1.0, 1.25)))],
  [('inútil', '(SPOILER: NO ERA INÚTIL)')], [('super', 'SUPER GLUE', 2.6)], [('1942', '1942', 'EN PLENA GUERRA')],
  'MIRA TUS ZAPATILLAS…',
  [('nueve', '9 AÑOS', 'DESPUÉS')], [('harry', 'HARRY COOVER · KODAK')]),
 ('8', 'LOS CARDOS QUE INVENTARON EL VELCRO', 'velcro', 'science_doc',
  [V(9974240), E('08', 'a', '50% 50%', (1.0, 1.12)), E('08', 'b', '50% 50%', (1.0, 1.12))],
  [('suiza', MAPA(6.63, 46.52, 'SUIZA')), ('alpes', V(9974240)), ('perro', V(29486954)), ('cardos', V(3483972)), ('microscopio', E('08', 'a', '50% 50%', (1.2, 1.45))),
   ('ganchos', COMP({'src': 'v35/esc/08_a_h.jpg', 'tit': 'EL CARDO', 'val': 'GANCHOS'}, {'src': 'v35/esc/08_b_h.jpg', 'tit': 'EL VELCRO', 'val': 'GANCHO + BUCLE'})),
   ('velcro', V(34267952)), ('nasa', V(7615678))],
  [('feo', '(LA MODA: «QUÉ FEO». LA NASA: «ME LO QUEDO»)')], [('velcro', 'VELCRO', 2.6)], [('10', '10', 'AÑOS PARA COPIARLO')],
  'EL SIGUIENTE ACABÓ EN LA CÁRCEL… Y EN TU COCHE',
  [('terciopelo', 'TERCIOPELO', '+ GANCHO')], [('george', 'GEORGE DE MESTRAL · INGENIERO')]),
 ('7', 'LA ESTUFA QUE HIZO LOS NEUMÁTICOS', 'vulcanización', 'dark_doc',
  [E('07', 'b', '50% 50%', (1.0, 1.12)), V(5637840, o='50% 15%', z=(1.3, 1.35)), E('07', 'a', '50% 50%', (1.0, 1.12)), V(40576579, fr=4.0)],
  [('charles', F('v35/07_0.jpg', 'CHARLES GOODYEAR', 'M. B. BRADY · DOMINIO PÚBLICO')), ('caucho', E('07', 'a', '50% 60%', (1.0, 1.2))), ('cárcel', E('07', 'a', '30% 40%', (1.4, 1.2))),
   ('estufa', V(40576579)), ('cuero', E('07', 'a', '50% 50%', (1.2, 1.4))), ('neumáticos', V(5302694)), ('1860', F('v35/07_0.jpg', 'CHARLES GOODYEAR', 'M. B. BRADY · DOMINIO PÚBLICO')), ('marca', E('07', 'b', '50% 50%', (1.0, 1.2))), ('honor', V(5302694, fr=4.0))],
  [('cárcel', '(MAL MOMENTO PARA INVENTAR)')], [('vulcanización', 'VULCANIZACIÓN', 2.8)], [('1839', '1839', 'NACE LA VULCANIZACIÓN'), ('1860', '1860', 'MUERE LLENO DE DEUDAS')],
  'EL SIGUIENTE ES UN PEGAMENTO… QUE NO PEGABA',
  [('nada', 'NADA QUE VER', 'CON SU FAMILIA')], []),
 ('6', 'EL PEGAMENTO QUE NO PEGABA', 'pósits', 'detective_doc',
  [E('06', 'a', '50% 50%', (1.0, 1.12)), E('06', 'b', '50% 50%', (1.0, 1.12)), E('06', 'b', '30% 60%', (1.35, 1.2))],
  [('3m', MAPA(-93.09, 44.95, 'SAINT PAUL · MINNESOTA')), ('despegar', E('06', 'a', '34% 38%', (1.4, 1.7))), ('marcapáginas', V(9490310)),
   ('papel', E('06', 'b', '50% 50%', (1.0, 1.2))), ('pósits', F('v35/06_0.jpg', 'UN PÓSIT', 'BLADNER32 · CC BY-SA 4.0')), ('idaho', V(853759))],
  [('nadie', '(NI SU INVENTOR LO SABÍA)')], [('pósits', 'PÓSITS', 2.6)], [('1980', '1980', 'SALEN A LA VENTA')],
  'EL SIGUIENTE EMPEZÓ CON UNA CHOCOLATINA DERRETIDA',
  [('apenas', 'UN PEGAMENTO QUE', 'APENAS PEGA')], [('spencer', 'SPENCER SILVER · QUÍMICO DE 3M')]),
 ('5', 'LA CHOCOLATINA DERRETIDA', 'microondas', 'science_doc',
  [E('05', 'a', '65% 40%', (1.15, 1.05)), E('05', 'a', '30% 60%', (1.35, 1.2))],
  [('magnetrón', E('05', 'a', '50% 50%', (1.2, 1.4))), ('chocolatina', V(9808555)), ('maíz', V(854959)), ('patente', F('v35/05_0.jpg', 'UN RADARANGE DE LOS AÑOS 50', 'ACROTERION · CC BY-SA 4.0')),
   ('microondas', E('05', 'b', '50% 50%', (1.0, 1.2))), ('restaurantes', F('v35/05_1.jpg', 'EN LA COCINA DE UN BARCO', 'ACROTERION · CC BY-SA 4.0'))],
  [('palomitas', '(LAS PRIMERAS PALOMITAS DE MICROONDAS)')], [('microondas', 'EL MICROONDAS', 2.6)], [('1945', '1945', 'RAYTHEON · EE. UU.')],
  'PERO ANTES DEL Nº3, EL 4: UNA LUZ INVISIBLE',
  [('derretido', 'LA CHOCOLATINA', 'DERRETIDA')], [('percy', 'PERCY SPENCER · INGENIERO DE RAYTHEON')]),
 ('4', 'LA LUZ QUE ATRAVESABA LA PIEL', 'rayos$', 'suspense_doc',
  [E('04', 'a', '30% 50%', (1.3, 1.15)), E('04', 'a', '50% 50%', (1.0, 1.12))],
  [('alemania', MAPA(9.93, 49.79, 'WURZBURGO · ALEMANIA')), ('wilhelm', F('v35/04_1.jpg', 'WILHELM RÖNTGEN', 'E. HANFSTAENGL · DOMINIO PÚBLICO')), ('tubo', E('04', 'a', '30% 50%', (1.2, 1.4))), ('pantalla', E('04', 'a', '80% 50%', (1.3, 1.5))),
   ('invisible', E('04', 'a', '50% 50%', (1.0, 1.15))), ('mano', F('v35/04_0.jpg', 'LA MANO DE ANNA BERTHA, 1895', 'W. RÖNTGEN · DOMINIO PÚBLICO')), ('muerte', F('v35/04_0.jpg', 'LA MANO DE ANNA BERTHA, 1895', 'W. RÖNTGEN · DOMINIO PÚBLICO')),
   ('médicos', V(4316873, o='35% 50%', z=(1.15, 1.25))), ('nobel', F('v35/04_1.jpg', 'WILHELM RÖNTGEN', 'E. HANFSTAENGL · DOMINIO PÚBLICO'))],
  [('muerte', '(ROMÁNTICO, WILHELM)')], [('rayos$', 'RAYOS X', 2.6)], [('1895', '1895', '8 DE NOVIEMBRE'), ('1901', '1901', 'PRIMER NOBEL DE FÍSICA')],
  'Y AHORA, EL ERROR QUE MANTIENE VIVOS A MILLONES',
  [('negó', 'NO QUISO', 'PATENTARLOS')], []),
 ('3', 'LA PIEZA EQUIVOCADA QUE SALVA VIDAS', 'marcapasos', 'cinematic_doc',
  [E('03', 'a', '50% 50%', (1.0, 1.12)), V(3866849), E('03', 'b', '50% 50%', (1.0, 1.12))],
  [('latidos', V(6130551)), ('caja', E('03', 'a', '50% 50%', (1.0, 1.2))), ('equivocada', E('03', 'a', '42% 42%', (1.4, 1.8))),
   ('pulsos', V(855944)), ('marcapasos', E('03', 'b', '50% 50%', (1.0, 1.25))), ('millones', V(6130551, fr=4.0))],
  [('equivocada', '(EL CLÁSICO «ESTA PIEZA SOBRA»)')], [('marcapasos', 'EL MARCAPASOS', 2.8)], [('1956', '1956', 'LA RESISTENCIA EQUIVOCADA'), ('100', '×100', 'MÁS GRANDE DE LO QUE TOCABA')],
  'Y EL Nº2 EMPEZÓ CON UNAS VACACIONES',
  [('pulsos', 'UNO POR SEGUNDO', 'COMO UN CORAZÓN')], [('wilson', 'WILSON GREATBATCH · INGENIERO')]),
 ('2', 'EL MOHO DE LAS VACACIONES', 'penicilina', 'suspense_doc',
  [E('02', 'a', '50% 50%', (1.0, 1.12)), V(36043708), E('02', 'b', '50% 50%', (1.0, 1.12))],
  [('londres', MAPA(-0.17, 51.52, 'LONDRES')), ('alexander', F('v35/02_0.jpg', 'ALEXANDER FLEMING EN SU LABORATORIO', 'FOTÓGRAFO OFICIAL · DOMINIO PÚBLICO')), ('desastre', E('02', 'b', '50% 50%', (1.0, 1.2))),
   ('placas', V(10189160)), ('moho', V(36043708)), ('muerto', E('02', 'a', '50% 50%', (1.2, 1.4))), ('penicilina', E('02', 'a', '30% 50%', (1.0, 1.25)))],
  [('desastre', '(COMO MI CUARTO)')], [('penicilina', 'PENICILINA', 2.6)], [('1928', '1928', 'SEPTIEMBRE')],
  'Y EL Nº1… YA SABES QUE EMPIEZA CON UNAS PALOMAS',
  [('primer', 'EL PRIMER', 'ANTIBIÓTICO')], []),
 ('1', 'LAS PALOMAS Y EL BIG BANG', 'no', 'dark_doc',
  [E('01', 'b', '50% 50%', (1.0, 1.12)), V(37965341, fr=4.0), V(34496323, fr=5.0)],
  [('nueva', MAPA(-74.18, 40.39, 'HOLMDEL · NUEVA JERSEY')), ('antena', F('v35/01_1.jpg', 'LA ANTENA DE HOLMDEL', 'NASA · DOMINIO PÚBLICO')), ('zumbido', E('01', 'a', '50% 45%', (1.0, 1.2))),
   ('cielo', E('01', 'b', '40% 60%', (1.2, 1.35))), ('palomas', V(34496323, fr=1.0)), ('anidan', V(37965341)), ('limpian', V(37965341, fr=1.0)),
   ('eco', V(27680151, z=(1.0, 1.15))), ('nobel', E('01', 'b', '50% 50%', (1.0, 1.15)))],
  [('venga', '(Y NO HABÍA MANERA DE QUITARLO)')], [('eco', 'EL ECO DEL BIG BANG', 3.5)], [('1964', '1964', 'NUEVA JERSEY')],
  None,
  [('sigue', 'Y EL ZUMBIDO…', 'SIGUE')], [('arno', 'ARNO PENZIAS Y ROBERT WILSON')]),
]
for pid, tema, gap, mn, pool, anclas, notas, textos, cifras, mini, pops, etiq in DAT:
    p = PART[pid]; g0, g1 = p['words'][0]['a'] - 0.1, p['words'][-1]['b'] + 0.3
    sfx(ED.t - 0.1, 'px_whoosh1', 0.45); sfx(ED.t + 0.2, 'px_impact1', 0.35)
    voz(pid, g0, g1, gap_antes={gap.rstrip('$')}, pool=pool, anclas=anclas, notas=notas, textos=textos, cifras=cifras,
        mus=mus(mn, g1 - g0 + 2), pops=pops, etiquetas=etiq, badge=int(pid))
    out['badges'][-1]['tema'] = tema
    out['shots'][-1]['d'] = round(out['shots'][-1]['d'] + 1.0, 3); ED.t += 1.0   # 1 s de respiro tras la revelación, con su imagen
    if mini: carta('mini', 1.8, txt=mini); sfx(out['cartas'][-1]['t'], 'px_glitch', 0.35)
# ---------- 4 · cierre y pantalla final ----------
p = PART['cierre']
voz('cierre', p['words'][0]['a'] - 0.1, p['words'][-1]['b'] + 0.4,
    pool=[V(9808555), E('16', 'a', '50% 50%', (1.0, 1.12)), V(855397), E('01', 'a', '50% 50%', (1.0, 1.12)), V(27680151), E('05', 'b', '50% 50%', (1.0, 1.12))],
    pops=[('piénsalo', 'PIÉNSALO', 'DOS VECES')], textos=[('cuál', '¿CUÁL TE HA SORPRENDIDO MÁS?', 3.4)], mus=mus('cinematic_doc', 22))
carta('final', 14.0, l1='¿CUÁL TE HA SORPRENDIDO MÁS?', l2='TE LEO EN LOS COMENTARIOS')
fin_edicion('anim/src/largo35.json')
