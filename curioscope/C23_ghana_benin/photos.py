# photos/*.jpg + photos/credits.json -> assets/p_*.jpg + assets/credits.json + assets/fond.png
# R : recadrages (nom d'arrivée : photo, x0, y0, x1 en parts de l'image ; hauteur = 16/9)
import json,os
from PIL import Image,ImageFilter,ImageChops
C=json.load(open('photos/credits.json'));O={}
pap=Image.open('anim/papier.png').convert('RGB').resize((1920,1080));fond=ImageChops.multiply(Image.new('RGB',(1920,1080),(227,185,176)),pap);fond.save('assets/fond.png')
R=dict(indep=('indep',0,.12,1),porte=('porte',.12,.02,.93),amazone=('amazone',.0,.02,1),oualata=('oualata',0,.33,1),carte_ang=('hansen',.47,.43,.80),carte_dah=('hansen',.04,.40,.72),
 bellin_roy=('bellin',.52,.10,.96),bellin_golfe=('bellin',.26,.36,.98),abomey=('abomey',.25,.30,.65),abomey2=('abomey2',0,.12,1),boston=('boston',0,.1,1),
 bronze3=('bronze3',.12,.17,.88),bronze2=('bronze2',.12,.16,.88),bronze1=('bronze1',.2,.16,.8),gold=('gh1s',.30,.02,.76),surcharge=('gh1s',.08,.21,.70),surcharge6=('gh6',.36,.19,.93))
def ecrire(n,im,s):
    q=C[s];O['p_'+n]=dict(titre=q['titre'],musee=q['auteur']+', '+q['licence'].replace('Public domain','domaine public'),page=q['page']);im.save(f'assets/p_{n}.jpg',quality=93)
for n,(s,x0,y0,x1) in R.items():
    im=Image.open(f'photos/{s}.jpg').convert('RGB');w,h=im.size;W=(x1-x0)*w;H=W*9/16;y=max(0,min(y0*h,h-H))
    im=im.crop((int(x0*w),int(y),int(x1*w),int(min(h,y+H))))
    g=1920 if W<1920 else min(2600,int(W));im=im.resize((g,round(g*9/16)),Image.LANCZOS)
    if W<700: im=im.filter(ImageFilter.UnsharpMask(3,70,2))
    ecrire(n,im,s)
def pose(n,L):   # timbres posés sur le buvard, avec ombre
    o=fond.copy()
    for s,h,cx,cy,r in L:
        im=Image.open(f'photos/{s}.jpg').convert('RGBA');im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS).rotate(r,expand=True,resample=Image.BICUBIC)
        m=im.getchannel('A');sh=Image.new('RGBA',o.size,(0,0,0,0));k=Image.new('RGBA',im.size,(27,20,45,150));k.putalpha(m.point(lambda v:v*150//255));p=(cx-im.width//2,cy-im.height//2)
        sh.paste(k,(p[0]+14,p[1]+22));sh=sh.filter(ImageFilter.GaussianBlur(16));o=Image.alpha_composite(o.convert('RGBA'),sh);o.paste(im,p,im);o=o.convert('RGB')
    ecrire(n,o,L[0][0])
pose('timbre',[('gh1s',860,960,520,-2)]);pose('timbres2',[('gh6',700,1390,500,3),('gh1s',700,510,520,-3)])
json.dump(O,open('assets/credits.json','w'),ensure_ascii=False,indent=1);print(len(O),*O)
