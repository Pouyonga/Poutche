# Photos de petite taille posées sur un fond flouté : elles restent nettes à l'écran. usage : python3 cartes.py <dossier des images jointes>
import sys,numpy as np
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
S=sys.argv[1]; W,H=2496,1404
def fond(im):
    s=max(W/im.width,H/im.height); f=im.resize((int(im.width*s)+1,int(im.height*s)+1)); x,y=(f.width-W)//2,(f.height-H)//2
    return ImageEnhance.Brightness(ImageEnhance.Color(f.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(60))).enhance(.7)).enhance(.32)
def carte(n,out,crop=None,h=1130,cx=.68,bg=None):
    im=Image.open(f'{S}/{n}.jpg').convert('RGB'); im=im.crop(crop) if crop else im
    p=im.resize((int(im.width*h/im.height),h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2)); b=fond(bg or im)
    x,y=int(W*cx-p.width/2),(H-h)//2; o=Image.new('L',(W,H)); ImageDraw.Draw(o).rectangle((x-6,y+10,x+p.width+22,y+h+26),fill=190); b.paste((0,0,0),(0,0),o.filter(ImageFilter.GaussianBlur(26)))
    b.paste(p,(x,y)); b.save(f'assets/{out}.jpg',quality=94)
def plein(n,out):
    im=Image.open(f'{S}/{n}.jpg').convert('RGB'); s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,80,2)); im.save(f'assets/{out}.jpg',quality=94)
plein(1,'ph_70'); plein(7,'ph_ballots')
carte(3,'ph_derniers',h=1060,cx=.69); carte(14,'ph_pct',(0,30,510,470)); carte(13,'ph_table'); carte(6,'ph_tag',(80,0,367,447),cx=.72)
carte(4,'ph_sac',(40,0,420,447),cx=.70)
