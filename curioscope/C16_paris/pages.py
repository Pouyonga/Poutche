# vraies pages (PDF des bibliothèques) -> assets/<nom>.png + position de la phrase surlignée. python3 pages.py <dossier des pdf> [nom…]
import sys,subprocess,re,json,os,html
from PIL import Image,ImageDraw,ImageChops,ImageOps
S=sys.argv[1]+'/'; IA='https://archive.org/details/'
MA=('ia/IA41535717_0002.pdf',IA+'IA41535717_0002'); DA=('ia/IA41539514_0095.pdf',IA+'IA41539514_0095'); MG=('ia/IA41552807_0003.pdf',IA+'IA41552807_0003')
OR=('orselli.pdf','https://www.onisr.securite-routiere.gouv.fr/sites/default/files/2019-11/Naissance%20code%20de%20la%20route%20Jean%20Orselli.pdf')
V4=('va/1.pdf','https://cnum.cnam.fr/redir?P575.1'); V10=('va/7.pdf','https://cnum.cnam.fr/redir?P575.7')
# nom : (pdf, page, phrase exacte, numéro de l'occurrence, x0, x1 de la bande gardée en part de la page (None = tout), hauteur/largeur)
Q=dict(
 m_une=(MA,293,"conclut nettement à l'adoption de la circulation à gauche",0,None),
 m_comm=(MA,293,"commission vient de déposer un projet de Code de la Route",0,None),
 m_keep=(MA,293,"Keep to the left",0,None),
 m_droite=(MA,292,"Elle se fait à droite",0,None),
 m_train=(MA,292,"chacun le sait",0,1),
 m_protege=(MA,294,"beaucoup mieux protégés",0,None),
 m_habit=(MA,294,"les habitudes séculaires des hommes et des animaux",0,None),
 v_roanne=(V4,666,"à droite, il ne le peut",0,None),
 v_mode=(V4,666,"la mode tyrannique",0,None),
 v_indif=(V10,259,"indifféremment à droite ou à gauche",0,None),
 v_gabegie=(V10,259,"gabegie de la route",0,None),
 v_loi=(V10,259,"30 mai 1851",0,None),
 v_dorigine=(V10,259,"pris dès l'origine l'habitude",0,None),
 v_solution=(V10,259,"une autre solution pour résoudre la difficulté en conservant le conducteur à droite : il faut changer le sens de la circulation générale",0,None),
 v_conserv=(V10,259,"en conservant le conducteur à droite",0,None),
 v_adopt=(V4,666,"N'y aurait-il donc pas lieu d'adopter la place à gauche",0,None),
 v_lecteur=(V4,666,"vos lecteurs roannais",0,None),
 v_ines=(V10,453,"Aspect inesthétique",0,None),
 v_titre=(V10,259,"CROISEMENTS ET DÉPASSEMENTS",0,None),
 o_baudry=(OR,None,"campagne depuis longtemps pour le siège à gauche",0,None),
 o_desesp=(OR,None,'désespéraient de voir adopter le siège à gauche',0,None),
 v_dion=(V10,259,"qui ne recule jamais devant les difficultés",0,None),
 v_illog=(V10,259,"l'illogisme de cette manière de faire",0,None),
 d_siege=(DA,63,"de nos constructeurs d'automobiles placent la direction",0,None),
 g_siege=(MG,250,"le siège étant habituellement à droite",0,None),
 g_signature=(MG,None,"la signature du Président de la République, le 27 mai 1921",0,None),
 g_tend=(MG,None,"La pratique du siège à gauche tend à se",0,None),
 o_art=(OR,None,"prendre à gauche pour croiser",0,None),
 o_voix=(OR,None,"majorité d'une voix",0,None),
 o_taxis=(OR,None,"Direction à gauche : 1,5 %, Direction à droite : 6 à 7 %",0,None),
 o_route=(OR,None,"est restée en route",0,None),
 o_major=(OR,None,"la majorité des constructeurs automobiles",0,None),
 o_dignite=(OR,None,"une question de « mode » ou plutôt de « dignité »",0,None),
 o_peu=(OR,None,"avait d'ailleurs bien peu de chances",0,None),
 o_loiret=(OR,None,"287 communes sur 307",0,None),
 o_trafic=(OR,None,"de 65 % de voitures hippomobiles",0,None),
 o_fouet=(OR,None,"pour manier le fouet",0,None),
 o_noble=(OR,None,"côté le plus noble",0,None),
)
N=lambda s:re.sub(r'[^\w%]','',html.unescape(s).lower().replace('œ','oe'))
for n,((pdf,url),pg,q,occ,col) in Q.items():
    if sys.argv[2:] and n not in sys.argv[2:]:continue
    pp=['-f',str(pg),'-l',str(pg)] if pg else []
    x=subprocess.run(['pdftotext','-bbox',*pp,S+pdf,'-'],capture_output=True,text=True).stdout
    pages=re.split(r'<page ',x)[1:];ok=None;cible=''.join(map(N,q.split()))
    for i,p in enumerate(pages):
        w=[(float(a),float(b),float(c),float(d),N(e)) for a,b,c,d,e in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',p)]
        w=[a for a in w if a[4]];seen=0
        for k in range(len(w)):
            s='';j=k
            while j<len(w) and len(s)<len(cible):s+=w[j][4];j+=1
            if s==cible or (len(cible)>12 and s.startswith(cible)) or (s[-len(cible):]==cible and len(s)-len(cible)<4):
                if seen==occ:ok=(i,k,j);break
                seen+=1
        if ok:break
    if not ok:print('introuvable',n,q);continue
    i,k,j=ok;page=pg or i+1;W,H=map(float,re.search(r'width="([\d.]+)" height="([\d.]+)"',p).groups());s=w[k:j]
    L=[]
    for a in s:
        if L and abs((a[1]+a[3])/2-(L[-1][-1][1]+L[-1][-1][3])/2)<6*(H/840)*.8 and a[0]>=L[-1][-1][0]:L[-1].append(a)
        else:L.append([a])
    med=lambda v:sorted(v)[len(v)//2];hm=med([a[3]-a[1] for a in w])
    # bande : la colonne qui contient la phrase, trouvée par les blancs verticaux autour d'elle
    u=H/840;yc=(s[0][1]+s[-1][3])/2;v=[a for a in w if abs((a[1]+a[3])/2-yc)<75*u];n_l=max(1,len({round(a[1]/(6*u)) for a in v}))
    B=400;occ_=[0]*B
    for a in v:
        for z in range(int(a[0]/W*B),min(B,int(a[2]/W*B)+1)):occ_[z]+=1
    vide=[z for z in range(B) if occ_[z]<=max(1,n_l*.06)];g=int(s[0][0]/W*B);dr=int(max(a[2] for a in s)/W*B)
    ga=[z for z in vide if z<g and all(q in vide for q in range(z-3,z+1))];dd=[z for z in vide if z>dr and all(q in vide for q in range(z,z+4))]
    a0=(max(ga)+1)/B*W if ga else 0;a1=min(dd)/B*W if dd else W
    if col:a0,a1=0,W
    zone=[a for a in v if a0<=(a[0]+a[2])/2<=a1] or v;xs=min(a[0] for a in zone);xe=max(a[2] for a in zone)
    m=(xe-xs)*.03;x0=max(0,xs-m);x1=min(W,xe+m);larg=x1-x0;haut=larg*760/1640
    cy=(min(a[1] for a in s)+max(a[3] for a in s))/2;y0=max(0,min(H-haut,cy-haut*.52));R=2300/larg
    subprocess.run(['pdftoppm','-r',str(72*R),'-f',str(page),'-l',str(page),'-x',str(int(x0*R)),'-y',str(int(y0*R)),'-W',str(int(larg*R)),'-H',str(int(haut*R)),'-png','-singlefile',S+pdf,'assets/_p'])
    im=Image.open('assets/_p.png').convert('RGB')
    if os.path.exists('/dev/null') and not pdf.startswith('ors'):im=ImageOps.autocontrast(im,cutoff=(1,12))
    o=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(o)
    for l in L:
        a0,b0,a1,b1=min(a[0] for a in l),med([a[1] for a in l]),max(a[2] for a in l),med([a[3] for a in l]);e=(b1-b0)*.02
        d.rectangle([(a0-1-x0)*R,(b0+e-y0)*R,(a1+1-x0)*R,(b1-e-y0)*R],fill=(255,222,70))
    im=ImageChops.multiply(im,o);im.save(f'assets/{n}.png')
    X=[min(a[0] for a in s),min(a[1] for a in s),max(a[2] for a in s),max(a[3] for a in s)]
    json.dump(dict(hl=dict(x=(X[0]-x0)/larg,y=(X[1]-y0)/haut,w=(X[2]-X[0])/larg,h=(X[3]-X[1])/haut),url=url,page=page,vraie_capture=True),open(f'assets/{n}.json','w'));print(n,'page',page,im.size,len(L),'ligne(s)')
if os.path.exists('assets/_p.png'):os.remove('assets/_p.png')
# pages dont la réponse est cachée par une bande de papier : rien de ce qui suit la bande n'est montré
import random
def bande(a,b,haut=True,suite=False):
    if not os.path.exists(f'assets/{a}.png'):return
    im=Image.open(f'assets/{a}.png').convert('RGB');h=json.load(open(f'assets/{a}.json'))['hl'];W,H=im.size;d=ImageDraw.Draw(im);random.seed(3)
    y0,y1=((h['y']-.015)*H,(h['y']+h['h']+.015)*H) if haut else (-20,(h['y']-.004)*H);x0,x1=.012*W,.988*W
    if haut:y1=y0+250;im=im.crop((0,0,W,int(y1+45)));d=ImageDraw.Draw(im)
    A=[(x0+i*(x1-x0)/60,y0+random.uniform(-6,6)) for i in range(61)];B=[(x1-i*(x1-x0)/60,y1+random.uniform(-6,6)) for i in range(61)]
    if haut:d.rectangle([0,y1-20,W,H],fill=(236,232,224))
    d.polygon([(x+10,y+14) for x,y in A+B],fill=(120,112,100));d.polygon(A+B,fill=(180,57,43));d.line(A,fill=(245,230,205),width=7);d.line(B,fill=(245,230,205),width=7)
    im.save(f'assets/{b}.png');return h
bande('v_solution','v_cache');bande('v_mode','v_cache2')
h=bande('o_baudry','o_baudry2',haut=False)
if h:json.dump(dict(hl=h),open('assets/o_baudry2.json','w'))
