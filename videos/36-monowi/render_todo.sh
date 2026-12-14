# Vídeos 36–39 en modo híbrido (reglas del vídeo largo): planos fijos = 1 fotograma Cycles, animados = EEVEE con techo de
# 150 fotogramas por vídeo (presupuesto.py), interpolación a 24 fps a la vez que Blender, 1080x1920.
cd /c/Users/migue/videos-curiosidades
for E in "38-basura-luna luna luna" "39-wojtek wojtek wojtek" "37-garbo garbo garbo" "36-monowi monowi monowi"; do set -- $E
  python motor/render_hibrido.py motor/blender_$2.py videos/$1 $3 v
  python motor/anim_audio.py videos/$1 | tail -1
  echo "VIDEO_LISTO $1"
done
