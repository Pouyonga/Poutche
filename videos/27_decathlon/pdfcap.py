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
E,V,R='sec/esg.pdf','sec/vig.pdf','sec/res.pdf'
if __name__=='__main__':
    def t(*a,**k):
        try: cap(*a,**k)
        except StopIteration: print('ECHEC',a[2])
    D,G=(.515,.985),(.015,.485)
    t(E,18,'d_tab','Nombre de sites de production dont Decathlon est propriétaire 19 9 6',215,16,cx=D)
    t(E,18,'d_six','Nombre de sites de production dont Decathlon est propriétaire 19 9 6',61,16,cx=D)
    t(E,18,'d_fourn','Nombre de fournisseurs pour les produits Decathlon :',30,62,cx=D)
    t(E,14,'d_sites','6 sites 7 de production en propre',24,46,cx=D)
    t(E,14,'d_deux','sites en France (AML à Lille, Simond à Chamonix),',26,14,cx=(.515,.803))
    t(E,14,'d_1210','1 210 fournisseurs dans 45 pays/régions.',24,235,cx=D)
    t(E,18,'d_vendus','Quantités de produits vendus',120,16,cx=G)
    t(E,68,'d_simond','Simond (alpinisme et escalade) : 0,1 %',85,176,cx=D)
    t(E,18,'d_bur','DP China continental (x10:',22,20,cx=D)
    t(E,18,'d_page','Nombre de sites de production dont Decathlon est propriétaire 19 9 6',page=True)
    t(V,24,'d_aud','554 audits sociaux réalisés',110,40)
    t(R,1,'d_res','résultat net atteignant 910 millions',70,70)
    subprocess.run(['pdftoppm','-r','130','-png','-singlefile','-f','1','-l','1',E,'assets/d_une']);json.dump({},open('assets/d_une.json','w'))
