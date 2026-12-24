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
I='Domaines skiables de France, Indicateurs et analyses 2026'; DP='Domaines skiables de France, dossier de presse 2026'; C='Cour des comptes, février 2024'; U='Compagnie des Alpes, rapport annuel 2025'
def page(n,pdf,pg,k,src,hl=None,jaune=True):   # zone libre (graphique), surlignage donné en points
    d=fitz.open(f'sec/{pdf}.pdf');p=d[pg-1];k=fitz.Rect(k);z=2200/k.width
    if hl and jaune:
        for h in hl: a=p.add_highlight_annot(fitz.Rect(h));a.set_colors(stroke=(1,.93,.35));a.update()
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=k).save(f'assets/{n}.png');j={'source':src}
    if hl:
        r=fitz.Rect(hl[0]); [r:=r|fitz.Rect(h) for h in hl[1:]]
        j['hl']={'x':(r.x0-k.x0)/k.width,'y':(r.y0-k.y0)/k.height,'w':r.width/k.width,'h':r.height/k.height}
    json.dump(j,open(f'assets/{n}.json','w'))
page('g_recette','i26',4,(268,316,590,492),I,[(541,357,581,385)],False)
page('g_freq','i26',4,(262,38,572,290),I)
page('d_ctitre','cc',1,fitz.open('sec/cc.pdf')[0].rect,C)
c('d_hausse','cc',58,(110,195,490,268),['baisse du nombre de journées-skieurs','augmenter le prix des forfaits pour accroître le'],C)
c('d_record','cc',27,(110,330,490,520),['58,6 millions de journées-skieurs'],C)
c('d_loi','cc',21,(110,190,490,270),['public industriel et commercial'],C)
page('d_pays','cc',113,(105,364,500,552),C,[(112,520,482,532)])
page('d_resultat','dp',34,(345,212,560,512),DP,[(385,295,472,308)],False)
page('d_moyenne','dp',34,(350,212,560,258),DP,[(415,241,533,256)],False)
page('d_invest','dp',35,(75,150,560,215),DP,[(369,160,540,172)])
page('d_elec','deu25',22,(44,335,222,516),U,[(107,493,187,502),(57,502,130,511)])
page('d_revenu','deu25',23,(55,150,362,290),U,[(247,248,350,276)])
page('d_cdc','deu25',364,(50,160,560,258),U,[(56,206,540,215)])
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
for n in ('d_loi','d_hausse','d_record','w_mse','w_mse2','w_cham','w_cham2','w_samedi','w_moy','w_cda','w_tignes','w_commune','w_3v'):
    if n[0]=='d' or __import__('sys').argv[1:]==['net']: net(n)
