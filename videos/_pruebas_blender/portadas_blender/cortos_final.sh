#!/bin/bash
# Portadas de los Shorts en modo PORTADA (borrador: ESC=0.5). Uso: [ESC=1 CALIDAD=final] bash cortos.sh [nombres…]
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=videos/_pruebas_blender/portadas_blender/final
declare -A BASE=([kodak]=gancho [kongo]=gancho [mattoon]=final [bitcoin]=gancho [diferencial]=final)
declare -A OJOS=([kodak]=0.02,0.14 [kongo]=0.0,0.05 [mattoon]=-0.06,-0.06 [bitcoin]=0.0,0.0 [diferencial]=0.12,0.26)
declare -A TAM=([kodak]=0.2 [kongo]=0.18 [mattoon]=0.08 [bitcoin]=0.1 [diferencial]=0.2)
declare -A EXTRA=([bitcoin]='PORTADA_CONTORNO=0.8 PORTADA_NIEBLA=0.002 OJO_BRILLO=9' [kongo]='PORTADA_RIM=9 PORTADA_CAM=9,-13,1.5;0,8,5.5;22' [kodak]='OJO_BRILLO=8' [mattoon]='OJO_BRILLO=8' [diferencial]='')
declare -A NOCHE=([kodak]=1 [kongo]=1 [mattoon]=1 [bitcoin]=1 [diferencial]=0)
for P in ${@:-kodak kongo mattoon bitcoin diferencial}; do
  env ${EXTRA[$P]} OJO=${OJOS[$P]} OJO_TAM=${TAM[$P]} PORTADA=1 PLANO=${BASE[$P]} PORTADA_NOCHE=${NOCHE[$P]} "$B" -b -P motor/blender_$P.py -- "C:/Users/migue/videos-curiosidades/$D/$P" todos ${ESC:-0.5} > $D/log_$P.txt 2>&1
  echo "$P $? $(grep -E 'Traceback|Error:' $D/log_$P.txt | head -2)"
done
