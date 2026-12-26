# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('deux mille vingt-six','2026'),('trente et un décembre','31 décembre'),('premier janvier','1er janvier'),('Les trente et un.','Les 31.'),('Vingt minutes','20 minutes'),('Sur cent habitants','Sur 100 habitants'),('quatorze vols','14 vols'),('Dix-sept mars deux mille trois', '17 mars 2003'), ('deux mille trois', '2003'), ('deux mille six cent quatre-vingt-huit', '2 688'), ('quatre cents kilomètres', '400 kilomètres'), ('deux mille sept', '2007'), ('six cent soixante', '660'), ('mille neuf cent cinquante-six', '1956'), ('mille neuf cent cinquante-trois', '1953'), ('mille neuf cent quatre-vingt-cinq', '1985'), ('mille neuf cent vingt-huit', '1928'), ('trois cent soixante-dix minutes', '370 minutes'), ('A trois cent cinquante', 'A350'), ('cent quatre-vingt-dix', '190'), ('quatre cent quatre-vingts', '480'), ('quatre-vingt-sept', '87'), ('trois cent trente', '330'), ('soixante minutes', '60 minutes'), ('trente et une', '31'), ('trente-quatre', '34'), ('quatre mille cinq cents', '4 500'), ('trois mille mètres', '3 000 mètres'), ('onze mille', '11 000'), ('Deux mille trois', '2003'), ('Deux mille six cent quatre-vingt-huit', '2 688'), ('Quatre cents kilomètres', '400 kilomètres'), ('Deux mille sept', '2007'), ('Six cent soixante', '660'), ('Mille neuf cent cinquante-six', '1956'), ('Mille neuf cent cinquante-trois', '1953'), ('Mille neuf cent quatre-vingt-cinq', '1985'), ('Mille neuf cent vingt-huit', '1928'), ('Trois cent soixante-dix minutes', '370 minutes'), ('Cent quatre-vingt-dix', '190'), ('Quatre cent quatre-vingts', '480'), ('Quatre-vingt-sept', '87'), ('Trois cent trente', '330'), ('Soixante minutes', '60 minutes'), ('Trente et une', '31'), ('Trente-quatre', '34'), ('Quatre mille cinq cents', '4 500'), ('Trois mille mètres', '3 000 mètres'), ('Onze mille', '11 000')]
o=[]
for s in json.load(open('timings.json')):
    c=[]
    W=list(s['words']);k=0
    while k<len(W):   # fusionne les nombres écrits en lettres avant de couper les lignes
        for a,b in R:
            n=len(a.split());x=' '.join(w[2] for w in W[k:k+n])
            if x.startswith(a) and len(W[k:k+n])==n: W[k:k+n]=[[W[k][0],W[k+n-1][1],b+x[len(a):]]];break
        k+=1
    for w in W:
        if c and len(' '.join(x[2] for x in c)+w[2])>62: o.append(c);c=[]
        c.append(w)
    if len(c)==1 and len(s['words'])>1 and o: o[-1]=o[-1]+c
    elif c:o.append(c)
L=[]
for i,c in enumerate(o):
    t=' '.join(x[2] for x in c)
    e=c[-1][1]+.15; e=min(e,o[i+1][0][0]) if i+1<len(o) else e
    L.append(f'{i+1}\n{f(c[0][0])} --> {f(e)}\n{t}\n')
open('sous_titres.srt','w').write('\n'.join(L));print(len(L))
