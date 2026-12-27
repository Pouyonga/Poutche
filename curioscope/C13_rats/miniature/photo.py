# miniature C13 : vrai rat brun (Leon Haag-Fank, iNaturalist, CC BY) détouré à la main de son fond. python3 photo.py <version> <sortie>
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
ici=os.path.dirname(os.path.abspath(__file__));W,H=1920,1080;rng=np.random.default_rng(4);AX=dict(opsz=14,wdth=75,wght=800)
v,OUT,FT=sys.argv[1:4]   # FT : Bricolage Grotesque variable (ttf)
def fond(c1,c2):
    y,x=np.mgrid[0:H,0:W];d=np.clip(np.hypot((x-1050)/1150,(y-480)/800),0,1)[...,None];a=np.array(c1)*(1-d)+np.array(c2)*d+rng.normal(0,3.5,(H,W,1));return Image.fromarray(a.clip(0,255).astype('uint8'))
def colle(o,k,x,y,om=.55,fl=26,dx=14,dy=22):
    s=Image.new('L',o.size,0);s.paste(k.getchannel('A'),(x+dx,y+dy));s=s.filter(ImageFilter.GaussianBlur(fl)).point(lambda q:int(q*om));o=Image.composite(Image.new('RGB',o.size,(10,5,2)),o,s);o.paste(k,(x,y),k);return o
def queue(c):   # la queue, un peu plus rose pour ne pas passer pour une anse
    P=[(765,338),(790,278),(860,244),(930,266),(985,328),(1015,408),(1027,468),(990,478),(955,388),(915,308),(865,288),(820,298),(800,338)]
    m=Image.new('L',c.size,0);ImageDraw.Draw(m).polygon([((a/1.0125-570)/.931,(b/1.0125+90)/.931) for a,b in P],fill=255);m=np.array(m.filter(ImageFilter.GaussianBlur(3)))[...,None]/255
    a=np.array(c).astype(float);return Image.fromarray((a*(1-m)+a*np.array([1.11,.94,.94])*m).clip(0,255).astype('uint8'))
def rat(n,h,lum=1.12,con=1.12,sat=1.15):
    r=Image.open(f'{ici}/../assets/r_{n}.png').convert('RGBA');a=r.getchannel('A');c=r.convert('RGB');c=queue(c) if n=='bol' else c
    for E,q in((ImageEnhance.Brightness,lum),(ImageEnhance.Contrast,con),(ImageEnhance.Color,sat)):c=E(c).enhance(q)
    c=c.filter(ImageFilter.UnsharpMask(3,90,2));c.putalpha(a);return c.resize((int(r.width*h/r.height),h),Image.LANCZOS)
def texte(t,s,c,ec=0):
    f=ImageFont.truetype(FT,s);f.set_variation_by_axes([AX[a] for a in('opsz','wght','wdth')]);b=f.getbbox(t);k=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),(0,0,0,0));ImageDraw.Draw(k).text((20-b[0],20-b[1]),t,font=f,fill=c);return k
def panneau(lignes,w,h,bg,c,s,r,bd=None,dx=0):
    k=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(k);p=[(30+rng.uniform(-6,6)+x*w/12,30+rng.uniform(-4,4)) for x in range(13)]+[(30+w+rng.uniform(-6,6),30+h+rng.uniform(-6,6))]+[(30+w-x*w/12,30+h+rng.uniform(-5,5)) for x in range(1,13)];d.polygon(p,fill=bg)
    if bd:d.rectangle([52,52,8+w,8+h],outline=bd,width=9)
    n=len(lignes)
    for i,t in enumerate(lignes):
        q=texte(t,s,c);k.paste(q,(30+dx+(w-q.width)//2,int(30+h*(i+.5)/n-q.height/2)),q)
    z=np.array(k).astype(float);z[...,:3]=np.clip(z[...,:3]+rng.normal(0,6,z.shape[:2]+(1,)),0,255);return Image.fromarray(z.astype('uint8')).rotate(r,expand=True,resample=Image.BICUBIC)
def bras(h):   # le bras du rat (même photo) repassé devant le panneau
    r=rat('bol',h,1.1,1.15,1.25);r0=Image.open(f'{ici}/../assets/r_bol.png').convert('RGBA');q=np.array(r0.convert('RGB').convert('HSV')).astype(float);sat=np.array(Image.fromarray(q[...,1].astype('uint8')).filter(ImageFilter.GaussianBlur(2))).astype(float)
    m=Image.new('L',r0.size,0);ImageDraw.Draw(m).polygon([(450+a,550+b) for a,b in[(330,60),(372,180),(400,235),(392,300),(362,370),(352,425),(250,495),(170,600),(175,630),(195,665),(245,705),(300,690),(370,655),(352,540),(420,480),(500,410),(560,345),(610,270),(700,185),(740,130),(700,20)]],fill=255);m=Image.fromarray((np.array(m)*np.where(np.arange(sat.shape[0])[:,None]>1005,np.clip((40-sat)/10,0,1),1)).astype('uint8')).filter(ImageFilter.GaussianBlur(1.3))
    r.putalpha(Image.fromarray(np.minimum(np.array(m.resize(r.size,Image.LANCZOS)),np.array(r.getchannel('A')))));return r
if v in 'AEF':   # le rat accoudé, le bras devant le panneau
    o=fond(*dict(A=((214,244,84),(150,204,28)),E=((120,205,235),(30,120,175)),F=((255,226,70),(247,186,18)))[v]);h=1160;X,Y=570,-90;r=rat('bol',h,1.1,1.15,1.25);o=colle(o,r,X,Y);pn=panneau(['ILLÉGAL ICI'],1330,340,(214,28,20),(255,255,255),262,-3,dx=-105);o=colle(o,pn,10,H-455);b=bras(h);s_=Image.new('L',o.size,0);s_.paste(b.getchannel('A'),(X+10,Y+12));zone=Image.new('L',o.size,0);zone.paste(pn.getchannel('A'),(10,H-455));s_=Image.fromarray((np.array(s_.filter(ImageFilter.GaussianBlur(9))).astype(float)*np.array(zone)/255*.5).astype('uint8'));o=Image.composite(Image.new('RGB',o.size,(60,0,0)),o,s_);o.paste(b,(X,Y),b)
if v=='B':   # l'étiquette est collée sur le bol
    o=fond((255,214,40),(244,170,10));r=rat('bol',1040);X=430;o=colle(o,r,X,40);pn=panneau(['ILLÉGAL','ICI'],640,360,(222,34,24),(255,255,255),190,-4);o=colle(o,pn,X+40,H-440,.4,12,6,10)
if v=='C':   # avis de recherche
    o=Image.open(ici+'/../assets/i_bois.jpg').convert('RGB');k=panneau([''],1130,1000,(236,214,168),(40,24,14),10,3,(60,34,18));t=texte('ILLÉGAL ICI',210,(40,24,14));k2=k.copy();k2.paste(t.rotate(3,expand=True,resample=Image.BICUBIC),((k.width-t.width)//2,70),t.rotate(3,expand=True,resample=Image.BICUBIC));r=rat('bol',720);o=colle(o,k2,330,-10);o=colle(o,r,470,330)
if v=='D':   # face caméra
    s=Image.open(ici+'/../assets/p_rocher.jpg').convert('RGB');s=s.crop((420,60,1500,668)).resize((W,H),Image.LANCZOS);o=ImageEnhance.Brightness(ImageEnhance.Contrast(s).enhance(1.15)).enhance(1.25);pn=panneau(['ILLÉGAL ICI'],1080,290,(222,34,24),(255,255,255),240,-3);o=colle(o,pn,60,H-360)
o.resize((1280,720),Image.LANCZOS).save(OUT,quality=94)
