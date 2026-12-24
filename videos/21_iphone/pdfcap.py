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
E='sec/epic.pdf'
cap(E,48,'p_hooked','one of the best things we can do to get people hooked to the ecosystem.”',62,74)
cap(E,48,'p_samsung','“Who’s going to buy a Samsung phone if they have apps movies, etc. already purchased? They now need to spend hundreds more to get where they are today.”',62,40)
cap(E,52,'p_juge','the Court finds that Epic Games failed to prove that users are “locked-in”',50,60)
cap(E,1,'p_une','Epic',page=True)if 0 else None
cap('sec/google.pdf',107,'p_google','In 2022, Google’s revenue share payment to Apple was an estimated $20 billion',50,60)
for f,o in ((E,'p_epic1'),('sec/google.pdf','p_goo1')):
    subprocess.run(['pdftoppm','-r','130','-png','-singlefile','-f','1','-l','1',f,'assets/'+o]);json.dump({},open(f'assets/{o}.json','w'))
