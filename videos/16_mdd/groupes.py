# Vraies captures Rappel Conso rapprochées côte à côte (rien n'est réécrit) : photo, nom, marque, puis ligne « Marque de salubrité »
import json
from PIL import Image
o=lambda f:Image.open(f'assets/{f}.png').convert('RGB')
def code(i,m=(75,45)):
    im=o(f'f{i}_code');h=json.load(open(f'assets/f{i}_code.json'))['hl'];y=h['y']*im.height;b=(h['y']+h['h'])*im.height
    return im.crop((90,int(y-m[0]),1090,int(b+m[1]-22)))
def carte(i,ph=True,bas=690):
    im=o(f'f{i}_carte'); t=im.crop((90,im.height-bas,1090 if not ph else 1830,im.height-190 if bas<=690 else im.height-190))
    return im,t
def grille(nom,ids,cols,photo,W=1000):
    T=[]
    for i,bas in ids:
        im=o(f'f{i}_carte');parts=[]
        if photo:
            p=im.crop((30,20,1780,im.height-bas-140));q=Image.new('RGB',(W,620),p.getpixel((5,p.height//2)));p.thumbnail((W-60,600));q.paste(p,((W-p.width)//2,(620-p.height)//2));parts.append(q)
        t=im.crop((90,im.height-bas,1890,im.height-175));t=t.resize((W,int(t.height*W/1800)),1);parts.append(t)
        k=code(i);parts.append(k.resize((W,int(k.height*W/1000)),1))
        H=sum(x.height for x in parts);c=Image.new('RGB',(W,H),(246,246,246));y=0
        for x in parts:c.paste(x,(0,y));y+=x.height
        T.append(c)
    h=max(t.height for t in T);g=16;R=-(-len(T)//cols);im=Image.new('RGB',(cols*W+(cols-1)*g,R*h+(R-1)*g),(25,25,28))
    for n,t in enumerate(T):
        q=Image.new('RGB',(W,h),(246,246,246));q.paste(t,(0,0));im.paste(q,(n%cols*(W+g),n//cols*(h+g)))
    im.save(f'assets/{nom}.png');print(nom,im.size)
grille('g_six',[(9439,760),(9423,690),(9434,690),(9432,690),(9463,690),(9457,690)],3,False)
grille('g_yop',[(24071,760),(24083,690),(24078,690)],3,True)
grille('g_comte',[(14391,690),(14395,690)],2,True)
grille('g_creme',[(3727,690),(12025,690)],2,True)
grille('g_chevre',[(8105,690),(8111,690),(8094,690)],3,True)
