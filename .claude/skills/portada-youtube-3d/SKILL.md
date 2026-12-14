---
name: portada-youtube-3d
description: Genera la portada de un vídeo del canal como UN único fotograma de Blender (cámara cercana, contraluz con luz de contorno, fondo desenfocado, sujeto a un tercio) más el titular encima. Usar al final de cada proyecto, o cuando pida «portada», «miniatura» o «thumbnail». Vertical 1080x1920 para Shorts/TikTok; 1920x1080 para vídeos largos de YouTube.
---

# Portada 3D de YouTube

Un solo fotograma en calidad final (~95 s en la RTX 2060, casi todo es construir la escena). No toca el render del vídeo.

## 1. Plano `portada` en la escena (`motor/blender_<escena>.py`)
Añadir a `PLANOS` (ejemplo real en `motor/blender_wojtek.py`):
```python
'portada': dict(dur=1.0, cam=lambda k, t: (POS_CAM, OBJETIVO, 40), sol_rel=150, f=1.2, contorno=6.0,
                shift=(-0.18, 0.0) if os.environ.get('FORMATO') == 'h' else (0.0, 0.14), mano=0.0),
```
- **Cámara cercana**: a 4–5 m del sujeto, lente 40–50, a la altura de la cara (desde el suelo la cabeza se corta).
- **Contraste/contorno**: `sol_rel=140–160` (contraluz) + `contorno` (luz de área detrás del sujeto, opuesta a la cámara;
  opcionales `contorno_color`, `contorno_tam`, `contorno_dist`, `contorno_alto`).
- **Fondo desenfocado**: `f=1.2–2.0` (apertura; el foco cae en el objetivo de la cámara).
- **Un tercio**: `shift` desplaza la lente sin cambiar la perspectiva. En horizontal, `-0.18` pone el sujeto a la derecha y
  el texto a la izquierda (`+0.18` al revés). En vertical, `shift_y 0.14` pone el sujeto abajo y el texto arriba.
- Si la escena elige el HDRI o la colocación por `PLANO`, tratar `portada` como el plano del que sale
  (`{'portada': 'gancho'}.get(PLANO, PLANO)`, y añadir `'portada'` donde `actualiza` coloca al protagonista).

## 2. Render (un fotograma)
```bash
FORMATO=v CALIDAD=final PLANO=portada "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -P motor/blender_<escena>.py -- videos/NN/portada_blender/v 0.0 1.0
FORMATO=h CALIDAD=final PLANO=portada ... -- videos/NN/portada_blender/h 0.0 1.0   # solo si hay vídeo largo
```
Para probar el encuadre, poner `0.5` al final (la mitad de tamaño). Comprobar: cabeza entera, cara visible, sujeto nítido,
fondo desenfocado y borde de luz en la silueta. Corregir antes de seguir.

## 3. Titular
```bash
python motor/portada_texto.py videos/NN/portada_blender/v/still_000.0.png videos/NN/portada.jpg "LÍNEA 1" "LÍNEA 2"
python motor/portada_texto.py videos/NN/portada_blender/h/still_000.0.png videos/NN/portada_h.jpg "LÍNEA 1" "LÍNEA 2" izq
```
Línea 1 en blanco y línea 2 en amarillo `#FFD23F` (otro color: 6.º argumento). De 2 a 4 palabras, el texto de portada de
`publicar.md`, sin repetir el título. En horizontal también guarda `_1280.jpg` (menos de 2 MB) para YouTube.

## 4. Entregar
SendUserFile con `portada.jpg` (y `portada_h_1280.jpg` si hay vídeo largo).
