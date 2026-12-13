# Hoja de contacto: python motor/d20/hoja.py <dir> <patrón glob> <salida.jpg> [ancho_celda]
import sys, glob
from PIL import Image
fs = sorted(glob.glob(sys.argv[1] + '/' + sys.argv[2])); W = int(sys.argv[4]) if len(sys.argv) > 4 else 640
ims = [Image.open(f).convert('RGB') for f in fs]; ims = [im.resize((W, int(W * im.height / im.width))) for im in ims]
H = max(im.height for im in ims); cols = 3 if ims[0].width >= ims[0].height else 5; rows = (len(ims) + cols - 1) // cols
h = Image.new('RGB', (W * cols, H * rows))
for i, im in enumerate(ims): h.paste(im, ((i % cols) * W, (i // cols) * H))
h.save(sys.argv[3], quality=85); print(len(ims), 'imágenes')
