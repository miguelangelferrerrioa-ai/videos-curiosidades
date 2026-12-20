# Estilo de los vídeos largos: documental moderno y dinámico (aprobado por el dueño el 2026-12-20)

- **Tono:** cercano, ágil, inteligente y con ritmo de documental actual. Nada de sonar a enciclopedia ni a «top 20» genérico.
- **Ritmo y retención:** micro-ganchos cada ~45–60 s; alternar momentos ágiles con pausas de tensión; cerrar cada bloque con una conclusión o un giro claro.
- **Formato:** Remotion 2560×1440 a 24 fps.
- **Paleta fija:** fondo `#0B1220` · texto principal `#F8FAFC` · secundario `#94A3B8` · acento principal `#F59E0B` (ámbar, palabra clave y cifras) · acento secundario `#38BDF8` (azul cielo, años y etiquetas).
- **Tipografía:** Montserrat 800 (títulos y subtítulos) y 600 (texto secundario). Rótulo (kicker) arriba a la izquierda con barra ámbar, subtítulo abajo centrado, barra de progreso en el borde inferior.
- **Visuales:** priorizar comparaciones de escala, mapas, líneas de tiempo y diagramas claros frente a fondos decorativos vacíos.

## Piezas listas (`anim/src/lib/doc.tsx`, ejemplos en `anim/src/EstiloDoc.tsx`)
`Marco` (base) · `Gancho` (cifra enorme + frase) · `Escala` (1 grande frente a n pequeños) · `Mapa` (puntos con nombre y año, `lado`/`dy` para evitar solapes) ·
`Tiempo` (2–5 eventos con tarjetas alternas) · `Amb` (palabra clave en ámbar). Todas reciben los datos por props; `progreso` (0–1) pinta la barra inferior.
Vista previa: `cd anim && npx remotion still src/index.ts DocMapa salida.png --gl=angle` (también `DocGancho`, `DocEscala`, `DocTiempo`).

## Cómo usarlo
Los planos que no sean escena de Blender (datos, comparaciones, mapas, líneas de tiempo) se hacen con estas piezas. Las escenas de Blender se mantienen
(estilo único del canal); el color de los rótulos y subtítulos encima sigue esta paleta. Primer uso: siguiente vídeo largo (el 35 ya está cerrado).
