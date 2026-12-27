# sonnettes : vraie photo (Our House OM10, Flickr, CC BY 2.0), noms ajoutés par retouche. python3 sonnettes.py TTF sortie variante
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T,OUT,VAR=sys.argv[1:4];rng=np.random.default_rng(3)
im=cv2.imread('../sources/photos/sonnettes_4_plaques_vides_22505978819.jpg').astype(np.float32)/255
K=6;src=(150,100)   # repères lus sur l'extrait ×2 (150,100)
Lb=[((246,240),(668,340)),((248,406),(669,508)),((248,576),(669,678)),((249,746),(670,848))]
R=[((a[0]/2+src[0],a[1]/2+src[1]),(b[0]/2+src[0],b[1]/2+src[1])) for a,b in Lb]
def rend(cx,cy,w,noms,W=1920,H=1080,nuit=.0,lum=1.0,teint=None):
    h=w*H/W;s=W/w;M=np.float32([[s,0,-(cx-w/2)*s],[0,s,-(cy-h/2)*s]])
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    o=np.clip(o,0,1);o=cv2.bilateralFilter(o,7,.05,4) if s>2.5 else o
    o=np.clip(o+.75*(o-cv2.GaussianBlur(o,(0,0),2.2))+.25*(o-cv2.GaussianBlur(o,(0,0),9)),0,1)
    g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.9)[...,None]
    d=o*(1-nuit)*(1+nuit*(np.array(TE)-1)) ;glow=np.zeros((H,W,3),np.float32);res=d.copy();encre=np.zeros((H,W,1),np.float32);coul=np.zeros((H,W,3),np.float32)
    for i,(a,b) in enumerate(R):
        x0,y0,x1,y1=[int(v) for v in((a[0]-cx+w/2)*s,(a[1]-cy+h/2)*s,(b[0]-cx+w/2)*s,(b[1]-cy+h/2)*s)]
        if y1<0 or y0>H:continue
        n=noms[i%len(noms)];m=Image.new('L',(W,H),0);ImageDraw.Draw(m).rounded_rectangle([x0+2,y0+3,x1-2,y1-2],int(3*s),fill=255);m=np.array(m.filter(ImageFilter.GaussianBlur(.5*s)),np.float32)[...,None]/255
        lw,lh=x1-x0,y1-y0;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=np.clip((xx-x0)/lw,0,1);v=np.clip((yy-y0)/lh,0,1)
        # papier glissé derrière le plastique, éclairé par l'ampoule
        pap=np.stack([.52+0*u,.86+0*u,1.0+0*u],-1)*(1-.30*((u-.5)*1.7)**2-.22*((v-.45)*1.6)**2)[...,None]
        c=n.get('fond');pap=pap if c is None else np.array(c[::-1],np.float32)/255*(1-.25*((u-.5)*1.7)**2-.2*((v-.45)*1.6)**2)[...,None]
        tex=cv2.warpAffine(im.mean(2),M,(W,H),flags=cv2.INTER_CUBIC);loc=tex/(cv2.GaussianBlur(tex,(0,0),14*s)+1e-3);pap=pap*np.clip(loc,.86,1.1)[...,None]*lum
        if n['t']:
            f=ImageFont.truetype(f"{T}/{n['f']}.ttf",400)
            try:f.set_variation_by_axes([800] if n['f']=='brico' else [])
            except Exception:pass
            bb=f.getbbox(n['t']);tw,th=bb[2]-bb[0],bb[3]-bb[1];k=min(lw*n.get('l',.86)/tw,lh*n.get('h',.66)/th);t=Image.new('L',(tw+80,th+80),0);ImageDraw.Draw(t).text((40-bb[0],40-bb[1]),n['t'],font=f,fill=255);t=t.resize((int(t.width*k),int(t.height*k)),Image.LANCZOS).rotate(n.get('r',0),expand=True,resample=Image.BICUBIC)
            e=Image.new('L',(W,H),0);e.paste(t,(int((x0+x1)/2-t.width/2+n.get('dx',0)*lw),int((y0+y1)/2-t.height/2)));e=np.array(e.filter(ImageFilter.GaussianBlur(.28*s)),np.float32)/255
            usure=np.clip(cv2.resize(rng.random((H//6,W//6)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.35+.80,0,1);e=(e*usure)[...,None];enc=np.array(n.get('c',(24,22,26))[::-1],np.float32)/255;pap=pap*(1-e*.95)+enc*e*.95
        refl=np.clip(.10*np.exp(-((v-.14)/.10)**2),0,1)[...,None];pap=np.clip(pap+refl,0,1);res=res*(1-m)+pap*m;glow+=m*pap;encre=np.maximum(encre,(e*m if n['t'] else 0*m));coul=coul*(1-(e*m if n['t'] else 0*m))+(enc*e*m if n['t'] else 0*m)
    if nuit>0:gl=cv2.GaussianBlur(glow,(0,0),16*s)*.55*nuit+cv2.GaussianBlur(glow,(0,0),5*s)*.35*nuit;res=res+gl*(.25+o)*(1-np.clip(glow,0,1)*.8)
    res=res*(1-encre*.93)+coul*.93
    return np.clip(res+g*.012,0,1)
TE=(1.75,.86,.55)
N='NDIAYE';A=[dict(t=N,f='oswald',h=.72),dict(t=N,f='marker',h=.80,r=1.2,c=(18,38,140),l=.9),dict(t=N,f='elite',h=.70,l=.9),dict(t=N,f='brico',h=.7)]
TROIS=[dict(A[0]),dict(A[1],t='DIARRA'),dict(A[2],t='TRAORÉ',h=.80),dict(A[3],t='')]
def txt(a,lignes,W=1920,H=1080):
    p=Image.fromarray((a[...,::-1]*255).astype(np.uint8))
    for t,x,y,S,c,r in lignes:
        f=ImageFont.truetype(f'{T}/brico.ttf',S);f.set_variation_by_axes([800]) if 0 else None
        try:f.set_variation_by_name('ExtraBold')
        except Exception:pass
        b=f.getbbox(t);k=Image.new('L',(b[2]-b[0]+60,b[3]-b[1]+60),0);ImageDraw.Draw(k).text((30-b[0],30-b[1]),t,font=f,fill=255);k=k.rotate(r,expand=True,resample=Image.BICUBIC);s=Image.new('L',(W,H),0);s.paste(k,(int(x-k.width/2)+6,int(y-k.height/2)+12));p=Image.composite(Image.new('RGB',(W,H),(0,0,0)),p,s.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.8)));p.paste(c,(int(x-k.width/2),int(y-k.height/2)),k)
    return p
def papier(p,lignes,x,y,r,S,W=1920,H=1080):
    fs=[ImageFont.truetype(f'{T}/brico.ttf',q) for _,q in lignes];[f.set_variation_by_axes([800 if a['name'] in(b'Weight',) or a['maximum']>=700 and a['minimum']>=100 else (75 if a['maximum']==100 else a['maximum']) for a in f.get_variation_axes()]) for f in fs];bb=[f.getbbox(t) for f,(t,_) in zip(fs,lignes)];w=max(b[2]-b[0] for b in bb)+90;h=sum(b[3]-b[1] for b in bb)+46*(len(bb)-1)+100
    k=np.ones((h,w,3),np.float32)*np.array([.97,.95,.90]);yy,xx=np.mgrid[0:h,0:w];pli=.05*np.exp(-((xx-w*.52+yy*.03)/9)**2)-.05*np.exp(-((xx-w*.545+yy*.03)/14)**2);k=k*(1+.05*(xx/w)-.05*(yy/h)+pli)[...,None]+rng.normal(0,.010,(h,w,1))
    i=Image.fromarray((np.clip(k,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(i);Y=50
    for (t,_),f,b in zip(lignes,fs,bb):d.text(((w-(b[2]-b[0]))/2-b[0],Y-b[1]),t,font=f,fill=(214,30,22) if '?' in t else (13,27,61));Y+=b[3]-b[1]+46
    a=Image.new('L',i.size,0);a.paste(255,(3,3,i.width-3,i.height-3));i.putalpha(a.filter(ImageFilter.GaussianBlur(1.4)));i=i.rotate(r,expand=True,resample=Image.BICUBIC);px,py=int(x-i.width/2),int(y-i.height/2)
    s=Image.new('L',(W,H),0);s.paste(i.split()[3],(px+8,py+16));p=Image.composite(Image.new('RGB',(W,H),(5,6,10)),p,s.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.75)));p.paste(i,(px,py),i)
    for sx in(-1,1):
        t=Image.new('RGBA',(190,62),(236,226,190,150)).rotate(-sx*38+r,expand=True,resample=Image.BICUBIC);p.paste(t,(int(x+sx*(w/2-20)-t.width/2),int(y-h/2-t.height/2+14)),t)
    return p
if __name__=='__main__':
    if VAR=='dupont':a=rend(378,366,560,[dict(t='',f='elite'),dict(t='DUPONT',f='elite',h=.62),dict(t='',f='elite'),dict(t='',f='elite')]);p=txt(a,[])
    if VAR=='A':a=rend(309,341,458,TROIS,nuit=.42,lum=1.1);p=papier(txt(a,[]),[('TOUS',285),('COUSINS ?',164)],352,535,4,0)
    if VAR=='E':TE=(.45,.62,1.75);a=rend(309,341,458,A,nuit=.42,lum=1.1);p=papier(txt(a,[]),[('TOUS',285),('COUSINS ?',164)],352,535,4,0)
    if VAR=='B':a=rend(378,344,392,A,nuit=.5,lum=1.05);p=txt(a,[])
    if VAR=='C':a=rend(322,342,470,A,nuit=.5,lum=1.05);p=papier(txt(a,[]),[('LE MÊME',150),('NOM ?!',190)],370,520,4,0)
    (p if VAR=='dupont' else p.resize((1280,720),Image.LANCZOS)).save(OUT,quality=94)
