# pages officielles -> images avec les prénoms cachés (seul le nom de famille reste) + position des noms. python3 anim/listes.py
import json,subprocess,re
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S='/tmp/claude-0/s/371120964135/scratchpad/';o={}
# rangs des NDIAYE par page (contrôlés à l'œil) : page -> [(libellé du parti, n° ...)] ; repérés par l'ordre vertical des lignes numérotées
for p in (5,6,7,8):
    im=Image.open(f'{S}sh-{p}.png').convert('L');W,H=im.size;a=np.array(im);b=a<150
    b[int(H*.90):]=0;b[:, :int(W*.05)]=0;b[:,int(W*.62):]=0
    # correction : lignes par profil horizontal sur la bande des noms
    pr=nd.gaussian_filter1d(b[:,int(W*.1):int(W*.45)].sum(1).astype(float),2)
    L,n=nd.label(pr>3);R=[]
    for i in range(1,n+1):
        y=np.where(L==i)[0];y0,y1=y[0]-2,y[-1]+3
        if y1-y0<18:continue
        c=b[y0:y1].any(0);x=np.where(nd.binary_dilation(c,iterations=4))[0]
        if not len(x):continue
        g,m=nd.label(nd.binary_dilation(c,iterations=4));w=[(np.where(g==k)[0][0]+4,np.where(g==k)[0][-1]-3) for k in range(1,m+1)];w=[q for q in w if q[1]-q[0]>2]
        R.append((y0,y1,w))
    o[p]=dict(W=W,H=H,R=[(int(y0),int(y1),[(int(u),int(v)) for u,v in w]) for y0,y1,w in R])
    print(p,W,H,len(R),R[2],R[3])
json.dump(o,open(S+'lignes.json','w'))
# --- Sénégal : une bande par page, prénoms couverts
Y0=3;ech=910/2977   # repères lus sur la planche des 4 pages
N={5:[495],6:[100,577,751],7:[56,229,487,525],8:[280,297]};SI=(8,244);meta=[];ims=[];off=0
rng=np.random.default_rng(4)
for p in (5,6,7,8):
    d=o[p];im=Image.open(f'{S}sh-{p}.png').convert('L');W,H=d['W'],d['H'];g=ImageDraw.Draw(im)
    for y0,y1,w in d['R']:
        w=[q for q in w if not(q[1]-q[0]<14 and q[0]>640)] if False else w
        if len(w)>1 and w[-1][1]-w[-1][0]<16: w=w[:-1]
        n=[q for q in w if q[0]>=335]
        if w[0][0]>265 and len(n)>1:
            a,z=n[0][0]-8,n[-1][0]-7
            g.rectangle([a,y0+2,z,y1-3],fill=205)
    for y in N[p]+([SI[1]] if p==SI[0] else []):
        yy=(y-Y0)/ech;r=min(d['R'],key=lambda r:abs((r[0]+r[1])/2-yy));w=[q for q in r[2] if q[1]-q[0]>=16];q=w[-1]
        meta.append(dict(page=p,x=q[0]-150,y=(r[0]+r[1])/2-60+off,w=q[1]-q[0],h=r[1]-r[0]-6,si=(y==SI[1] and p==8)))
    c=im.crop((150,60,150+1150,60+2560));ims.append(c);off+=2560+40
B=Image.new('L',(1150,off),255)
for i,c in enumerate(ims):B.paste(c,(0,i*2600))
B.save('assets/liste_sn.png');json.dump(meta,open('assets/liste_sn.json','w'),default=float);print(len(meta),B.size)
# --- Mali : colonne de droite, page 1299
x=subprocess.run(['pdftotext','-bbox','-f','15','-l','15','sources/ml_jo_2020-32.pdf','-'],capture_output=True,text=True).stdout
w=[(float(a),float(b),float(c),float(d),e) for a,b,c,d,e in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',x)]
im=Image.open(S+'ml-15.png').convert('L');k=300/72;g=ImageDraw.Draw(im);L={}
for q in w:
    if q[0]>300 and q[1]>60:L.setdefault(round(q[1]),[]).append(q)
M=[]
for y,r in sorted(L.items()):
    r.sort();num=[q for q in r if re.match(r'\d\d',q[4]) and q[0]<320]
    if not num:continue
    f=[q for q in r if q not in num and not(len(q[4])>1 and q[4].isupper())];f=f+[q for q in r if q[4] in('N.','Z')]
    m=re.match(r'\d\d(.+)',num[0][4])
    if f or m:
        a=min([q[0] for q in f] or [num[0][0]+12]);a=num[0][0]+12 if m else a
        g.rectangle([a*k-3,y*k+2,max([q[2] for q in f] or [num[0][2]])*k+3,y*k+44],fill=212)
    for q in r:
        if q[4] in('DIARRA','DIALLO') and num[0][4]!='49' and num[0][4]!='50':M.append(dict(n=q[4],x=q[0]*k-1262,y=(q[1]+q[3])/2*k-260,w=(q[2]-q[0])*k,h=36))
im.crop((1262,260,2262,3300)).save('assets/liste_ml.png');json.dump(M,open('assets/liste_ml.json','w'));print(len(M))
