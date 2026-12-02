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
