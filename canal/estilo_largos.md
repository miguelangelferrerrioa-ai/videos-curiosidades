# Estilo de los vídeos largos: documental moderno y dinámico (aprobado por el dueño el 2026-12-20)

> **Identidad común, adaptada a cada nicho (él, 2026-12-20):** la paleta (#0B1220, #F8FAFC, #94A3B8, ámbar #F59E0B, cian #38BDF8), Montserrat 800/600 y el subtítulo con la clave en ámbar van en TODOS los vídeos.
> Las piezas documentales completas (mapas, líneas de tiempo, escalas) y las transiciones son de los largos; curiosidades cortas: rótulos, cifras y subtítulos con esta paleta sobre el 3D de Blender; POV: solo subtítulos/rótulos con esta paleta, sin gráficos que rompan la ficción.

- **Tono:** cercano, ágil, inteligente y con ritmo de documental actual. Nada de sonar a enciclopedia ni a «top 20» genérico.
- **Ritmo y retención:** micro-ganchos cada ~45–60 s; alternar momentos ágiles con pausas de tensión; cerrar cada bloque con una conclusión o un giro claro.
- **Formato:** Remotion 2560×1440 a 24 fps.
- **Paleta fija:** fondo `#0B1220` · texto principal `#F8FAFC` · secundario `#94A3B8` · acento principal `#F59E0B` (ámbar, palabra clave y cifras) · acento secundario `#38BDF8` (azul cielo, años y etiquetas).
- **Tipografía:** Montserrat 800 (títulos y subtítulos) y 600 (texto secundario). Rótulo (kicker) arriba a la izquierda con barra ámbar, subtítulo abajo centrado, barra de progreso en el borde inferior.
- **Visuales:** priorizar comparaciones de escala, mapas, líneas de tiempo y diagramas claros frente a fondos decorativos vacíos.

## Piezas listas y ANIMADAS (`anim/src/lib/doc.tsx`, ejemplos en `anim/src/EstiloDoc.tsx`)
**Nada estático (él, 2026-12-20: «animaciones de verdad, no simples cortes»):** cámara con empuje lento, partículas, subtítulo palabra a palabra,
cifras que cuentan, mapa con zoom y chinchetas que caen, línea de tiempo que se dibuja. Cada pieza arranca en su frame 0: envolver en `<Sequence from=…>`.
Clip de referencia con todo unido: composición `DocReel` en `anim/src/Transiciones.tsx`.
`Marco` (base) · `Gancho` (cifra enorme + frase) · `Escala` (1 grande frente a n pequeños) · `Mapa` (puntos con nombre y año, `lado`/`dy` para evitar solapes) ·
`Tiempo` (2–5 eventos con tarjetas alternas) · `Amb` (palabra clave en ámbar). Todas reciben los datos por props; `progreso` (0–1) pinta la barra inferior.
Vista previa: `cd anim && npx remotion still src/index.ts DocMapa salida.png --gl=angle` (también `DocGancho`, `DocEscala`, `DocTiempo`).

## Cómo usarlo
Los planos que no sean escena de Blender (datos, comparaciones, mapas, líneas de tiempo) se hacen con estas piezas. Las escenas de Blender se mantienen
(estilo único del canal); el color de los rótulos y subtítulos encima sigue esta paleta. Primer uso: siguiente vídeo largo (el 35 ya está cerrado).

## Transiciones (aprobadas para probar el 2026-12-20; código en `anim/src/Transiciones.tsx`)
- Entre 6 y 12 frames a 24 fps (nunca más de 0,8 s). Prohibidos: fundidos a negro/blanco genéricos, giros 3D baratos y cortes secos repetitivos.
- Orden de preferencia: 1) **match cut** (un círculo/línea conecta dos escenas, p. ej. el Sol que se convierte en el punto de la línea de tiempo) ·
  2) **whip pan** lateral con freno `spring` (damping 200, sin rebote) y leve desenfoque · 3) **cortina de dato** (banda ámbar en diagonal con el número y título del bloque) ·
  4) **J-cut** (el audio del bloque siguiente entra 12 frames antes que la imagen).
- Vista previa: `npx remotion render src/index.ts TrMatchCut|TrWhipPan|TrCortina|TrJCut salida.mp4 --scale=0.5`.

## Avatar del canal: el ojo (aprobado el 2026-12-20; `anim/src/lib/ojo.tsx`, prueba `OjoReel` en `anim/src/OjoDemo.tsx`)
- Ojo metálico con iris en espiral, sacado de la foto de perfil (capas en `anim/src/ojo/`: `perfil.png`, `iris.png`, `nucleo.png`).
- **Puntual, nunca fijo:** 2–4 s en micro-ganchos, preguntas clave y transiciones (entrar por el iris a la escena siguiente).
- Animación: nace de una línea de luz y se abre (8 frames), parpadeos de 5 frames, espiral que gira con el ritmo de la voz (`ritmoVoz`; cambiar por la
  envolvente del audio real), brillo interno **cian `#38BDF8`** para datos/ciencia y **ámbar `#F59E0B`** para giros/sorpresas.
- Uso: `<Ojo f={frame} size={1000} color={OJO_CYAN} entra={4} sale={64} parpadeos={[36]}/>`.
- Por nicho: **largos sí**; curiosidades cortas solo si encaja (un micro-gancho); **series POV no**.


## Acento de portada por categoría (regla del dueño, 2026-12-21)
El acento colorea el ojo del canal, el contraluz y la cifra o palabra clave.
- Largos y los Shorts sacados de ellos: morado #A78BFA.
- POV: naranja #F59E0B.
- Curiosidades cortas: cian #38BDF8.

El ojo va integrado en un sitio con sentido dentro de la escena (en la ventana del microondas, como moho en la placa de Petri…), nunca al azar ni en una esquina.
