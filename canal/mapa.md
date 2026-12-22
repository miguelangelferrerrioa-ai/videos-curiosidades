# Mapa del proyecto (leer esto primero en vez de recorrer carpetas)

Actualizado 2026-12-20. Detalle de cada vídeo: `canal/temas.md` (tabla «Hechos»). Estado y fechas de publicación: panel (`canal/panel.md`).

## Qué hay y dónde
| Quiero… | Mirar |
|---|---|
| ver si un tema ya está hecho | `python motor/tema_repetido.py <palabras>` · `canal/temas.md` |
| saber qué mejora la retención | `canal/aprendizajes.md` |
| ver el flujo paso a paso | `canal/flujo.md` · plantilla de guion `canal/plantilla_guion.md` |
| ver estado/fecha de cada vídeo | panel (`canal/panel.md`, tabla `videos` con `db_get`) |
| publicar (horas, textos) | `canal/publicacion.md` · `videos/NN-tema/publicar.md` |
| métricas | `canal/metricas.md` (YouTube y TikTok, las pasa el chat jefe) |
| estilo visual de los largos (paleta, piezas) | `canal/estilo_largos.md` · `anim/src/lib/doc.tsx` |
| reglas de los largos | memoria «Largos: edición fija» · `motor/d35/edicion.py` |
| comentarios de YouTube | `motor/yt_comentarios.py` (`pendientes`, `responder`) |
| efectos de sonido sin créditos | `python motor/openverse_sonidos.py "whoosh" <carpeta> [n] [max_seg]` (solo CC0/dominio público, nunca CC-BY) |
| el ojo del canal en 3D (nunca uno genérico) | `motor/ojo_canal.py` · en Remotion `anim/src/lib/ojo.tsx` |
| personajes 3D realistas listos (POV) | `from reparto import trae` → `P = trae('vecino')` · `vecino`, `joven`, `abuelo`, `nina`, `trajeado`, `amigo` en `personajes/*.blend` (no van a git; se rehacen con `motor/reparto.py`) · solo Cycles · uso en `canal/reparto.md` |
| crear y «escuchar» sonidos | `earshot make "a fast cinematic whoosh" -o x.wav` (MIT, sin créditos) · `earshot describe x.wav` / `earshot timeline mezcla.mp3` para revisar el audio |

## Anatomía de `videos/NN-tema/`
`guion.md` (con fuentes) · `plan.json` · `NN-tema_voz.txt` (texto de la voz) · `voz_eleven/narracion.mp3` · `musica/` ·
`blender/` (planos renderizados) · `final*.mp4` · `portada.jpg` · `publicar.md`. Lo pesado (`blender/`, `pruebas*/`, `.mp4`) no se lee.
Escena de Blender: `motor/blender_<escena>.py` · montaje: `anim/src/<Nombre>*.tsx` registrado en `anim/src/Root.tsx`.

## Series y quién las lleva
| Nºs | Qué es | Chat |
|---|---|---|
| 01–23 | primeras pruebas y formatos antiguos (SVG, low-poly, cómic) | cerrado |
| 24, 29–31, 36–39 | curiosidades sueltas en Blender cine | curiosidades |
| 25–28, 32 | «Enterrado vivo» (5 partes, cerrada) | historias |
| 33, 40–41 | «Alguien vive en tu casa» (cerrada, final A) | historias |
| 42–44 | «Atrapado en el ascensor» (P1, 2A/2B, 3A/3B; sube solo la que gane el voto) | historias |
| 34 | largo «20 datos» + 7 Shorts | yt-largo |
| 35 | largo «16 inventos por error» (2K) + 7 Shorts | yt-largo |

Chats: **jefe** (este: comentarios y métricas), **yt-largo**, **historias**, **curiosidades**, **panel**.

## Pendiente conocido
- Comentarios de YouTube en la nube: faltan las 3 claves (`YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`) en el entorno «Default» de claude.ai/code; la autorización caduca cada 7 días.
- Votos de la serie del ascensor: decidir la Parte 2 y el final.
