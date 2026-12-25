# Rapports officiels de Decathlon : vraies pages du PDF, phrase surlignée. usage interne : cap(pdf,page,nom,premier mot…,dernier…)
import subprocess,re,json,html
from PIL import Image,ImageChops,ImageDraw
def mots(pdf,p):
    t=subprocess.run(['pdftotext','-bbox','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout
    W,H=map(float,re.search(r'<page width="([\d.]+)" height="([\d.]+)"',t).groups())
    return W,H,[(*map(float,m[:4]),html.unescape(m[4])) for m in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',t)]
def cap(pdf,p,nom,phrase,av=60,ap=60,page=False,cx=None):
    W,H,M=mots(pdf,p);c=phrase.split();n=len(c);N=lambda s:s.replace('’',"'")
    i=next(i for i in range(len(M)) if [N(x[4]) for x in M[i:i+n]]==[N(x) for x in c] or (n>9 and [N(x[4]) for x in M[i:i+n-1]]==[N(x) for x in c[:-1]]));S=M[i:i+n]
    subprocess.run(['pdftoppm','-r','300','-png','-singlefile','-f',str(p),'-l',str(p),pdf,'sec/pg'],check=True)
    im=Image.open('sec/pg.png').convert('RGB');k=300/72;L=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(L);li={}
    for x in S: li.setdefault(round(x[1]/4),[]).append(x)
    for l in li.values(): d.rectangle([min(x[0] for x in l)*k-6,min(x[1] for x in l)*k-3,max(x[2] for x in l)*k+6,max(x[3] for x in l)*k+3],fill='#ffe95c')
    im=ImageChops.multiply(im,L);x0,x1=min(x[0] for x in M)-22,max(x[2] for x in M)+22
    y0,y1=(0,H) if page else (min(x[1] for x in S)-av,max(x[3] for x in S)+ap)
    if page: x0,x1=0,W
    if cx: x0,x1=cx[0]*W,cx[1]*W
    hx0,hx1,hy0,hy1=min(x[0] for x in S),max(x[2] for x in S),min(x[1] for x in S),max(x[3] for x in S)
    im.crop([int(v*k) for v in (x0,y0,x1,y1)]).save(f'assets/{nom}.png')
    json.dump(dict(page=p,hl=dict(x=(hx0-x0)/(x1-x0),y=(hy0-y0)/(y1-y0),w=(hx1-hx0)/(x1-x0),h=(hy1-hy0)/(y1-y0))),open(f'assets/{nom}.json','w'));print('ok',nom)
def pink():
    # tableau de la Banque mondiale : ligne du cacao surlignée
    P='sec/pink.pdf';W,H,M=mots(P,1);y=next(x for x in M if x[4]=='Cocoa');k=300/72
    subprocess.run(['pdftoppm','-r','300','-png','-singlefile','-f','1','-l','1',P,'sec/pgp'],check=True)
    im=Image.open('sec/pgp.png').convert('RGB');L=Image.new('RGB',im.size,'white');S=[x for x in M if abs(x[1]-y[1])<4];a,b,c,d=min(x[0] for x in S),y[1],max(x[2] for x in S),y[3]
    ImageDraw.Draw(L).rectangle([a*k-6,b*k-2,c*k+6,d*k+2],fill='#ffe95c');im=ImageChops.multiply(im,L)
    X0,X1,Y0,Y1=min(x[0] for x in M)-10,max(x[2] for x in M)+10,min(x[1] for x in M if x[4]=='World')-8,d+22
    im.crop([int(v*k) for v in (X0,Y0,X1,Y1)]).save('assets/d_pink.png');json.dump(dict(page=1,hl=dict(x=(a-X0)/(X1-X0),y=(b-Y0)/(Y1-Y0),w=(c-a)/(X1-X0),h=(d-b)/(Y1-Y0))),open('assets/d_pink.json','w'));print('ok d_pink',im.size)
if __name__=='__main__':
    def t(*a,**k):
        try: cap(*a,**k)
        except StopIteration: print('ECHEC',a[2])
    T,H,P,Y='sec/lindtT.pdf','sec/lindt.pdf','sec/pink.pdf','sec/fy25.pdf'
    pink()
    t(T,6,'d_exc','The exception was Easter, where we took price increases in the 2026 season.',62,30)
    t(T,6,'d_excpage','The exception was Easter, where we took price increases in the 2026 season.',page=True)
    t(T,1,'d_une','Half-Year',page=True)
    t(H,1,'d_hy','Groupwide price increases of 11.8% led to a Volume/Mix decline of 7.5%;',62,34)
    t(H,1,'d_marge','delivering a margin of 11.2% (H1 2025: CHF 259.2',44,46)
    t(T,7,'d_cout','For 2027, we will have a positive impact from lower',70,30)
    t(T,6,'d_maj','Due to higher input costs for cocoa, double-digit pricing actions were still required.',40,30)
