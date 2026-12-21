# Miniatura del vídeo 35: compone el render de d90.py (blender -b -P motor/d35/render.py -- 90 <dir> h - 1.0) con el ojo y el titular.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
import sys
S=sys.argv[1] if len(sys.argv)>1 else 'C:/Users/migue/AppData/Local/Temp/claude/s/292843987261/scratchpad/mini/'
MORADO=len(sys.argv)>2 and sys.argv[2]=='morado'   # versión morada: ojo, brillo y ERROR en #A78BFA
AC=(167,139,250) if MORADO else (245,158,11); SUF='_morado' if MORADO else ''
F='canal/fuentes/Montserrat-ExtraBold.ttf'; W,H=1920,1080
im=Image.open(S+'90_p_h.jpg').convert('RGB')
im=ImageEnhance.Brightness(im).enhance(1.12)
# ventana del microondas: brillo naranja interior + ojo que mira desde dentro
x0,y0,x1,y1=1105,352,1625,612
cap=Image.new('RGB',(W,H),(0,0,0)); ImageDraw.Draw(cap).rectangle((x0,y0,x1,y1),fill=(int(AC[0]*0.6),int(AC[1]*0.45),int(AC[2]*0.6)) if MORADO else (150,70,10))
cap=cap.filter(ImageFilter.GaussianBlur(40)); im=ImageChops.screen(im,cap)
ojo=Image.open('canal/logo.png').convert('L'); h=int((y1-y0)*1.3); ojo=ojo.resize((int(ojo.width*h/ojo.height),h),Image.LANCZOS)
ojo=ImageEnhance.Contrast(ojo).enhance(1.4)
tint=Image.merge('RGB',[ojo.point(lambda v,k=k:min(255,int(v*AC[k]/255))) for k in range(3)])
capa=Image.new('RGB',(W,H),(0,0,0)); cx=(x0+x1)//2-ojo.width//2; cy=(y0+y1)//2-h//2; capa.paste(tint,(cx,cy))
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rounded_rectangle((x0,y0,x1,y1),20,fill=255); mask=mask.filter(ImageFilter.GaussianBlur(6))
capa=Image.composite(capa,Image.new('RGB',(W,H)),mask)
im=ImageChops.screen(im,capa); im=ImageChops.screen(im,capa.filter(ImageFilter.GaussianBlur(25)))
# halo sobre el cristal (rebote hacia la mesa)
# viñeta izquierda hacia #0B1220 para el texto
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
for x in range(W): d.line([(x,0),(x,H)],fill=int(max(0,200-x*0.25)))
im=Image.composite(Image.new('RGB',(W,H),(11,18,32)),im,m)
def txt(xy,s,tam,col):
    f=ImageFont.truetype(F,tam); sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).text((xy[0]+5,xy[1]+8),s,font=f,fill=230)
    sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste((0,0,0),(0,0),sh); ImageDraw.Draw(im).text(xy,s,font=f,fill=col)
txt((90,300),'NACIDOS',150,'white')
txt((90,465),'DE UN',150,'white')
txt((90,630),'ERROR',178,AC)
im.save(f'videos/35-inventos-error/portada_h{SUF}.jpg',quality=95)
im.resize((1280,720),Image.LANCZOS).save(f'videos/35-inventos-error/portada_h{SUF}_1280.jpg',quality=90)
im.resize((320,180),Image.LANCZOS).save(S+'movil.jpg')
