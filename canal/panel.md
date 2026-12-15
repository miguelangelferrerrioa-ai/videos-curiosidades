# Panel del canal (app en claude.ai) — cómo mantenerlo al día

App privada del dueño para llevar el canal desde el móvil: lista, semana y calendario de todos los vídeos.
- **Enlace:** https://claude.ai/artifact/J5vGXa12xY8pstAzTciFyA
- **slug:** `8a5b28e1-8454-4922-9cbe-f9a0c5951e49`
- **Código de la página:** `canal/panel_app.html` (si se cambia: `publish_files` con ese slug y `base_version` de `get_artifact`).

**Regla para TODOS los chats:** cada vez que un vídeo avance de estado (o tenga fecha, enlace o cambio de título), actualiza
su fila con `db_write` (herramientas `claude-artifacts`; cárgalas con ToolSearch `select:mcp__claude-artifacts__db_get,mcp__claude-artifacts__db_write,mcp__claude-artifacts__db_query`).
Toca solo las filas de TUS vídeos. Él también cambia cosas a mano desde el móvil: no le pises lo suyo.

## Tabla `videos` (un documento por vídeo)
Ruta: `videos/<id>`. `<id>` = número con dos cifras (`"05"`, `"29"`, `"35"`); cortes de un largo: `"34-c1"` … `"34-c7"`.

| campo | tipo | valores / ejemplo |
|---|---|---|
| `num` | texto | lo que se ve: `"29"`, `"34·C3"` |
| `n` | número | para ordenar: `29`, `34.3` |
| `titulo` | texto | `"La explosión de Halifax (1917)"` |
| `tipo` | texto | `curiosidad` · `pov` · `largo` · `corte` |
| `serie` | texto | POV: nombre de la serie (`"Enterrado vivo"`); corte: el largo (`"34 · 20 datos que no sabías"`); si no, `""` |
| `parte` | número o null | parte de la serie / nº de corte |
| `estado` | texto | `idea` → `guion` → `voz` → `escena` → `montaje` → `listo` → `programado` → `publicado` |
| `yt_fecha`, `tt_fecha` | texto | `"2026-12-15"` (vacío `""` si no hay) |
| `yt_hora`, `tt_hora` | texto | `"15:00"` (curiosidades) / `"21:00"` (series) |
| `yt_url`, `tt_url` | texto | `https://…` o `""` |
| `carpeta` | texto | `"videos/29-halifax"` |
| `notas` | texto | corto, para él |
| `actualizado` | texto | fecha-hora ISO del cambio |
| `por` | texto | quién lo cambió: `"chat curiosidades"`, `"chat historias"`, `"chat YouTube largo"`, `"panel (móvil)"` |

Qué significa cada estado: **listo** = render final hecho, aún sin mandar; **programado** = ya subido y programado en YouTube
y TikTok; **publicado** = ya salió (en la app sale tachado).
**Regla del dueño (2026-12-13, confirmada el 14):** en cuanto le mandes el vídeo final + portada + `publicar.md`, él lo descarga,
lo sube y lo programa: pon `estado: "programado"` en ese momento, sin preguntar. Lo que aún no se le ha mandado NO va como
programado aunque tenga fecha prevista (en la vista semanal sale punteado, «sin subir»). Reglas del canal: 1 vídeo al día, misma fecha
y hora en YouTube y TikTok, curiosidades a las 15:00, historias POV a las 21:00.
**Panel SIEMPRE al día (él lo pidió el 2026-12-14):** fila al empezar un vídeo, cambio de estado al avanzar, `programado` al entregar.
**Vídeos largos (2026-12-14):** se suben los LUNES a las 17:00; cada largo tiene 7 cortes verticales (`<nº>-c1` … `-c7`),
uno cada día de esa semana (lunes a domingo) a las 17:00 en YouTube y TikTok. Crea las 7 filas con sus fechas al empezar el largo.

## Ejemplos de `db_write`
Cambiar el estado de uno que ya existe (leer antes su versión con `db_get` y pasarla en `ifVersion`):
```json
db_get  {"slug": "8a5b28e1-8454-4922-9cbe-f9a0c5951e49", "path": "videos/29"}   → version: 3
db_write {"slug": "8a5b28e1-8454-4922-9cbe-f9a0c5951e49", "ops": [
  {"op": "update", "path": "videos/29", "ifVersion": 3,
   "data": {"estado": "programado", "yt_fecha": "2026-12-15", "yt_hora": "15:00", "tt_fecha": "2026-12-15", "tt_hora": "15:00",
            "actualizado": "2026-12-14T10:00:00", "por": "chat curiosidades"}}]}
```
Vídeo nuevo (no existe aún: sin `ifVersion`, con todos los campos):
```json
db_write {"slug": "8a5b28e1-8454-4922-9cbe-f9a0c5951e49", "ops": [
  {"op": "set", "path": "videos/35", "data": {"num": "35", "n": 35, "titulo": "…", "tipo": "curiosidad", "serie": "", "parte": null,
   "estado": "guion", "yt_fecha": "", "yt_hora": "", "tt_fecha": "", "tt_hora": "", "yt_url": "", "tt_url": "",
   "carpeta": "videos/35-…", "notas": "", "actualizado": "2026-12-14T10:00:00", "por": "chat curiosidades"}}]}
```
Ver lo que hay: `db_query {"slug": "…", "collection": "videos", "where": {"estado": "listo"}}`.
Si `db_write` responde con conflicto de versión, vuelve a leer con `db_get` y repite.

## Carga inicial (2026-12-13)
Desde `canal/temas.md` y las carpetas de `videos/`. 01–28 marcados como publicados (01–22 supuestos; 04, 12, 15 y 16 sin
`publicar.md`: confirmar), 23 con fecha 9 dic 21:00 y enlace de YouTube; 29–33 programados (él lo confirmó); 34 (largo) en
escena y sus 7 cortes como idea con título provisional. Demos y pruebas (13, 14, 17) fuera. Las fechas exactas no hace falta pedírselas.

## Desde el 15 dic: textos para copiar, portadas y métricas
- La app vive ahora en `canal/panel/` (`index.html` + `textos.json` + `logo.png` + `p/<carpeta>.jpg`). `canal/panel_app.html` ya no se usa.
- Al entregar un vídeo (con su `publicar.md` y `portada.jpg`): `python motor/panel_sync.py` y volver a publicar la carpeta
  con publish_files (index.html, textos.json, y las miniaturas nuevas de `p/`). Así aparecen sus botones de «Copiar» y su portada.
  Cortes de un largo: salen de `publicar_shorts.md` (`## N · …`) y `shorts_entregar/NN_*_portada.jpg` → clave `<nº>-cN`.
- Métricas por vídeo (pestaña «Métricas»): campos `m_vistas`, `m_ret` (% que se queda a ver), `m_subs`, `m_fecha` (AAAA-MM-DD).
  El chat jefe los rellena con db_write cuando revisa YouTube Studio.
- Estadísticas por plataforma (las rellena la revisión horaria desde los Studios): `m_vistas`, `yt_likes`, `yt_coms` (YouTube) y
  `tt_vistas`, `tt_likes`, `tt_coms` (TikTok). **Nunca abrir páginas de vídeo para leerlas: suenan en los cascos del dueño.**
