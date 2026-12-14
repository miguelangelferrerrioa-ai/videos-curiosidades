# Titular sobre el fotograma de portada de Blender (skill portada-youtube-3d).
# Uso: python motor/portada_texto.py <still.png> <salida.jpg> "LÍNEA 1" "LÍNEA 2" [lado: izq|der|arriba] [color #FFD23F]
#   horizontal (1920x1080): texto en el tercio libre (izq/der); también guarda <salida>_1280.jpg (< 2 MB, para YouTube).
#   vertical (1080x1920): texto arriba (el sujeto va en el tercio de abajo).
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src, out, l1, l2 = sys.argv[1:5]
lado = sys.argv[5] if len(sys.argv) > 5 else None
color = sys.argv[6] if len(sys.argv) > 6 else '#FFD23F'
im = Image.open(src).convert('RGB'); W, H = im.size; horiz = W > H
lado = lado or ('izq' if horiz else 'arriba')
im = ImageEnhance.Contrast(im).enhance(1.08)
# degradado oscuro bajo el texto + viñeta
g = Image.new('L', (W, H), 0); d = ImageDraw.Draw(g)
for i in range(W if horiz else H):
    f = i / (W if horiz else H)
    v = int(190 * max(0, 1 - f / 0.55) ** 1.4) if lado in ('izq', 'arriba') else int(190 * max(0, (f - 0.45) / 0.55) ** 1.4)
    (d.line([(i, 0), (i, H)], fill=v) if horiz else d.line([(0, i), (W, i)], fill=v))
im = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), im, g)
FONT = 'C:/Windows/Fonts/impact.ttf'
def ajusta(txt, ancho, tam):
    while tam > 40:
        f = ImageFont.truetype(FONT, tam)
        if ImageDraw.Draw(im).textlength(txt, font=f) <= ancho: return f
        tam -= 6
    return ImageFont.truetype(FONT, tam)
ancho = W * (0.44 if horiz else 0.86)
f1, f2 = ajusta(l1, ancho, int(H * (0.17 if horiz else 0.085))), ajusta(l2, ancho, int(H * (0.22 if horiz else 0.11)))
d = ImageDraw.Draw(im)
h1, h2 = f1.getbbox(l1)[3], f2.getbbox(l2)[3]; alto = h1 + h2 + 10
if horiz: x0 = W * 0.05 if lado == 'izq' else W * 0.95 - ancho; y0 = (H - alto) / 2
else: x0 = (W - ancho) / 2; y0 = H * 0.08
def texto(y, t, f, c):
    w = d.textlength(t, font=f); x = x0 + (0 if horiz and lado == 'izq' else (ancho - w) / 2 if not horiz else ancho - w)
    sombra = Image.new('L', (W, H), 0); ImageDraw.Draw(sombra).text((x + 6, y + 8), t, font=f, fill=200)
    im.paste((0, 0, 0), mask=sombra.filter(ImageFilter.GaussianBlur(6)))
    d.text((x, y), t, font=f, fill=c, stroke_width=max(3, f.size // 28), stroke_fill=(0, 0, 0))
texto(y0, l1, f1, '#FFFFFF'); texto(y0 + h1 + 10, l2, f2, color)
im.save(out, quality=92)
if horiz: im.resize((1280, 720), Image.LANCZOS).save(out.rsplit('.', 1)[0] + '_1280.jpg', quality=88)
print('portada', out, W, 'x', H)
