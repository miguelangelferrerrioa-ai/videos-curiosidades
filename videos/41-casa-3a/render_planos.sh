#!/bin/bash
# Planos del vídeo 41A (final A). Borrador: escala 0.5; final: CALIDAD=final ESC=1.0 -> anim/public/casa3a/
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=videos/41-casa-3a/blender; S=$(date +%s); mkdir -p $D
for P in ${PLS:-a_ojos a_techo a_desvan a_sirenas a_vacio}; do
  rm -rf "${D:?}/${P:?}"; PLANO=$P "$B" -b -P motor/blender_casa3.py -- "C:/Users/migue/videos-curiosidades/$D/$P" todos ${ESC:-0.5} > $D/log_$P.txt 2>&1
  echo "$P $(grep -o "'tipo': '[a-z]*'" $D/log_$P.txt | head -1) $(( $(date +%s) - S )) s"
done
python motor/montar_planos.py $D casa3a 1080 1920
