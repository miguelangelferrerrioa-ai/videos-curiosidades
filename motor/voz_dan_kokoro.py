# Voz del canal con Kokoro (Apache 2.0, monetizable) ajustada para parecerse a Dan (ElevenLabs).
# Medido (2026-12-03): Dan F0 mediana ~145-165 Hz, mucho rango, brillo (centroide ~2,2 kHz), ~2,85 palabras/s con pausas;
# Kokoro em_santa ~134 Hz, más plano y apagado. Cadena: Kokoro (frases con pausas) -> +1,5 semitonos conservando formantes
# -> ecualización que copia la curva media de Dan (cuerpo en 125-200 Hz, menos 1,2 kHz, aire en 3-11 kHz) -> compresión suave.
# Uso: python motor/voz_dan_kokoro.py guion.txt salida.wav [voz=em_santa] [velocidad=1.1]
#      guion: una frase por línea; "…" dentro de la frase = pausa corta; números en letra.
import sys, subprocess, numpy as np, soundfile as sf
from kokoro import KPipeline
txt, out = open(sys.argv[1]).read(), sys.argv[2]
voz = sys.argv[3] if len(sys.argv) > 3 else 'em_santa'; vel = float(sys.argv[4]) if len(sys.argv) > 4 else 1.1
p = KPipeline(lang_code='e', repo_id='hexgrad/Kokoro-82M'); sr = 24000; partes = []
for linea in [l.strip() for l in txt.splitlines() if l.strip()]:
    for trozo in [t.strip() for t in linea.replace('...', '…').split('…') if t.strip()]:
        for _, _, a in p(trozo, voice=voz, speed=vel): partes.append(np.asarray(a))
        partes.append(np.zeros(int(sr * 0.28)))   # pausa antes de revelar
    partes.append(np.zeros(int(sr * 0.22)))       # fin de frase
sf.write(out + '.raw.wav', np.concatenate(partes), sr)
EQ = "firequalizer=gain_entry='entry(60,-6);entry(80,-4);entry(125,5);entry(200,4);entry(315,2);entry(500,1);entry(800,0);entry(1250,-3);entry(2000,1);entry(3150,2.5);entry(5000,5);entry(8000,3.5);entry(11000,4)'"
filtro = f'rubberband=pitch=1.09:formant=preserved,{EQ},acompressor=threshold=-22dB:ratio=2.5:attack=10:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.raw.wav', '-af', filtro, '-ar', '48000', '-ac', '1', out], check=True)
import os; os.remove(out + '.raw.wav'); print('ok', out)
