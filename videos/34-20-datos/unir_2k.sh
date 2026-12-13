#!/bin/bash
# une el vídeo 2K sin sonido con su mezcla de audio (audio_final/<Id>.wav)
cd "$(dirname "$0")"; FF=../../anim/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe
$FF -v error -y -i final_2k_mudo.mp4 -i audio_final/Datos20.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest final_2k.mp4 && echo ok largo
for c in a b c d e f g; do [ -f corte_${c}_2k_mudo.mp4 ] && $FF -v error -y -i corte_${c}_2k_mudo.mp4 -i audio_final/Corte20$c.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest corte_${c}_2k.mp4 && echo ok $c; done
