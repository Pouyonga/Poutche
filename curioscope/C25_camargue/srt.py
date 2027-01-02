# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)

vrai=lambda w:{'Vacarèsse':'Vaccarès','Fosse':'Fos','Fosse,':'Fos,'}.get(w,w).replace('Fosse-sur-Mer','Fos-sur-Mer')
R=[('quarante fois','40 fois'),('trois cent mille','300 000'),('Deux cent dix','210'),('deux cent dix','210'),('quatre cents millions','400 millions'),('quatre cents','400'),('Trente mille','30 000'),('dix mille','10 000'),('cent mille','100 000'),('six mille','6 000'),('cinquante-six','56'),('trente kilomètres','30 kilomètres'),('deux mille deux cent quarante-quatre','2 244')]
o=[]
for s in json.load(open('timings.json')):
    c=[]
    W=[[a,b,vrai(w)] for a,b,w in s['words']];k=0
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
    e=max(c[-1][1]+.15,c[0][0]+1); e=min(e,o[i+1][0][0]) if i+1<len(o) else e
    L.append(f'{i+1}\n{f(c[0][0])} --> {f(e)}\n{t}\n')
open('sous_titres.srt','w').write('\n'.join(L));print(len(L))
