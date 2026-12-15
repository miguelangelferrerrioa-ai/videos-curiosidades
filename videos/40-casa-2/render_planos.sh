#!/bin/bash
# Planos del vídeo 40 (borrador: escala 0.5; fijos = 1 fotograma, «pasos» = 12 reales/s interpolados a 24) -> anim/public/casa2/
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=videos/40-casa-2/blender; S=$(date +%s); mkdir -p $D
for P in ${PLS:-pasos sabana luz armario sombra}; do
  rm -rf "${D:?}/${P:?}"; PLANO=$P "$B" -b -P motor/blender_casa2.py -- "C:/Users/migue/videos-curiosidades/$D/$P" todos ${ESC:-0.5} > $D/log_$P.txt 2>&1
  echo "$P $(grep -o "'tipo': '[a-z]*'" $D/$P/../log_$P.txt | head -1) $(( $(date +%s) - S )) s"
done
python motor/montar_planos.py $D casa2 1080 1920
cp $D/sabana/pantalla.json anim/public/casa2/pantalla.json 2>/dev/null
