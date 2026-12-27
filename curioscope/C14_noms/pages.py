# pages de l'étude (PDF) -> assets/<nom>.png + position de la phrase à surligner. python3 pages.py east.pdf
import sys,subprocess,re,json,os
from PIL import Image,ImageDraw
pdf=sys.argv[1]
JT='https://revuesciences-techniquesburkina.org';JL='http://www.dri.gouv.sn'
QQ={'gaibazzi2013_diaspora_without_homeland.pdf':dict(e_gai=('slaves adopted their masters’ patronym',)),
'traore2011_jamu.pdf':dict(e_titre=("TRAORE Bakary",),e_voyageur=("tout voyageur arrivant dans une localité était conduit dans une famille",),e_dembele=("était conduit chez des Dembélé",),e_passeport=("Ces noms sont plus que des passeports",),e_jamu=("adoptaient le jamu (patronyme) des Jula qu’ils hébergeaient ou établissaient une équivalence",),e_haoussa=("Touré, Cissé, Fofana",),e_guerre=("aristocraties guerrières du Mali",),e_wolof=("ce seraient les Diouf ou les Diop",)),
'loi_1974_57_noms_senegal.pdf':dict(e_loi=("REPUBLIQUE DU SENEGAL",),e_apos=("apostrophes dans la transcription",),e_bouches=("ont les bouches françaises",),e_ndiaye=("Ndiaye",),e_lettre=("transcription des noms propres",))}
Q=QQ[os.path.basename(pdf)]
x=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout
pages=re.split(r'<page ',x)[1:];N=lambda s:re.sub(r'[^\w%,-]','',s.lower())
for n,(q,) in Q.items():
    t=[N(w) for w in q.split()];ok=0
    for i,p in enumerate(pages):
        w=[(float(a),float(b),float(c),float(d),N(e)) for a,b,c,d,e in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',p)]
        for k in range(len(w)):
            if all(k+j<len(w) and t[j] in w[k+j][4] for j in range(len(t))):
                ok=1;break
        if ok:break
    if ok and 'traore' in pdf:w=[(a,b+(d-b)*.42,c,d-(d-b)*.02,e) for a,b,c,d,e in w]
    if not ok:print('introuvable',n,q);continue
    W,H=map(float,re.search(r'width="([\d.]+)" height="([\d.]+)"',p).groups());s=w[k:k+len(t)]
    L={}
    for a in s:L.setdefault(round(a[1]/4),[]).append(a)
    xs=min(a[0] for a in w);xe=max(a[2] for a in w);cy=(s[0][1]+s[-1][3])/2;larg=xe-xs+30;haut=larg*760/1640*1.0
    y0=max(0,min(H-haut,cy-haut/2));x0=xs-15;R=4.6
    subprocess.run(['pdftoppm','-r',str(72*R),'-f',str(i+1),'-l',str(i+1),'-png','-singlefile',pdf,'assets/_p'])
    im=Image.open('assets/_p.png').convert('RGB');k2=im.width/W;o=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(o)
    for l in L.values():d.rectangle([k2*(min(a[0] for a in l)-1),k2*(min(a[1] for a in l)-.5),k2*(max(a[2] for a in l)+1),k2*(max(a[3] for a in l)+.5)],fill=(255,176,156))
    from PIL import ImageChops
    im=ImageChops.multiply(im,o).crop([int(k2*v) for v in(x0,y0,x0+larg,y0+haut)]);im.save(f'assets/{n}.png')
    X=[min(a[0] for a in s),min(a[1] for a in s),max(a[2] for a in s),max(a[3] for a in s)]
    json.dump(dict(hl=dict(x=(X[0]-x0)/larg,y=(X[1]-y0)/haut,w=(X[2]-X[0])/larg,h=(X[3]-X[1])/haut),url=JT if 'traore' in pdf else '' if 'gai' in pdf else JL,vraie_capture=True),open(f'assets/{n}.json','w'));print(n,i+1,im.size)
os.remove('assets/_p.png')
