# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('mille neuf cent soixante-quatorze', '1974'), ('mille huit cent cinquante et un', '1851'), ('mille neuf cent vingt et un', '1921'), ('mille neuf cent quatre', '1904'), ('mille neuf cent douze', '1912'), ('mille neuf cent dix', '1910'), ('mille neuf cent trente', '1930'), ('deux cent quatre-vingt-sept', '287'), ('Deux cent quatre-vingt-sept', '287'), ('trois cent sept', '307'), ('soixante-cinq', '65'), ('Vingt-sept à vélo', '27 à vélo'), ('un et demi pour cent', '1,5 %'), ('six à sept pour cent', '6 à 7 %'), ('cent kilomètres', '100 kilomètres'), ('le vingt-sept mai', 'le 27 mai'), ('le quatre août', 'le 4 août'), ('vingt-cinq ans', '25 ans')]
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
