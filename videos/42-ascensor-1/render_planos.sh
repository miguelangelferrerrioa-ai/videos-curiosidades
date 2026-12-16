#!/bin/bash
# Planos del serie del ascensor (42–44). Borrador: escala 0.5; final: CALIDAD=final ESC=1.0 -> anim/public/ascensor/
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=videos/42-ascensor-1/blender; S=$(date +%s); mkdir -p $D
for P in ${PLS:-cabina parada botones techo pared39 hueco sotano bombero}; do
  rm -rf "${D:?}/${P:?}"; PLANO=$P "$B" -b -P motor/blender_ascensor.py -- "C:/Users/migue/videos-curiosidades/$D/$P" todos ${ESC:-0.5} > $D/log_$P.txt 2>&1
  echo "$P $(grep -o "'tipo': '[a-z]*'" $D/log_$P.txt | head -1) $(( $(date +%s) - S )) s"
done
python motor/montar_planos.py $D ascensor 1080 1920
