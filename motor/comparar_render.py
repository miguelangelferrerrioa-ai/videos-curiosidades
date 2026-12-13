# Compara dos fotogramas (antes / después de optimizar): PSNR global, PSNR de la zona central (donde está el sujeto) y
# mapa de diferencias ampliado ×8 para ver dónde ha cambiado algo. Uso: python motor/comparar_render.py a.png b.png salida.jpg
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGB'), np.float32); b = np.asarray(Image.open(sys.argv[2]).convert('RGB'), np.float32)
def psnr(x, y):
    m = np.mean((x - y) ** 2); return 99.0 if m < 1e-9 else 10 * np.log10(255 ** 2 / m)
h, w = a.shape[:2]; c = (slice(h // 4, 3 * h // 4), slice(w // 4, 3 * w // 4))
d = np.abs(a - b).max(2); print(f'PSNR total {psnr(a, b):.1f} dB | centro {psnr(a[c], b[c]):.1f} dB | píxeles con cambio >8: {100 * np.mean(d > 8):.2f} %')
print('(más de 40 dB = no se nota; 35–40 = apenas; menos de 32 = se ve)')
if len(sys.argv) > 3:
    m = np.clip(d * 8, 0, 255).astype(np.uint8); Image.fromarray(np.concatenate([a.astype(np.uint8), b.astype(np.uint8), np.stack([m] * 3, 2)], 1)).save(sys.argv[3], quality=85)
