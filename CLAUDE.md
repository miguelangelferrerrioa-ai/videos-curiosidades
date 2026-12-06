# Vídeos de curiosidades — instrucciones para Claude

Canal de vídeos cortos verticales (TikTok / Reels / Shorts) de curiosidades, en español, con narrador en off.
El dueño trabaja **desde el móvil**: responder siempre en español, **máximo 2 líneas por respuesta** (tiene pocos tokens). Él da una idea; Claude hace el resto.

## Al empezar una sesión
`./setup.sh && ./setup.sh voz` en segundo plano (~10 min): entorno de Python, Node (mapas), 614 efectos CC0, skills (yt-script,
yt-viral, yt-package, yt-seo, earshot, verification-before-completion, systematic-debugging, caveman) y Whisper + earshot
(`.venv-voz`, para partir la voz de ElevenLabs y escuchar el audio). Copia `canal/voice.md`.

## ⭐⭐ FLUJO DEFINITIVO (desde 2026-12-05): 3D low-poly en su PC Windows — SIEMPRE así
Él lo fijó con el vídeo 20 (`videos/20-surtsey`, `anim/src/SurtseyTres.tsx` = plantilla de referencia). Máquina: Windows, RTX 2060.
1. **Leer `canal/aprendizajes.md` y aplicarlo.** **Tema poco visto** (nada de lo básico ni lo que ya ha hecho mucha gente; `/tendencias` solo como señal) → 4 opciones con
   AskUserQuestion; él elige. Datos comprobados con WebSearch y fuentes en `guion.md`.
2. **Guion** (`canal/plantilla_guion.md`): ~170 palabras (Dan a 1.0 → 65–68 s), gancho fuerte, cierre con pregunta abierta sin bucle.
   `plan.json` (`frases` con say/show/clave, `musica`, `anim_sfx`) + `voz.txt` (texto de `say` seguido) → mandárselo con SendUserFile.
3. **Voz:** él la hace en ElevenLabs (Dan, Multilingual v2, Speed 1.0) y la deja en Descargas → `voz_eleven/narracion.mp3`.
   Tiempos por palabra: whisper.cpp (`C:/Users/migue/whisper.cpp/main.exe -m ggml-medium.bin -l es -ml 1 -sow -oj` sobre wav 16 kHz)
   alineados 1:1 con las palabras de `show` → `anim/src/<nombre>.json` (`frases[].words`, `audio`). Todo en uno:
   `python motor/alinear_whisper.py videos/NN videos/NN/voz_eleven/narracion.mp3` (sin el mp3: tiempos provisionales para montar antes).
4. **Escena 3D** (`anim/src/<Nombre>Tres.tsx`, Three.js con `@remotion/three`): un mundo continuo que cambia de estado con la historia,
   cámara que vuela entre escenas, cielo en degradado, niebla, luces y sombras que cambian por escena, miles de objetos con InstancedMesh,
   subtítulos palabra a palabra arriba (clave en amarillo #FFD23F) y cifras grandes abajo. Fotograma 0 lleno.
   **Estilos (desde 2026-12-05):** librería Lemo-Opuscar en `~/lemo-opuscar` (skill `lemo-opuscar` en ~/.claude/skills). Para cada
   vídeo, **PREGUNTARLE el estilo** (él lo pidió el 2026-12-06): 3–4 opciones con AskUserQuestion, la del tipo de curiosidad
   (`canal/estilos_por_tipo.md`) como recomendada, y mandarle antes con SendUserFile una imagen/collage de cada opción.
   Leer su `STYLE.md` y `~/lemo-opuscar/DIRECTOR.md` (ritmo, cámara, sonido, autocomprobaciones) y aplicarlos en NUESTRA escena de
   Remotion: no se usa su render. Licencia: los vídeos que hagamos son nuestros (también los monetizados); sus guías no se republican. Revisar un fotograma de
   cada escena y corregir antes de renderizar: `cd anim && node hoja.mjs <Id> ../videos/NN/pruebas 0.4 <seg1> <seg2> …` (muchos de una vez).
5. **Música** en Colab, por el navegador de la app: `python3 motor/celdas.py videos/NN fase1` (con `timeline.json` {"total": s} para
   la duración; quitar los \r) → pegar la celda codificada en base64 dentro de `get_ipython().run_cell(...)` (escrita tal cual, el
   editor la estropea) → GPU T4 → él acepta el acceso a Drive → él baja el zip de Drive a Descargas → `musica/`.
6. **Mezcla:** `anim_sfx` (golpes en las cifras y revelaciones, clics en los rótulos; `eventos`/`series`/`silencios` para sonidos
   concretos, ver cabecera del script) + `python3 motor/anim_audio.py videos/NN` → `anim/public/<nombre>/mezcla.wav`.
7. **Render 1080p** (él lo pidió el 2026-12-05: «siempre en 1080p, no hace falta 4K»): `npx remotion render src/index.ts <Id>
   ../videos/NN/final_anim.mp4 --gl=angle --concurrency=4 --crf=18` y comprobar con ffprobe (1080×1920 + audio). Para no esperar a Colab: renderizar con `--muted` mientras se hace la música y
   luego unir la mezcla con ffmpeg (`-c:v copy -c:a aac`). Si pasa de 30 MB, recomprimir para su móvil. **Portada** `<Nombre>Portada` → `portada.jpg`.
8. **Entregar** (y publicar según `canal/publicacion.md`): SendUserFile (vídeo 1080 + portada), `publicar.md`, fila en `canal/temas.md`, commit + push.
**Blender 5.3** (instalado 2026-12-06, `C:/Program Files/Blender Foundation/Blender 5.3/blender.exe`): para vídeos 3D (lugares, espacio)
se puede renderizar la escena en Blender sin ventana (`blender -b -P script.py -- …`, ejemplo `motor/blender_prueba.py`) con la RTX 2060
(OptiX) y montar subtítulos/sonido en Remotion. EEVEE ≈ 1 s/fotograma, Cycles 64 muestras ≈ 5 s; usar vista «Standard» (AgX lava los colores).
Herramientas del PC: Python 3.12 (winget; `~/bin/python3` para Git Bash), ffmpeg en `anim/node_modules/@remotion/compositor-win32-x64-msvc/`.

## FORMATO ANTERIOR (2026-11-25 a 12-04): animación vectorial SVG en Remotion — solo como respaldo
Referencia: `videos/05-bostezo` → `anim/src/BostezoSVG.tsx`. Estilo @1mdatos / @NEXO.sciences:
0. **Todo guion sigue `canal/plantilla_guion.md`** (61–65 s, voz grave cinematográfica, gancho 0–3 s, giros cada 4–6 s, cierre abierto,
   fondo temático distinto por escena con Ken Burns y desenfoque, subtítulos de 1–3 palabras en amarillo/blanco, SFX al segundo).
1. Temas (`/tendencias`, variados, no solo espacio) → guion escena por escena (`videos/NN/guion.md`: tiempo, visual, voz, palabra clave),
   **MÍNIMO 60 s** (él lo exige; ~185 palabras con Dan a 1.2 → 62–66 s), gancho fuerte en 3 s y cierre SIN bucle (nunca repetir la frase del gancho): pregunta abierta o reflexión nueva que invite a comentar. **Fotograma 0 lleno** (protagonista ya en pantalla, `inT="none"`,
   nada de fundidos desde negro): en el 05 la portada/primer fotograma salió vacío y solo el 45 % se quedó a verlo (meta: >70 %). `plan.json`: `frases` con `say`, `show`, `clave` y `color`; `musica`.
2. Ilustraciones **100 % SVG en línea** (`anim/src/vec/arte.tsx`: Persona, Cabeza que bosteza, Perro, Cerebro, CabezaPerfil, Movil,
   Termometro, fondos Metro/Noche/Salon/Abstracto…). Ampliar esa librería con lo que pida cada tema. NADA de imágenes de SDXL ni recortes.
   Reglas visuales: `canal/biblia_estilo.md` (sin contornos negros, paleta nocturna, sombras de contacto, grano).
   **Fondos: nunca estáticos ni repetidos**; cada escena con su fondo temático (columna «Fondo» en el guion) y Ken Burns lento en capa propia.
3. Movimiento: `anim/src/lib/motion.tsx` (nada quieto, easing, transiciones whip/fade/zoomThrough, punch en palabras clave).
   Subtítulos: `anim/src/lib/captions.tsx` (grupos de 2–3 palabras arriba, clave en color al pronunciarse).
4. Colab: solo la **música** (`python3 motor/celdas.py videos/NN fase1` con `"imagenes": []`; ¡GPU T4 activada!). Voz: **Dan a Speed 1.0** (él lo eligió el 2026-11-30;
   ~180 palabras → ~70 s), sin acelerar.
   Monetizar con ElevenLabs exige plan de pago (Starter o superior), sea cual sea la voz.
5. `partir_narracion.py` → `.venv/bin/python motor/anim_datos.py videos/NN 0.42` (tiempos en `anim/src/<nombre>.json`) →
   componente `anim/src/<Nombre>SVG.tsx` registrado en `anim/src/Root.tsx` → fotogramas de prueba con `npx remotion still`
   (de uno en uno: en paralelo se queda sin memoria) → `anim_sfx` en plan.json + `.venv-voz/bin/python motor/anim_audio.py videos/NN`
   → `npx remotion render src/index.ts <Id> out.mp4 --browser-executable=/opt/pw-browsers/chromium --concurrency=2` + ffmpeg con
   `mezcla_anim.wav` → `videos/NN/final_anim.mp4`. Revisar tira de fotogramas y loudness antes de mandar.
6. **Portada SIEMPRE** (él la pide con cada vídeo): composición `<Nombre>Portada` (`Portada` de `anim/src/lib/cine.tsx`: escena más
   vistosa + titular enorme de 2 líneas = texto de portada de `publicar.md`) → `npx remotion still … --jpeg-quality=92` →
   `videos/NN/portada.jpg` (1080×1920) y mandarla con SendUserFile junto al vídeo.
El flujo antiguo de abajo (imágenes SDXL + motor/render.js) queda solo como respaldo.

## Flujo antiguo (respaldo): imágenes SDXL + render.js — objetivo ~1 h, él solo pega 2 celdas y genera la voz en ElevenLabs
0. **Temas** — SIEMPRE que diga "nuevo vídeo" (aunque traiga tema): skill `/tendencias` (`motor/tendencias.py`, datos reales de
   YouTube + noticias con WebSearch) → 5 propuestas con su evidencia. Él elige; anotarla en `canal/temas.md`.
1. **Guion** — gancho con `/viral-hooks` (lote de 6–10 en 3 capas; elegir yo el mejor), resto con `/yt-script` y `canal/voice.md`.
   **61–65 s** (~215 palabras): TikTok solo paga vídeos de más de 1 minuto. Frases cortas, datos comprobados con fuentes.
   `say` (números en letra, para la voz) y `show` (cifras, para subtítulos).
2. **Plan** — `videos/NN-tema/plan.json` (copiar la estructura de `videos/03-voyager/plan.json`, el más completo):
   - `imagenes`: ~18–20 prompts en inglés para SDXL, 2 semillas cada uno; planos variados, nada de texto. **Estilo gráfico SIEMPRE 3D animado estilizado** (`canal/estilo.md`); si salen personas, en ese mismo estilo 3D. Modo animación (Remotion, `anim/`): seguir `canal/biblia_estilo.md`.
     `mov` opcional (movimiento explícito para los clips, en inglés).
   - `frases`: `say`, `show`, `planos` (1–3 imágenes, cortes cada 2–3 s), `textos` (cifras grandes: `t` = fracción de la frase,
     `hasta`, `pos`, `tam`, `color`, `contar`, `golpe`, `flash`; 4–6 `golpe` en todo el vídeo) y `sfx` (ver abajo).
   - `mapa` (opcional, en una frase): globo con países reales sobre la imagen oscurecida (lanzamientos, meteoritos, eclipses…).
     `vuela`: `[lon, lat, zoom]` por los que pasa la cámara (zoom 1 = globo entero, 3 = un país; un solo punto = gira despacio);
     `ruta`: `[[lon, lat], …]` dibujada entre `ruta_t` (`[0.15, 0.85]`); `marcas`: `[{"en": [lon, lat], "texto": "…", "t": 0.6}]`;
     `t`/`hasta`: fracción de la frase; `frases`: cuántas dura. Coordenadas: buscarlas, nunca inventarlas.
   - `sfx` (por frase): `[{"id": "glitch/dropout", "t": 0.6, "g": 0.5}]` (el pico cae en esa fracción de la frase). Ids: 252 del
     banco de earshot (`earshot sfx list`; `dur`/`pitch` opcionales) y 614 CC0 (`motor/sfx/cc0/indice.txt`, `cc0:…`). Elegirlos
     por lo que dice la frase, escucharlos antes con `earshot describe`, y que no tapen palabras clave (Whisper sobre `mezcla.wav`).
   - `camara`: por imagen `[movimiento, partículas, calor]` (push pull orbitL orbitR crane rush drift spin;
     embers ash dust acid bubbles sparks none; calor 0–1).
   - `musica`: `{"prompt": "…en inglés, instrumental…", "bpm": 100, "seed": 7}`; tras elegir, `"elegida": "m_0"`.
3. **Celda fase1** — `python3 motor/celdas.py videos/NN-tema fase1` → `celda_fase1.txt`; mandársela COMPLETA en un bloque de código
   (Colab → Entorno de ejecución → T4 GPU; ~25 min). Imágenes + mapas de profundidad + 2 músicas (ACE-Step 1.5, MIT). Guarda en su
   Drive (`Mi unidad/videos-curiosidades/<nombre>/`) y, si Colab se corta, al volver a ejecutar sigue donde iba. Me pasa
   `<nombre>_fase1.zip`. Las celdas van SIN sangrías (el editor del móvil las rompe).
4. **Voz (a la vez)** — él la genera en **ElevenLabs** (plan de pago: el gratis no permite monetizar). **Voz del canal (elegida
   2026-11-22):** estilo de su referencia (`canal/voz_ref/voz_canal.wav`, no se sube): hombre joven de España, tono medio-grave
   (~120 Hz), cercano, rápido (~3,5 palabras/s), seguro y algo pícaro, pausas antes de revelar. Voz: **Dan - Upbeat Dynamic and
   Friendly** (biblioteca ElevenLabs; a Speed 1.0 va a ~2,4 p/s → acelerar hasta ~3,5 p/s como la referencia),
   Multilingual v2, Speed ~1.15–1.2, **guion entero de una vez** (mandarle el texto de `say` seguido). Guardarla en
   `videos/NN-tema/voz_eleven/narracion.wav` y `HF_HUB_DISABLE_XET=1 .venv-voz/bin/python motor/partir_narracion.py videos/NN-tema
   videos/NN-tema/voz_eleven/narracion.wav` → `voz/vo_XX.wav` + `voz/palabras.json` (subtítulos y efectos al milisegundo).
   Sin ElevenLabs: `motor/voz_local.py` (Chatterbox en CPU, suena más a IA). Cambiar de voz sin tocar el montaje: guardar la vieja
   en `voz_A/` y `python motor/igualar_ritmo.py videos/NN-tema videos/NN-tema/voz_A`.
5. **Elegir (yo, sin preguntarle)** — descomprimir el zip en la carpeta del vídeo, `python3 motor/hojas.py videos/NN-tema`, mirar las
   hojas y poner en `elegidas` la mejor semilla de cada prompt (`"a03": "a03_20"`); descartar texto, deformaciones, planetas que
   parecen otros. Música: `earshot describe` + curva de volumen; la que suba en el clímax.
6. **Clips (opcional)** — `python3 motor/celdas.py videos/NN-tema clips` → imagen a vídeo (LTX-Video 2B) SOLO de planos clave
   (gancho, golpes, cierre; máx. 6, o `"clips": [...]`). **Lección (vídeo 03):** LTX 2B apenas mueve escenas espaciales estáticas
   y a veces se funde a negro o se deforma pasados ~1,7 s: medir el movimiento de cada clip y quedarse con los que se mueven
   (`clip_max`: `{"c18": 40}` fotogramas buenos; `clip_no`: `["c04"]` = foto con cámara 3D). Planos largos: el clip va y vuelve.
7. **Borrador** — `RES=1080 motor/montar.sh videos/NN-tema` (~10 min) → mandárselo. Antes, fotogramas de prueba
   (`node motor/render.js videos/NN-tema t SEGUNDO salida.jpg`): que los textos no tapen lo importante.
8. **Final** — cuando lo apruebe: `RES=2k` (lo que pidió en el vídeo 03) o 4K por defecto, en segundo plano (~30–40 min).
9. **Revisión obligatoria antes de mandar nada** — `motor/revisar.sh videos/NN-tema` → `RESULTADO: OK` + mirar `revision/hoja.jpg`
   (no detecta todo: en el vídeo 03 dio OK con planos sin imagen). `earshot measure` del audio y Whisper sobre la mezcla.
   Skill `verification-before-completion`: nada de "listo" sin esa salida delante. Si algo falla, `systematic-debugging`.
10. **Entregar** — SendUserFile + título, portada, descripción, hashtags y comentario fijado (`/yt-package`, `/yt-seo`,
   `/viral-captions-and-ctas`) en `videos/NN-tema/publicar.md`, recordándole marcar **contenido con IA** al subir.
11. Commit + push de `plan.json`, `publicar.md` y celdas (imágenes, voz, clips, música y vídeo NO se suben: .gitignore).

**Monetizar:** YouTube paga contenido con IA si es original y está declarado; lo que no paga es lo "inauténtico" (vídeos
en serie casi iguales): cada vídeo con tema, guion y montaje propios. Celdas antiguas (`motor/celda.py --solo-imagenes /
--musica / --clips`, sin Drive) siguen valiendo como respaldo.

## Calidad de imagen (flujo antiguo; en el PC Windows se renderiza en 1080p, ver paso 7 del flujo definitivo)
- Flujo antiguo: exportar en 4K vertical (2160×3840) o 2K (1440×2560). Comprobar con ffprobe la resolución real antes de entregar.
- SDXL en la T4 de Colab genera ~832×1216: **no es 4K nativo**. Las imágenes elegidas se escalan ×4 con IA
  (Real-ESRGAN, `motor/escalar.py`, ~40 s/imagen en CPU) → 3328×4864, y el vídeo se renderiza a 4K a partir de ellas.
  Decirlo así al entregar: "renderizado en 4K a partir de imágenes escaladas ×4 con IA", nunca "4K nativo".
- Prompts: hiperrealistas, iluminación cinematográfica, texturas detalladas, sin texto. Descartar imágenes con
  artefactos, deformaciones o borrosas. Mantener un estilo coherente entre escenas.
- Movimientos suaves; el grano de película va más bajo en 4K para no ensuciar.

## Límites de esta máquina
Sin GPU: imágenes, música y clips se generan en Colab; la voz, en ElevenLabs. La red permite YouTube y Hugging Face (desde el 2026-11-19). El render (WebGL por software) va aquí.
