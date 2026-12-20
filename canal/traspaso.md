# Traspaso para una sesión en el PC del dueño (Windows, con tarjeta gráfica)

Lee primero `CLAUDE.md` y `canal/plantilla_guion.md`. Resumen de lo que no está escrito en otro sitio:

- **Responder en español y en 2 líneas como máximo.** El dueño trabaja desde el móvil.
- **Voz:** la genera él en ElevenLabs (Dan, Multilingual v2, Speed 1.0). Se le manda el guion y él manda el audio.
  ~160 palabras ≈ 55–64 s; si el vídeo queda por debajo de 61 s, alargar las pausas entre escenas (`anim_datos.py` con un margen de 0,5–0,7).
- **Estilo actual (vídeos 18 y 19):** ilustración cinematográfica 2.5D en SVG con capas, paralaje y desenfoque, y subtítulos grandes
  centrados con cambio de color instantáneo. Piezas en `anim/src/lib/cine.tsx`; ejemplos en `anim/src/AgujerosSVG.tsx` y `anim/src/DanakilSVG.tsx`.
- **Portada SIEMPRE** con cada vídeo (`Portada` en lib/cine.tsx → `videos/NN/portada.jpg`).
- **Temas:** variados (miedo real, tecnología, lugares del mundo, historia, animales, cuerpo, espacio…); `/tendencias` da 5 de
  temáticas distintas (máximo 1 de espacio).
- **HECHO (2026-12-05):** el 3D low-poly es ya el flujo fijo (ver «FLUJO DEFINITIVO» en CLAUDE.md). Antes estaba pendiente probar un estilo **3D low-poly** (referencia: Reel con pista de aterrizaje al atardecer, cientos de soldados simples
  en formación, avión de carga que abre la rampa, cámara que vuela, ciudad de bloques de noche, subtítulos palabra a palabra arriba).
  Hacerlo con Three.js dentro de Remotion (`@remotion/three`), con InstancedMesh, niebla y cielo en degradado, y renderizarlo en ESTE PC
  con la GPU (`npx remotion render … --gl=angle`). Empezar con una prueba de 10 s. Nada de copiar ese vídeo: escenas propias de cada tema.
- **Skills:** las de la carpeta `canal/archivo/skills_globales/` (tendencias, viral-hooks, viral-captions-and-ctas) se copian a `~/.claude/skills/`.
  `setup.sh` es para Linux: en Windows, instalar solo lo necesario (`cd anim && npm install`).
- Audios, música y vídeos no están en git (los tiene el dueño en Descargas o hay que regenerarlos).
- Rama de trabajo: `ccr-9f029fcc-bx6tti`. Hacer commit y push al terminar.
