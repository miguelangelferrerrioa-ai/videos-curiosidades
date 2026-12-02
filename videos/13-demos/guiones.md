# Demos de los 10 estilos (sin voz ni música) — guion y desglose técnico

**Sonido (todas):** los SFX son ids del banco del proyecto (CC0, `motor/sfx/cc0/indice.txt`, se usan como `cc0:…/<id>` en `anim_sfx`;
los de earshot, como `drip/bubble`). Los segundos son los de la demo. Música libre de derechos: generada en Colab con ACE-Step
(licencia MIT, prompt indicado) o de la Biblioteca de audio de YouTube; con voz, mezclarla ~18 dB por debajo y con ducking.

## 1 · Historia y misterios — documental Vox (`Demo1Historia`, 25 s)
**Tema:** «El hombre que sobrevivió a Hiroshima y a Nagasaki» (Tsutomu Yamaguchi).
**Guion:** Este hombre sobrevivió a DOS bombas atómicas. / 6 de agosto de 1945: HIROSHIMA. / Herido, vuelve a casa… a NAGASAKI. /
Tres días después, la SEGUNDA bomba. / Y vivió hasta los 93 años.
**Animación:** recortes de periódico con textura de papel viejo y bordes rasgados bajo una lámpara cálida que se balancea → mapa
oscuro real de Japón (d3-geo) con destello en Hiroshima y ruta luminosa de ~300 km a Nagasaki, cámara deslizándose → línea de
tiempo vertical que se enciende (6, 7 y 9 de agosto) → necrológica de 2010 (bucle con el inicio). Subtítulos sans en blanco,
claves en amarillo con brillo.
**Sonido (segundo → SFX):** 0,0 roce de papel `foley-paper-slide` (recortes) · 1,3 `boom-hit-soft` en «DOS» · 2,2 `foley-paper-slide` (3.er recorte) ·
5,0 `whoosh-medium-soft` + destello (corte al mapa) · 6,3 `cinematic-thunder-big` (destello en Hiroshima) · 8,6–11,0 `riser-2s-soft` mientras se dibuja la
ruta · 10,9 `impact-deep-firm` (pin en Nagasaki) · 13,0 `whoosh-medium-soft` (corte) · 13,3 / 14,8 / 16,3 `tone-step-1/2/3` (hitos de la línea de tiempo) ·
16,3 `cinematic-drum-big` (11:02, segunda bomba) · 20,0 `whoosh-slow-soft` + `foley-paper-slide` (necrológica) · 21,3 `tone-ding-low` en «93» ·
24,5 `reverse-whoosh-medium-soft` (enlaza el bucle).
**Música:** documental tenso, 80 bpm, re menor: piano grave, cuerdas en pizzicato y un tic-tac de reloj; se vacía 0,5 s en cada destello y
vuelve. Prompt ACE-Step: *"tense investigative documentary underscore, low piano, pizzicato strings, ticking clock, 80 bpm, D minor, instrumental"*.

## 2 · Espacio y astronomía — 3D Three.js (`Demo2Espacio`, 24 s)
**Tema:** «En Venus un día dura más que un año».
**Guion:** En Venus, un DÍA dura más que un AÑO. / Tarda 225 días en dar la vuelta al Sol… / …pero 243 en girar sobre sí mismo. /
Y gira AL REVÉS: allí el Sol sale por el OESTE. / Un día más largo que un AÑO. (243 = rotación sideral; el día solar son 117.)
**Animación (React Three Fiber):** campo de 1500 estrellas; Venus con textura de nubes en bandas generada por código y halo
atmosférico aditivo; el Sol como única luz puntual (terminador marcado). Cámara: órbita lenta cerca de Venus por el lado iluminado
→ se eleva para ver el Sol y la órbita cian que se dibuja mientras Venus avanza → vuelve a Venus (bucle). Contadores futuristas
que suben (225 / 243 días) y un punto rosa en la superficie para ver el giro retrógrado. Subtítulos limpios, claves en cian.
**Sonido:** 0,0 `shimmer-long-soft` (estrellas) · 5,6 `whoosh-slow-medium` (la cámara se eleva) · 6,4 `shimmer-medium-sparkle` (se dibuja la órbita) ·
7,0 `data-countup-long` → 8,6 `data-number-land` (225) · 11,2 `data-countup-medium` → 12,8 `data-number-land` (243) · 13,4 `whoosh-slow-soft` (baja a
Venus) · 15,4 `reverse-whoosh-medium-soft` en «al revés» · 17,3 `tone-ding-high` en «oeste» · 20,8 `sting-airy-short` · 23,8 `shimmer-short-soft` (bucle).
**Música:** ambient espacial, 70 bpm: pads de sintetizador amplios, drone grave y campanitas lejanas; sin percusión hasta 7 s, luego un pulso
suave de bombo. Prompt: *"cinematic space ambient, wide synth pads, deep drone, soft bells, subtle kick pulse, 70 bpm, instrumental"*.

## 3 · ¿Qué pasaría si…? — What If (`Demo3QuePasaria`, 24 s)
**Tema:** «¿Y si la Luna desapareciera ahora?»
**Guion:** ¿Y si la LUNA desapareciera AHORA? / Las MAREAS caerían a UN TERCIO. / Media vida marina, SIN HOGAR. /
El eje de la Tierra empezaría a TAMBALEARSE… / …GLACIACIONES y DESIERTOS extremos. / Y las noches serían TOTALMENTE NEGRAS.
**Animación:** playa nocturna tranquila (azules cotidianos, olas que respiran, reflejo de la Luna) → la Luna estalla en luz:
flash, 3 ondas expansivas, 40 partículas y camera shake → el mar baja bajo la línea «marea de hoy» (−⅔) dejando peces en la
arena mientras el cielo vira a morado → la Tierra desde el espacio con el eje tambaleándose (contador de grados), casquetes de
hielo que crecen y continentes que se vuelven desierto; fondo a rojo y segundo shake → noche negra total con silueta; la Luna
vuelve a asomar (bucle). Claves en amarillo y luego en naranja de alerta.
**Sonido:** 0,0–4,5 olas suaves (ambiente, dentro de la música o Freesound CC0 «calm waves») · 3,6 `riser-1s-strong` · 4,6 `cinematic-thunder-massive` +
`boom-drop-strong` (la Luna estalla) · 4,7–5,5 `bass-rumble-long` bajo el shake · 6,4–9,0 `faller-2s-soft` (el mar baja) · 9,6 `transform-deflate` en «sin
hogar» · 12,0 `whoosh-fast-hard` + destello (corte a la Tierra) · 12,6 `bass-rumble-medium` (eje tambaleándose) · 16,0 `cinematic-slam-big` (2.º shake) ·
16,2 `notification-alert-soft` (glaciaciones) · 19,5 `faller-4s-soft` y SILENCIO (noche negra) · 23,2 `shimmer-medium-soft` (la Luna vuelve).
**Música:** épica que escala: 0–4,6 piano en calma (90 bpm); desde 4,6 percusión híbrida y cuerdas staccato que crecen; clímax en 16 s;
corte seco a silencio en 19,5. Prompt: *"calm piano that escalates into epic hybrid percussion and staccato strings, rising tension, 90 bpm, instrumental"*.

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
**Sonido:** burbujas `drip/bubble` sueltas cada ~1,5 s durante todo el vídeo · 0,5 `pop-small-bubble` · 5,4 `move-zoom-in` + `shimmer-short-soft`
(rayos X) · 6,0–18,8 latido: `impact-deep-soft` muy bajo a ritmo de corazón (~1 por segundo) · 6,2 `tone-step-1` («2 × branquias») · 9,0 `tone-step-2`
(«1 × cuerpo») · 12,4 `swish-soft` + `props-drip` en bucle (sangre azul) · 13,0 `pop-medium-in` (aparece «Cu») · 18,8 el latido se CORTA +
`faller-1s-soft` · 19,0 `whoosh-medium-soft` (nada hacia arriba) · 21,8 vuelve el latido + `notification-success-soft` · 22,2 `pop-large-bubble`.
**Música:** acuática lo-fi, 85 bpm: marimba, pads húmedos y bajo suave; se queda solo el pad en 18,8–21,8 (corazón parado).
Prompt: *"underwater lofi, soft marimba, warm watery pads, gentle bass, 85 bpm, playful and curious, instrumental"*.

## 5 · Psicología y mente — minimalismo surrealista (`Demo5Mente`, 24 s)
**Tema:** «¿Por qué no puedes hacerte cosquillas a ti mismo?»
**Guion:** ¿Por qué no puedes hacerte COSQUILLAS a ti mismo? / Tu CEREBELO PREDICE cada movimiento tuyo… / …y CANCELA la sensación
antes de que llegue. / Solo funcionan si vienen de OTRO. / Inténtalo: IMPOSIBLE.
**Animación:** fondo índigo con anillos concéntricos infinitos y formas geométricas desenfocadas flotando (profundidad).
Silueta de perfil sin contornos con una red neuronal violeta por la que viajan pulsos cian; la mano propia (coral) se acerca →
zoom a la cabeza: el cerebelo (espiral giratoria) se transforma en un ojo que «predice» y emite una onda cian → la onda real
(coral) llega en contrafase y la suma se aplana: «SEÑAL: 0» → espejo: dos siluetas enfrentadas, la mano de OTRO dispara una
onda coral enorme: «¡COSQUILLAS!». Cada cambio de escena entra con desenfoque que se aclara (transición hipnótica).
**Sonido:** 0,8 `swipe-slow-soft` (la mano se acerca) · 4,8 `foley-fabric-touch` (roce) · 6,0 `reverse-whoosh-long-soft` (desenfoque) · 7,6
`transform-morph` (cerebelo → ojo) · 9,6 `digital-scan-subtle` (onda de predicción) · 12,0 `reverse-whoosh-medium-soft` · 13,2 `shimmer-long-soft`
(ondas que se cancelan) · 15,8 `digital-power-down` («SEÑAL: 0») · 17,8 `whoosh-slow-soft` (espejo) · 19,0 `swipe-medium-soft` (mano de otro) ·
20,2 `pop-large-out` + `appear-burst` («¡COSQUILLAS!») · 21,6 `tone-ding-low` en «imposible» · 23,8 `reverse-whoosh-short-soft` (bucle).
**Música:** ambient hipnótica, 72 bpm: Rhodes con mucha reverb, pads invertidos y un pulso de reloj; en 20,0 entra un pluck juguetón.
Prompt: *"hypnotic minimal ambient, reverb rhodes, reversed pads, soft clock pulse, 72 bpm, dreamy and introspective, instrumental"*.

## 6 · Tecnología e internet — UI dark mode (`Demo6Tecno`, 24 s)
**Tema:** «Cada minuto se suben 500 horas de vídeo a YouTube».
**Guion:** Cada MINUTO se suben 500 HORAS de vídeo. / Desde todo el planeta, SIN PARAR. / Son 30.000 horas cada hora. /
Para ver lo de UN SOLO DÍA… / …necesitarías 82 AÑOS. / Por eso decide un ALGORITMO. (500 × 1.440 = 720.000 h/día ÷ 8.760 = 82 años.)
**Animación:** cuadrícula que se desplaza sobre negro carbón; ventana flotante «upload_queue» con 5 subidas y barras verde
ciber/azul eléctrico, contador gigante con glow que sube a 500 (bezier enérgica 0.16,1,0.3,1) → red de 34 nodos que se encienden
en cadena desde el centro con paquetes de datos viajando y tarjeta «30.000 h» → terminal «calc.sh» escribiendo el cálculo con
cursor parpadeante, «82 AÑOS SIN DORMIR» y barra de vida → lluvia de código y embudo del algoritmo: cientos de vídeos entran, casi
ninguno sale a «TU FEED». Sin logos de marcas.
**Sonido:** 0,0 `digital-power-up` · 0,0–3,2 `data-countup-medium` → 3,2 `data-number-land` (500) · 0,5–5,0 `data-progress-short` escalonado (barras) ·
5,8 `whoosh-fast-medium` · 6,0–8,0 `digital-blip-subtle` cada ~150 ms (nodos en cadena) · 9,2 `data-countup-short` → 10,6 `data-number-land` (30.000) ·
12,0 `swipe-fast-firm` · 12,2–14,4 `keyboard-typing-quick-medium` (calc.sh) + 14,2 `keyboard-return-firm` · 15,2 `data-countup-medium` → 16,7
`data-number-land` (82) + 15,4 `data-progress-long` (barra de vida) · 18,6 `digital-glitch-clear` + `whoosh-fast-soft` · 19,0 `digital-process-subtle`
(embudo) · 20,2 `notification-success-chime` («TU FEED») · 23,8 `digital-glitch-subtle` (bucle).
**Música:** electrónica minimal/synthwave, 118 bpm: bajo sintetizado pulsante, hi-hats rápidos y arpegio; caída del bombo en 12,0–15,2 para dejar
oír el tecleo. Prompt: *"minimal tech electronic, pulsing synth bass, fast hi-hats, arpeggiator, 118 bpm, futuristic, instrumental"*.

## 7 · Comida y química cotidiana — zoom microscópico (`Demo7Comida`, 24 s)
**Tema:** «¿Por qué explotan las palomitas?»
**Guion:** ¿Por qué EXPLOTAN las PALOMITAS? / Dentro de cada grano hay una gota de AGUA. / A 180 GRADOS se vuelve VAPOR… / …y la
presión sube a 9 ATMÓSFERAS. / ¡POP! El almidón estalla en ESPUMA. / Por eso EXPLOTAN.
**Animación:** bol de rayas rojas con palomitas apetecibles (brillos, sin contornos), vapor que sube y palomitas saltando en
parábola → aparece un grano dorado y la cámara lo atraviesa (zoomThrough ×14 con destello) → corte microscópico: cáscara dorada,
gránulos de almidón y moléculas de agua (H₂O) que rebotan cada vez más rápido; el halo pasa de crema a naranja, termómetro a
180 ºC, las moléculas se vuelven vapor, manómetro hasta 9 atm, la imagen vibra y la cáscara se agrieta → ¡POP!: muelle elástico
a una palomita gigante + onda blanca → se encoge y vuelve al bol (bucle). Claves en rojo.
**Sonido:** 0,0–4,3 `pop-small-out` al azar cada ~0,4 s (palomitas saltando) · 3,8 `pop-medium-in` (aparece el grano) · 4,3 `riser-1s-soft` · 5,6
`whoosh-fast-hard` + `move-zoom-in` (zoomThrough) · 5,8 `shimmer-short-soft` · 6,4 / 6,9 / 7,4 `props-drip` (agua) · 9,4–13,4 `riser-4s-soft` + chisporroteo
(Freesound CC0 «sizzle») subiendo con el termómetro · 13,2–16,6 `mechanical-ratchet-light` repetido (manómetro) · 15,8 `riser-2s-strong` · 16,2
`impact-light-hard` (grietas) · 17,4 `celebration-popper` + `boom-hit-medium` (¡POP!) + `move-spring` · 19,8 `whoosh-medium-soft` (vuelve al bol) ·
20,0 vuelven los `pop-small-out`.
**Música:** funk alegre, 105 bpm: bajo slap, clavinet y palmas; se corta 0,1 s antes del ¡POP! (17,3) y vuelve con el bol.
Prompt: *"playful funk, slap bass, clavinet, hand claps, 105 bpm, fun cooking show vibe, instrumental"*.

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
**Sonido:** 0,0 `tone-step-1` · 0,4–10,4 `reverse-whoosh-long-soft` cada ~2,5 s (zoom out continuo) · 2,0 `tone-step-2` (autobús) · 4,6 `tone-step-3`
(ballena) + 5,0 `notification-failure-pluck` («no es…») · 7,0–10,0 `data-chart-reveal` (el micelio crece) · 10,4 `whoosh-fast-hard` + `impact-medium-firm`
(corte a vista cenital) · 10,8 `data-number-land` (9 km²) · 13,8–17,4 `data-countup-long` → 17,4 `data-number-land` + `boom-hit-medium` (1.200) · 19,6
`whoosh-medium-medium` + `data-countup-medium` → 21,0 `data-number-land` (2.400) · 23,4 `move-zoom-in` (bucle).
**Música:** épica de infografía, 100 bpm: ostinato de piano y cuerdas que crecen sin parar con el zoom (crescendo de 0 a 17 s), golpe en 17,4 y
bajada. Prompt: *"epic minimal infographic score, driving piano ostinato, swelling strings, steady crescendo, 100 bpm, instrumental"*.

## 9 · Miedo y casos reales — noir minimalista (`Demo9Miedo`, 24 s)
**Tema:** «El misterio del paso Dyatlov (1959)».
**Guion:** 1959. NUEVE excursionistas en los Urales. / Su tienda apareció RAJADA… desde DENTRO. / Huyeron DESCALZOS a −30 GRADOS. /
Ninguno volvió. / Aún nadie sabe DE QUÉ huían. (Hipótesis más aceptada hoy: un alud de placa, estudio de 2021; no es seguro.)
**Animación:** noche azul-negra con nieve cayendo, ladera con una tienda a contraluz, haz de linterna que barre con parpadeos
irregulares, niebla volumétrica en movimiento y viñeta fuerte → acercamiento lento y tenso a la tienda: aparecen dos cortes en
el único color de tensión (rojo apagado) → huellas de pies descalzos que se alejan hacia la niebla y «−30 ºC» en blanco frío →
expediente oscuro con fotos sin rostro y sello rojo «SIN RESOLVER»; fundido a negro hacia la tienda (bucle). Transiciones fade,
grano alto (0,11) y subtítulos secos sin rebote.
**Sonido:** viento helado continuo muy bajo (`pro_whoosh_big/windy` en bucle o Freesound CC0 «cold wind») · 0,0 / 8,5 / 17,0 `mechanical-switch-light`
(parpadeo de la linterna) · 5,4 `whoosh-slow-soft` (fundido) · 7,6 tela rasgándose: `props-zip` con pitch −5 · 9,8 `impact-deep-soft` · 11,2
`bass-sub-drop-medium` (fundido) · 11,4–16,0 pasos en nieve: `foley-fabric-touch` con pitch bajo cada 0,4 s · 12,4 `impact-deep-hard` («−30 ºC») ·
16,2–17,2 SILENCIO TOTAL («Ninguno volvió») · 18,4 `props-page-turn` + `foley-paper-slide` (expediente) · 19,6 `mechanical-latch-heavy` + `boom-hit-soft`
(sello «SIN RESOLVER») · 22,6 `faller-2s-soft` hacia el negro (bucle).
**Música:** dark ambient, 60 bpm, re menor: drone de violonchelo y una caja de música desafinada; sin percusión; se corta a silencio en 16,2.
Prompt: *"dark ambient horror drone, low cello, detuned music box, no drums, 60 bpm, D minor, unsettling, instrumental"*.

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
**Sonido:** burbujas `drip/bubble` sueltas · latido del estómago `impact-deep-soft` muy bajo cada ~3 s · 5,2 `pop-medium-in` («pH 1,5») · 7,0
`riser-1s-soft` → 8,0 `whoosh-fast-medium` + `move-zoom-in` (zoomThrough) · 8,2 `transform-fill` (capa de moco) · 8,4–11,8 `props-drip` bajo cada
~0,3 s (gotas de ácido) · 11,8 `notification-failure-deflate` (células que mueren) · 13,2 `swish-soft` ×4 (se desprenden) · 14,0–14,5 `pop-small-in` ×4
cada 120 ms + `move-spring` (células nuevas) · 14,8 `notification-success-sparkle` («3–5 días») · 19,4 `whoosh-medium-soft` + `move-zoom-out` · 19,6
`sting-playful-short` · 19,8 `shimmer-medium-soft` (silueta).
**Música:** estilo Kurzgesagt, 95 bpm: synth ambient optimista con pizzicato, marimba y pads cálidos; baja a pad solo en 11,8–14,0 (células que
mueren) y vuelve con las nuevas. Prompt: *"optimistic science explainer ambient, pizzicato, marimba, warm synth pads, 95 bpm, curious and uplifting, instrumental"*.

