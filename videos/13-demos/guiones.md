# Demos de los 10 estilos (sin voz ni música) — guion y desglose técnico

## 1 · Historia y misterios — documental Vox (`Demo1Historia`, 25 s)
**Tema:** «El hombre que sobrevivió a Hiroshima y a Nagasaki» (Tsutomu Yamaguchi).
**Guion:** Este hombre sobrevivió a DOS bombas atómicas. / 6 de agosto de 1945: HIROSHIMA. / Herido, vuelve a casa… a NAGASAKI. /
Tres días después, la SEGUNDA bomba. / Y vivió hasta los 93 años.
**Animación:** recortes de periódico con textura de papel viejo y bordes rasgados bajo una lámpara cálida que se balancea → mapa
oscuro real de Japón (d3-geo) con destello en Hiroshima y ruta luminosa de ~300 km a Nagasaki, cámara deslizándose → línea de
tiempo vertical que se enciende (6, 7 y 9 de agosto) → necrológica de 2010 (bucle con el inicio). Subtítulos sans en blanco,
claves en amarillo con brillo.

## 2 · Espacio y astronomía — 3D Three.js (`Demo2Espacio`, 24 s)
**Tema:** «En Venus un día dura más que un año».
**Guion:** En Venus, un DÍA dura más que un AÑO. / Tarda 225 días en dar la vuelta al Sol… / …pero 243 en girar sobre sí mismo. /
Y gira AL REVÉS: allí el Sol sale por el OESTE. / Un día más largo que un AÑO. (243 = rotación sideral; el día solar son 117.)
**Animación (React Three Fiber):** campo de 1500 estrellas; Venus con textura de nubes en bandas generada por código y halo
atmosférico aditivo; el Sol como única luz puntual (terminador marcado). Cámara: órbita lenta cerca de Venus por el lado iluminado
→ se eleva para ver el Sol y la órbita cian que se dibuja mientras Venus avanza → vuelve a Venus (bucle). Contadores futuristas
que suben (225 / 243 días) y un punto rosa en la superficie para ver el giro retrógrado. Subtítulos limpios, claves en cian.

## 3 · ¿Qué pasaría si…? — What If (`Demo3QuePasaria`, 24 s)
**Tema:** «¿Y si la Luna desapareciera ahora?»
**Guion:** ¿Y si la LUNA desapareciera AHORA? / Las MAREAS caerían a UN TERCIO. / Media vida marina, SIN HOGAR. /
El eje de la Tierra empezaría a TAMBALEARSE… / …GLACIACIONES y DESIERTOS extremos. / Y las noches serían TOTALMENTE NEGRAS.
**Animación:** playa nocturna tranquila (azules cotidianos, olas que respiran, reflejo de la Luna) → la Luna estalla en luz:
flash, 3 ondas expansivas, 40 partículas y camera shake → el mar baja bajo la línea «marea de hoy» (−⅔) dejando peces en la
arena mientras el cielo vira a morado → la Tierra desde el espacio con el eje tambaleándose (contador de grados), casquetes de
hielo que crecen y continentes que se vuelven desierto; fondo a rojo y segundo shake → noche negra total con silueta; la Luna
vuelve a asomar (bucle). Claves en amarillo y luego en naranja de alerta.

## 4 · Animales y naturaleza — flat orgánico (`Demo4Animales`, 24 s)
**Tema:** «El pulpo tiene tres corazones y sangre azul».
**Guion:** El PULPO tiene TRES CORAZONES. / Dos bombean a las BRANQUIAS… / …y uno, al RESTO del CUERPO. / Su sangre es AZUL: lleva
COBRE, no hierro. / Y al nadar, su corazón principal se PARA. / Tres CORAZONES. (hemocianina con cobre; el corazón sistémico se
detiene al nadar.)
**Animación:** fondo marino que respira: rayos de luz filtrada que oscilan, burbujas que suben, algas que se mecen, rocas y
sombra de contacto bajo el pulpo. Pulpo vectorial sin contornos (degradado radial, brillo, manchas), 8 tentáculos afilados que
ondulan, respiración del manto y parpadeo. Zoom suave a «rayos X»: los 3 corazones laten (los 2 branquiales desfasados) y el
flujo azul corre por los vasos → partículas de sangre azul hasta el símbolo Cu → nada hacia arriba (tentáculos juntos) y el
corazón principal se apaga en gris → vuelve a latir y a su sitio (bucle). Claves en verde agua.

## 5 · Psicología y mente — minimalismo surrealista (`Demo5Mente`, 24 s)
**Tema:** «¿Por qué no puedes hacerte cosquillas a ti mismo?»
**Guion:** ¿Por qué no puedes hacerte COSQUILLAS a ti mismo? / Tu CEREBELO PREDICE cada movimiento tuyo… / …y CANCELA la sensación
antes de que llegue. / Solo funcionan si vienen de OTRO. / Inténtalo: IMPOSIBLE.
**Animación:** fondo índigo con anillos concéntricos infinitos y formas geométricas desenfocadas flotando (profundidad).
Silueta de perfil sin contornos con una red neuronal violeta por la que viajan pulsos cian; la mano propia (coral) se acerca →
zoom a la cabeza: el cerebelo (espiral giratoria) se transforma en un ojo que «predice» y emite una onda cian → la onda real
(coral) llega en contrafase y la suma se aplana: «SEÑAL: 0» → espejo: dos siluetas enfrentadas, la mano de OTRO dispara una
onda coral enorme: «¡COSQUILLAS!». Cada cambio de escena entra con desenfoque que se aclara (transición hipnótica).

## 6 · Tecnología e internet — UI dark mode (`Demo6Tecno`, 24 s)
**Tema:** «Cada minuto se suben 500 horas de vídeo a YouTube».
**Guion:** Cada MINUTO se suben 500 HORAS de vídeo. / Desde todo el planeta, SIN PARAR. / Son 30.000 horas cada hora. /
Para ver lo de UN SOLO DÍA… / …necesitarías 82 AÑOS. / Por eso decide un ALGORITMO. (500 × 1.440 = 720.000 h/día ÷ 8.760 = 82 años.)
**Animación:** cuadrícula que se desplaza sobre negro carbón; ventana flotante «upload_queue» con 5 subidas y barras verde
ciber/azul eléctrico, contador gigante con glow que sube a 500 (bezier enérgica 0.16,1,0.3,1) → red de 34 nodos que se encienden
en cadena desde el centro con paquetes de datos viajando y tarjeta «30.000 h» → terminal «calc.sh» escribiendo el cálculo con
cursor parpadeante, «82 AÑOS SIN DORMIR» y barra de vida → lluvia de código y embudo del algoritmo: cientos de vídeos entran, casi
ninguno sale a «TU FEED». Sin logos de marcas.

## 7 · Comida y química cotidiana — zoom microscópico (`Demo7Comida`, 24 s)
**Tema:** «¿Por qué explotan las palomitas?»
**Guion:** ¿Por qué EXPLOTAN las PALOMITAS? / Dentro de cada grano hay una gota de AGUA. / A 180 GRADOS se vuelve VAPOR… / …y la
presión sube a 9 ATMÓSFERAS. / ¡POP! El almidón estalla en ESPUMA. / Por eso EXPLOTAN.
**Animación:** bol de rayas rojas con palomitas apetecibles (brillos, sin contornos), vapor que sube y palomitas saltando en
parábola → aparece un grano dorado y la cámara lo atraviesa (zoomThrough ×14 con destello) → corte microscópico: cáscara dorada,
gránulos de almidón y moléculas de agua (H₂O) que rebotan cada vez más rápido; el halo pasa de crema a naranja, termómetro a
180 ºC, las moléculas se vuelven vapor, manómetro hasta 9 atm, la imagen vibra y la cáscara se agrieta → ¡POP!: muelle elástico
a una palomita gigante + onda blanca → se encoge y vuelve al bol (bucle). Claves en rojo.

## 8 · Récords y escalas — infografía comparativa (`Demo8Records`, 24 s)
**Tema:** «El ser vivo más grande del mundo es un hongo de 9 km²» (Armillaria ostoyae, Oregón).
**Guion:** El ser vivo más GRANDE del mundo… / …no es una BALLENA. / Es un HONGO bajo tierra. / Ocupa 9 KM² en Oregón: / más de
1.200 campos de fútbol. / Y tiene unos 2.400 años. / El ser vivo más GRANDE. (9,1 km² ÷ 0,714 ha por campo ≈ 1.275; edad estimada
2.400–8.650 años.)
**Animación:** fondo gris neutro y UN acento naranja neón (el hongo). Vista lateral con siluetas de referencia (tú 1,75 m,
autobús 12 m, ballena azul 30 m) y una seta diminuta; zoom out continuo logarítmico (420 → 1,4 px/m) con regla métrica que se
recalcula sola (50 cm → 100 m) y líneas de velocidad, mientras el micelio naranja crece bajo tierra en ramas cada vez más largas
→ corte a vista cenital: un campo de fútbol detallado, zoom out sobre cientos de campos que se van pintando de naranja dentro de
la mancha del hongo + contador «1.200 CAMPOS DE FÚTBOL» → vuelta a la vista lateral con contador «2.400 AÑOS» acercándose de nuevo
a la seta (bucle).

## 9 · Miedo y casos reales — noir minimalista (`Demo9Miedo`, 24 s)
**Tema:** «El misterio del paso Dyatlov (1959)».
**Guion:** 1959. NUEVE excursionistas en los Urales. / Su tienda apareció RAJADA… desde DENTRO. / Huyeron DESCALZOS a −30 GRADOS. /
Ninguno volvió. / Aún nadie sabe DE QUÉ huían. (Hipótesis más aceptada hoy: un alud de placa, estudio de 2021; no es seguro.)
**Animación:** noche azul-negra con nieve cayendo, ladera con una tienda a contraluz, haz de linterna que barre con parpadeos
irregulares, niebla volumétrica en movimiento y viñeta fuerte → acercamiento lento y tenso a la tienda: aparecen dos cortes en
el único color de tensión (rojo apagado) → huellas de pies descalzos que se alejan hacia la niebla y «−30 ºC» en blanco frío →
expediente oscuro con fotos sin rostro y sello rojo «SIN RESOLVER»; fundido a negro hacia la tienda (bucle). Transiciones fade,
grano alto (0,11) y subtítulos secos sin rebote.

## 10 · Cuerpo humano y ciencia — Kurzgesagt (`Demo10Cuerpo`, 24 s)
**Tema:** «Tu estómago se renueva cada pocos días».
**Guion:** Tu ESTÓMAGO podría DIGERIRSE a sí mismo. / Su ÁCIDO llega a pH 1,5. / Lo protege una capa de MOCO… / …pero aun así,
sus células MUEREN. / Así que renueva su pared cada 3 A 5 DÍAS. / Un estómago NUEVO cada SEMANA. (Las células de la superficie
del epitelio gástrico se reemplazan cada 3–5 días.)
**Animación:** fondo púrpura profundo con partículas de colores flotando; estómago rosa neón sin contornos (degradado radial,
brillo, sombra proyectada con glow) que late, con ácido verde biológico que oleaje y burbujea dentro; píldora «pH 1,5» →
zoomThrough a la pared: ácido arriba con gotas que atacan, capa de moco azul eléctrico que ondula, fila de células con cara
(parpadean y respiran) sobre el tejido → las células viejas se apagan a gris con ojos en X y se desprenden; las nuevas brotan
desde abajo con muelle elástico + «3–5 días» → zoom out al estómago dentro de la silueta del cuerpo (bucle). Claves en amarillo.
