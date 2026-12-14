---
name: elevenlabs-remotion-sync
description: Sincroniza los planos de Blender con los tiempos reales de cada frase de la voz de ElevenLabs, monta subtítulos limpios de 2 líneas como máximo con la palabra clave resaltada, aplica un zoom suave a los planos lentos en Remotion y baja la música cuando habla la voz. Usar cuando llegue la narración de ElevenLabs, al montar un vídeo en Remotion o cuando pida «sincronizar», «subtítulos» o «mezcla».
---

# ElevenLabs → Blender → Remotion en sincronía

Reutiliza lo que ya existe (`alinear_whisper.py`, `anim_audio.py`); no lo rehagas. Blender renderiza solo los segundos que
dura cada plano: el render no crece y suele bajar.

## 1. Tiempos de la voz
```bash
python motor/alinear_whisper.py videos/NN videos/NN/voz_eleven/narracion.mp3
```
→ `anim/src/<nombre>.json` (palabra a palabra) + `videos/NN/voz_unida.wav`. Sin el mp3 escribe tiempos provisionales.

## 2. Duración de cada plano
En `plan.json`, qué frases cubre cada plano, en orden:
```json
"planos": {"gancho": [0, 1], "iran": [2, 2], "cassino": [5, 6], "final": [8, 8]}
```
```bash
python motor/duraciones_planos.py videos/NN      # → videos/NN/duraciones.json y una tabla
DURACIONES=videos/NN/duraciones.json CALIDAD=final PLANO=<p> blender -b -P motor/blender_<escena>.py -- <salida> todos
```
`blender_base.renderizar` sustituye `dur` por la duración real (salvo los planos con `fija`). Planos sin acción: imagen
fija (memoria «render rápido»).

## 3. Montaje en Remotion (`anim/src/lib/sync.tsx`, prueba en `anim/src/SyncPrueba.tsx`)
```tsx
import D from './<nombre>.json'; import {planosVoz, PlanoSync, Subs2L} from './lib/sync';
const PL = planosVoz(D, {gancho: [0, 1], ...});      // mismos rangos que en plan.json
{PL.map(q => <Sequence key={q.p} from={Math.round(q.a * 30)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * 30))}>
  <PlanoSync q={q} carpeta="<nombre>" fija={...} /></Sequence>)}
<Subs2L D={D} t={t} />                                // top, size, ancho (caracteres por línea), color
```
- **PlanoSync**: zoom suave de 1 a 1,06 con easing en los planos de 4 s o más y en las imágenes fijas (`q.zoom = [s0, s1]`
  para forzarlo o `false` para quitarlo). Con `clip` (segundos del mp4) ajusta la velocidad entre 0,8 y 1,25.
- **Subs2L**: frases partidas en tramos de 2 líneas como máximo (~20 caracteres por línea en vertical; ~34 en horizontal);
  la palabra de `clave` (varias con «|») en amarillo `#FFD23F`; cada palabra se enciende al decirse.

## 4. Música que baja con la voz
`python motor/anim_audio.py videos/NN`: la música baja sola cuando hay voz (envolvente suavizada de 0,3 s). Se ajusta en
`plan.json` → `anim_sfx`: `"musica": 0.30` (volumen sin voz) y `"duck": 0.20` (cuánto baja). Para silencios antes de
un golpe, `"silencios"`. Sale a -14 LUFS con limitador.

## 5. Comprobar
Fotogramas con `node hoja.mjs` o `npx remotion still` en 3–4 momentos: que el subtítulo no pase de 2 líneas, que la clave
vaya en amarillo y que el cambio de plano caiga con la frase. Escuchar o medir la mezcla (la voz por encima de la música).
