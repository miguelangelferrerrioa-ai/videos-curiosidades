import numpy as np, soundfile as sf
from kokoro import KPipeline
txt = ("¿Cuánto es mil millones? Cuenta un número por segundo. Mil segundos: diecisiete minutos. Un millón: once días. "
       "Mil millones: treinta y un años. Media vida contando sin dormir. ¿Y un billón? Treinta y un mil setecientos años. "
       "Más que toda la historia escrita.")
p = KPipeline(lang_code='e')
for v in ['em_alex', 'ef_dora', 'em_santa']:
    a = np.concatenate([au for _, _, au in p(txt, voice=v, speed=1.1)])
    sf.write(f'videos/14-pruebas/voz_kokoro/{v}.wav', a, 24000); print(v, round(len(a) / 24000, 1), 's')
