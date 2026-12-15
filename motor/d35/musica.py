# Música del vídeo 35: una pista de Pixabay por bloque de voz (licencia de Pixabay, sin atribución), cada una a -18 LUFS,
# fundidas con 3 s de crossfade en el cambio de bloque, con un fundido final. Volver a ejecutar cuando cambien los tiempos (datos35.json).
# Uso: python motor/d35/musica.py   → anim/public/datos20/v35/musica.wav
import json, subprocess, os
D = 'videos/34-20-datos/musica_pixabay/'
PISTAS = ['detective_doc', 'cinematic_doc', 'science_doc', 'documentary', 'atmosphere_doc']
T = json.load(open('anim/src/datos35.json', encoding='utf-8'))
ini = {}
for p in T['partes']: ini.setdefault(p['bloque'], p['ini'])
cortes = [ini[b] for b in sorted(ini)][1:]
total = T['total'] + 2
lim = [0] + cortes + [total]
X = 3.0
os.makedirs('anim/public/datos20/v35/_mus', exist_ok=True)
partes = []
for k, n in enumerate(PISTAS):
    d = lim[k + 1] - lim[k] + (X if k < 4 else 0)
    o = f'anim/public/datos20/v35/_mus/{k}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-i', D + n + '.wav', '-t', f'{d:.3f}',
                    '-af', 'loudnorm=I=-18:TP=-2:LRA=11', '-ar', '48000', '-ac', '2', o], check=True)
    partes.append(o)
f = ''; prev = '[0]'
for k in range(1, 5):
    f += f'{prev}[{k}]acrossfade=d={X}:c1=tri:c2=tri[x{k}];'; prev = f'[x{k}]'
f += f'{prev}afade=t=out:st={total - 4:.2f}:d=4[o]'
cmd = ['ffmpeg', '-v', 'error', '-y'] + sum([['-i', p] for p in partes], []) + ['-filter_complex', f, '-map', '[o]', 'anim/public/datos20/v35/musica.wav']
subprocess.run(cmd, check=True)
print('ok', round(total, 2), [round(c, 1) for c in cortes])
