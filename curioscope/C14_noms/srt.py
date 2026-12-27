# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('deux mille vingt-quatre','2024'),('décembre deux mille vingt-six','décembre 2026'),('décembre deux mille vingt','décembre 2020'),('cent soixante-cinq','165'),('cinq cent soixante-quatorze','574'),('les années cinquante','les années 1950'),('les années quatre-vingt-dix','les années 1990'),('deux mille sept cent cinquante-deux','2 752'),('trente-cinq','35'),('mille neuf cent soixante-quatorze','1974'),('vingtième siècle','XXe siècle'),('djamou','jamu'),('Dioula','Jula'),('Sô','Sow'),('sant\'','sant')]
o=[]
TT=json.load(open('timings.json'))
for p,q in zip(TT,TT[1:]):
    if q['words'][0][2]=='»': p['words'][-1][2]+=' »';q['words'].pop(0)
for s in TT:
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
    t=' '.join(x[2] for x in c).replace('« ','« ').replace(' »',' »')
    e=c[-1][1]+.15; e=min(e,o[i+1][0][0]) if i+1<len(o) else e
    L.append(f'{i+1}\n{f(c[0][0])} --> {f(e)}\n{t}\n')
open('sous_titres.srt','w').write('\n'.join(L));print(len(L))
