# Voz "documental grave" gratis y monetizable: Kokoro (Apache 2.0) + cadena de estudio con ffmpeg.
# Uso: python motor/voz_documental.py guion.txt salida.wav [voz=em_santa] [velocidad=0.88]
# En el guion: frases cortas, "…" o salto de línea = pausa dramática, números en letra.
import sys, subprocess, numpy as np, soundfile as sf
from kokoro import KPipeline
txt = open(sys.argv[1]).read(); out = sys.argv[2]
voz = sys.argv[3] if len(sys.argv) > 3 else 'em_santa'; vel = float(sys.argv[4]) if len(sys.argv) > 4 else 0.88
p = KPipeline(lang_code='e'); sr = 24000; silencio = lambda s: np.zeros(int(sr * s))
partes = []
for linea in [l.strip() for l in txt.splitlines() if l.strip()]:   # cada línea = una frase con pausa detrás
    for _, _, a in p(linea, voice=voz, speed=vel): partes.append(a.numpy() if hasattr(a, 'numpy') else a)
    partes.append(silencio(0.55 if linea.endswith(('…', '...', '?')) else 0.35))
sf.write(out + '.raw.wav', np.concatenate(partes), sr)
# cadena: -1,5 semitonos conservando formantes · cuerpo en graves · presencia · menos sibilancia · compresión · sala corta · volumen de emisión
filtro = ('rubberband=pitch=0.917:formant=preserved,'
          'equalizer=f=110:t=q:w=1:g=4,equalizer=f=250:t=q:w=1.2:g=1.5,equalizer=f=3200:t=q:w=1:g=2,equalizer=f=7500:t=q:w=2:g=-3,'
          'acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,'
          'aecho=0.8:0.5:35|60:0.12|0.07,loudnorm=I=-16:TP=-1.5:LRA=7')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.raw.wav', '-af', filtro, '-ar', '48000', out], check=True)
print('ok', out)
