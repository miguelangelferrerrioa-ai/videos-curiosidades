# Flujo detallado de un vídeo (leer solo al hacer un vídeo)

_Movido de CLAUDE.md el 2026-12-20. Plantilla de referencia: `videos/20-surtsey`, `anim/src/SurtseyTres.tsx`. Máquina: Windows, RTX 2060._

Él lo fijó con el vídeo 20 (`videos/20-surtsey`, `anim/src/SurtseyTres.tsx` = plantilla de referencia). Máquina: Windows, RTX 2060.
0. **NORMA OBLIGATORIA (él, 2026-12-14): ninguna curiosidad puede repetir un vídeo ya hecho** (largos, Shorts, cortes, series,
   datos sueltos de los vídeos de «N datos»). Antes de proponer temas y antes de escribir cada guion:
   `python motor/tema_repetido.py <palabras clave>` (busca en `canal/temas.md` y en guiones, listas, voces y publicar de todos
   los vídeos) y descartar lo que salga. Al terminar un vídeo, apuntarlo en `canal/temas.md` (también cada dato de los vídeos de datos).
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
   **Estilo único (desde 2026-12-12): 3D realista y oscuro en Blender** (como «Enterrado vivo», `motor/blender_enterrado*.py`),
   cámara documental, sin preguntar estilo.
   **Reglas de escena (él las fijó el 2026-12-14):** nada de primitivas para arquitectura ni naturaleza: edificios con
   `edificio()` (ventanas hundidas, marcos, impostas, cornisa) o modelos de `assets/models/` / Poly Haven con `modelo()`;
   árboles con `bosque()`. Siempre niebla de volumen y HDRI real; nada flota (`asentar_todo()` con ray_cast, automático).
   Planos cerrados a altura humana o en contrapicado, con primer plano desenfocado (`delante()`, `f` 2–2,8); `renderizar`
   avisa de los planos a más de 60 m. Ejemplo: `motor/blender_whittier.py`.
   **Fotogramas (desde 2026-12-14):** base **24 fps** y Persistent Data siempre. `renderizar` en modo `todos` clasifica cada
   plano: si es estático/descriptivo renderiza UN fotograma (Remotion lo mueve en 2D con `PlanoSync`); si tiene movimiento 3D,
   `frame_step 2` (12 reales). Forzar con `tipo='fija'|'anim'`. Después `python motor/montar_planos.py <carpeta_blender> <nombre>`
   (interpola a 24 fps y escribe `public/<nombre>/planos.json`). Composiciones de Remotion a 24 fps.
   **Vídeos largos (modo híbrido, 2026-12-14):** `plan.json` → `"anim": [planos con movimiento 3D real]`;
   `python motor/presupuesto.py videos/NN 500` (techo de fotogramas + estimación) → `python motor/render_hibrido.py
   motor/blender_<escena>.py videos/NN <nombre> h2k` (fijos: Cycles 16 muestras + denoiser; animados: EEVEE; 2560x1440)
   → Remotion a 2560x1440. Medido: fijo 2K ≈ 24 s por plano en total; animado ≈ 6,3 s por fotograma. Borrador rápido y final solo tras su sí (ver memoria render-rapido). Revisar un fotograma de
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

## Tope de tiempo: UNA HORA por vídeo (él, 2026-12-22: «hay que bajarlo a una hora»)
Desde que llega la voz hasta entregar. Aún sin cumplir en un vídeo entero: cronometrar el siguiente y corregir esta tabla.
El vídeo 54 (plano secuencia de 53 s, todo a 1080p) costó ~5 h 15, ~3 h 25 de ellas de render final.

**Medido en la escena del 54 (RTX 2060, un solo Blender):**
| Ajuste | s/fotograma |
|---|---|
| EEVEE 1080p, pasillo | ~4,5 |
| EEVEE 720p (0.6667), pasillo | 3,6 |
| Cycles 1080p, 32 muestras, dueña | 19–28 |
| **Cycles 720p, 16 muestras, dueña, ampliado a 1080p** | **8,3 y casi igual a la vista** |
| EEVEE con la dueña | 10,7 y queda mal (pelo y ojos rotos): no usar |

**Presupuesto (~40 min de render, en paralelo al montaje):**
- Cara de un personaje: 5 s como máximo, Cycles 720p a 16 muestras → ~17 min.
- Movimiento 3D: ~30 s a 12 fps interpolados a 24 → ~360 fotogramas, ~22 min. Manos rápidas, giros y golpes a 24 fps, restando de ahí.
- El resto (~15–18 s): imagen fija de Blender con movimiento de cámara en Remotion.
**Reparto:** 10 min tiempos y plan · 15 min escena sobre lo que ya existe · 5 min hoja de imágenes fijas y correcciones, todas juntas ·
render por tramos en cuanto cada uno esté bien, y mientras sonido, subtítulos, portada y texto · 5 min unión y revisión.
**Reglas:** calcular fotogramas × segundos antes de animar y recortar si no cabe · un solo elemento nuevo que modelar por vídeo, el resto
reutilizado (casa, manos, `motor/duena.py`, `motor/ojo_canal.py`, sonido, montaje) · un solo Blender a la vez entre todos los chats ·
en correcciones, rehacer solo los fotogramas afectados (ejemplo: `SOLO_OJO=1` en `motor/blender_traductor3.py`).

## El ojo, siempre el del canal (él, 2026-12-22)
Si en un vídeo o portada sale un ojo del canal, es el de la foto de perfil (almendra de metal, iris trenzado y espiral), nunca uno genérico.
En Blender: `motor/ojo_canal.py` (`OjoCanal(ancho, color)`, `.poner(t, abre)`), con el acento de la categoría. En Remotion: `anim/src/lib/ojo.tsx`.
**Hecho con la materia de la escena, nunca pegado encima** (él lo vio «sobrepuesto» en metal limpio y eligió que la pared tome su forma):
`OjoPared('relieve' | 'carbon' | 'enterrado', …)` en `motor/ojo_canal.py`; aparece con una acción (se abomba, se dibuja), con grietas, polvo y sonido propios.
