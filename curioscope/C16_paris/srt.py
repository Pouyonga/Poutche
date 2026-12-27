# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('mille neuf cent soixante-dix-sept', '1977'), ('mille neuf cent soixante-treize', '1973'), ('mille neuf cent soixante-quatre', '1964'), ('mille huit cent cinquante-neuf', '1859'), ('Napoléon trois', 'Napoléon III'), ('Le premier janvier mille huit cent soixante', 'Le 1er janvier 1860'), ('mille huit cent soixante', '1860'), ('années mille huit cent quarante', 'années 1840'), ('deux mille seize', '2016'), ('quatre-vingt-onze', '91'), ('Quatre-vingt-onze', '91'), ('cent quatre-vingts', '180'), ('cent cinq', '105'), ('cent dix-huit', '118'), ('Cinquante mètres', '50 mètres'), ('deux cent cinquante mètres', '250 mètres'), ('trois cent cinquante mille', '350 000'), ('treize mille', '13 000'), ('trente kilomètres', '30 kilomètres'), ('vingt-sept voix contre neuf', '27 voix contre 9'), ('numéro vingt-quatre', 'numéro 24'), ('treizième', '13e'), ('seizième', '16e'), ('Soixante-quinze', '75'), ('quatre-vingt-douze', '92'), ('quatre-vingt-treize', '93'), ('quatre-vingt-quatorze', '94')]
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
