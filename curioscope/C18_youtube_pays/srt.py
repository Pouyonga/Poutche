# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('Environ deux mille', 'Environ 2 000'), ('huit mille heures', '8 000 heures'), ('Cent quatre-vingt-treize', '193'), ('cent quatre-vingt-treize', '193'), ('cent quatre-vingt-onze', '191'), ('Quarante et un', '41'), ('cinquante-quatre', '54'), ('Quatre-vingt-sept', '87'), ('quatre-vingt-sept', '87'), ('deux mille vingt-deux', '2022'), ('deux mille treize', '2013'), ('deux mille quinze', '2015'), ('plus de deux mille habitants', 'plus de 2 000 habitants'), ('cent trente-cinq millions', '135 millions'), ("deux millions d'abonnés", "2 millions d'abonnés"), ('cent soixante-dix-sept millions', '177 millions'), ('mille euros', '1 000 euros'), ('Cent neuf', '109'), ('vingt-huit', '28')]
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
