# Vídeos de curiosidades — instrucciones para Claude

Canal de vídeos cortos verticales (YouTube Shorts / TikTok / Reels) de curiosidades en español, con narrador en off.
El dueño trabaja **desde el móvil**: responder siempre en español, **máximo 2 líneas** (tiene pocos tokens). Él da una idea; Claude hace el resto.
PC Windows con RTX 2060: Blender y Remotion aquí; música en Colab y voz en ElevenLabs (Dan, Speed 1.0, la graba él).

## Normas fijas
- **Sin temas repetidos:** antes de proponer o escribir, `python motor/tema_repetido.py <palabras>`; al terminar, apuntar en `canal/temas.md`.
- **Tema poco visto** (nada básico ni muy hecho; `/tendencias` solo como señal). Datos comprobados con WebSearch, fuentes en `guion.md`.
- **Canal anónimo:** nunca vincular teléfono, contactos ni nada que lo identifique. Nunca escribir contraseñas ni claves: las pone él.
- **Estilo único:** 3D realista y oscuro en Blender (cámara documental), sin preguntar estilo. Render 1080p vertical (largos: 2K).
- **Entregado = programado:** al mandar vídeo + portada + `publicar.md` ya está subido; él publica y programa. Cada Short, 3 tarjetas (`NN_tema`).
- **Portadas:** fondo #0B1220, contraluz y el ojo del canal integrado donde tenga sentido en la escena (nunca al azar ni en una esquina). Acento fijo por categoría (ojo, contraluz y cifra): largos y sus Shorts morado #A78BFA · POV naranja #F59E0B · curiosidades cortas cian #38BDF8.
- Leer `canal/mapa.md` primero (dónde está cada cosa) y `canal/aprendizajes.md` (retención) antes de escribir un guion.

## Flujo de un vídeo (detalle en `canal/flujo.md`, leer solo al hacerlo)
1. Tema (4 opciones con AskUserQuestion) → 2. Guion (`canal/plantilla_guion.md`, ~170 palabras, `plan.json` + `NN-tema_voz.txt`)
→ 3. Voz y tiempos (`motor/alinear_whisper.py`) → 4. Escena en Blender + montaje en Remotion (`anim/`)
→ 5. Música (Colab, `motor/celdas.py`) → 6. Mezcla (`motor/anim_audio.py`) → 7. Render y portada → 8. Entregar, `canal/temas.md`, commit + push.
Vídeos largos: modo híbrido (`motor/presupuesto.py`, `motor/render_hibrido.py`) y estilo documental en `canal/estilo_largos.md` (piezas en `anim/src/lib/doc.tsx`). Pruebas en borrador; final solo tras su sí.

## Skills (`.claude/skills`)
`short-form-video-script` (guion), `youtube-seo` (título/descripción), `portada-youtube-3d` (portada), `elevenlabs-remotion-sync`
(voz + subtítulos), `blender-modeling` / `-materials` / `-animation` (escenas). Remotion y `tendencias`/`viral-*` van globales.

## Carpetas
`videos/NN-tema/` (cada vídeo) · `anim/` (Remotion) · `motor/` (scripts) · `canal/` (guías; `canal/archivo/` = obsoleto).
