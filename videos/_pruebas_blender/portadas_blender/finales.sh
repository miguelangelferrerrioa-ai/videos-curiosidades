#!/bin/bash
# Portadas en calidad final (1080x1920): los 5 Shorts en modo PORTADA + Ryugyong, globos y POV con su plano 'portada'.
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; F=videos/_pruebas_blender/portadas_blender/final; mkdir -p $F
for P in ryugyong balloonfest traductor; do
  CALIDAD=final PLANO=portada "$B" -b -P motor/blender_$P.py -- "C:/Users/migue/videos-curiosidades/$F/$P" todos 1.0 > $F/log_$P.txt 2>&1; echo "$P $?"
done
cd videos/_pruebas_blender/portadas_blender && sed "s#D=videos/_pruebas_blender/portadas_blender\$#D=videos/_pruebas_blender/portadas_blender/final#" cortos.sh > cortos_final.sh
CALIDAD=final ESC=1.0 bash cortos_final.sh
