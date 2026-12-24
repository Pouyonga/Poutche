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
E='sec/igas.pdf'
def t(*a,**k):
    try: cap(*a,**k)
    except StopIteration: print('ECHEC',a[2])
t(E,33,'p_25','Environ 25 %',10,95)
t(E,33,'p_tout','Coûts immobiliers Entre 10 et 16 %',52,16)
t(E,33,'p_pub','Coûts marketing Entre 6 et 10 %',62,14)
t(E,33,'p_public','70 % pour les groupes et 83% pour les universités, principalement en raison de l’apprentissage',34,40)
t(E,32,'p_10000','jusqu’à 10 000 euros par an',50,50)
t(E,35,'p_rang','les groupes contrôlés, une priorité de second rang',30,60)
t(E,35,'p_heures','15 et 20 heures en moyenne),',50,50)
t(E,35,'p_abs','supérieurs à 20 %).',55,45)
t(E,34,'p_21','21 % du chiffre d\'affaires',50,60)
t(E,34,'p_rent','particulièrement rentables, à l’instar des formations en commerce et management pour lesquelles',50,40)
t(E,36,'p_campus','campus',50,50)
t(E,30,'p_50','2023, Collège de Paris a par exemple intégré ou créé une cinquantaine d’entités',50,50)
t(E,30,'p_em','l’acquisition par Galileo de l’EM Lyon en 2022,',50,40)
t(E,3,'p_dette','Cette dynamique de croissance s’est accompagnée d’un recours important à l’endettement, qui, combiné à l’exigence de rentabilité, conduit les écoles à devoir générer chaque année une trésorerie suffisante',40,50)
t(E,3,'p_redr','placé en redressement judiciaire',50,30)
t(E,5,'p_400','400 000 étudiants du secteur lucratif privé, soit environ 15 % des étudiants',50,50)
t('sec/senat.pdf',13,'p_dgccrf','Plus de la moitié des établissements',50,60)
t('sec/senat.pdf',13,'p_clauses','constatées dans 40 % des établissements contrôlés,',60,50)
subprocess.run(['pdftoppm','-r','130','-png','-singlefile','-f','1','-l','1',E,'assets/p_une']);json.dump({},open('assets/p_une.json','w'))
