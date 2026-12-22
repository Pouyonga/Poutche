# Miniatures V10 : vraie photo pleine image, sujet à droite, texte Anton à gauche, sans chevauchement. usage : python3 faire.py (depuis miniatures/)
import numpy as np, glob, os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1280,720; JA,RO,BL=(255,214,0),(225,26,32),(255,255,255)
AN=[p for p in glob.glob('../../../**/Anton*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Anton*.ttf',recursive=True)][0]
F=lambda z:ImageFont.truetype(AN,z)
def fond(src,y0,y1,larg,bri,sat,con=1.1):
    """photo recadrée (y0..y1), calée à droite sur « larg » pixels ; la gauche prolonge le décor, flouté"""
    i=Image.open('../assets/'+src).convert('RGB'); i=i.crop((0,int(y0*i.height),i.width,int(y1*i.height))); h=H; w=int(i.width*h/i.height); i=i.resize((w,h),Image.LANCZOS)
    c=Image.new('RGB',(W,H)); x=W-w+larg
    if x>0: c.paste(i.crop((0,0,14,h)).resize((x+230,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(14)),(0,0))
    a=Image.new('L',(w,h),255)
    if x>0: a=Image.fromarray(np.tile(np.clip(np.arange(w)/200,0,1)*255,(h,1)).astype(np.uint8))
    c.paste(i,(x,0),a); c=c.filter(ImageFilter.UnsharpMask(2,60,2))
    c=ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(c).enhance(bri)).enhance(sat)).enhance(con)
    g=np.clip(1-np.linspace(0,1,W)*1.9,0,1)[None,:,None]; return Image.fromarray((np.asarray(c)*(1-.72*g)).astype(np.uint8))
def gros(im,x,y,t,z,c=JA):
    s=Image.new('RGBA',(W,H)); ImageDraw.Draw(s).text((x+7,y+9),t,font=F(z),fill=(0,0,0,230)); im=im.convert('RGBA'); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(im).text((x,y),t,font=F(z),fill=c,stroke_width=5,stroke_fill=(0,0,0)); return im.convert('RGB')
def bande(im,x,y,t,z):
    b=F(z).getbbox(t); q=Image.new('RGBA',(b[2]-b[0]+56,b[3]-b[1]+44),RO+(255,)); ImageDraw.Draw(q).text((28-b[0],22-b[1]),t,font=F(z),fill=BL); q=q.rotate(1.5,expand=True,resample=Image.BICUBIC); im.paste(q,(x,y),q); return im
A=fond('ph_boites.jpg',.105,.62,190,1.35,1.3); A=gros(A,40,70,'−80 %',215); bande(A,46,385,'EN BOURSE',118).save('V10-miniature-A.jpg',quality=94)
B=fond('ph_af1.jpg',.12,1,250,1.12,1.25); B=gros(B,40,80,'TROP',240); bande(B,46,410,'VUES ?',165).save('V10-miniature-B.jpg',quality=94)
C=fond('ph_outlet.jpg',.14,.84,60,1.3,1.3); C=gros(C,40,50,'QUI A',190,BL); bande(C,46,330,'TOUT GÂCHÉ ?',112).save('V10-miniature-C.jpg',quality=94)
