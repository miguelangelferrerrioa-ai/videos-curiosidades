#!/bin/bash
# Renderiza los planos del vídeo 30 (borrador 12 fps + interpolación a 30) y las imágenes fijas.
cd /c/Users/migue/videos-curiosidades
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
FF=$(ls /c/Users/migue/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe | head -1)
D=videos/30-centralia/blender; S=$(date +%s)
for P in ${ANIM:-gancho pueblo corte arder socavon derribo hoy}; do
  rm -rf $D/$P; PLANO=$P "$B" -b -P motor/blender_centralia.py -- "C:/Users/migue/videos-curiosidades/$D/$P" todos ${ESC:-0.5} > $D/log_$P.txt 2>&1
  "$FF" -v error -y -framerate 12 -i $D/$P/%04d.png -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=1080:1920:flags=lanczos" -c:v libx264 -pix_fmt yuv420p -crf 18 anim/public/centralia/$P.mp4
  echo "$P $(( $(date +%s) - S )) s"
done
for P in ${FIJOS:-humo final}; do
  PLANO=$P "$B" -b -P motor/blender_centralia.py -- "C:/Users/migue/videos-curiosidades/$D/$P" "0" ${ESC:-0.5} > $D/log_$P.txt 2>&1
  "$FF" -v error -y -i $D/$P/still_000.0.png -vf scale=1080:1920:flags=lanczos anim/public/centralia/$P.jpg
  echo "$P $(( $(date +%s) - S )) s"
done
