# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
from script import vrai
R=[('huit heures deux','8 h 02'),('sept heures cinquante-sept','7 h 57'),('sept heures cinquante-huit','7 h 58'),('huit heures cinq','8 h 05'),('huit heures','8 heures'),('onze heures trente-trois','11 h 33'),('onze heures cinquante-cinq','11 h 55'),('mille neuf cent sept','1907'),('mille neuf cent onze','1911'),('mille neuf cent dix','1910'),('mille huit cent quatre-vingt-onze','1891'),('mille huit cent quatre-vingt-sept','1887'),('mille huit cent quatre-vingt-seize','1896'),('mille huit cent quatre-vingt-dix-huit','1898'),('neuf minutes vingt et une secondes','9 minutes 21 secondes'),('vingt et une secondes','21 secondes'),('vingt-sept minutes','27 minutes'),('vingt-deux minutes','22 minutes'),('dix au onze mars','10 au 11 mars')]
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
open('sous_titres.srt','w').write('\n'.join(L).replace('retardée de 9 minutes 21 secondes.','retardée de 9 minutes 21 secondes. »').replace('Monsieur, on vous avait laissé cinq minutes.','« Monsieur, on vous avait laissé cinq minutes. »'));print(len(L))
