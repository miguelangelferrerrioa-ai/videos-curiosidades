# Pruebas «ritmo extremo» (0–45 s): guion y desglose

**Reglas comunes:** vectorial limpio sin contornos negros, degradados suaves, fondo oscuro y UN acento de color en el punto focal (con glow).
Plano nuevo cada 1,8 s con entrada alterna (zoom-punch, whip, zoom-out, giro) en cubic-bezier(0.16, 1, 0.3, 1) de 380 ms, desenfoque de
movimiento, destello del color de acento de 0,2 s en cada corte y empuje de cámara continuo (+6 %). Subtítulos Montserrat 900 de 96 px,
2–3 palabras, a media altura; la clave entra en MAYÚSCULAS, color de acento y escala 1,45→1 con giro. Fotograma 0 lleno y cierre en bucle.
SFX reales ya mezclados en el vídeo (banco CC0 del proyecto, `motor/sfx_prueba.py`): un whoosh en cada corte + los efectos de la tabla.
Música: no incluida (se genera en Colab); prompt sugerido en cada vídeo.

## Prueba A · Historia (`PruebaCleopatra`, 39.6 s)
**Título gancho:** Cleopatra vivió más cerca del iPhone que de las pirámides 🤯  
**Acento:** oro #FFC23D sobre azul noche  
**Guion (voz):** Cleopatra vivió más cerca del iPhone… …que de las pirámides. Parece imposible. Haz cuentas. La Gran Pirámide: hacia el 2560 antes de Cristo. Cleopatra muere en el año 30 antes de Cristo. Entre las dos: más de 2.500 años. Y de Cleopatra al primer iPhone, en 2007… …solo hay unos 2.000. Para ella, las pirámides ya eran ruinas antiguas. Más antiguas que, para nosotros, el Imperio romano. Cleopatra: más cerca del iPhone… …que de las pirámides.

| Tiempo | Subtítulo | Visual (entrada) | SFX |
|---|---|---|---|
| 0.0–1.8 s | Cleopatra vivió más cerca del iPhone… | Cleopatra de perfil (tocado con franjas doradas, cobra, collar turquesa), halo dorado detrás; parpadea y flota (fotograma 0 lleno) | 0.2 boom-hit-soft |
| 1.8–3.6 s | · | Móvil con pantalla en degradado cian→violeta→rosa y glow violeta, se balancea (whip desde la izquierda) | 1.8 whoosh-fast-soft, 2.0 digital-blip-clear |
| 3.6–5.4 s | …que de las pirámides. | La Gran Pirámide de noche sobre dunas, halo dorado (zoom-out (0,8→1)) | 3.6 swipe-fast-soft, 3.9 boom-hit-medium |
| 5.4–7.2 s | Parece imposible. Haz cuentas. | Cifras flotando (2560, −30, 2007…) y un «?» dorado gigante (whip desde la derecha) | 5.4 whoosh-fast-medium, 5.6 tone-step-1, 6.2 tone-step-3 |
| 7.2–9.0 s | La Gran Pirámide: hacia el 2560 antes de Cristo. | Bloques de piedra que caen y se apilan formando la pirámide (giro corto (−8°)) | 7.2 swish-soft, 7.4 impact-light-soft, 7.8 impact-light-soft, 8.1 impact-light-soft, 8.4 impact-medium-soft |
| 9.0–10.8 s | · | Contador 0→2.560 «ANTES DE CRISTO» sobre la pirámide (zoom-punch (1,25→1)) | 9.0 whoosh-fast-soft, 9.1 data-countup-short, 9.9 data-number-land |
| 10.8–12.6 s | Cleopatra muere en el año 30 antes de Cristo. | Cleopatra + «30 a.C.» que entra con escala (whip desde la izquierda) | 10.8 swipe-fast-soft, 11.0 tone-ding-low |
| 12.6–14.4 s | · | Línea de tiempo que se dibuja: hitos 2560 a.C. y 30 a.C. (zoom-out (0,8→1)) | 12.6 whoosh-fast-medium, 12.8 data-chart-reveal |
| 14.4–16.2 s | Entre las dos: más de 2.500 años. | Barra dorada que se llena + contador 2.530 AÑOS (whip desde la derecha) | 14.4 swish-soft, 14.5 data-countup-medium, 15.4 data-number-land |
| 16.2–18.0 s | · | Reloj de arena que se vacía y gira 180° (giro corto (−8°)) | 16.2 whoosh-fast-soft, 16.3 time-clock |
| 18.0–19.8 s | Y de Cleopatra al primer iPhone, en 2007… | La línea sigue: Cleopatra → móvil viajando por la barra violeta (zoom-punch (1,25→1)) | 18.0 swipe-fast-soft |
| 19.8–21.6 s | · | Móvil grande con «2007» (whip desde la izquierda) | 19.8 whoosh-fast-medium, 19.9 notification-message-in-clear |
| 21.6–23.4 s | …solo hay unos 2.000. | Dos barras comparadas: Pirámide→Cleopatra (larga) vs Cleopatra→iPhone (corta) (zoom-out (0,8→1)) | 21.6 swish-soft, 21.7 data-bar-grow |
| 23.4–25.2 s | · | Contador 0→2.037 AÑOS en cian (whip desde la derecha) | 23.4 whoosh-fast-soft, 23.5 data-countup-short, 24.3 data-number-land |
| 25.2–27.0 s | Para ella, las pirámides ya eran ruinas antiguas. | Pirámide gastada (punta apagada, grietas) con arena volando (giro corto (−8°)) | 25.2 swipe-fast-soft, 25.3 impact-heavy-soft |
| 27.0–28.8 s | · | Cleopatra diminuta frente a la pirámide en ruinas (escala) (zoom-punch (1,25→1)) | 27.0 whoosh-fast-medium |
| 28.8–30.6 s | Más antiguas que, para nosotros, el Imperio romano. | Tres columnas romanas con halo rojo (whip desde la izquierda) | 28.8 swish-soft, 28.9 cinematic-drum-big |
| 30.6–32.4 s | · | Columnas rotas + «~2.000 AÑOS PARA NOSOTROS» (zoom-out (0,8→1)) | 30.6 whoosh-fast-soft, 30.7 impact-deep-soft |
| 32.4–34.2 s | · | Balanza dorada: pirámide vs móvil, se inclina (whip desde la derecha) | 32.4 swipe-fast-soft, 32.5 foley-wood-touch |
| 34.2–36.0 s | Cleopatra: más cerca del iPhone… | Cleopatra sosteniendo el móvil (giro corto (−8°)) | 34.2 whoosh-fast-medium, 34.3 boom-hit-medium |
| 36.0–37.8 s | · | Móvil en primerísimo plano (zoom-punch (1,25→1)) | 36.0 swish-soft, 36.1 digital-blip-clear |
| 37.8–39.6 s | …que de las pirámides. | Vuelve la pirámide (bucle con el inicio) (whip desde la izquierda) | 37.8 whoosh-fast-soft, 37.9 boom-hit-soft |

**Música sugerida:** "tense documentary hip-hop beat, deep 808, plucked oud, ticking hi-hats, 95 bpm, instrumental"

## Prueba B · Espacio y astronomía (`PruebaNeutrones`, 39.6 s)
**Título gancho:** Una cucharadita de esto pesa más que toda la humanidad 😱  
**Acento:** cian #3EE6FF sobre índigo profundo  
**Guion (voz):** Una cucharadita de esto pesa más que toda la humanidad. Es una estrella de neutrones. Lo que queda cuando una estrella gigante explota. Más masa que el Sol… …aplastada en una bola de solo 20 km. Del tamaño de una ciudad. Una cucharadita pesaría 1.000 millones de toneladas. Más que 8.000 millones de personas juntas. Y gira hasta 700 veces por segundo. Si cayeras, llegarías a 100.000 km por segundo. Y su magnetismo es billones de veces el de la Tierra. Una cucharadita… más que toda la humanidad.

| Tiempo | Subtítulo | Visual (entrada) | SFX |
|---|---|---|---|
| 0.0–1.8 s | Una cucharadita de esto pesa más que toda la humanidad. | Cucharilla metálica con materia cian brillante que hierve (partículas) (fotograma 0 lleno) | 0.2 shimmer-medium-bright |
| 1.8–3.6 s | · | Multitud de personitas de colores que se mueven (whip desde la izquierda) | 1.8 whoosh-fast-soft, 1.9 bass-808-short |
| 3.6–5.4 s | Es una estrella de neutrones. | Estrella de neutrones: esfera blanca-azul con glow y dos haces que giran (zoom-out (0,8→1)) | 3.6 swipe-fast-soft, 3.7 boom-hit-medium |
| 5.4–7.2 s | Lo que queda cuando una estrella gigante explota. | Gigante roja enorme que palpita (whip desde la derecha) | 5.4 whoosh-fast-medium, 5.5 riser-1s-strong |
| 7.2–9.0 s | · | Supernova: flash, 3 anillos de choque y 40 partículas; queda un punto cian (giro corto (−8°)) | 7.2 swish-soft, 7.2 cinematic-thunder-massive |
| 9.0–10.8 s | Más masa que el Sol… | El Sol con glow + «EL SOL» (zoom-punch (1,25→1)) | 9.0 whoosh-fast-soft, 9.1 shimmer-short-bright |
| 10.8–12.6 s | …aplastada en una bola de solo 20 km. | El Sol se encoge y se vuelve cian (estrella de neutrones) (whip desde la izquierda) | 10.8 swipe-fast-soft, 10.9 transform-shrink |
| 12.6–14.4 s | · | Regla cian que mide la estrella: contador «20 km» (zoom-out (0,8→1)) | 12.6 whoosh-fast-medium, 12.7 data-bar-grow, 13.5 data-number-land |
| 14.4–16.2 s | Del tamaño de una ciudad. | La estrella sobre una ciudad que crece desde el suelo con ventanas encendidas (whip desde la derecha) | 14.4 swish-soft, 14.5 impact-medium-soft |
| 16.2–18.0 s | Una cucharadita pesaría 1.000 millones de toneladas. | Cucharilla + «1 CUCHARADITA» (giro corto (−8°)) | 16.2 whoosh-fast-soft, 16.3 pop-medium-in |
| 18.0–19.8 s | · | Contador 0→1.000.000.000 «TONELADAS» (zoom-punch (1,25→1)) | 18.0 swipe-fast-soft, 18.1 data-countup-medium, 19.3 data-number-land |
| 19.8–21.6 s | Más que 8.000 millones de personas juntas. | Balanza: la cucharilla hunde a un grupo de personas (whip desde la izquierda) | 19.8 whoosh-fast-medium, 19.9 cinematic-slam-big |
| 21.6–23.4 s | · | Mar de 168 personas + contador «8.000 M» en rosa (zoom-out (0,8→1)) | 21.6 swish-soft, 21.7 data-countup-short, 22.5 data-number-land |
| 23.4–25.2 s | Y gira hasta 700 veces por segundo. | Púlsar: los haces giran rápido (whip desde la derecha) | 23.4 whoosh-fast-soft, 23.5 move-spin |
| 25.2–27.0 s | · | Púlsar girando más + contador 0→700 «VUELTAS / SEGUNDO» (giro corto (−8°)) | 25.2 swipe-fast-soft, 25.3 time-clock-fast |
| 27.0–28.8 s | Si cayeras, llegarías a 100.000 km por segundo. | Astronauta cayendo y girando hacia la estrella con líneas de velocidad (zoom-punch (1,25→1)) | 27.0 whoosh-fast-medium, 27.1 whoosh-slow-hard |
| 28.8–30.6 s | · | Contador 0→100.000 «KM POR SEGUNDO» con estelas horizontales (whip desde la izquierda) | 28.8 swish-soft, 28.9 data-countup-short, 29.7 boom-drop-medium |
| 30.6–32.4 s | Y su magnetismo es billones de veces el de la Tierra. | Líneas de campo magnético violetas que se abren en capas (zoom-out (0,8→1)) | 30.6 whoosh-fast-soft, 30.7 digital-interference |
| 32.4–34.2 s | · | La Tierra y su campo débil vs la estrella y su campo gigante «×1.000.000.000.000» (whip desde la derecha) | 32.4 swipe-fast-soft, 32.5 digital-power-down |
| 34.2–36.0 s | Una cucharadita… más que toda la humanidad. | Cucharilla otra vez (giro corto (−8°)) | 34.2 whoosh-fast-medium, 34.3 shimmer-medium-bright |
| 36.0–37.8 s | · | Multitud otra vez (zoom-punch (1,25→1)) | 36.0 swish-soft, 36.1 bass-808-short |
| 37.8–39.6 s | · | Estrella (bucle con el inicio) (whip desde la izquierda) | 37.8 whoosh-fast-soft, 37.9 boom-hit-medium |

**Música sugerida:** "dark cinematic space trap, sub bass drops, airy synth pads, fast hi-hats, 100 bpm, instrumental"

## Prueba C · Animales y naturaleza (`PruebaFlamencos`, 39.6 s)
**Título gancho:** Los flamencos NO nacen rosas 🦩  
**Acento:** rosa #FF5FA2 sobre verde laguna oscuro  
**Guion (voz):** Los flamencos no nacen rosas. Nacen grises. Su color sale de lo que comen. Algas y gambitas llenas de carotenoides… …el mismo pigmento que tiñe la zanahoria. Su hígado lo transforma… …y lo lleva a las plumas. Si dejan de comerlo, se vuelven blancos. Por eso en los zoos les dan pigmento extra. Cuanto más rosa, más sano… …y más atractivo para la pareja. Eres lo que comes… literalmente. Los flamencos no nacen rosas.

| Tiempo | Subtítulo | Visual (entrada) | SFX |
|---|---|---|---|
| 0.0–1.8 s | Los flamencos no nacen rosas. | Flamenco rosa sobre una pata en la laguna, cuello que respira, halo rosa (fotograma 0 lleno) | 0.2 notification-success-pluck |
| 1.8–3.6 s | · | Pollito gris esponjoso que bota (whip desde la izquierda) | 1.8 whoosh-fast-soft, 1.9 pop-small-in |
| 3.6–5.4 s | Nacen grises. | Primer plano del pollito + «GRIS» (zoom-out (0,8→1)) | 3.6 swipe-fast-soft, 3.7 pop-large-in |
| 5.4–7.2 s | Su color sale de lo que comen. | Flamenco con la cabeza bocabajo filtrando el agua (whip desde la derecha) | 5.4 whoosh-fast-medium, 5.5 props-splash |
| 7.2–9.0 s | · | Bajo el agua: algas verdes que suben y dos gambitas nadando (giro corto (−8°)) | 7.2 swish-soft, 7.3 pop-small-bubble, 7.8 pop-small-bubble, 8.3 pop-medium-bubble |
| 9.0–10.8 s | Algas y gambitas llenas de carotenoides… | Gamba gigante rosa con glow (zoom-punch (1,25→1)) | 9.0 whoosh-fast-soft, 9.1 appear-materialise |
| 10.8–12.6 s | · | Molécula de carotenoide que se dibuja (cadena en zigzag + anillos) + «CAROTENOIDES» (whip desde la izquierda) | 10.8 swipe-fast-soft, 10.9 transform-morph |
| 12.6–14.4 s | …el mismo pigmento que tiñe la zanahoria. | Zanahoria con hojas y glow naranja (zoom-out (0,8→1)) | 12.6 whoosh-fast-medium, 12.7 pop-medium-in |
| 14.4–16.2 s | · | Puntos naranjas viajan en arco de la zanahoria a una pluma blanca, que se vuelve rosa (whip desde la derecha) | 14.4 swish-soft, 14.5 transform-fill |
| 16.2–18.0 s | Su hígado lo transforma… | Flamenco oscurecido con el hígado latiendo en rojo + «HÍGADO» (giro corto (−8°)) | 16.2 whoosh-fast-soft, 16.3 digital-process-subtle |
| 18.0–19.8 s | …y lo lleva a las plumas. | Partículas naranjas salen del hígado y el flamenco se tiñe de rosa (zoom-punch (1,25→1)) | 18.0 swipe-fast-soft, 18.1 shimmer-medium-sparkle |
| 19.8–21.6 s | · | Pluma gigante que pasa de blanco a rosa (whip desde la izquierda) | 19.8 whoosh-fast-medium, 19.9 transform-fill |
| 21.6–23.4 s | Si dejan de comerlo, se vuelven blancos. | El flamenco rosa se destiñe a blanco (zoom-out (0,8→1)) | 21.6 swish-soft, 21.7 faller-1s-soft |
| 23.4–25.2 s | · | Flamenco blanco, cabeza gacha + «BLANCO» (whip desde la derecha) | 23.4 whoosh-fast-soft, 23.5 notification-failure-deflate |
| 25.2–27.0 s | Por eso en los zoos les dan pigmento extra. | Comedero del zoo: caen bolitas rosas y naranjas (giro corto (−8°)) | 25.2 swipe-fast-soft, 25.3 money-coin-drop |
| 27.0–28.8 s | · | El flamenco blanco recupera el rosa (zoom-punch (1,25→1)) | 27.0 whoosh-fast-medium, 27.1 shimmer-short-bright |
| 28.8–30.6 s | Cuanto más rosa, más sano… | Barra de color blanco→fucsia con indicador + «MÁS SANO» (whip desde la izquierda) | 28.8 swish-soft, 28.9 data-bar-grow |
| 30.6–32.4 s | …y más atractivo para la pareja. | Dos flamencos frente a frente y un corazón rosa que sube (zoom-out (0,8→1)) | 30.6 whoosh-fast-soft, 30.7 notification-success-sparkle |
| 32.4–34.2 s | · | Bandada de 7 flamencos en tonos rosa (whip desde la derecha) | 32.4 swipe-fast-soft, 32.5 celebration-popper |
| 34.2–36.0 s | Eres lo que comes… literalmente. | Flamenco + gamba enfrentados («eres lo que comes») (giro corto (−8°)) | 34.2 whoosh-fast-medium, 34.3 boom-hit-soft |
| 36.0–37.8 s | · | Flamenco comiendo con una gamba en el agua (zoom-punch (1,25→1)) | 36.0 swish-soft, 36.1 props-splash |
| 37.8–39.6 s | Los flamencos no nacen rosas. | Flamenco rosa (bucle con el inicio) (whip desde la izquierda) | 37.8 whoosh-fast-soft, 37.9 notification-success-pluck |

**Música sugerida:** "playful tropical pluck beat, marimba, light percussion, bouncy bass, 105 bpm, instrumental"

---
# Tanda 2 · tres pruebas con técnicas radicalmente distintas

| | D | E | F |
|---|---|---|---|
| Cámara | cenital continua, zoom out log | sin cámara: paneles divididos | 3D, se recoloca cada 1,8 s |
| Transición | fundido de capas | paneles que se deslizan desde su lado | movimiento de cámara 3D |
| Acento | amarillo neón | rojo fuego | cian eléctrico |
| Subtítulos | caja | corte con máscara | máquina de escribir |
| Sonido de transición | ninguno (solo efectos de contenido) | swipe + slider mecánico en cada reorganización | whoosh/zoom en cada salto de cámara |

## Prueba D · Naturaleza y escalas
**Estilo visual único:** VISTA CENITAL (vista de pájaro) con UNA sola cámara que nunca corta: zoom out logarítmico continuo copa → bosque → Amazonia → Tierra → Vía Láctea (también vista desde arriba). Las "transiciones" son fundidos de capas, no cortes. Subtítulos en modo CAJA (la clave se marca con un bloque amarillo que se despliega).  
**Título gancho:** Hay MÁS árboles en la Tierra que estrellas en la galaxia 🌳✨  
**Acento:** amarillo neón #E8FF3A sobre verdes bosque / azul espacio  
**Guion (voz):** Hay más árboles en la Tierra… …que estrellas en nuestra galaxia. Míralo desde arriba. Un árbol. Un bosque: 10.000 árboles. La Amazonia: 390.000 millones. Toda la Tierra: unos 3 billones. La Vía Láctea: entre 100.000 y 400.000 millones de estrellas. Hasta 30 árboles por cada estrella. Pero talamos 15.000 millones al año. Desde la agricultura, hemos perdido casi la mitad. Aun así… más árboles que estrellas. Mira arriba… y mira abajo.

| Tiempo | Subtítulo | Visual | SFX |
|---|---|---|---|
| 0.0–1.8 s | Hay más árboles en la Tierra… | Copa de un árbol vista desde arriba con foco amarillo que palpita; bosque alrededor en movimiento de dron | 0.1 shimmer-medium-soft |
| 1.8–3.6 s | …que estrellas en nuestra galaxia. | Brotan 24 estrellas amarillas de las copas (giran) | 1.9 shimmer-short-sparkle |
| 3.6–5.4 s | Míralo desde arriba. | La cámara sube (deriva continua) | 3.7 reverse-whoosh-medium-soft |
| 5.4–7.2 s | Un árbol. | Foco sobre el árbol protagonista | 5.5 pop-small-in |
| 7.2–9.0 s | Un bosque: 10.000 árboles. | Zoom out logarítmico: el bosque se vuelve textura; contador 0→10.000 | 7.2 move-zoom-out, 7.6 data-countup-short, 8.5 data-number-land |
| 9.0–10.8 s | La Amazonia: 390.000 millones. | El bosque se funde con la Tierra vista desde arriba, muy cerca de la Amazonia, mancha amarilla | 9.1 whoosh-slow-medium, 10.0 appear-materialise |
| 10.8–12.6 s | · | Contador 390.000 M; la Tierra se va alejando | 10.9 data-number-land |
| 12.6–14.4 s | Toda la Tierra: unos 3 billones. | La mancha amarilla se atenúa | 12.7 move-zoom-out, 13.0 data-countup-medium |
| 14.4–16.2 s | · | La Tierra entera: 220 puntos amarillos se encienden sobre los continentes + «3 BILLONES» | 14.4 boom-hit-soft |
| 16.2–18.0 s | La Vía Láctea: entre 100.000 y 400.000 millones de estrellas. | Puntos completos | 16.2 whoosh-slow-hard, 17.2 shimmer-long-sparkle |
| 18.0–19.8 s | · | La Tierra se encoge a un punto (zoom out al espacio) | · |
| 19.8–21.6 s | · | La Vía Láctea aparece desde arriba (900 estrellas en espiral girando, núcleo cálido) | 19.8 data-number-land |
| 21.6–23.4 s | Hasta 30 árboles por cada estrella. | «100.000–400.000 M» | 21.6 pop-medium-in, 22.0 tone-step-1, 22.4 tone-step-2, 22.8 tone-step-3, 23.2 tone-step-4 |
| 23.4–25.2 s | · | 1 estrella amarilla en el centro y 30 copas aparecen en anillo, giran | · |
| 25.2–27.0 s | Pero talamos 15.000 millones al año. | «×30» | 25.2 notification-failure-low, 25.6 foley-wood-touch, 26.2 foley-wood-touch, 26.8 foley-wood-touch |
| 27.0–28.8 s | · | Vuelve el bosque: filas que se convierten en tocones marrones | 27.4 data-decrease-short |
| 28.8–30.6 s | Desde la agricultura, hemos perdido casi la mitad. | «−15.000 M / año» | 28.9 transform-empty |
| 30.6–32.4 s | · | Cuadrícula de 120 copas: la mitad izquierda se apaga a gris fila a fila + línea amarilla | 30.6 data-number-land |
| 32.4–34.2 s | Aun así… más árboles que estrellas. | «−46 %» | 32.5 shimmer-medium-bright |
| 34.2–36.0 s | · | Bosque con la galaxia superpuesta en transparencia (arriba y abajo) | 34.2 boom-hit-soft |
| 36.0–37.8 s | Mira arriba… y mira abajo. | Estrellas y copas a la vez | 36.0 reverse-whoosh-long-soft |
| 37.8–39.6 s | · | Zoom in de vuelta a la copa con foco amarillo (bucle) | 37.8 shimmer-short-sparkle |

## Prueba E · Cuerpo humano
**Estilo visual único:** PANTALLA DIVIDIDA que se reorganiza cada 1,8 s (2 columnas, 2 filas, 4 cuadrantes, 3 franjas, completa). Sin movimientos de cámara: cada panel entra deslizándose desde su propio lado con desfase de 90 ms (cubic-bezier 0.16,1,0.3,1). Cronómetro fijo arriba. Subtítulos en modo CORTE (cada palabra sube cortada por una máscara).  
**Título gancho:** Esto hace tu cuerpo en 1 SEGUNDO ⏱️❤️  
**Acento:** rojo fuego #FF3B1F sobre carbón #140C0C  
**Guion (voz):** En 1 segundo, tu cuerpo hace esto: Tu corazón late una vez. Bombea 80 ml de sangre. Tu médula fabrica 2 millones de glóbulos rojos. Y mueren casi 4 millones de células. Tus nervios disparan a 400 km/h. Tus ojos saltan 3 veces. Y cada 3 segundos, parpadeas. Todo esto, cada segundo. En un día: 200.000 millones de glóbulos rojos… …y 330.000 millones de células nuevas. Ya van 36 segundos: todo, ×36. Y no para ni un segundo.

| Tiempo | Subtítulo | Visual | SFX |
|---|---|---|---|
| 0.0–1.8 s | En 1 segundo, tu cuerpo hace esto: | 2 columnas: reloj que barre 1 s | corazón que late | 0.1 time-clock |
| 1.8–3.6 s | · | 4 cuadrantes: corazón, gota, célula, rayo | 1.8 swipe-medium-firm |
| 3.6–5.4 s | Tu corazón late una vez. | 2 filas: corazón | electrocardiograma que corre | 3.6 mechanical-slider-light, 3.6 cinematic-drum-big, 4.5 impact-deep-soft |
| 5.4–7.2 s | · | Completa: corazón grande + «×1» | 5.4 swipe-fast-firm, 5.5 impact-deep-soft, 5.7 data-number-land |
| 7.2–9.0 s | Bombea 80 ml de sangre. | 2 columnas: corazón | vaso que se llena de sangre | 7.2 swipe-medium-firm, 7.3 transform-fill |
| 9.0–10.8 s | · | Completa: vaso + contador «80 ml» | 9.0 mechanical-slider-light, 9.1 data-countup-short, 9.9 data-number-land |
| 10.8–12.6 s | Tu médula fabrica 2 millones de glóbulos rojos. | 2 filas: hueso con médula y glóbulos | glóbulos que aparecen | 10.8 swipe-fast-firm, 11.0 pop-small-in, 11.3 pop-small-in, 11.6 pop-small-in |
| 12.6–14.4 s | · | Completa: lluvia de glóbulos + contador 2.000.000 | 12.6 swipe-medium-firm, 12.7 data-countup-short, 13.8 data-number-land |
| 14.4–16.2 s | · | 3 franjas: cintas de glóbulos a 3 velocidades | 14.4 mechanical-slider-light, 14.5 mechanical-ratchet-light |
| 16.2–18.0 s | Y mueren casi 4 millones de células. | 2 columnas: célula viva | célula que se apaga y encoge | 16.2 swipe-fast-firm, 16.7 notification-failure-deflate |
| 18.0–19.8 s | · | Completa: 70 células que se apagan + «−3.800.000» | 18.0 swipe-medium-firm, 18.1 pop-small-out, 18.4 pop-small-out, 18.7 data-decrease-short |
| 19.8–21.6 s | · | 4 cuadrantes: células que mueren en cadena | 19.8 mechanical-slider-light, 19.8 pop-small-out, 20.1 pop-small-out, 20.4 pop-small-out |
| 21.6–23.4 s | Tus nervios disparan a 400 km/h. | 2 filas: neurona con impulso ámbar | velocímetro que sube | 21.6 swipe-fast-firm, 21.7 digital-blip-clear, 22.3 data-countup-short |
| 23.4–25.2 s | · | Completa: líneas de velocidad + «432 km/h» | 23.4 swipe-medium-firm, 23.5 whoosh-fast-hard, 24.4 data-number-land |
| 25.2–27.0 s | · | 2 columnas: 432 vs 120 (coche en autopista) | 25.2 mechanical-slider-light, 25.3 tone-ding-low |
| 27.0–28.8 s | Tus ojos saltan 3 veces. | Completa: ojo con sacadas (3 saltos/s) | 27.0 swipe-fast-firm, 27.1 click-tap-soft, 27.4 click-tap-soft, 27.7 click-tap-soft |
| 28.8–30.6 s | Y cada 3 segundos, parpadeas. | 2 columnas: ojo que parpadea | contador de segundos | 28.8 swipe-medium-firm, 29.8 foley-fabric-touch |
| 30.6–32.4 s | Todo esto, cada segundo. | 4 cuadrantes resumen: 1 · 80 ml · 2 M · −4 M | 30.6 mechanical-slider-light, 30.6 tone-step-1, 30.8 tone-step-2, 30.9 tone-step-3, 31.1 tone-step-4 |
| 32.4–34.2 s | En un día: 200.000 millones de glóbulos rojos… | Completa: 7 días que se encienden + «200.000 M AL DÍA» | 32.4 swipe-fast-firm, 32.5 data-countup-medium, 33.6 data-number-land |
| 34.2–36.0 s | …y 330.000 millones de células nuevas. | 2 columnas: células nuevas | «330.000 M» | 34.2 swipe-medium-firm, 34.2 shimmer-medium-sparkle, 35.1 data-number-land |
| 36.0–37.8 s | Ya van 36 segundos: todo, ×36. | Completa: reloj + «×36» | 36.0 mechanical-slider-light, 36.0 time-stopwatch, 37.0 boom-hit-medium |
| 37.8–39.6 s | Y no para ni un segundo. | 2 columnas: reloj | corazón (bucle) | 37.8 swipe-fast-firm, 37.9 cinematic-drum-big |

## Prueba F · Matemáticas y escalas
**Estilo visual único:** GRÁFICO 3D INTERACTIVO (React Three Fiber): barras a escala REAL lineal; sin cortes, la cámara 3D se recoloca cada 1,8 s (órbita izquierda/derecha, contrapicado casi a ras de suelo, cenital, travelling) y se aleja ×1.000 en cada salto, así la barra anterior se vuelve invisible. Subtítulos en modo MÁQUINA DE ESCRIBIR con cursor.  
**Título gancho:** Si cuentas hasta MIL MILLONES… tardas 31 AÑOS 🤯  
**Acento:** cian eléctrico #00E5FF sobre azul marino #050A1A  
**Guion (voz):** ¿Cuánto es mil millones? Cuenta un número por segundo. Mil segundos: 17 minutos. Un millón: 11 días. Mil millones: 31 años. Media vida contando sin dormir. ¿Y un billón? 31.700 años. Más que toda la historia escrita. Cuando empezaste a contar… había mamuts. Un millón y un billón… no se parecen en nada. Los números grandes engañan. ¿Cuánto es mil millones?

| Tiempo | Subtítulo | Visual | SFX |
|---|---|---|---|
| 0.0–1.8 s | ¿Cuánto es mil millones? | Barra de 1.000 s creciendo, cámara muy cerca en órbita | 0.1 digital-power-up |
| 1.8–3.6 s | Cuenta un número por segundo. | La cámara gira al otro lado | 1.9 time-clock-fast |
| 3.6–5.4 s | Mil segundos: 17 minutos. | Contrapicado: «1.000 s = 17 MINUTOS» | 3.6 data-bar-grow, 4.7 data-number-land |
| 5.4–7.2 s | · | Cámara alta mirando la barra | 5.5 move-zoom-out |
| 7.2–9.0 s | Un millón: 11 días. | Zoom ×1.000: crece la barra de 1.000.000 s; la anterior es un punto | 7.2 whoosh-slow-medium, 7.6 data-bar-grow, 8.9 data-number-land |
| 9.0–10.8 s | · | «1.000.000 s = 11 DÍAS», cámara a ras de suelo | · |
| 10.8–12.6 s | Mil millones: 31 años. | Zoom ×1.000: crece la barra de mil millones | 10.8 whoosh-slow-hard, 11.2 riser-2s-soft |
| 12.6–14.4 s | · | «1.000 M s = 31 AÑOS», cámara alta | 13.2 boom-hit-medium |
| 14.4–16.2 s | Media vida contando sin dormir. | Aparece la barra gris de una vida (80 años), 2,5 veces más alta | 14.4 data-bar-grow |
| 16.2–18.0 s | · | Órbita al otro lado | 16.2 move-spin |
| 18.0–19.8 s | ¿Y un billón? | Zoom ×1.000: crece la barra del billón | 18.1 riser-2s-strong |
| 19.8–21.6 s | 31.700 años. | «31.700 AÑOS», contrapicado extremo | 19.9 cinematic-slam-massive, 20.3 bass-rumble-medium |
| 21.6–23.4 s | · | Vista cenital desde arriba de la barra | 21.6 move-zoom-out |
| 23.4–25.2 s | Más que toda la historia escrita. | Barra gris «5.200 años · historia escrita» a su lado | 23.4 data-bar-grow |
| 25.2–27.0 s | · | Órbita | 25.2 click-latch-medium |
| 27.0–28.8 s | Cuando empezaste a contar… había mamuts. | «−31.700: edad de hielo · mamuts» | 27.1 boom-drop-soft |
| 28.8–30.6 s | · | Cámara alta | 28.9 whoosh-medium-soft |
| 30.6–32.4 s | Un millón y un billón… no se parecen en nada. | Vuelta rápida a la barra de mil millones («×1.000.000») | 30.6 move-zoom-in |
| 32.4–34.2 s | · | Travelling de vuelta a la del billón a ras de suelo | 32.5 whoosh-slow-medium |
| 34.2–36.0 s | Los números grandes engañan. | Vista cenital total | 34.2 digital-glitch-subtle |
| 36.0–37.8 s | · | Órbita final | 36.0 move-spin |
| 37.8–39.6 s | ¿Cuánto es mil millones? | Vuelta a la barra de 1.000 s (bucle) | 37.9 reverse-whoosh-medium-soft |

**Música sugerida:** D *"airy nature documentary ambient, soft pads, gentle plucks, wide reverb, 85 bpm, instrumental"* · E *"pulsing heartbeat electronic, tight kick on every beat, red-hot synth stabs, 72 bpm, instrumental"* · F *"cinematic minimal tech, deep sub swells, glitchy ticks, steady build, 90 bpm, instrumental"*
