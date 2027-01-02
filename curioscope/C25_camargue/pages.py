# vraies pages des rapports (PDF) -> assets/<nom>.png, phrase surlignée + position. python3 pages.py
# nom=(pdf, page, x0, x1 montrés, début, fin de la phrase, url)
import json,sys,re,pymupdf
from PIL import Image,ImageDraw,ImageChops
UP='https://www.ecologie.gouv.fr/ (revue « Pour mémoire », hors-série 20, 2017)';UC='https://www.parc-camargue.fr/parc-camargue/201100482/0001/DP_40_ans_Parc_camargue.pdf';UD='https://tourduvalat.org/wp-content/uploads/2020/04/synthese-d%C3%A9moustication-2011.pdf';UT='https://tourduvalat.org/wp-content/uploads/2020/04/Dossier_demoustication_position_TourduValat.pdf';UR='https://www.culture.gouv.fr/Media/Regions/Drac-Occitanie/Files/Doc-Actu/Doc-Actu-2018/La-Grande-Motte/Depliant-Mission-Racine'
Q=dict(
 r_louis=('pourmemoire',152,30,215,'propriétés en Camargue','Japon',UP),
 r_reserve=('pourmemoire',154,30,215,'créer une réserve','conflictuelle',UP),
 r_six=('pourmemoire',153,30,215,'Olivier Guichard se battit','naturel régional',UP),
 r_hors=('pourmemoire',154,212,395,'Il était hors de','industrielles',UP),
 r_hect=('pourmemoire',154,30,215,'vendre','littoral',UP),
 r_homme=('pourmemoire',152,30,215,'c’est l’homme qui met','parfois inonde',UP),
 r_digues=('pourmemoire',153,208,395,'eaux en 1993','2003',UP),
 r_lotis=('pourmemoire',153,384,571,'plus inondées furent','zones basses',UP),
 r_verte=('parc40',3,284,503,'coupure verte|coupure','à cette époque',UC),
 r_confort=('demoustication',2,33,395,'Voulue comme','démoustication',UD),
 r_toxique=('demoustication',2,33,395,'sélectifs et hautement|toxiques','interdits',UD),
 r_communes=('tourduvalat',1,0,0,'210 communes','300 000',UT),
 r_dep=('racine',0,0,0,'Pyrénées-Orientales','Pyrénées-Orientales',UR),
)
N=lambda s:re.sub(r'[«»“”"\s]+',' ',s.replace("'",'’')).strip().lower()
for n,(f,pg,x0,x1,a,b,u) in Q.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    p=pymupdf.open(f'sources/{f}.pdf')[pg]
    if not x1:
        r=p.search_for(a)
        if not r:print(n,'RIEN');continue
        x0,x1=max(0,r[0].x0-90),min(p.rect.width,r[0].x1+(52 if n=='r_communes' else 190))
    W=[w for w in p.get_text('words',sort=False) if w[0]>=x0-3 and w[2]<=x1+25]
    T=[N(w[4]) for w in W];A=[N(k).split() for k in a.split('|')];B=N(b).split();m=lambda i,K:all(i+j<len(T) and (T[i+j].strip('.,() ')==k.strip('.,() ') or k in T[i+j]) for j,k in enumerate(K))
    i=next((i for K in A for i in range(len(T)) if m(i,K)),None);j=None if i is None else next((j+len(B)-1 for j in range(i,len(T)) if m(j,B)),None)
    if j is None:print(n,'INTROUVABLE',i,' '.join(T)[:400]);continue
    R=[]
    for w in W[i:j+1]:
        if R and abs(w[1]-R[-1][1])<4:R[-1]=(R[-1][0],min(R[-1][1],w[1]),w[2],max(R[-1][3],w[3]))
        else:R.append(w[:4])
    L=x1-x0;yc=(R[0][1]+R[-1][3])/2;h=max(L*760/1640,R[-1][3]-R[0][1]+26);y0=max(0,min(p.rect.height-h,yc-h/2));k=2300/L
    px=p.get_pixmap(matrix=pymupdf.Matrix(k,k),clip=pymupdf.Rect(x0,y0,x1,y0+h));im=Image.frombytes('RGB',(px.width,px.height),px.samples);o=Image.new('RGB',im.size,'white');g=ImageDraw.Draw(o)
    for c in R:g.rectangle([(c[0]-x0)*k-4,(c[1]-y0)*k,(c[2]-x0)*k+4,(c[3]-y0)*k],fill=(255,208,138))
    ImageChops.multiply(im,o).save(f'assets/{n}.png');X0=min(r[0] for r in R);X1=max(r[2] for r in R)
    json.dump(dict(hl=dict(x=(X0-x0)/L,y=(R[0][1]-y0)/h,w=(X1-X0)/L,h=(R[-1][3]-R[0][1])/h),url=u,page=pg+1,vraie_capture=True),open(f'assets/{n}.json','w'));print(n,im.size,' '.join(w[4] for w in W[i:j+1])[:160])
