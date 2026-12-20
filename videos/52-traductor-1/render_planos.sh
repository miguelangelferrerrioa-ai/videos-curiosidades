#!/bin/bash
# Planos del serie del traductor (52…). Borrador: escala 0.5; final: CALIDAD=final ESC=1.0 -> anim/public/traductor/
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=videos/52-traductor-1/blender; S=$(date +%s); mkdir -p $D
for P in ${PLS:-pasillo techo tuberia libreta duena}; do
  rm -rf "${D:?}/${P:?}"; PLANO=$P "$B" -b -P motor/blender_traductor.py -- "C:/Users/migue/videos-curiosidades/$D/$P" todos ${ESC:-0.5} > $D/log_$P.txt 2>&1
  echo "$P $(grep -o "'tipo': '[a-z]*'" $D/log_$P.txt | head -1) $(( $(date +%s) - S )) s"
done
python motor/montar_planos.py $D traductor 1080 1920
