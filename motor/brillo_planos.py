# Comprueba sin mirar la imagen que cada prueba no salga negra, quemada o plana: brillo medio, % de píxeles negros y contraste.
import sys, glob, os
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*', '*.png'))):
    a = np.asarray(Image.open(f).convert('L'), dtype=float) / 255
    m, neg, sd = a.mean(), (a < 0.04).mean(), a.std()
    av = 'NEGRO' if m < 0.07 or neg > 0.6 else 'QUEMADO' if m > 0.8 else 'PLANO' if sd < 0.05 else 'ok'
    print(f'{os.path.basename(os.path.dirname(f)):14s} brillo {m:.2f}  negros {neg * 100:4.0f} %  contraste {sd:.2f}  {av}')
