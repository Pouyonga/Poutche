# Captures des rapports officiels (sec/*.pdf, non versionnés), passages surlignés
import pymupdf as fitz,json
def c(nom,pdf,pg,clip,hl,src):
    """clip : zone, ajustée aux lignes entières ; hl : morceaux de phrase exacts (un par ligne)"""
    d=fitz.open(f'sec/{pdf}.pdf');p=d[pg-1];r=None;k=fitz.Rect(clip)
    L=[fitz.Rect(l['bbox']) for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) if ''.join(q['text'] for q in l['spans']).strip()]
    if hl:
        I=[l for l in L if l.y0>=k.y0-2 and l.y1<=k.y1+2]
        k.y0=min(l.y0 for l in I)-9;k.y1=max(l.y1 for l in I)+9
        H=[l.y1-2 for l in L if l.y1<min(q.y0 for q in I)+4]; B=[l.y0+2 for l in L if l.y0>max(q.y1 for q in I)-4]
        if H: k.y0=max(k.y0,max(H))
        if B: k.y1=min(k.y1,min(B))
    for t in hl:
        q=[x for x in p.search_for(t) if x.y0>=k.y0-3 and x.y1<=k.y1+3]
        assert q,(nom,t)
        h=fitz.Rect(q[0])
        for x in q[1:]:
            if abs(x.y0-h.y0)<6: h|=x
        a=p.add_highlight_annot(h);a.set_colors(stroke=(1,.93,.35));a.update();r=h if r is None else r|h
    z=2200/k.width
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=k).save(f'assets/{nom}.png')
    j={'source':src}
    if r: j['hl']={'x':(r.x0-k.x0)/k.width,'y':(r.y0-k.y0)/k.height,'w':r.width/k.width,'h':r.height/k.height}
    json.dump(j,open(f'assets/{nom}.json','w'))
P='ANSM / Assurance maladie, étude PERIMED, 24 juin 2026'; C='Cour des comptes, novembre 2025'; B='Cour des comptes, septembre 2025'
pe=lambda n,p,k,h:c(n,'perimed',p,k,h,P); co=lambda n,p,k,h:c(n,'300841',p,k,h,C)
pe('d_titre',1,(55,300,560,430),[])
pe('d_517',6,(75,46,545,135),['517 millions d’euros en montants remboursés'])
pe('d_85',5,(55,206,545,278),['2 944 contenants de MNU ont été analysés','plus de 85 kg d’échantillons'])
pe('d_60',5,(55,290,545,335),['Environ 60 % des unités observées étaient périmées'])
pe('d_53',32,(55,183,545,216),['les MNU non périmés portent','plus de la moitié du coût financier'])
pe('d_date',27,(65,313,535,392),['CETIRIZINE VIATRIS 10 mg, comprimé pelliculé sécable','CETIRIZINE BIOGARAN 10 mg, comprimé pelliculé sécable'])
pe('d_300',35,(55,646,545,704),['les médicaments onéreux (> 300 € la','n’ont pas été retrouvés dans l’échantillon'])
pe('d_82',32,(55,258,545,325),['82% des montants remboursés','médicales obligatoires'])
pe('d_minor',37,(55,120,545,253),['ces montants sont minorés'])
c('d_561','300052',53,(135,517,460,576),['comprise entre 561 M€ et 1,735 Md€'],B)
co('d_ctitre',1,(60,295,560,470),[])
co('d_008',22,(55,380,545,425),['que pour 0,08 % des dépenses totales'])
co('d_450',11,(55,490,545,560),['environ 450 M€ le gain financier'])
co('d_robot',49,(55,170,545,225),['compris entre 1 et 4 Md€'])
co('d_pred',40,(55,250,545,333),['majoritairement vendu, est de 20 comprimés','le nombre moyen de comprimés prescrits est de 8, 11 ou 13'])
co('d_17',43,(55,358,545,430),['valorisée à près de 17 M€'])
co('d_has',54,(55,473,545,530),['Aucun','conditionnement n’a évolué en conséquence'])
co('d_preuve',21,(55,427,545,470),['Fondé exclusivement sur la boîte, le modèle économique de la distribution au public des','médicaments n’incite pas à la maîtrise de leur vente et de leur consommation'])
co('d_102',28,(60,722,540,758),['1,02 € TTC par boîte'])
co('d_rosp',57,(50,182,545,240),['avant de prendre fin en 2025','dépend, pour l’essentiel, du nombre de boîtes vendues'])
co('d_metf',55,(50,512,545,583),['31 % de ces derniers n’ont pas','reçu d’autre boîte de ce dosage dans les six mois'])
co('d_reco',15,(55,311,545,354),['Fonder, d’ici à la fin de 2027','indépendamment du nombre de boîtes'])

# Captures de sites : retire les lignes de texte coupées en haut et en bas (rien d'autre n'est modifié)
import numpy as np
from PIL import Image
def net(nom,haut=None,bas=None):
    im=Image.open(f'assets/{nom}.png').convert('RGB');a=np.asarray(im).astype(int);H=im.height
    vide=(a.max(1)-a.min(1)).max(1)<25
    t=0;b=H
    if haut: t=int(haut*H)
    if bas: b=int(bas*H)
    while t<H//3 and not vide[t]: t+=1
    while b>2*H//3 and not vide[b-1]: b-=1
    f=f'assets/{nom}.json';j=json.load(open(f));h=j['hl'];h['y']=(h['y']*H-t)/(b-t);h['h']=h['h']*H/(b-t)
    im.crop((0,t,im.width,b)).save(f'assets/{nom}.png');json.dump(j,open(f,'w'),ensure_ascii=False);print(nom,t,H-b)
for n in ('d_008','d_102','d_17','d_300','d_450','d_robot','d_pred','d_has','d_preuve','d_rosp','d_metf','d_reco','d_53','d_60','d_minor'): net(n)
if __import__('sys').argv[1:]==['net']:
    net('w_qdp',.1,.66); [net(n) for n in ('w_ansm','w_info','w_sp70','w_vidal','w_vie','w_sp')]
