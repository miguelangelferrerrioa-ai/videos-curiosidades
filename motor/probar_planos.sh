# Prueba rápida de planos de una escena: bash motor/probar_planos.sh <escena> <carpeta_video> <plano1> <plano2> …  -> <carpeta>/pruebas/hoja.jpg
cd /c/Users/migue/videos-curiosidades; E=$1; D=$2; shift 2
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; T=C:/Users/migue/AppData/Local/Temp/claude/s/805924979012/scratchpad/rev/$(basename $D); mkdir -p $T; L=""; n=0
FF=$(ls /c/Users/migue/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe | head -1)
for P in "$@"; do rm -rf $T/$P; PLANO=$P "$B" -b -P motor/blender_$E.py -- "$T/$P" "1.0" 0.3 > $T/log_$P.txt 2>&1
  f=$(ls $T/$P/*.png 2>/dev/null | head -1); if [ -n "$f" ]; then L="$L -i $f"; n=$((n+1)); else echo "FALLO $P: $(grep -E 'Error|FALTA' $T/log_$P.txt | tail -2)"; fi; done
if [ $n -gt 1 ]; then "$FF" -v error -y $L -filter_complex "hstack=$n,scale=$((n*300)):-1" $T/hoja.jpg; elif [ $n -eq 1 ]; then "$FF" -v error -y $L -vf scale=400:-1 $T/hoja.jpg; fi; echo "ok $n"
