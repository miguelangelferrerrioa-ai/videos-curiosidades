# Fuente única del guion del vídeo 53. Genera guion.md, plan.json y los textos de voz. Uso: python guion_fuente.py
# Cada tramo: (golpe, locución, segundos extra sin voz, planos [(tipo, qué se ve)], gráfico Remotion, transición/audio, ojo)
# Tipos: S = Blender still 2K + movimiento 2D · M = Blender con cámara 3D real · R = foto/clip real 1–3 s · G = gráfico Remotion
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
FPS = 24
B = []
def bloque(nombre, ini, fin, voz, tramos): B.append(dict(nombre=nombre, ini=ini, fin=fin, voz=voz, tramos=tramos))

bloque('Apertura fría', 0, 50, 1, [
 ('Choque', 'En mitad del mar Caspio hay una ciudad. Ha tenido calles, hoteles, bloques de hasta nueve plantas y su propia fábrica de pan. Lo que nunca ha tenido es suelo.', 0,
  [('M', 'Vuelo rasante sobre el mar de noche: aparecen pasarelas y bloques iluminados sobre pilotes'), ('S', 'Calle de acero con farolas; por la barandilla solo se ve agua')],
  'Frame 0: «UNA CIUDAD SIN SUELO»', 'Voz antes de 0,3 s; oleaje grave', '—'),
 ('Cifra', 'La costa queda a unos cuarenta kilómetros. Debajo de esas calles solo hay agua. Y barcos. Barcos hundidos a propósito.', 0.6,
  [('G', 'Mapa del Caspio con regla costa–ciudad'), ('M', 'La cámara cruza la superficie y encuentra un casco hundido')],
  '«≈ 40 KM» contando', 'Match cut: punto del mapa → farola bajo el agua', '—'),
 ('Pregunta', '¿Quién hunde un barco para poner una calle encima?', 0.8,
  [('S', 'Ojo de buey del casco, a oscuras')], '—', 'Golpe grave; la música sigue', 'ÁMBAR 3 s: se enciende dentro del ojo de buey'),
 ('Promesa', 'Y no es el único sitio que parece un error. Hay un puente enorme que se quedó sin río. Unas oficinas en las que no trabaja ni un solo oficinista. Una montaña que no es una montaña. Todos son reales. Y todos tienen sentido… en cuanto encuentras la pieza que falta.', 0.5,
  [('S', 'Puente sobre tierra seca'), ('S', 'Edificio sin ventanas'), ('S', 'Colina con cúpulas blancas'), ('G', 'Título del vídeo: puzle con un hueco')],
  'Tres palabras clave, una por plano', 'Whip pan entre los tres sitios', '—'),
])
bloque('Acto 1 · Caso 1: la montaña que no estaba (Teufelsberg, Berlín)', 50, 120, 1, [
 ('Choque', 'Empezamos en un bosque de Berlín. Entre los árboles asoman unas cúpulas blancas, medio desgarradas. Es una estación de espionaje: desde aquí, durante la Guerra Fría, estadounidenses y británicos escuchaban lo que se decía al otro lado del Muro.', 0,
  [('M', 'Subida entre pinos hasta descubrir las cúpulas'), ('S', 'Sala de escucha con radios encendidas'), ('R', 'Clip o foto real de la estación')], 'Rótulo «TEUFELSBERG · Berlín»', 'J-cut 12 f: interferencia de radio', '—'),
 ('Cifra', 'Para escuchar lejos hace falta altura. Y tenían una colina perfecta: unos ochenta metros por encima de una ciudad casi plana. Qué suerte, ¿no? Pues no. Esa colina no existía.', 0.6,
  [('G', 'Perfil de Berlín plano y la colina creciendo'), ('S', 'Colina a contraluz')], '«80 M» + escala con un edificio de 25 plantas', 'Corte seco en «no existía»', '—'),
 ('Giro', 'Esa colina es Berlín. El de antes de la guerra. Veintiséis millones de metros cúbicos de casas bombardeadas: ladrillos, azulejos, cocinas enteras. Unos seiscientos camiones al día, hasta formar una montaña.', 0.4,
  [('R', 'Archivo: ruinas de Berlín y escombros, 1945–50'), ('S', 'Fila de camiones subiendo la colina'), ('M', 'Corte de la colina: la cámara entra y todo es ladrillo')], '«26.000.000 m³» · «600 camiones al día»', 'Match cut: hierba → ladrillo', '—'),
 ('Giro 2', '¿Y por qué justo ahí? Porque debajo había algo que nadie conseguía quitar: una escuela militar nazi a medio construir. Intentaron volarla. Aguantó. Así que hicieron lo más fácil: enterrarla bajo la ciudad que aquella guerra había destruido. Encima, los espías. Y cuentan que un día notaron algo raro: en ciertas fechas, la señal llegaba mejor. Era por la noria de una feria cercana.', 0.5,
  [('S', 'Mole de hormigón en el fondo de la colina'), ('S', 'Explosión que no la tumba'), ('S', 'Los escombros la tapan'), ('S', 'Noria iluminada tras las cúpulas')], '«INTENTARON VOLARLA»', 'Silencio de voz 0,45 s antes de «Aguantó»', 'ÁMBAR 2,5 s: grabado en el hormigón, lo tapa el escombro'),
 ('Gancho', 'En Berlín sobraba una montaña. En Honduras pasó lo contrario: un día, lo que faltaba era el río.', 0.2,
  [('S', 'Última capa de escombro'), ('S', 'Cauce seco')], '—', 'Whip pan', '—'),
])
bloque('Acto 1 · Caso 2: el puente que perdió su río (Choluteca, Honduras)', 120, 190, 2, [
 ('Choque', 'Este puente es moderno, es sólido y está casi intacto. Y no lleva a ninguna parte. No hay carretera al llegar. No hay carretera al salir. Y debajo, en vez de agua, tierra.', 0,
  [('M', 'Órbita alrededor del puente aislado'), ('S', 'El asfalto termina en el aire')], 'Rótulo «CHOLUTECA · Honduras, 1998»', 'J-cut 12 f: viento', '—'),
 ('Cifra', 'Son cuatrocientos ochenta y cuatro metros de puente. Podrías pensar que alguien leyó el plano al revés. Pero no: cuando lo terminaron, en mil novecientos noventa y ocho, el río pasaba justo por debajo.', 0.4,
  [('G', 'Escala: 484 m frente a cuatro campos y medio de fútbol'), ('S', 'El mismo puente, con río')], '«484 M»', 'Match cut: línea de la escala → tablero', '—'),
 ('Giro', 'Pocos meses después llegó el huracán Mitch. En cuatro días cayó la lluvia de medio año. Murieron miles de personas, y muchos puentes del país quedaron destrozados. Este apenas se movió.', 0.5,
  [('R', 'Imagen de satélite del huracán'), ('R', 'Foto de daños de 1998'), ('M', 'Crecida nocturna golpeando los pilares')], '«4 DÍAS = 6 MESES DE LLUVIA»', 'La lluvia sube y se corta en «Este apenas se movió»', '—'),
 ('Giro 2', 'Lo que no aguantó fue todo lo demás. El agua se llevó las carreteras de los dos extremos. Y el río, de más de cien metros de ancho, se abrió un cauce nuevo… al lado. El puente hizo su trabajo. Fue el río el que se marchó.', 0.6,
  [('S', 'Asfalto arrancado por el agua'), ('G', 'Mapa cenital: el cauce se desplaza'), ('S', 'Puente y río, uno al lado del otro')], 'Flecha del cauce antiguo al nuevo', 'Pausa antes de «al lado»', 'CIAN 2,5 s: remolino del río en el mapa'),
 ('Gancho', 'No volvió a estar unido a la carretera hasta dos mil tres. Puedes calcularlo todo bien y que se te mueva el mundo. ¿Y si construyes donde no hay mundo? Volvemos al Caspio. A los barcos.', 0.2,
  [('R', 'Imagen real del puente'), ('G', 'Línea de tiempo: la carretera vuelve a unirse'), ('S', 'Mar negro con una sola luz')], '«1998 → 2003»', 'Whip pan', '—'),
])
bloque('Acto 2 · Caso 3: la ciudad sobre barcos hundidos (Neft Daşları, Azerbaiyán)', 190, 265, 2, [
 ('Choque', 'Mil novecientos cuarenta y nueve. La Unión Soviética busca petróleo en alta mar, y solo tiene unas rocas que apenas asoman del agua. El siete de noviembre, a unos mil metros de profundidad, lo encuentra.', 0,
  [('S', 'Rocas, oleaje y una torre de madera'), ('M', 'Descenso por el pozo hasta el petróleo')], 'Rótulo «NEFT DAŞLARI · 1949» + «1.000 M»', 'J-cut 12 f: sirena de barco', '—'),
 ('Problema', 'Hay un problema: los obreros no tienen dónde dormir. Ni siquiera dónde pisar. Así que traen siete barcos viejos… y los hunden allí mismo. Al principio, la gente vivía en los camarotes.', 0.5,
  [('S', 'Siete cascos en fila'), ('M', 'Un barco se asienta en el fondo y la cubierta queda fuera'), ('S', 'Camarote con luz cálida')], '«7 BARCOS»', 'Golpe metálico al tocar fondo', '—'),
 ('Giro', 'Y uno de ellos no era un barco cualquiera. Era el Zoroaster, el primer vapor construido para llevar petróleo a granel, un encargo de Ludwig Nobel. Sí, el hermano de Alfred, el de los premios. El primer petrolero acabó siendo el suelo de una ciudad petrolera.', 0.6,
  [('R', 'Grabado o foto antigua del Zoroaster'), ('S', 'La bodega con sus tanques de hierro'), ('S', 'El casco del Zoroaster bajo una calle')], '«ZOROASTER · 1877»', 'Pausa antes de la última frase', 'ÁMBAR 3 s: en el ojo de buey de la apertura (cierra el bucle)'),
 ('Escala', 'Encima crecieron islas. Y entre las islas, más de doscientos kilómetros de pasarelas de acero. Llegaron a trabajar allí cinco mil personas. Hoy sigue sacando petróleo, pero el mar se está cobrando la deuda: parte de aquellas calles ya se ha hundido.', 0.4,
  [('G', 'La red de calles se dibuja sobre el mapa'), ('M', 'Zoom-out gigante desde una farola hasta la ciudad entera'), ('S', 'Pasarela rota que acaba en el agua')], '«+200 KM» · «5.000 personas»', 'La música abre en el zoom-out', '—'),
 ('Gancho', 'Miles de personas viviendo encima de la nada. Ahora, al revés: una ciudad entera que casi no piensa en lo que tiene debajo.', 0.2,
  [('S', 'La cámara se hunde bajo la ciudad del mar'), ('S', 'Asfalto mojado de otra ciudad')], '—', 'Match cut: tapa de mar → tapa de alcantarilla', '—'),
])
bloque('Acto 2 · Caso 4: las carreteras de debajo (mina de sal de Detroit)', 265, 340, 3, [
 ('Choque', 'Esto es Detroit. Una calle, un semáforo, un camión que pasa. Ahora baja conmigo. Más. Más. Trescientos cuarenta metros más abajo. Aquí también hay calles. Y también pasan camiones.', 0.5,
  [('R', 'Clip de una calle de noche'), ('M', 'Descenso continuo: asfalto, tierra, roca'), ('S', 'Galería de sal con los faros de un camión')], 'Contador «0 → 340 M»', 'J-cut 12 f: eco de motor', '—'),
 ('Cifra', 'Son unos ciento sesenta kilómetros de carreteras a oscuras, bajo una superficie de más de ochocientos campos de fútbol. Y las paredes brillan, porque son de sal. Hace unos cuatrocientos millones de años, esto era un mar.', 0.4,
  [('G', 'Plano de galerías bajo la ciudad'), ('S', 'Pared de sal a contraluz'), ('S', 'El mar antiguo evaporándose')], '«160 KM» · «400 millones de años»', 'Match cut: brillo de sal → ola', '—'),
 ('Giro', 'Pero lo raro de verdad no es el agujero. Es el camión. Porque el pozo de bajada es más estrecho que él. Entonces, ¿cómo ha llegado hasta aquí? Por piezas. Lo cortan arriba, lo bajan trozo a trozo y lo vuelven a montar abajo.', 0.5,
  [('S', 'Camión enorme en la galería'), ('G', 'Camión frente al hueco del pozo, a escala'), ('M', 'Piezas que bajan por el pozo y se ensamblan')], '«¿CÓMO HA LLEGADO?»', 'Pausa antes de «Por piezas»', 'CIAN 2,5 s: reflejado en el faro del camión'),
 ('Giro 2', 'Y no vuelven a subir. Cuando uno se muere, sirve de recambio para los demás. ¿Y sabes para qué quieren tanta sal? Para echarla en invierno en las carreteras de arriba. Así que hay una carretera secreta trabajando para que la otra no se hiele.', 0.4,
  [('S', 'Cementerio de camiones entre sal'), ('R', 'Camión esparciendo sal en la nieve'), ('G', 'Corte: carretera de arriba y de abajo')], '«NUNCA VUELVEN A SUBIR»', 'Match cut: sal cayendo → nieve', '—'),
 ('Gancho', 'Hasta aquí, problemas de ingeniería. El siguiente es más incómodo: un faro construido en el país equivocado.', 0.2,
  [('S', 'Un copo se convierte en la luz de un faro')], '—', 'Whip pan', '—'),
])
bloque('Acto 3 · Caso 5: la frontera en forma de S (isla de Märket)', 340, 415, 3, [
 ('Choque', 'Entre Suecia y Finlandia hay una roca de trescientos cincuenta metros de largo. No tiene ni un árbol. Y aun así la cruza una frontera internacional… con forma de ese.', 0.4,
  [('M', 'Órbita alrededor de la isla con el faro encendido'), ('G', 'La línea en S se dibuja encima')], 'Rótulo «MÄRKET · mar Báltico» + «350 M»', 'J-cut 12 f: viento y gaviotas', '—'),
 ('Contexto', 'La primera raya se trazó en mil ochocientos nueve, recta, por el medio. Total, era una piedra. Pero en mil ochocientos ochenta y cinco, Finlandia, que entonces era del Imperio ruso, levanta un faro en el punto más alto. ¿El problema? El punto más alto estaba en Suecia.', 0.6,
  [('G', 'Línea de tiempo 1809 → 1885'), ('S', 'Obreros levantando el faro'), ('G', 'La raya recta deja el faro en el lado sueco')], '«1809» · «1885»', 'Pausa antes de «El punto más alto»', '—'),
 ('Tensión', 'Tardaron alrededor de un siglo en arreglarlo. Y no era fácil. No podían mover el faro. Ningún país quería perder terreno. Y si tocaban la costa, tocaban los derechos de pesca.', 0.3,
  [('R', 'Clip de mar batiendo en rocas'), ('S', 'La linterna del faro de cerca'), ('G', 'Tres candados: FARO, TERRENO, COSTA')], 'Los tres candados, de uno en uno', 'Un golpe por candado', 'CIAN 2,5 s: en la linterna del faro, gira con el haz'),
 ('Giro', '¿La solución? Doblar la frontera. La raya se tuerce, rodea el faro y se lo da a Finlandia. Luego se tuerce hacia el otro lado y le devuelve a Suecia el mismo terreno. Nadie gana. Nadie pierde. Y como el hielo arrancaría cualquier poste, la marcaron con agujeros en la roca.', 0.4,
  [('G', 'La recta se dobla hasta ser una S; dos áreas iguales'), ('S', 'Isla desde arriba con la S iluminada'), ('S', 'Agujero taladrado en la roca con hielo')], '«+ 0 m² / − 0 m²»', 'La línea suena como una cuerda tensada', '—'),
 ('Gancho', 'Allí retorcieron una frontera para que todo quedara claro. En Los Ángeles hicieron lo contrario: algo gigante, a la vista de todos, y disfrazado.', 0.2,
  [('S', 'El haz del faro barre la niebla'), ('S', 'Faros de coche en una avenida')], '—', 'Match cut: haz → faros de coche', '—'),
])
bloque('Acto 3 · Caso 6: las oficinas sin techo (Packard, Los Ángeles)', 415, 490, 4, [
 ('Choque', 'Bulevar Pico, Los Ángeles. Un edificio de oficinas de lo más aburrido. Podrías pasar por delante mil veces sin mirarlo. Pues míralo. No tiene ventanas. Y visto desde arriba… tampoco tiene techo.', 0.6,
  [('R', 'Clip de tráfico en Los Ángeles'), ('S', 'Fachada lisa a pie de calle'), ('M', 'La cámara sube por la fachada y se asoma dentro')], 'Rótulo «PICO BOULEVARD · Los Ángeles»', 'J-cut 12 f: maquinaria apagada tras la pared', '—'),
 ('Cifra', 'Dentro no hay mesas ni ascensores. Hay más de cincuenta pozos de petróleo y gas, y una torre de perforación que se desplaza sobre raíles de uno a otro. Es una fábrica con traje y corbata.', 0.4,
  [('M', 'Interior: la torre avanza por los raíles'), ('G', 'Planta con los pozos encendiéndose')], '«+50 POZOS»', 'La maquinaria entra a todo volumen y baja con la voz', 'ÁMBAR 2,5 s: en el fondo de una boca de pozo'),
 ('Giro', 'Porque Los Ángeles creció encima del petróleo. Hace un siglo las torres estaban a la vista de cualquiera. Pero en los años sesenta el problema ya no era sacarlo: era que lo vieran los vecinos. ¿Quién quiere una torre de perforación delante de la ventana? Solución: ponerle una fachada.', 0.4,
  [('R', 'Archivo: bosque de torres de petróleo en Los Ángeles'), ('S', 'Ventana de una casa con la torre enfrente'), ('S', 'Cuatro paredes que se cierran sobre la torre')], '«AÑOS 60»', 'Match cut: torre de archivo → torre de Blender', '—'),
 ('Giro 2', 'Y no es el único. En ese mismo bulevar, otra torre se disfrazó para parecer una sinagoga. Y frente a Long Beach hay islas petroleras con palmeras, diseñadas por un paisajista que había trabajado para Disneyland. En dos mil veinticuatro, los vecinos lograron un acuerdo para cerrar la falsa sinagoga. El disfraz tapaba la vista. No el problema.', 0.5,
  [('S', 'Torre alta sin ventanas en un barrio de casas'), ('R', 'Imagen real de las islas de Long Beach'), ('S', 'Palmeras y torre camuflada sobre el agua'), ('G', 'Mapa con los tres disfraces')], '«2024: ACUERDO DE CIERRE»', 'Whip pan entre disfraces', '—'),
 ('Gancho', 'Seis lugares. Seis disparates. Y debajo, exactamente el mismo truco.', 0.3,
  [('G', 'Las seis siluetas se alinean')], 'Seis siluetas, sin números', 'Whip pan', '—'),
])
bloque('Cierre', 490, 600, 4, [
 ('Repaso', 'Vuelve a mirarlos. Una montaña en una ciudad plana. Un puente sin río. Una ciudad sin suelo. Una carretera debajo de otra. Una frontera torcida. Unas oficinas sin techo. De lejos, todos parecen un fallo. Como si alguien se hubiera equivocado y nadie se hubiera atrevido a decirlo.', 0.6,
  [('S', f'Plano nuevo: {x}') for x in ('colina', 'puente', 'ciudad del mar', 'mina', 'faro', 'fachada')], 'Una palabra clave por plano', 'Cortes al ritmo de la voz', '—'),
 ('Tesis', 'Pero detrás de casi todos hay alguien con un problema que no se podía mover. Una escuela que no se dejaba volar. Petróleo a cuarenta kilómetros de la costa. Un camión que no cabía. Un faro ya construido. Y cuando no puedes mover el problema… mueves todo lo demás. Entierras la escuela. Hundes los barcos. Desmontas el camión. Doblas la frontera. Le pones paredes al pozo.', 0.6,
  [('G', 'PROBLEMA: escuela y petróleo'), ('G', 'PROBLEMA: camión y faro'), ('S', 'Escuela enterrada'), ('S', 'Barco hundido'), ('S', 'Camión desmontado'), ('S', 'Frontera doblada y pozo con paredes')], 'Parejas problema → solución, una cada vez', 'Match cut por pareja; un golpe por verbo', 'ÁMBAR 3 s: antes de «mueves todo lo demás»'),
 ('Excepción', 'Todos, menos uno. En Choluteca nadie hizo nada raro. El puente estaba bien pensado, bien construido, y aguantó. Y aun así fue el que se quedó más fuera de sitio. Porque allí nadie movió nada. Se movió el mundo. Y eso, por muy bueno que seas, no viene en los planos.', 0.8,
  [('M', 'Órbita lenta final del puente al amanecer frío'), ('S', 'Pilar intacto con hierba seca'), ('S', 'El río pasa de largo')], '«TODOS, MENOS UNO»', 'La música se queda en una sola nota', '—'),
 ('Remate', 'Así que la próxima vez que veas una puerta que da al vacío, o una escalera que no sube a ningún sitio, no te rías tan rápido. Pregunta qué había antes. Quizá nadie se equivocó. Quizá es la respuesta correcta a una pregunta que ya no está. El lugar sigue en su sitio. Lo que se ha ido… es el motivo.', 1.2,
  [('S', 'Puerta en un tercer piso que da al vacío'), ('S', 'Escalera sola en un descampado'), ('G', '«UNA PREGUNTA QUE YA NO ESTÁ»'), ('M', 'Zoom-out: la escalera queda sola en la niebla')], 'Última frase en blanco, «motivo» en ámbar', 'Todo se apaga menos la última nota', 'ÁMBAR 3 s: última imagen, se cierra con «motivo»'),
 ('Pantalla final', '', 10,
  [('G', 'Fondo #0B1220 con hueco para dos vídeos')], '«¿Qué hay en tu ciudad que no encaje?»', 'La música sigue y se funde', '—'),
])

# ---------- tiempos: cada bloque dura lo pedido; dentro, reparto por palabras + pausas ----------
nw = lambda t: len(t.split())
filas = []; TIPO = dict(S='Blender still 2K', M='Blender 3D real', R='Real', G='Remotion')
for b in B:
    tot = (b['fin'] - b['ini']) * FPS; pausa = sum(round(t[2] * FPS) for t in b['tramos']); w = sum(nw(t[1]) for t in b['tramos'])
    b['pal'] = w; b['wps'] = w / ((tot - pausa) / FPS); f0 = b['ini'] * FPS; ac = 0
    for i, t in enumerate(b['tramos']):
        ac += nw(t[1]); pa = sum(round(x[2] * FPS) for x in b['tramos'][:i + 1])
        f1 = b['ini'] * FPS + round((tot - pausa) * ac / w) + pa
        filas.append(dict(bloque=b['nombre'], golpe=t[0], voz=t[1], f0=f0, f1=f1, frames=f1 - f0, planos=t[3], grafico=t[4], trans=t[5], ojo=t[6])); f0 = f1
    assert f0 == b['fin'] * FPS
assert sum(r['frames'] for r in filas) == 14400
tc = lambda f: f'{int(f / FPS) // 60}:{int(f / FPS) % 60:02d}'
sg = lambda f: f'{f / FPS:.1f}'.replace('.', ',')
if __name__ == '__main__':
    P = sum(b['pal'] for b in B); print('palabras', P)
    for b in B: print(f"{b['nombre'][:45]:46}{b['pal']:4} pal  {b['wps']:.2f} pal/s")
    for r in filas: print(tc(r['f0']), r['golpe'], sg(r['frames']), len(r['planos']), f"{r['frames'] / FPS / len(r['planos']):.1f} s/plano")
    # reparto de fotogramas por plano: lo real, 2,5 s; el resto a partes iguales
    for r in filas:
        nr = sum(p[0] == 'R' for p in r['planos']); no = len(r['planos']) - nr; resto = r['frames'] - 60 * nr; k = 0; r['fp'] = []
        for t_, _ in r['planos']:
            if t_ == 'R': r['fp'].append(60)
            else: k += 1; r['fp'].append(round(resto * k / no) - round(resto * (k - 1) / no))
        assert sum(r['fp']) == r['frames'] and all(f > 34 for f in r['fp'])
    largos = [(r['golpe'], sg(f)) for r in filas for f in r['fp'] if f > 9 * FPS and r['voz']]; print('planos > 9 s:', largos)
    cuenta = {t: (sum(p[0] == t for r in filas for p in r['planos']), sum(f for r in filas for p, f in zip(r['planos'], r['fp']) if p[0] == t)) for t in 'SMRG'}
    print(cuenta)
    o = []; a = o.append
    a('# Vídeo 53 · Lugares y estructuras que no encajan en su sitio\n')
    a(f'Largo 16:9 · 2560×1440 · 24 fps · 14.400 frames (10:00) · {P} palabras de locución (ritmo real de Dan medido en el vídeo 35: ~2,5 palabras/s).\n')
    a('**Idea que une todo:** ninguno es un error; es la respuesta a un problema que no se podía mover. El puente es la excepción: allí se movió el mundo.\n')
    a('**Bucle abierto:** los barcos hundidos de la apertura no se explican hasta el 3:10.\n\n---\n\n## 1. Guion')
    for b in B:
        a(f"\n### {tc(b['ini'] * FPS)}–{tc(b['fin'] * FPS)} · {b['nombre']}")
        for r in filas:
            if r['bloque'] == b['nombre'] and r['voz']: a(f"\n**{r['golpe']}** ({tc(r['f0'])})  \n{r['voz']}")
    a('\n---\n\n## 2. Tabla técnica de montaje (24 fps)\n')
    a('`S` still 2K de Blender + paneo/zoom 2D · `M` Blender con cámara 3D real · `R` foto o clip real (2,5 s) · `G` gráfico en Remotion. Entre paréntesis, los frames de cada plano.')
    for b in B:
        a(f"\n### {b['nombre']} · {b['fin'] - b['ini']} s = {(b['fin'] - b['ini']) * FPS} f\n\n| Inicio | Tramo | s | Frames (desde → dura) | Planos | Rótulo / gráfico | Transición y audio | Ojo |\n|---|---|---|---|---|---|---|---|")
        for r in filas:
            if r['bloque'] == b['nombre']:
                pl = '<br>'.join(f'`{p[0]}` {p[1]} ({f})' for p, f in zip(r['planos'], r['fp']))
                a(f"| {tc(r['f0'])} | {r['golpe']} | {sg(r['frames'])} | {r['f0']} → {r['frames']} | {pl} | {r['grafico']} | {r['trans']} | {r['ojo']} |")
    a('\n**Totales**\n\n| Tipo | Planos | Segundos | Frames |\n|---|---|---|---|')
    for t in 'SMRG': a(f'| {TIPO[t]} | {cuenta[t][0]} | {sg(cuenta[t][1])} | {cuenta[t][1]} |')
    a(f"| **Total** | **{sum(c[0] for c in cuenta.values())}** | **600,0** | **14400** |")
    a('''
**Audio**
- Los tiempos son la previsión. Al llegar la voz se miden sobre el audio real y manda la voz: si un tramo dura más, se alarga su `<Sequence>`; nunca se corta.
- J-cut: el sonido entra 12 frames antes, así que su `<Sequence>` empieza en `from − 12` y dura `frames + 12` como mínimo.
- Las pausas son solo de voz; la música sigue siempre. Ninguna va detrás de un artículo o una preposición.
- Orden de trabajo: medir la voz → montar 0:00–0:50 en borrador → revisar → resto.

**Material real:** solo dominio público o CC0, sin créditos (NASA/USGS, archivos del Gobierno de EE. UU., Biblioteca del Congreso, Pexels). Todavía no está buscado: donde no haya nada válido de ese lugar, el plano pasa a Blender; nunca una imagen de otro sitio con su rótulo. Nada de la película de James Bond, que tiene derechos.

---

## 3. Miniaturas (render propio en Blender, 16:9)

1. **La ciudad y el barco (recomendada).** Encuadre partido por la línea del agua: arriba, dos bloques y una farola; debajo, un casco enorme que los sostiene. Contraluz ámbar `#F59E0B` en el casco sobre `#0B1220`. El ojo, dentro del ojo de buey. Texto: **SIN SUELO**.
2. **El puente que perdió su río.** Puente en diagonal, cortado por los dos lados sobre tierra seca, y el río brillando justo al lado. Contraluz cian `#38BDF8` en el agua. El ojo, en el remolino del río. Texto: ninguno.
3. **Las oficinas sin techo.** Vista picada: cuatro paredes lisas y dentro una torre de petróleo encendida en ámbar `#F59E0B`. El ojo, en la boca del pozo. Texto: **¿OFICINAS?**

## 4. Títulos

1. **Hundieron 7 barcos para construir una ciudad encima** (recomendado, con la miniatura 1)
2. **Estos lugares parecen un error… hasta que sabes qué falta**
3. **Este puente se quedó sin río (y no fue culpa del puente)**

---

## 5. Fuentes y dudas
- **Teufelsberg:** [Wikipedia](https://en.wikipedia.org/wiki/Teufelsberg), [visitBerlin](https://www.visitberlin.de/en/teufelsberg). 120 m sobre el nivel del mar, ~80 m sobre el terreno. Wikipedia da también 75 millones de m³ movidos; se usan los 26 millones que quedaron. La noria solo sale en Wikipedia: por eso «cuentan».
- **Choluteca:** [Wikipedia](https://en.wikipedia.org/wiki/Choluteca_Bridge), [Infobae](https://www.infobae.com/america/mundo/2025/11/27/el-puente-de-choluteca-la-obra-que-vencio-al-huracan-mitch-pero-perdio-su-rio/). Una dice «daños menores» y la otra «sin daños»: por eso «casi intacto».
- **Neft Daşları:** [AAPG Explorer](https://www.aapg.org/news-and-media/details/explorer/articleid/63954/oil-rocks-early-offshore-production-from-the-caspian-city-in-the-sea), [Wikipedia](https://en.wikipedia.org/wiki/Neft_Da%C5%9Flar%C4%B1). Pozo a 1.000 o 1.100 m; costa a 39 o 42 km; calles, de 200 a 350 km. Se usa siempre la cifra prudente. El parentesco de Ludwig y Alfred Nobel es de conocimiento general, no sale en estas dos páginas.
- **Mina de Detroit:** [Wikipedia](https://en.wikipedia.org/wiki/Detroit_salt_mine), [WorldAtlas](https://www.worldatlas.com/places/the-salt-mine-under-detroit.html), [Detroit Salt](https://detroitsalt.squarespace.com/history). 610 hectáreas ≈ 850 campos de fútbol. Las galerías caen sobre todo bajo Dearborn y River Rouge, pegadas a Detroit.
- **Märket:** [Wikipedia](https://en.wikipedia.org/wiki/M%C3%A4rket), [Amusing Planet](https://www.amusingplanet.com/2015/10/the-unusual-border-of-market-island.html). El arreglo es de 1981 o de 1985 según la fuente: por eso «alrededor de un siglo».
- **Los Ángeles:** [LAmag](https://lamag.com/technology/hidden-oil-wells/), [99% Invisible](https://99percentinvisible.org/article/hollywood-worthy-camouflage-uncovering-the-urban-oil-derricks-of-los-angeles/), [Beverly Press, 2024](https://beverlypress.com/2024/12/plan-leads-to-closure-of-west-pico-drill-site/), [Distrito 5 de Los Ángeles](https://councildistrict5.lacity.gov/councilmember-katy-yaroslavsky-announces-closure-west-pico-drill-site). 51 o 52 pozos; construido en 1967 o 1968. No consta que la «sinagoga» esté ya sellada, solo el acuerdo. **Antes de publicar:** confirmar si Packard sigue activo.

Generado con `guion_fuente.py`: los cambios se hacen allí.''')
    open('guion.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
    for v in range(1, 5):
        open(f'53-no-encajan_voz_bloque{v}.txt', 'w', encoding='utf-8').write('\n\n'.join('\n\n'.join(t[1] for t in b['tramos'] if t[1]) for b in B if b['voz'] == v) + '\n')
    json.dump(dict(fps=FPS, frames=14400, ancho=2560, alto=1440, tramos=filas), open('plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
