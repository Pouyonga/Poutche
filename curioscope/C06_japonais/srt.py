# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('mille neuf cent soixante-cinq', '1965'), ('mille neuf cent soixante-douze', '1972'), ('deux mille huit', '2008'), ('soixante-quatorze mille', '74 000'), ('quarante et soixante-quatorze ans', '40 et 74 ans'), ('quatre-vingt-cinq centimètres', '85 cm'), ('quatre-vingt-dix pour les', '90 pour les'), ('quatre-vingt-dix', '90'), ('trois mille quatre cents', '3 400'), ('deux mille neuf cents', '2 900'), ('cinq cents', '500'), ('trois cents grammes', '300 grammes'), ('cent quarante-huit grammes', '148 grammes'), ('quatre-vingt-sept', '87'), ('quatre-vingts pour cent', '80 %'), ('sept cent mille', '700 000'), ('six cent cinquante', '650'), ('sept mille', '7 000'), ('six mille', '6 000'), ('quarante-trois ans', '43 ans'), ('quarante-sept', '47'), ('quarante ans', '40 ans'), ('vingt-sixième', '26e'), ('quatre-vingt-trois', '83'), ('quatre-vingt-cinq', '85'), ('dix ans', '10 ans'), ('onze ans', '11 ans'), ('cent ans', '100 ans')]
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
