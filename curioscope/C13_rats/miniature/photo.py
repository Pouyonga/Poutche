# miniature C13 : vrai rat brun (Leon Haag-Fank, iNaturalist, CC BY) détouré à la main de son fond. python3 photo.py <version> <sortie>
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
ici=os.path.dirname(os.path.abspath(__file__));W,H=1920,1080;rng=np.random.default_rng(4);DX,DY=83,-289;BQ0,BQ1,BQ2,BQ3=462,453,447,445;AX=dict(opsz=14,wdth=75,wght=800)
v,OUT,FT=sys.argv[1:4]   # FT : Bricolage Grotesque variable (ttf)
def fond(c1,c2):
    y,x=np.mgrid[0:H,0:W];d=np.clip(np.hypot((x-1050)/1150,(y-480)/800),0,1)[...,None];a=np.array(c1)*(1-d)+np.array(c2)*d+rng.normal(0,3.5,(H,W,1));return Image.fromarray(a.clip(0,255).astype('uint8'))
def colle(o,k,x,y,om=.55,fl=26,dx=14,dy=22):
    s=Image.new('L',o.size,0);s.paste(k.getchannel('A'),(x+dx,y+dy));s=s.filter(ImageFilter.GaussianBlur(fl)).point(lambda q:int(q*om));o=Image.composite(Image.new('RGB',o.size,(10,5,2)),o,s);o.paste(k,(x,y),k);return o
def sansqueue(r):   # la queue enroulée ressemblait à une anse : effacée (fond hors du bol, intérieur du bol reconstruit)
    import cv2
    P=[(752,345),(785,270),(860,234),(935,256),(992,322),(1022,408),(1034,474),(985,486),(950,395),(910,318),(865,297),(822,305),(806,345)]
    P=[((a/1.0125-570)/.931,(b/1.0125+90)/.931) for a,b in P];m=Image.new('L',r.size,0);ImageDraw.Draw(m).polygon(P,fill=255);m=np.array(m.filter(ImageFilter.MaxFilter(9)))
    a=np.array(r);h,w=m.shape;yy,xx=np.mgrid[0:h,0:w]
    bord=lambda X:np.interp(X,[186,300,420,470],[BQ0,BQ1,BQ2,BQ3])   # bord arrière du bol
    hors=(yy<bord(xx));a[...,3]=np.where((m>0)&hors,0,a[...,3]);zone=((m>0)&~hors).astype('uint8')*255
    q=a[...,:3].astype(float);ref=np.stack([cv2.GaussianBlur(q[:,335:360].mean(1),(1,9),0) for _ in [0]])[0]   # couleur de la paroi, ligne par ligne
    k=cv2.GaussianBlur(zone,(0,0),3)[...,None]/255.;dec=np.clip(yy-(bord(xx)-bord(348)),0,h-1).astype(int);bruit=np.random.default_rng(2).normal(0,4,(h,w,1));q=q*(1-k)+(ref[dec]*.93+bruit)*k;a[...,:3]=q.clip(0,255);return Image.fromarray(a)
def rat(n,h,lum=1.12,con=1.12,sat=1.15):
    r=Image.open(f'{ici}/../assets/r_{n}.png').convert('RGBA');r=sansqueue(r) if n=='bol' else r;a=r.getchannel('A');c=r.convert('RGB')
    for E,q in((ImageEnhance.Brightness,lum),(ImageEnhance.Contrast,con),(ImageEnhance.Color,sat)):c=E(c).enhance(q)
    c=c.filter(ImageFilter.UnsharpMask(3,90,2));c.putalpha(a);return c.resize((int(r.width*h/r.height),h),Image.LANCZOS)
def texte(t,s,c,ec=0):
    f=ImageFont.truetype(FT,s);f.set_variation_by_axes([AX[a] for a in('opsz','wght','wdth')]);b=f.getbbox(t);k=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),(0,0,0,0));ImageDraw.Draw(k).text((20-b[0],20-b[1]),t,font=f,fill=c);return k
def panneau(lignes,w,h,bg,c,s,r,bd=None,dx=0):
    k=Image.new('RGBA',(w+60,h+60),(0,0,0,0));d=ImageDraw.Draw(k);p=[(30+rng.uniform(-6,6)+x*w/12,30+rng.uniform(-4,4)) for x in range(13)]+[(30+w+rng.uniform(-6,6),30+h+rng.uniform(-6,6))]+[(30+w-x*w/12,30+h+rng.uniform(-5,5)) for x in range(1,13)];d.polygon(p,fill=bg)
    if bd:d.rectangle([52,52,8+w,8+h],outline=bd,width=9)
    n=len(lignes)
    for i,t in enumerate(lignes):
        q=texte(t,s,c);k.paste(q,(30+dx+(w-q.width)//2,int(30+h*(i+.5)/n-q.height/2)+(20-12*i if n>1 else 0 if v in 'LM' else 0)),q)
    z=np.array(k).astype(float);z[...,:3]=np.clip(z[...,:3]+rng.normal(0,6,z.shape[:2]+(1,)),0,255);return Image.fromarray(z.astype('uint8')).rotate(r,expand=True,resample=Image.BICUBIC)
def bras(h,lum=1.1,con=1.15):   # le bras du rat (même photo) repassé devant le panneau
    r=rat('bol',h,lum,con,1.25);r0=Image.open(f'{ici}/../assets/r_bol.png').convert('RGBA');q=np.array(r0.convert('RGB').convert('HSV')).astype(float);sat=np.array(Image.fromarray(q[...,1].astype('uint8')).filter(ImageFilter.GaussianBlur(2))).astype(float)
    m=Image.new('L',r0.size,0);ImageDraw.Draw(m).polygon([(450+a,550+b) for a,b in[(330,60),(372,180),(400,235),(392,300),(362,370),(352,425),(250,495),(170,600),(175,630),(195,665),(245,705),(300,690),(370,655),(352,540),(420,480),(500,410),(560,345),(610,270),(700,185),(740,130),(700,20)]],fill=255);m=Image.fromarray((np.array(m)*np.where(np.arange(sat.shape[0])[:,None]>1005,np.clip((40-sat)/10,0,1),1)).astype('uint8')).filter(ImageFilter.GaussianBlur(1.3))
    r.putalpha(Image.fromarray(np.minimum(np.array(m.resize(r.size,Image.LANCZOS)),np.array(r.getchannel('A')))));return r
def toise(o,c,n0=40):   # mur gradué des photos d'identité judiciaire
    k=Image.new('RGBA',o.size,(0,0,0,0));d=ImageDraw.Draw(k)
    for i in range(9):
        y=(70 if v not in 'JK' else 62)+i*95;g=i%2==0;q=texte(str(n0-i*5),135,c+(255,)) if g and i<(4 if v in 'JKLM' else 6) else None
        d.rectangle([q.width+75 if q else 0,y,W,y+(12 if g else 5)],fill=c+(255 if g else 150,))
        if q:k.paste(q,(50,y+6-q.height//2),q)
    o=o.convert('RGBA');o.alpha_composite(k.filter(ImageFilter.GaussianBlur(1)));return o.convert('RGB')
if v in 'AEFGHI':   # le rat accoudé, le bras devant le panneau
    o=fond(*dict(A=((214,244,84),(150,204,28)),E=((120,205,235),(30,120,175)),F=((255,226,70),(247,186,18)),G=((214,244,84),(160,212,34)),H=((250,248,238),(205,212,214)),I=((255,226,70),(247,186,18)))[v]);o=toise(o,(28,32,30)) if v in 'GHI' else o;h=1160;X,Y=570,-90;r=rat('bol',h,1.1,1.15,1.25);o=colle(o,r,X,Y);pn=panneau(['ILLÉGAL ICI'],1330,340,(214,28,20),(255,255,255),262,-3,dx=-105);o=colle(o,pn,10,H-455);b=bras(h);s_=Image.new('L',o.size,0);s_.paste(b.getchannel('A'),(X+10,Y+12));zone=Image.new('L',o.size,0);zone.paste(pn.getchannel('A'),(10,H-455));s_=Image.fromarray((np.array(s_.filter(ImageFilter.GaussianBlur(9))).astype(float)*np.array(zone)/255*.5).astype('uint8'));o=Image.composite(Image.new('RGB',o.size,(60,0,0)),o,s_);o.paste(b,(X,Y),b)
def suspect():   # le rat seul, sans bol ni queue ; renvoie (corps, pattes passées devant la pancarte). Moustaches redessinées sur celles de la photo
    r=Image.open(f'{ici}/../assets/r_bol.png').convert('RGBA');K=3
    def m_(P,f=1.2):m=Image.new('L',(r.width*K,r.height*K),0);ImageDraw.Draw(m).polygon([(a*K,b*K) for a,b in P],fill=255);return np.array(m.resize(r.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(f))).astype(float)/255
    a=np.array(r).astype(float)
    ote=np.maximum(m_([(0,300),(195,330),(300,330),(385,378),(440,428),(470,441),(505,443),(488,462),(480,480),(476,505),(472,530),(478,552),(492,574),(505,584),(530,640),(565,636),(640,634),(700,648),(770,680),(830,715),(840,800),(700,1246),(0,1246)]),0);a[...,3]*=1-ote
    c=Image.fromarray(a.clip(0,255).astype('uint8'));w=Image.new('RGBA',(r.width*K,r.height*K),(0,0,0,0));d=ImageDraw.Draw(w)
    for (x0,y0),(x1,y1),(x2,y2) in[((500,468),(430,436),(330,428)),((486,488),(420,486),(318,508)),((478,508),(410,518),(312,556)),((476,524),(415,545),(318,604)),((482,553),(440,585),(372,640))]:
        q=[((1-t)**2*x0+2*t*(1-t)*x1+t*t*x2,(1-t)**2*y0+2*t*(1-t)*y1+t*t*y2,t) for t in np.linspace(0,1,40)]
        for (A,B,t),(C,D,_) in zip(q,q[1:]):d.line([A*K,B*K,C*K,D*K],fill=(58,48,44,int(235*(1-.55*t))),width=max(2,int(K*2.3*(1-.6*t))))
    c.alpha_composite(w.resize(r.size,Image.LANCZOS))
    pat=m_([(500,578),(470,587),(440,605),(425,622),(420,640),(395,655),(375,662),(367,678),(383,677),(400,679),(430,662),(442,655),(432,678),(418,692),(410,714),(425,711),(438,701),(448,680),(460,665),(468,654),(478,647),(488,643),(491,652),(489,672),(485,690),(484,702),(500,702),(510,692),(518,650),(524,638),(545,640),(560,628),(575,570)])
    b=np.array(r).astype(float);b[...,:3]=b[...,:3]*1.0;b[...,3]*=pat;return c,Image.fromarray(b.clip(0,255).astype('uint8'))
def net(c,h,lum=1.1,con=1.15,sat=1.25):
    a=c.getchannel('A');c=c.convert('RGB')
    for E,q in((ImageEnhance.Brightness,lum),(ImageEnhance.Contrast,con),(ImageEnhance.Color,sat)):c=E(c).enhance(q)
    c=c.filter(ImageFilter.UnsharpMask(3,90,2));c.putalpha(a);return c.resize((int(c.width*h/c.height),h),Image.LANCZOS)
if v in 'JK':   # photo d'identité judiciaire : le suspect tient sa pancarte
    o=toise(fond(*dict(J=((250,248,238),(205,212,214)),K=((255,226,70),(247,186,18)))[v]),(28,32,30));h=1190;X,Y=480,-105;f=h/1246;c,p2=suspect();o=colle(o,net(c,h),X,Y)
    pn=panneau(['ILLÉGAL','ICI'],1800,600,(214,28,20),(255,255,255),300,-2.6,dx=-425);PX,PY=20,432;o=colle(o,pn,PX,PY)
    zone=Image.new('L',o.size,0);zone.paste(pn.getchannel('A'),(PX,PY))
    for b in(net(p2,h,1.1,1.15,1.1),bras(h)):
        s_=Image.new('L',o.size,0);s_.paste(b.getchannel('A'),(X+10,Y+12));s_=Image.fromarray((np.array(s_.filter(ImageFilter.GaussianBlur(9))).astype(float)*np.array(zone)/255*.5).astype('uint8'));o=Image.composite(Image.new('RGB',o.size,(60,0,0)),o,s_);o.paste(b,(X,Y),b)
if v=='N':   # essai : rat de face
    o=toise(fond((250,248,238),(205,212,214)),(28,32,30));r=Image.open(f'{ici}/../assets/r_gris.png').convert('RGBA');q=np.array(r).astype(float);q[...,:3]=(q[...,:3]-60)*1.75+np.array([22,8,-8]);r=net(Image.fromarray(q.clip(0,255).astype('uint8')),1180,1.05,1.15,1.7);o=colle(o,r,560,-20);pn=panneau(['ILLÉGAL ICI'],1840,430,(214,28,20),(255,255,255),346,-1.6,dx=-95);o=colle(o,pn,8,558)
if v in 'LM':   # version retenue : les deux pattes sur le bord de la pancarte, tout le corps derrière
    o=toise(fond(*dict(L=((250,248,238),(205,212,214)),M=((255,226,70),(247,186,18)))[v]),(28,32,30));f=1.04;h=int(1246*f);X,Y=430,-62;c,p2=suspect()
    a=c.getchannel('A');bd=np.array(a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))).astype(float);A=np.array(a).astype(float);A[:,1130:]=bd[:,1130:];A[740:]=0;C=np.array(c).astype(float);C[...,:3]*=(1-.5*np.clip((np.arange(C.shape[1])-1090)/190,0,1)**1.3)[None,:,None];C[...,3]=A;c=Image.fromarray(C.clip(0,255).astype('uint8'))   # dos arrondi par l'ombre
   
    o=colle(o,net(c,h),X,Y);pn=panneau(['ILLÉGAL  ICI'],1840,430,(214,28,20),(255,255,255),346,-1.6,dx=-95);PX,PY=8,558;o=colle(o,pn,PX,PY)
    zone=Image.new('L',o.size,0);zone.paste(pn.getchannel('A'),(PX,PY));m=bras(h,.86,1.3);q=np.array(m).astype(float);yy=np.arange(q.shape[0])[:,None]/f;q[...,:3]*=np.array([1.03,.97,.94]);q[...,3]*=np.clip((yy-985)/40,0,1);m=Image.fromarray(q.clip(0,255).astype('uint8'));e_=.9;m=m.resize((int(m.width*e_),int(m.height*e_)),Image.LANCZOS)
    for b,x_,y_ in((net(p2,h,.98,1.2,1.1),X,Y),(m,X+DX,Y+DY)):
        s_=Image.new('L',o.size,0);s_.paste(b.getchannel('A'),(x_+8,y_+12));s_=Image.fromarray((np.array(s_.filter(ImageFilter.GaussianBlur(8))).astype(float)*np.array(zone)/255*.55).astype('uint8'));o=Image.composite(Image.new('RGB',o.size,(60,0,0)),o,s_);o.paste(b,(x_,y_),b)
if v=='B':   # l'étiquette est collée sur le bol
    o=fond((255,214,40),(244,170,10));r=rat('bol',1040);X=430;o=colle(o,r,X,40);pn=panneau(['ILLÉGAL','ICI'],640,360,(222,34,24),(255,255,255),190,-4);o=colle(o,pn,X+40,H-440,.4,12,6,10)
if v=='C':   # avis de recherche
    o=Image.open(ici+'/../assets/i_bois.jpg').convert('RGB');k=panneau([''],1130,1000,(236,214,168),(40,24,14),10,3,(60,34,18));t=texte('ILLÉGAL ICI',210,(40,24,14));k2=k.copy();k2.paste(t.rotate(3,expand=True,resample=Image.BICUBIC),((k.width-t.width)//2,70),t.rotate(3,expand=True,resample=Image.BICUBIC));r=rat('bol',720);o=colle(o,k2,330,-10);o=colle(o,r,470,330)
if v=='D':   # face caméra
    s=Image.open(ici+'/../assets/p_rocher.jpg').convert('RGB');s=s.crop((420,60,1500,668)).resize((W,H),Image.LANCZOS);o=ImageEnhance.Brightness(ImageEnhance.Contrast(s).enhance(1.15)).enhance(1.25);pn=panneau(['ILLÉGAL ICI'],1080,290,(222,34,24),(255,255,255),240,-3);o=colle(o,pn,60,H-360)
o.resize((1280,720),Image.LANCZOS).save(OUT,quality=94)
