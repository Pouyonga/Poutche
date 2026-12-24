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
G='Interflora, Guide pratique du fleuriste, 30 mai 2024'; Q='Assemblée nationale, réponse à la question écrite n° 15693, 8 septembre 2026'; N='Assemblée nationale, rapport n° 3209, 30 septembre 2026'
F='Étude Kantar pour FranceAgriMer et VALHOR, Saint-Valentin 2025'; H='FranceAgriMer / DRAAF PACA, Saint-Valentin 2016, marché de Hyères'; R='RIVM, rapport 2025-0045'
def page(n,pdf,pg,k,src,hl=None,jaune=True):   # zone libre (graphique), surlignage donné en points
    d=fitz.open(f'sec/{pdf}.pdf');p=d[pg-1];k=fitz.Rect(k);z=2200/k.width
    if hl and jaune:
        for h in hl: a=p.add_highlight_annot(fitz.Rect(h));a.set_colors(stroke=(1,.93,.35));a.update()
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=k).save(f'assets/{n}.png');j={'source':src}
    if hl:
        r=fitz.Rect(hl[0]); [r:=r|fitz.Rect(h) for h in hl[1:]]
        j['hl']={'x':(r.x0-k.x0)/k.width,'y':(r.y0-k.y0)/k.height,'w':r.width/k.width,'h':r.height/k.height}
    json.dump(j,open(f'assets/{n}.json','w'))
def zone(n,pdf,pg,k,src,textes):   # zone fixe + phrases exactes surlignées
    p=fitz.open(f'sec/{pdf}.pdf')[pg-1];H=[]
    for t in textes:
        q=[x for x in p.search_for(t) if fitz.Rect(k).intersects(x)]; assert q,(n,t); h=q[0]
        for x in q[1:]:
            if abs(x.y0-h.y0)<4: h|=x
        H.append(tuple(h))
    page(n,pdf,pg,k,src,H)
page('i_couv','ifl',1,fitz.open('sec/ifl.pdf')[0].rect,G)
page('i_titre','ifl',19,(30,24,436,110),G,[(40,66,170,84)],False)
page('i_prix','ifl',19,(32,124,434,380),G,[(176,229,232,264)],False)
page('i_mkt','ifl',19,(32,376,434,516),G,[(176,398,232,432)],False)
page('i_part','ifl',19,(32,196,434,576),G,[(390,410,432,452)],False)
page('i_fleur','ifl',19,(32,196,434,380),G,[(390,276,430,308)],False)
c('i_dyn','ifl',18,(560,176,950,218),['adapter nos prix de vente et nos Privex','mais aussi de la demande'],G)
page('i_dyntitre','ifl',18,(515,55,925,150),G)
page('i_coef','ifl',18,(560,348.5,950,384),G,[(660,368,732,380)])
c('i_fetes','ifl',18,(560,384,950,423),['puis toutes','semaines à l’approche de la fête'],G)
zone('i_clic','ifl',18,(148,383,352,436),G,['2 € par clic le samedi de la Fête des'])
page('q_titre','q',1,(30,42,565,170),Q)
zone('q_loi','q',1,(22,660,566,740),Q,["n'existe pas actuellement de législation relative aux résidus de pesticides",'présents sur les fleurs coupées'])
zone('q_ctrl','q',1,(22,660,566,740),Q,['Les seuls contrôles pouvant être diligentés par la direction',"générale de l'alimentation lors de l'importation portent sur l'éventuelle présence de nuisibles sur les végétaux"])
zone('q_anses','q',2,(22,95.5,566,175),Q,['son avis est attendu pour le 30 juin 2027'])
page('n_titre','an',1,(20,20,434,470),N)
c('n_belge','an',7,(45,285,400,360),['107 substances actives','roses présentant les niveaux les plus élevés parmi les trois espèces étudiées'],N)
page('f_page','fam25',1,fitz.open('sec/fam25.pdf')[0].rect,F)
c('h_prix','fam16',1,(35,300,560,345),['offre assez faible et une forte demande principalement sur un produit, la rose, et une couleur, le rouge','conséquence, les prix des productions concernées s’envolent'],H)
page('h_titre','fam16',1,(30,20,565,150),H)
c('r_syn','rivm',7,(95,414,500,494),['Nevertheless, a health risk for consumers','cannot be completely ruled out'],R)
page('r_titre','rivm',1,fitz.open('sec/rivm.pdf')[0].rect,R)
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
for n in ('i_dyn','i_fetes','n_belge','h_prix','r_syn','w_flou','w_ufc','w_46','w_match','w_hiver'):
    if n[0]!='w' or __import__('sys').argv[1:]==['net']: net(n)
