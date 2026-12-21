# Texto de las portadas de los Shorts del 35 (estilo nuevo, como CortoB de anim/src/PortadasPrueba.tsx): degradado a #0B1220,
# cifra grande en morado #A78BFA con halo y una palabra corta en blanco, Montserrat 800, dentro de las zonas seguras
# (arriba 260, abajo 480, derecha 160). Uso: python motor/d35/portada_cortos_texto.py [dir_renders]
import sys, os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = sys.argv[1] if len(sys.argv) > 1 else 'videos/35-inventos-error/portadas_cortos'
E = 'videos/35-inventos-error/shorts_entregar'
F = 'canal/fuentes/Montserrat-ExtraBold.ttf'; W, H = 1080, 1920; BG = (11, 18, 32); CIAN = (167, 139, 250)
SEG = dict(top=260, bottom=480, right=160, left=60)
# n.º del Short: (dato de motor/d35, archivo, cifra, palabra, arriba del bloque de texto)
# cifra siempre en morado, como el ojo (todos son Shorts del largo: misma categoría, mismo color)
CORTOS = {1: ('05', '35-01_microondas-chocolatina', '1945', 'CHOCOLATINA', 1090, (167, 139, 250)),
          2: ('02', '35-02_penicilina-por-descuido', '1928', 'DESCUIDO', 290, (167, 139, 250)),
          3: ('04', '35-03_rayos-x-por-error', '1895', 'ERROR', 1090, (167, 139, 250)),
          4: ('09', '35-04_super-glue-fracaso', '1942', 'FRACASO', 1090, (167, 139, 250)),
          5: ('01', '35-05_palomas-big-bang', '1964', 'BIG BANG', 1090, (167, 139, 250)),
          6: ('08', '35-06_velcro-perro-cardos', '1941', 'CARDOS', 1090, (167, 139, 250)),
          7: ('06', '35-07_posit-pegamento-fallido', '1968', 'FALLIDO', 290, (167, 139, 250))}

def fuente(t, tam, ancho):
    while True:
        f = ImageFont.truetype(F, tam)
        if f.getlength(t) <= ancho or tam < 40: return f
        tam -= 4

def portada(n, guia=False):
    d, nom, cifra, palabra, top, CIAN = CORTOS[n]
    im = Image.open(os.path.join(R, f'{d}_portada_v.jpg')).convert('RGB').resize((W, H), Image.LANCZOS)
    g = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(g)   # degradado: transparente hasta el 45 %, 0xAA al 70 %, 0xE6 abajo
    for y in range(H):
        p = y / H
        if top < 900: a = 0xE0 - (0xE0 - 0x99) * p / 0.3 if p < 0.3 else (0x99 * (0.52 - p) / 0.22 if p < 0.52 else 0)   # texto arriba
        else: a = 0 if p < 0.45 else (0xAA * (p - 0.45) / 0.25 if p < 0.7 else 0xAA + (0xE6 - 0xAA) * (p - 0.7) / 0.3)
        dg.line([(0, y), (W, y)], fill=int(a))
    im = Image.composite(Image.new('RGB', (W, H), BG), im, g)
    x = SEG['left'] + 20; ancho = W - x - SEG['right']
    fc = fuente(cifra, 250, ancho); fp = fuente(palabra, 108, ancho)
    yc = top; yp = top + int(250 * 0.88) + 6
    halo = Image.new('L', (W, H), 0); ImageDraw.Draw(halo).text((x, yc), cifra, font=fc, fill=200); halo = halo.filter(ImageFilter.GaussianBlur(30))
    im = Image.composite(Image.new('RGB', (W, H), CIAN), im, halo.point(lambda v: int(v * 0.6)))
    sombra = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sombra)
    ds.text((x, yc + 8), cifra, font=fc, fill=230); ds.text((x, yp + 6), palabra, font=fp, fill=230); sombra = sombra.filter(ImageFilter.GaussianBlur(14))
    im.paste(BG, (0, 0), sombra.point(lambda v: int(v * 0.8)))
    dr = ImageDraw.Draw(im); dr.text((x, yc), cifra, font=fc, fill=CIAN); dr.text((x, yp), palabra, font=fp, fill='white')
    bb = dr.textbbox((x, yp), palabra, font=fp)
    assert bb[3] <= H - SEG['bottom'] and bb[2] <= W - SEG['right'], (n, bb)
    if guia:
        for r in ((0, 0, W, SEG['top']), (0, H - SEG['bottom'], W, H), (W - SEG['right'], SEG['top'], W, H - SEG['bottom'])):
            dr.rectangle(r, outline=(255, 0, 0), width=4)
    return im, nom

if __name__ == '__main__':
    final = '--final' in sys.argv
    for n in CORTOS:
        im, nom = portada(n)
        if final:
            dst = os.path.join(E, f'{nom}_portada.jpg'); vieja = os.path.join(E, f'{nom}_portada_vieja.jpg')
            if not os.path.exists(vieja): shutil.copy2(dst, vieja)
            im.save(dst, quality=93)
        else: im.save(os.path.join(R, f'{nom}_portada.jpg'), quality=93)
        print(n, nom)
