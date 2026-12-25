# Page de jugement : vraie page du PDF, phrase surlignée. usage interne : cap(pdf,page,nom,premier mot…,dernier…)
import subprocess,re,json,html
from PIL import Image,ImageChops,ImageDraw
def mots(pdf,p):
    t=subprocess.run(['pdftotext','-bbox','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout
    W,H=map(float,re.search(r'<page width="([\d.]+)" height="([\d.]+)"',t).groups())
    return W,H,[(*map(float,m[:4]),html.unescape(m[4])) for m in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',t)]
def cap(pdf,p,nom,phrase,av=60,ap=60,page=False):
    W,H,M=mots(pdf,p);c=phrase.split();n=len(c);N=lambda s:s.replace('’',"'")
    i=next(i for i in range(len(M)) if [N(x[4]) for x in M[i:i+n]]==[N(x) for x in c] or (n>9 and [N(x[4]) for x in M[i:i+n-1]]==[N(x) for x in c[:-1]]));S=M[i:i+n]
    subprocess.run(['pdftoppm','-r','300','-png','-singlefile','-f',str(p),'-l',str(p),pdf,'sec/pg'],check=True)
    im=Image.open('sec/pg.png').convert('RGB');k=300/72;L=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(L);li={}
    for x in S: li.setdefault(round(x[1]/4),[]).append(x)
    for l in li.values(): d.rectangle([min(x[0] for x in l)*k-6,min(x[1] for x in l)*k-3,max(x[2] for x in l)*k+6,max(x[3] for x in l)*k+3],fill='#ffe95c')
    im=ImageChops.multiply(im,L);x0,x1=min(x[0] for x in M)-22,max(x[2] for x in M)+22
    y0,y1=(0,H) if page else (min(x[1] for x in S)-av,max(x[3] for x in S)+ap)
    if page: x0,x1=0,W
    hx0,hx1,hy0,hy1=min(x[0] for x in S),max(x[2] for x in S),min(x[1] for x in S),max(x[3] for x in S)
    im.crop([int(v*k) for v in (x0,y0,x1,y1)]).save(f'assets/{nom}.png')
    json.dump(dict(page=p,hl=dict(x=(hx0-x0)/(x1-x0),y=(hy0-y0)/(y1-y0),w=(hx1-hx0)/(x1-x0),h=(hy1-hy0)/(y1-y0))),open(f'assets/{nom}.json','w'));print('ok',nom)
E='sec/arpe.pdf'
def t(*a,**k):
    try: cap(*a,**k)
    except StopIteration: print('ECHEC',a[2])
t(E,5,'p_49','4,9 €,',50,60)
t(E,10,'p_137','13,7 minutes',50,50)
t(E,11,'p_141','14,1',50,50)
t(E,13,'p_224b','Le revenu horaire en course nominal diminue de –22,4 %.',50,60)
subprocess.run(['pdftoppm','-r','130','-png','-singlefile','-f','1','-l','1',E,'assets/p_une']);json.dump({},open('assets/p_une.json','w'))
