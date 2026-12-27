# miniature « deux volants » : vraie Bugatti de 1925 mise en miroir, Champs-Élysées à travers le pare-brise
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp';sys.argv=[sys.argv[0],'',OUT]
from PIL import ImageOps
exec(open('maquettes.py').read().split('for n,f in dict(X=finale)')[0])
def cabine():
    b=Image.open('bugatti.jpg').convert('RGB');k=3;X0,Y0=450,20
    rim=[(-60,284),(460,298),(560,298),(760,308),(950,343),(1150,383),(1300,438),(1430,488),(1550,580),(1660,680),(1740,735)]
    ring=[(262,296),(330,233),(400,178),(480,128),(570,87),(680,53),(800,33),(930,28),(1060,45),(1170,77),(1280,127),(1370,187),(1450,262),(1530,355),(1592,432),(1642,520),(1682,640),(1698,725)]
    trou=[(563,262),(558,228),(590,197),(630,172),(700,152),(780,147),(870,135),(940,149),(1010,152),(1060,162),(1110,167),(1160,202),(1230,222),(1275,267),(1330,292),(1370,337),(1415,372),(1437,412),(1437,466),(1425,486),(1300,438),(1150,383),(950,343),(760,308),(582,300)]
    w,h=1024*k,768*k;m=Image.new('L',(w,h),255);d=ImageDraw.Draw(m);T=lambda P:[(x+X0*k,y+Y0*k) for x,y in P]
    d.polygon(T([(-1400,-100),(1740,-100)]+rim[::-1]+[(-1400,284)]),fill=0)
    d.polygon(T(ring+[(1500,900),(300,900)]),fill=255);d.polygon(T(trou),fill=0)
    b=b.resize((w,h),Image.LANCZOS);b.putalpha(m.filter(ImageFilter.GaussianBlur(2.2)));b=b.crop((455*k,20*k,1024*k,768*k))
    g=Image.new('RGBA',(b.width*2,b.height));g.paste(b,(b.width,0));
    q=b.copy();ox=(X0-455)*k   # côté gauche : cadrans et compteurs remis à l'endroit
    for x0,y0,x1,y1 in((448,485,560,515),(462,653,550,682)):
        z=(x0+ox,y0,x1+ox,y1);q.paste(q.crop(z).transpose(Image.FLIP_LEFT_RIGHT),z)
    for x,y,r in((1370,868,104),):
        z=(x-r+ox,y-r,x+r+ox,y+r);n=Image.new('L',(2*r,2*r),0);ImageDraw.Draw(n).ellipse((2,2,2*r-2,2*r-2),fill=255);q.paste(q.crop(z).transpose(Image.FLIP_LEFT_RIGHT),z[:2],n)
    g.paste(q.transpose(Image.FLIP_LEFT_RIGHT),(0,0))
    g=g.resize((W,round(g.height*W/g.width)),Image.LANCZOS);a=g.split()[3]
    r=g.convert('RGB').filter(ImageFilter.UnsharpMask(2.4,60,2));r=ImageEnhance.Contrast(ImageEnhance.Color(r).enhance(1.45)).enhance(1.05);
    # moitié droite éteinte : l'œil va au volant de gauche
    x=W//2;p=r.crop((x,0,W,r.height)).convert('L').point(lambda v:int(v*.56));r.paste(ImageOps.colorize(p,(6,8,12),(226,232,240)),(x,0));r.putalpha(a);return r
def monte(bg,y):
    o=bg.copy();c=cabine();a=Image.new('L',(W,H));a.paste(c.split()[3],(0,y));ombre(o,a,0,-4,8,.35);t=Image.new('RGB',(W,H));t.paste(c.convert('RGB'),(0,y));o.paste(t,(0,0),a);return o
def paris(l,x,y,ciel=True):   # photo retournée : brume réduite, pierre réchauffée, ciel bleu à la place du ciel brûlé
    import numpy as np
    b=Image.open('champs.jpg').convert('RGB').transpose(Image.FLIP_LEFT_RIGHT).crop((x,y,x+l,y+round(l*9/16))).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2))
    A=np.asarray(b).astype(float)/255;L=A.min(2);hs=(300-y)*W/l
    m=np.clip((L-.60)/.12,0,1);m[int(hs):]=0;m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2))).astype(float)[...,None]/255
    # immeubles derrière l'Arc effacés, sauf les arbres
    e=Image.new('L',(W,H),0);d=ImageDraw.Draw(e);f=1.5
    for P in([(408,0),(460,0),(460,92),(441,96),(441,108),(458,124),(458,345),(330,345),(330,160),(322,85),(270,60),(270,0)],[(829,0),(975,0),(975,345),(829,345),(829,124),(843,108),(843,92),(829,86)]):d.polygon([(a*f,c*f) for a,c in P],fill=255)
    vert=np.asarray(Image.fromarray((((A[...,1]>A[...,0]+.012)|(L<.36))*255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.5))).astype(float)/255
    m=np.maximum(m,(np.asarray(e.filter(ImageFilter.GaussianBlur(1)))/255*(1-vert))[...,None])
    yy=np.linspace(0,1,H)[:,None,None];v=np.clip((L-.22)/.2,0,1)[...,None];B=(np.clip((A-.16)/.60,0,1)**.92*np.array([1.10,1.0,.80]))*v+(A**.62*np.array([.95,1.06,.8]))*(1-v);g=B.mean(2,keepdims=True);B=np.clip(g+(B-g)*1.35,0,1)
    C=np.array([.16,.52,.90])*(1-np.clip(yy*2.2,0,1))+np.array([.72,.88,.98])*np.clip(yy*2.2,0,1)
    return Image.fromarray(((B*(1-m)+C*m)*255).clip(0,255).astype('uint8'))
T1=lambda o:et(o,'À GAUCHE ?',960,955,230,-2,JA,EN)
def decor(dx,z=1.0):   # Arc net et doré, décalé de dx ; arbres de gauche repris en miroir à droite (feu et panneau supprimés)
    import numpy as np
    b=paris(960,45,0);A=np.asarray(b).astype(float)/255;f=1.5
    q=Image.new('L',(W,H),0);ImageDraw.Draw(q).polygon([(a*f,c*f) for a,c in [(452,8),(822,8),(822,88),(838,94),(838,110),(823,124),(823,420),(455,420),(455,124),(434,110),(434,94),(452,88)]],fill=255)
    ImageDraw.Draw(q).polygon([(a*f,c*f) for a,c in [(579,200),(697,200),(697,345),(579,345)]],fill=0)   # vide sous la voûte
    bleu=((A[...,2]>A[...,0]+.02)*255).astype('uint8');q=ImageChops.multiply(q,ImageChops.invert(Image.fromarray(bleu)).filter(ImageFilter.MedianFilter(5))).filter(ImageFilter.GaussianBlur(1.3))
    L=A.mean(2,keepdims=True);t=np.clip((L-.24)/.42,0,1);t=t*t*(3-2*t)*.45+t*.55
    or_=np.array([.30,.17,.09])*(1-t)+np.array([1.0,.86,.58])*t;arc=Image.fromarray((or_*255).clip(0,255).astype('uint8')).filter(ImageFilter.UnsharpMask(5,90,2))
    yy=np.linspace(0,1,H)[:,None,None];o=Image.fromarray(np.broadcast_to((np.array([.13,.50,.92])*(1-np.clip(yy*2.2,0,1))+np.array([.75,.90,.99])*np.clip(yy*2.2,0,1))*255,(H,W,3)).astype('uint8'))
    n=(int(W*z),int(H*z));cx=958;o.paste(arc.resize(n,Image.LANCZOS),(int(cx-cx*z+dx),int(-12*z)),q.resize(n,Image.LANCZOS))
    t_=Image.new('L',(W,H),0);ImageDraw.Draw(t_).polygon([(a*f,c*f) for a,c in [(0,0),(262,0),(285,60),(318,85),(328,160),(345,235),(420,300),(430,420),(0,420)]],fill=255)
    vert=Image.fromarray((((A[...,1]>A[...,2]+.03)&(A[...,1]>A[...,0]-.10))*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(5));t_=ImageChops.multiply(t_,vert).filter(ImageFilter.GaussianBlur(1.3))
    o.paste(b,(0,0),t_);F=Image.FLIP_LEFT_RIGHT;o.paste(b.transpose(F),(150,0),t_.transpose(F))
    bas=b.crop((0,300,300,620));[o.paste(z,(x,560)) for z,x in((bas,0),(bas.transpose(F),W-300))];return o   # feuillage prolongé derrière les volants
def finale():
    o=monte(decor(290),372);et(o,'À GAUCHE ?',505,165,258,-3,RO,CR);return o
if __name__=='__main__':finale().convert('RGB').resize((1280,720),Image.LANCZOS).save(OUT+'/C15_gauche.jpg',quality=94)
