# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json,re
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
from script import vrai
R=[('mille neuf cent cinquante-six','1956'),('mille quatre cents','1 400'),('plus de sept cents','plus de 700'),('douze mosquées','12 mosquées'),('onzième siècle','XIe siècle'),('années mille neuf cent vingt','années 1920'),('soixante-douze voix','72 voix'),('zéro contre','0 contre'),('mille neuf cent cinquante-trois','1953'),('six mars mille neuf cent cinquante-sept','6 mars 1957'),('soixante-dix ans','70 ans'),('mille neuf cent soixante-quinze','1975'),('mille huit cent quatre-vingt-dix-sept','1897'),('trois cents kilomètres','300 kilomètres'),('deux mille vingt-cinq','2025'),('mille huit cent quatre-vingt-quatorze','1894'),('dix mars mille huit cent quatre-vingt-treize','10 mars 1893'),('Quatre-vingt-deux ans','82 ans')]
R+=[(a[0].upper()+a[1:],b) for a,b in R if a.startswith('mille')]
o=[]
T=[]
for s in json.load(open('timings.json')):   # « J. B. Danquah » : une seule phrase
    if T and re.fullmatch('[A-Z]\\.',T[-1]['words'][-1][2]): T[-1]['words']+=s['words']
    else: T.append(s)
for s in T:
    c=[]
    W=[[a,b,vrai(w)] for a,b,w in s['words']];k=0
    while k<len(W):   # fusionne les nombres écrits en lettres avant de couper les lignes
        for a,b in R:
            n=len(a.split());x=' '.join(w[2] for w in W[k:k+n])
            if x.startswith(a) and len(W[k:k+n])==n: W[k:k+n]=[[W[k][0],W[k+n-1][1],b+x[len(a):]]];break
        k+=1
    G=[]   # guillemets collés à leur mot
    for w in W:
        if G and (w[2].startswith('»') or G[-1][2].endswith('«')): G[-1]=[G[-1][0],w[1],G[-1][2]+'\u00a0'+w[2]]
        else: G.append(w)
    W=G
    for w in W:
        if c and len(' '.join(x[2] for x in c)+w[2])>62: o.append(c);c=[]
        c.append(w)
    if len(c)==1 and len(W)>1 and o: o[-1]=o[-1]+c
    elif c:o.append(c)
L=[]
for i,c in enumerate(o):
    t=' '.join(x[2] for x in c)
    e=c[-1][1]+.15; e=min(e,o[i+1][0][0]) if i+1<len(o) else e
    L.append(f'{i+1}\n{f(c[0][0])} --> {f(e)}\n{t}\n')
open('sous_titres.srt','w').write('\n'.join(L));print(len(L))
