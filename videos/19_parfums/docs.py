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
I='Interparfums, rapport annuel 2025';V='Givaudan, présentation investisseurs, juillet-octobre 2018';C='Conseil de la concurrence, décision n° 06-D-04 du 13 mars 2006';L='LVMH, document d’enregistrement universel 2023'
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
R=lambda f,p:fitz.open(f'sec/{f}.pdf')[p-1].rect
page('g_page','giv18',3,R('giv18',3),V)
for n,p in dict(ip_couv=1,ip_itin=13,ip_nomont=46).items(): page(n,'ra25',p,R('ra25',p),I)
for n,p in dict(ip_coach=31,ip_choo=32,ip_karl=35,ip_kate=36,ip_lacoste=39,ip_monc=44,ip_mont=47,ip_vanc=55).items():   # le visuel de la page, sans les marges
    q=fitz.open('sec/ra25.pdf')[p-1];r=max((fitz.Rect(b['bbox']) for b in q.get_image_info()),key=lambda r:r.get_area());page(n,'ra25',p,r&q.rect,I)
page('c_titre','06d04',1,R('06d04',1),C)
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
Z=lambda n,f,p,k,s,t:zone(n,f,p,k,s,t)
page('g_46','giv18',3,(362,138,714,311),V,[(424,206,536,272)],False)
page('g_txt','giv18',3,(384,314,712,430),V,[(394,320,700,336),(394,335,488,349)])
page('g_scent','giv18',3,(36,138,362,440),V,[(86,185,190,420)],False)
Z('ip_usine','ra25',106,(76,483,302,535),I,['fait qu’Interparfums ne possède pas d’usine de production','en propre et sous‑traite toute sa fabrication auprès de','partenaires.'])
Z('ip_lic','ra25',66,(76,281,302,324),I,['à concéder le droit d’utilisation de son nom au Groupe','Interparfums moyennant le versement d’une redevance'])
Z('ip_mb','ra25',46,(118,84,344,140),I,['la fabrication et la distribution'])
page('ip_marques','ra25',170,(76,240,520,378),I,[(83,290,512,333)],False)
page('ip_com','ra25',170,(76,520,520,668),I,[(83,581,512,592)],False)
page('ip_pub','ra25',170,(76,520,520,668),I,[(83,571,512,582)],False)
Z('ip_21','ra25',71,(76,718,302,772),I,['consacrant près de 192 millions','de marketing et publicité'])
Z('ip_norm','ra25',99,(296,129,522,175),I,['pour l’essentiel, en Haute Normandie'])
Z('ip_verre','ra25',13,(76,340,302,412),I,['sous‑traitants','sous forme de concentrés'])
page('ip_itin2','ra25',13,(20,20,560,300),I)
Z('l_six','lvmh',27,(50,412,297,482),L,['Les six centres de production français de Guerlain','Christian Dior et LVMH Fragrances Brands assurent la','totalité de la production des quatre grandes marques'])
Z('c_21','06d04',11,(76,345,545,402),C,['Les « PPI » s’obtiennent à partir des prix','de gros multipliés par un « taux multiplicateur », lequel est le plus souvent voisin de deux'])
Z('c_chanel','06d04',15,(76,592,545,665),C,['coefficient défini par la marque est de 1,99'])
Z('c_lanc','06d04',33,(76,143,545,215),C,['H.T. multipliés par un coefficient d’environ 1,9'])
if __import__('sys').argv[1:]==['net']:
    for n in ('w_58','w_agree','w_alcool','w_energie','w_enseignes','w_hausse','w_ecfine','w_echausse','w_surplus','w_ppi','w_police','w_adlc'): net(n)
    net('w_gucci',.12); net('w_cour',.12,.78)
    for n,h,b in (('w_ec_titre',0,.85),('w_gucci_titre',0,.80),('w_adlc',.13,1)):
        im=Image.open(f'assets/{n}.png');H=im.height;im.crop((0,int(h*H),im.width,int(b*H))).save(f'assets/{n}.png')
        f=f'assets/{n}.json'
        if __import__('os').path.exists(f): j=json.load(open(f));k=j['hl'];k['y']=(k['y']-h)/(b-h);k['h']/=b-h;json.dump(j,open(f,'w'))
    im=Image.open('assets/w_mb.png'); im=im.crop((0,0,im.width,int(.8*im.height)))
    for n,x in (('w_mb30',.40),('w_mb100',.055)): im.save(f'assets/{n}.png'); json.dump({'source':'montblanc.com','hl':dict(x=x,y=.54,w=.29,h=.31)},open(f'assets/{n}.json','w'))
