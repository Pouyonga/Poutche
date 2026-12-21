# Documentary-style render, 1920x1080 30fps: Ken Burns on photos, real SEC document captures,
# clean data graphics, grade + grain + vignette. usage: python3 render.py out.mp4 [t1 t2 ...] (png previews)
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
W,H,FPS=1920,1080,30
import soundfile as sf
DUR=sf.info('voice.wav').duration
N=int(DUR*FPS)
FD="/usr/share/fonts/opentype/inter/"
def F(n,s): return ImageFont.truetype(FD+n,s)
AMBER=(232,176,75); WHITE=(244,242,238); GREY=(160,158,152); DARK=(14,14,16)

def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def prog(t,a,b): return clamp((t-a)/(b-a))
def eo(x): return 1-(1-x)**3
def eio(x): return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2

# ---------- assets ----------
def grade(im, sat=.8, con=1.08, bri=.92, warm=0.0, bw=False):
    im=im.convert('RGB')
    if bw: im=ImageOps.grayscale(im).convert('RGB')
    im=ImageEnhance.Color(im).enhance(sat); im=ImageEnhance.Contrast(im).enhance(con); im=ImageEnhance.Brightness(im).enhance(bri)
    a=np.asarray(im).astype(np.float32)
    # teal shadows / warm highlights split-tone
    l=a.mean(2,keepdims=True)/255
    a+= (1-l)*np.array([-6,2,8]) + l*np.array([8+warm,3,-6])
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
SC=1.3
def big(path,**k):
    im=grade(Image.open(path),**k); return im.resize((int(W*SC),int(H*SC)),Image.LANCZOS)
P1=big('dl/p1.jpg',sat=.75); P2=big('dl/p2.jpg',sat=.7,warm=6,con=1.02); P3=big('dl/p3.jpg',sat=.85); P4=big('dl/p4.jpg',bw=True,con=1.12)
BLUR=grade(Image.open('dl/p1.jpg'),sat=.3,bri=.35).resize((W,H)).filter(ImageFilter.GaussianBlur(28))

def kb(img,t,a,b,z0,z1,c0,c1):
    """Ken Burns: zoom z (1=full frame of the 1.3x image), center c (fractions)"""
    p=eio(prog(t,a,b)); z=z0+(z1-z0)*p; cx=c0[0]+(c1[0]-c0[0])*p; cy=c0[1]+(c1[1]-c0[1])*p
    bw,bh=img.size; cw,ch=bw/z/SC*1.0, bh/z/SC*1.0
    cw,ch=W*SC/z/ SC* (bw/(W*SC)) * SC/1.0, 0  # placeholder replaced below
    cw=bw/z; ch=bh/z
    x0=clamp(cx*bw-cw/2,0,bw-cw); y0=clamp(cy*bh-ch/2,0,bh-ch)
    return img.resize((W,H),Image.BILINEAR,box=(x0,y0,x0+cw,y0+ch))

def paper(path,maxw):
    d=Image.open(path).convert('RGB'); s=maxw/d.width; d=d.resize((maxw,int(d.height*s)),Image.LANCZOS)
    pad=34; card=Image.new('RGB',(d.width+2*pad,d.height+2*pad),(250,248,243)); card.paste(d,(pad,pad))
    return card
DOC_R=paper('doc_rents.png',1500); DOC_L=paper('doc_land.png',1500)

# vignette + grain
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
VIG=Image.fromarray((np.clip((r-0.55)/0.9,0,1)**1.6*200).astype(np.uint8),'L')
rng=np.random.default_rng(1)
GRAIN=[Image.fromarray((128+rng.normal(0,22,(H//2,W//2))).clip(0,255).astype(np.uint8),'L').resize((W,H),Image.BILINEAR) for _ in range(6)]
BLACK=Image.new('RGB',(W,H),(0,0,0))

# ---------- text helpers ----------
def spaced(d,xy,s,font,fill,track=0,anchor='la'):
    if not track: d.text(xy,s,font=font,fill=fill,anchor=anchor); return
    x,y=xy
    tot=sum(d.textlength(c,font=font)+track for c in s)-track
    if anchor[0]=='m': x-=tot/2
    for c in s: d.text((x,y),c,font=font,fill=fill,anchor='l'+anchor[1]); x+=d.textlength(c,font=font)+track
def A(col,a): return col+(int(255*clamp(a)),)
def appear(t,a,dur=.45): return eo(prog(t,a,a+dur))
def text_in(lay,t,a,xy,s,font,col=WHITE,anchor='la',track=0,out=None,dy=24,shadow=True):
    p=appear(t,a)
    if out is not None: p*=1-prog(t,out,out+.35)
    if p<=0: return
    x,y=xy; y+= (1-p)*dy
    d=ImageDraw.Draw(lay)
    if shadow:
        sh=Image.new('RGBA',lay.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
        spaced(ds,(x+2,y+3),s,font,A((0,0,0),p*.7),track,anchor)
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    spaced(d,(x,y),s,font,A(col,p),track,anchor)
def lower_third(lay,t,a,kicker,title,out):
    p=appear(t,a,.6)*(1-prog(t,out,out+.4))
    if p<=0: return
    d=ImageDraw.Draw(lay); x,y=120,H-230
    d.rectangle((x,y,x+int(6),y+118),fill=A(AMBER,p))
    text_in(lay,t,a+.05,(x+34,y+4),kicker,F('Inter-SemiBold.otf',30),AMBER,track=6,out=out)
    text_in(lay,t,a+.2,(x+34,y+50),title,F('InterDisplay-Bold.otf',54),WHITE,out=out)
def tag(lay,s,a=1):
    d=ImageDraw.Draw(lay); f=F('Inter-Medium.otf',22)
    spaced(d,(W-60,52),s,f,A((220,218,212),.55*a),track=3,anchor='rs') if False else d.text((W-60,60),s,font=f,fill=A((220,218,212),.6*a),anchor='rs')
def source(lay,s,a=1):
    ImageDraw.Draw(lay).text((120,H-60),s,font=F('Inter-Medium.otf',24),fill=A((200,198,192),.75*a),anchor='ls')

# ---------- scenes (each returns RGB frame) ----------
def dim(img,amt): return Image.blend(img,BLACK,amt)
def sA(t):
    img=kb(P1,t,0,7,1.0,1.18,(.48,.32),(.47,.30))
    k=appear(t,3.2,.8); img=dim(img,.15+.4*k)
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    # big number counter
    if t>3.2:
        v=10.4*eo(prog(t,3.3,4.6))
        text_in(lay,t,3.3,(W/2,H/2-40),f"{v:.1f}".replace('.',',')+" milliards $",F('InterDisplay-Black.otf',150),WHITE,anchor='mm')
        text_in(lay,t,3.9,(W/2,H/2+70),"ENCAISSÉS PAR McDONALD'S EN 2025",F('Inter-SemiBold.otf',32),AMBER,anchor='mm',track=6)
        text_in(lay,t,4.8,(W/2,H/2+140),"… sans vendre un seul burger.",F('InterDisplay-Medium.otf',44),(225,222,215),anchor='mm')
    tag(lay,"IMAGE D'ILLUSTRATION")
    return img,lay
def doc_scene(t,a,b,doc,hl_rect=None,hl_t=None):
    img=BLUR.copy(); lay=Image.new('RGBA',(W,H),(0,0,0,0))
    p=eio(prog(t,a,b)); s=1.0+.06*p
    cw,ch=int(doc.width*s),int(doc.height*s); d=doc.resize((cw,ch),Image.BILINEAR)
    ap=appear(t,a+.1,.6); y=int(H/2-ch/2+(1-ap)*40)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((W/2-cw/2+10,y+16,W/2+cw/2+10,y+ch+22),fill=(0,0,0,int(170*ap)))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    dl=d.convert('RGBA'); dl.putalpha(int(255*ap)); lay.alpha_composite(dl,(int(W/2-cw/2),y))
    return img,lay,(int(W/2-cw/2),y,s)
def sB(t):
    img,lay,(x,y,s)=doc_scene(t,6.4,10,DOC_R)
    # emphasis box around "Rents" row at 8.56
    if t>8.5:
        p=appear(t,8.5,.4); d=ImageDraw.Draw(lay)
        import json; m=json.load(open('doc_meta.json'))['rents']; dh=(DOC_R.height-68)*s
        ry=y+int(34*s+m['y']*dh); rh=int(m['h']*dh)
        d.rounded_rectangle((x-14,ry-6,x+DOC_R.width*s+14,ry+rh+6),6,outline=A(AMBER,p),width=5)
        text_in(lay,t,8.56,(W/2,y+DOC_R.height*s+110),"DES LOYERS.",F('InterDisplay-Black.otf',92),AMBER,anchor='mm')
    text_in(lay,t,6.8,(W/2-260,y-90),"Pas de publicité.",F('InterDisplay-SemiBold.otf',52),WHITE,anchor='mm')
    text_in(lay,t,7.8,(W/2+260,y-90),"Pas de frites.",F('InterDisplay-SemiBold.otf',52),WHITE,anchor='mm')
    source(lay,"Source : McDonald's Corporation, rapport annuel 2025 (formulaire 10-K, SEC) · en millions de dollars")
    return img,lay
def sC(t):
    img=kb(P2,t,9.6,17,1.12,1.22,(.40,.42),(.52,.44)); img=dim(img,.12)
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    lower_third(lay,t,10.3,"ANNÉES 1950","Ray Kroc vend des franchises McDonald's",16.2)
    tag(lay,"IMAGE D'ILLUSTRATION"); return img,lay
def sD(t):
    img=kb(P3,t,16.4,21,1.05,1.25,(.5,.5),(.42,.6)); img=dim(img,.1)
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    lower_third(lay,t,18.3,"HARRY SONNEBORN","Le bras droit financier de Ray Kroc",20.5)
    tag(lay,"IMAGE D'ILLUSTRATION"); return img,lay
GRAD=Image.fromarray(np.tile((np.clip(1.25-np.linspace(0,1,W)*1.7,0,1)*235).astype(np.uint8),(H,1)),'L')
def sE(t):
    img=kb(P4,t,20.5,30,1.02,1.18,(.55,.5),(.62,.48))
    img=Image.composite(BLACK,img,GRAD.point(lambda v:int(v*appear(t,20.9,.6))))
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    steps=[(21.70,"01","Acheter le terrain"),(22.59,"02","Construire le restaurant"),(24.14,"03","Le louer au franchisé")]
    fade=1-.45*prog(t,25.6,26.0)
    for i,(a,n,s) in enumerate(steps):
        y=250+i*130
        text_in(lay,t,a,(130,y),n,F('InterDisplay-Black.otf',64),A(AMBER,1)[:3] if fade>.99 else tuple(int(c*fade) for c in AMBER),dy=0)
        text_in(lay,t,a+.05,(250,y+6),s,F('InterDisplay-Bold.otf',58),tuple(int(c*fade+20*(1-fade)) for c in WHITE),dy=0)
    if t>25.6:
        d=ImageDraw.Draw(lay); p=appear(t,26.1,.5)
        d.rectangle((130,700,130+int(760*p),704),fill=A(AMBER,p))
        text_in(lay,t,26.15,(130,730),"Un loyer minimum",F('InterDisplay-Black.otf',70),WHITE)
        text_in(lay,t,27.34,(130,830),"que le restaurant marche… ou pas.",F('InterDisplay-Medium.otf',46),(215,212,205))
    tag(lay,"IMAGE D'ILLUSTRATION"); return img,lay
def sF(t):
    img,lay,(x,y,s)=doc_scene(t,29.3,37.5,DOC_L)
    # move card up when stats appear
    return img,lay
def sF2(t):
    img=BLUR.copy(); lay=Image.new('RGBA',(W,H),(0,0,0,0))
    card=DOC_L; ap=appear(t,29.5,.6); up=eio(prog(t,32.6,33.3))
    y=int(H/2-card.height/2 - up*300 +(1-ap)*40)
    c=card.convert('RGBA'); c.putalpha(int(255*ap)); lay.alpha_composite(c,(int(W/2-card.width/2),y))
    stats=[(33.47,56,"des terrains",W/2-380),(35.25,80,"des bâtiments",W/2+380)]
    d=ImageDraw.Draw(lay)
    for a,v,lab,cx in stats:
        if t<a: continue
        p=eo(prog(t,a,a+1.1)); val=int(round(v*p))
        text_in(lay,t,a,(cx,600),f"{val} %",F('InterDisplay-Black.otf',170),WHITE,anchor='mm',dy=0)
        text_in(lay,t,a+.15,(cx,720),lab.upper(),F('Inter-SemiBold.otf',34),AMBER,anchor='mm',track=6,dy=0)
        bx=cx-260; d.rounded_rectangle((bx,780,bx+520,792),6,fill=(255,255,255,40))
        d.rounded_rectangle((bx,780,bx+int(520*v/100*p),792),6,fill=A(AMBER,1))
    text_in(lay,t,33.0,(W/2,870),"appartenant à McDonald's, sur ses principaux marchés (fin 2025)",F('Inter-Medium.otf',30),(200,198,192),anchor='mm')
    source(lay,"Source : McDonald's Corporation, rapport annuel 2025 (formulaire 10-K, SEC)")
    return img,lay
def sG(t):
    img=BLUR.copy(); lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    text_in(lay,t,37.6,(160,200),"MCDONALD'S EN 2025",F('Inter-SemiBold.otf',34),AMBER,track=6)
    text_in(lay,t,37.8,(160,250),"Ce qu'il gagne en loyers vs ce qu'il vend lui-même",F('InterDisplay-Bold.otf',56),WHITE)
    bars=[(39.0,10.442,"Loyers payés par les franchisés",AMBER),(40.9,9.690,"Ventes de ses propres restaurants",(150,148,142))]
    MAXW=1250
    for i,(a,v,lab,col) in enumerate(bars):
        if t<a: continue
        y=470+i*210; p=eo(prog(t,a,a+1.2))
        text_in(lay,t,a,(160,y-58),lab,F('InterDisplay-SemiBold.otf',40),(225,222,215),dy=0)
        d.rectangle((160,y,160+int(MAXW*v/10.442*p),y+90),fill=A(col,1))
        text_in(lay,t,a+.4,(160+int(MAXW*v/10.442*p)+30,y+45),f"{v*p:.1f}".replace('.',',')+" Md$",F('InterDisplay-Black.otf',64),WHITE,anchor='lm',dy=0)
    source(lay,"Source : McDonald's Corporation, rapport annuel 2025 (formulaire 10-K, SEC) · Rents vs Sales by Company-owned and operated restaurants")
    return img,lay
def sH(t):
    img=kb(P1,t,43.0,DUR,1.25,1.0,(.47,.30),(.5,.5)); img=dim(img,.35)
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    text_in(lay,t,43.9,(W/2,H/2-80),"Les burgers : la vitrine.",F('InterDisplay-SemiBold.otf',70),(225,222,215),anchor='mm')
    if t>45.4:
        p=appear(t,45.45,.5)
        f=F('InterDisplay-Black.otf',96); d=ImageDraw.Draw(lay)
        s1="Le vrai business : "; s2="le terrain."
        w1=d.textlength(s1,font=f); w2=d.textlength(s2,font=f); x=W/2-(w1+w2)/2; y=H/2+50+(1-p)*24
        d.text((x,y),s1,font=f,fill=A(WHITE,p),anchor='lm')
        d.text((x+w1,y),s2,font=f,fill=A(AMBER,appear(t,47.15,.5)),anchor='lm')
    text_in(lay,t,48.4,(W/2,H-120),"L'ENVERS DU BUSINESS",F('Inter-SemiBold.otf',30),(200,198,192),anchor='mm',track=10)
    return img,lay

SCENES=[(0,6.55,sA),(6.55,9.75,sB),(9.75,16.75,sC),(16.75,20.85,sD),(20.85,29.45,sE),(29.45,37.35,sF2),(37.35,43.45,sG),(43.45,DUR+1,sH)]
XF=.5
def render_scene(fn,t):
    img,lay=fn(t); img=img.convert('RGBA'); img.alpha_composite(lay); return img.convert('RGB')
def frame(t):
    for i,(a,b,fn) in enumerate(SCENES):
        if a<=t<b:
            im=render_scene(fn,t)
            if i>0 and t<a+XF:
                pa,pb,pfn=SCENES[i-1]; im=Image.blend(render_scene(pfn,t),im,eio((t-a)/XF))
            break
    # finishing: vignette, grain, fades
    im=Image.composite(BLACK,im,VIG)
    g=GRAIN[int(t*FPS)%len(GRAIN)]
    im=Image.blend(im,Image.merge('RGB',(g,g,g)),.06)
    f=min(prog(t,0,.6),1-prog(t,DUR-1.4,DUR-.2))
    if f<1: im=Image.blend(BLACK,im,clamp(f))
    return im

if __name__=='__main__':
    out=sys.argv[1]; prev=sys.argv[2:]
    if prev:
        for s in prev: frame(float(s)).save(f'prev_{s}.png'); print('saved',s)
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav',
        '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for k in range(N):
        p.stdin.write(frame(k/FPS).tobytes())
        if k%150==0: print(k,'/',N,flush=True)
    p.stdin.close(); p.wait(); print('done')
