# Estilos visuales por tipo de curiosidad (prompts del dueño)
Cuando pida un vídeo de una de estas temáticas, aplicar SU estilo y prompt (además de las reglas generales de CLAUDE.md).

## 2026-12-05 — ESTILO FIJO POR TIPO (Lemo-Opuscar, elegido por él)
Un estilo fijo para cada tipo, para que los vídeos de una misma categoría se reconozcan. Guía de cada estilo:
`~/lemo-opuscar/styles/<carpeta>/STYLE.md` (+ `DIRECTOR.md`), aplicada en nuestra escena de Remotion. Los prompts de abajo siguen valiendo para el tono.
| Tipo de curiosidad | Estilo | Carpeta |
|---|---|---|
| Lugares extremos y naturaleza | Isla low-poly 3D | `lowpoly-island` (vídeo 20 Surtsey) |
| Historia y misterios reales | Expediente con puntos de imprenta | `halftone-dossier` |
| Cuerpo y mente | Ilustración científica a lápiz de color | `colored-pencil` |
| Espacio y ciencia | Viaje de escala | `flat-space-explainer` |
| ¿Y si…? (hipótesis) | Gente en isométrico | `isometric-picture-book` |
Al proponer otros estilos, mandar siempre una imagen de cada uno (sus `poster.jpg`).

## 1. Historia, misterios y sucesos históricos — estilo documental / Vox
Actúa como un director de documentales y motion designer especializado en contenido histórico de alto impacto.
Diseña la estructura visual y el estilo estético para un vídeo corto sobre el suceso histórico. Reglas:
- ESTILO VISUAL: reportaje editorial e investigativo. Recortes de periódicos antiguos texturizados, mapas geográficos oscuros con
  líneas de ruta luminosas conectando puntos clave, y líneas de tiempo cronológicas animadas.
- ILUMINACIÓN Y PALETA: sepia oscuro, azul medianoche, contrastes con luz cálida de lámpara o destellos amarillos para resaltar
  documentos o rostros.
- MOVIMIENTO: cámara siempre en movimiento (paneos lentos sobre mapas o fotografías); subtítulos dinámicos sans-serif limpia con
  palabras clave en amarillo o blanco brillante.

## 2. Espacio, ciencia y astronomía — estilo 3D / Three.js
Base técnica: `anim/src/AbejasTres.tsx` (React Three Fiber en Remotion, render con `--gl=swangle`).
Actúa como un desarrollador gráfico 3D y experto en visualización espacial (estilo canal de ciencia avanzado). Reglas:
- ESTILO VISUAL: entorno espacial 3D minimalista y envolvente. Planetas con texturas y anillos detallados, órbitas elípticas
  luminosas, escalas de tamaño comparativas y campos de estrellas sutiles al fondo.
- ILUMINACIÓN: luz direccional dura que simule el Sol, sombras marcadas en planetas o naves, glow en líneas de energía o datos.
- MOVIMIENTO: cámara en órbita constante o acercamiento suave (zoom hacia el fenómeno); subtítulos limpios y futuristas.

## 3. Cuerpo humano, biología y curiosidades del mundo — estilo Kurzgesagt / vectorial complejo
Base técnica: formato SVG del canal (`anim/src/vec/arte.tsx`, `canal/biblia_estilo.md`, referencia `BostezoSVG.tsx`).
Actúa como un animador senior de motion graphics de divulgación científica estilo Kurzgesagt. Reglas:
- ESTILO ARTÍSTICO: flat design vectorial complejo y pulido. CERO contornos negros (sin strokes); formas definidas por sombras
  vectoriales suaves y degradados radiales profundos.
- PALETA: vibrante pero sofisticada: púrpuras oscuros, rosas neón, azules eléctricos y verdes biológicos; atmósfera inmersiva.
- DINÁMICA: todo elemento principal (células, órganos, objetos, personajes) con animación orgánica continua (latido, flotación,
  parpadeo) e integrado en el fondo con sombras proyectadas.

## 4. ¿Qué pasaría si…? (escenarios hipotéticos extremos) — estilo What If / Kurzgesagt
Base técnica: formato SVG del canal + `shake`/punch de `anim/src/lib/motion.tsx`.
Actúa como un director de animación y diseñador visual especializado en escenarios hipotéticos y física extrema. Reglas:
- ESTILO VISUAL: ilustración vectorial dramática de alto impacto: ondas expansivas, grietas luminosas, cambios bruscos de clima o
  escala, partículas de destrucción/energía en movimiento constante.
- PALETA Y ATMÓSFERA: empezar con tonos cotidianos y transformar progresivamente hacia colores de alerta (rojos intensos, naranjas
  volcánicos o azules eléctricos) según escala el escenario. Sin contornos negros.
- DINÁMICA: camera shake en los impactos y zooms rápidos para mostrar consecuencias a escala global o microscópica.

## 5. Animales y naturaleza — flat design orgánico
Base técnica: formato SVG del canal (`anim/src/vec/arte.tsx`, `Motes`, `Grain`).
Actúa como un ilustrador y animador de naturaleza salvaje especializado en diseño vectorial orgánico y limpio. Reglas:
- ESTILO ARTÍSTICO: flat design orgánico con grano suave, luz ambiental filtrada (rayos bajo el agua o entre árboles) y formas
  fluidas sin contornos negros.
- PALETA: tonos naturales vibrantes (verdes selva profundos, azules abisales, amarillos cálidos o bioluminiscencia si es fauna
  nocturna/marina).
- MOVIMIENTO: el entorno respira (hojas que se mecen, burbujas que suben, corrientes de aire) y el animal se mueve en bucle natural
  (parpadeo, respiración, desplazamiento fluido), integrado con sombras en su hábitat.

## 6. Psicología y mente — minimalismo surrealista simbólico
Base técnica: formato SVG del canal (`MorphBridge`, fundidos y desenfoques de `anim/src/lib/motion.tsx`).
Actúa como un diseñador de motion graphics especializado en psicología, neurociencia y conceptos abstractos de la mente. Reglas:
- ESTILO VISUAL: minimalismo surrealista y simbólico en SVG puro: metáforas limpias (laberintos geométricos, siluetas humanas con
  conexiones luminosas, espejos, engranajes mentales, ondas cerebrales fluidas).
- PALETA: fondos oscuros (índigo profundo o gris pizarra) con acentos en violeta neón, cian y coral suave. Cero contornos negros.
- MOVIMIENTO: transiciones hipnóticas y suaves (morphing entre formas, bucles infinitos, desenfoque de profundidad) al ritmo
  reflexivo de la narración.

## 7. Tecnología e internet — UI motion graphics / dark mode
Base técnica: formato SVG del canal (contadores `Big`/`Count`, `EASE.out` enérgico de `anim/src/lib/motion.tsx`).
Actúa como un diseñador UI/UX y animador especializado en visualización de datos, algoritmos e internet. Reglas:
- ESTILO VISUAL: interfaz futurista limpia (UI motion graphics) con redes de nodos, flujos de datos, ventanas minimalistas
  flotantes y gráficos vectoriales de alta precisión.
- PALETA: dark mode profesional: fondo negro carbón o azul marino muy oscuro, con líneas de código, circuitos y resaltados en
  verde ciber, azul eléctrico y blanco puro.
- MOVIMIENTO: animaciones rápidas y precisas (cubic-bezier enérgicas), contadores que suben a toda velocidad, barras de carga y
  conexiones de red que se iluminan en cadena.

## 8. Comida y química cotidiana — vectorial apetecible con zoom microscópico
Base técnica: formato SVG del canal (transición `zoomThrough` para entrar al nivel molecular).
Actúa como un divulgador científico y diseñador gráfico especializado en química cotidiana y gastronomía microscópica. Reglas:
- ESTILO VISUAL: ilustración vectorial limpia con "zoom microscópico": el alimento apetecible y pulido, y luego transiciones
  hacia su interior (moléculas, burbujas, reacciones térmicas, estructuras celulares estilizadas).
- PALETA: cálida, saturada y vibrante (dorados, rojos intensos, verdes frescos) sobre fondos limpios con degradados suaves,
  sin contornos negros.
- MOVIMIENTO: efervescencia, vapor que sube suave, moléculas que rebotan con elasticidad y zooms fluidos del objeto entero al
  nivel molecular.

## 9. Récords y escalas (lo más grande, pequeño o rápido) — infografía comparativa
Base técnica: formato SVG del canal (zoom de `Lienzo` en negativo para el zoom-out, `blur` de `Shot` para las estelas).
Actúa como un experto en infografías animadas y visualización comparativa de escalas y récords extremos. Reglas:
- ESTILO VISUAL: infografía de alto impacto centrada en la proporción: siluetas de referencia (humano, autobús, la Tierra) junto
  al objeto gigante o diminuto, reglas métricas, líneas de medición dinámicas y marcadores de velocidad.
- PALETA: fondos neutros o degradados limpios que no distraigan + UN acento muy llamativo (naranja neón o amarillo brillante)
  para el elemento que rompe el récord. Sin contornos negros.
- MOVIMIENTO: zoom out continuo ("infinito") para revelar tamaños colosales, o barridos horizontales rapidísimos con estelas
  (motion blur) para mostrar velocidad.

## 10. Miedo y casos reales — estilo oscuro / misterio inquietante (noir minimalista)
Base técnica: formato SVG del canal (niebla de `vec/barco.tsx`, grano más alto, transición `fade`, subtítulos sin rebote).
Actúa como un director de arte especializado en misterio, suspense y casos reales inquietantes (documental oscuro / thriller
minimalista). Reglas:
- ESTILO VISUAL: noir minimalista con vectores atmosféricos: siluetas a contraluz, niebla volumétrica sutil, luz de linterna o
  foco aislado, grano cinematográfico y archivos/mapas oscurecidos.
- PALETA: fría y sombría: negros profundos, gris humo, azul noche y UN único color de tensión (rojo sangre apagado o blanco frío)
  para los puntos focales. Nada de caricaturas coloridas.
- MOVIMIENTO: cámara lenta y tensa (acercamientos graduales a una silueta o pista), parpadeos sutiles de luz, sombras que se
  alargan y subtítulos limpios con apariciones secas y precisas.
