# Captures des communiqués officiels (sec/*.pdf, non versionnés ; liens dans YOUTUBE.md), passages surlignés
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
        a=p.add_highlight_annot(h);a.set_colors(stroke=(1,.93,.35));a.update();r=h   # cadre : dernier passage surligné
    z=2200/k.width
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=k).save(f'assets/{nom}.png')
    j={'source':src}
    if r: j['hl']={'x':(r.x0-k.x0)/k.width,'y':(r.y0-k.y0)/k.height,'w':r.width/k.width,'h':r.height/k.height}
    json.dump(j,open(f'assets/{nom}.json','w'))
C='Cafom, communiqué du 16 mars 2026'; S='Cafom, résultats semestriels, 30 juin 2026'; H='Cafom, communiqué du 30 mars 2026'; A='Amica S.A., rapport n° 12/2026, 29 juin 2026'
b=lambda n,p,k,h:c(n,'brandt',p,k,h,C)
b('d_titre',1,(50,150,545,300),[])
b('d_186',1,(50,560,545,640),['18,6 M€','Les marques (Brandt','Les stocks de produits finis'])
b('d_ouv',1,(50,560,545,640),['18,6 M€'])
b('d_marques',1,(50,560,545,640),['Les marques (Brandt, De Dietrich, Sauter et Vedette) et les brevets associés'])
b('d_noto',1,(50,300,545,384),['quatre marques disposant d’une forte notoriété auprès du grand public'])
b('d_arpa',1,(50,412,545,512),['société industrielle française implantée en Alsace'])
c('d_stocks','s1',2,(50,420,545,485),['principalement été envoyés dans les magasins Outre-mer'],S)
c('d_licence','s1',2,(50,490,545,585),['contrats de licence'],S)
c('d_hab','hab',1,(50,540,545,640),['valorisation de 11 M€'],H)
c('d_habt','hab',1,(50,90,545,275),['pour un montant total de 11 M€'],H)
c('d_9000','hab',1,(50,410,545,500),['9 000 clients'],H)
c('d_amica0','amica',1,(60,90,545,320),['Amica S.A.'],A)
c('d_2041','amica',1,(60,665,545,745),['Umowa została zawarta do 31 grudnia 2041'],A)
c('d_loyer','amica',2,(60,110,545,240),['kilkadziesiąt tysięcy euro','sto tysięcy euro rocznie'],A)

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
for n in ('d_2041','d_9000','d_amica0','d_arpa','d_habt','d_loyer'): net(n)
if __import__('sys').argv[1:]==['net']:   # une seule fois, juste après les captures de sites
    for n in ('w_1893','w_36','w_3ans','w_96','w_app','w_cam','w_clubic','w_dette','w_enchere','w_naf','w_part','w_portef','w_senat','w_sm','w_ue','w_sp','w_1947','w_gaz','w_qc','w_500'): net(n)
