# vraies pages (PDF des bibliothèques) -> assets/<nom>.png + position de la phrase surlignée. python3 pages.py <dossier des pdf> [nom…]
import sys,subprocess,re,json,os,html
from PIL import Image,ImageDraw,ImageChops,ImageOps
S=sys.argv[1]+'/'; IA='https://archive.org/details/'
LB=('lambeau_bercy00lamb.pdf',IA+'bercy00lamb');LV=('lambeau_vaugirardparmluc00lamb.pdf',IA+'vaugirardparmluc00lamb')
SE=('senat_dallier.pdf','https://www.senat.fr/rap/r07-262/r07-2621.pdf')
TA=('senat_ta1964.pdf','https://www.senat.fr/leg/1963-1964/ta1963_1964_0142.pdf')
# nom : (pdf, page, phrase exacte, numéro de l'occurrence, None ou 1 = toute la largeur)
Q=dict(
 l_loi=(LB,386,"Les limites de Paris sont portées jusqu'au pied du glacis de l'enceinte fortifiée",0,1),
 l_supp=(LB,386,"sont supprimées",0,1),
 l_treize=(LB,386,"des communes de Neuilly, Clichy, Saint-Ouen, Aubervilliers, Pantin",0,1),
 l_radi=(LV,455,"François Radi, entrepreneur de bals et fêtes publiques",0,1),
 l_pitie=(LV,455,"sans pitié",0,1),
 l_vote=(LV,476,"27 voix contre 9",0,1),
 l_bouissin=(LB,513,"et le XIIIe serait le XVIe",0,1),
 l_loto=(LB,512,"sac de loto",0,1),
 s_volonte=(SE,20,"la volonté du pouvoir central de limiter l'autonomie de la capitale",0,None),
 s_gaz=(SE,20,"pompes funèbres",0,None),
 s_blum=(SE,22,"quatre-vingts",0,None),
 s_aboutir=(SE,22,"Ces propositions n'aboutiront pas",0,None),
 s_periph=(SE,18,"l'ouvrage est achevé en 1973",0,None),
 s_mur=(SE,17,"zone de 250 mètres est grevée de servitudes",0,None),
 s_insurr=(SE,20,"L'expérience des insurrections parisiennes",0,None),
 s_1964=(TA,2,"Les départements de la Seine et de Seine-et-Oise",0,1),
 s_1977=(SE,15,"1977",0,None),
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
