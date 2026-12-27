# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('mille neuf cent cinquante-neuf', '1959'), ('mille neuf cent cinquante-trois', '1953'), ('mille neuf cent cinquante-cinq', '1955'), ('mille neuf cent soixante-trois', '1963'), ('mille neuf cent quatre-vingts', '1980'), ('mille neuf cent cinquante', '1950'), ('mille sept cent soixante-quinze', '1775'), ('mille neuf cent vingt', '1920'), ('deux mille vingt-cinq', '2025'), ('deux mille vingt-trois', '2023'), ('deux mille trois', '2003'), ('cent soixante-quinze ans', '175 ans'), ('cinq cent soixante-treize', '573'), ('huit cent soixante-quinze alertes', '875 alertes'), ('quarante-quatre vrais', '44 vrais'), ('six cents endroits', '600 endroits'), ('soixante-trois tonnes', '63 tonnes'), ('huit mille bâtiments', '8 000 bâtiments'), ('vingt-neuf kilomètres', '29 kilomètres'), ('quinze mille', '15 000'), ('cinq millions', '5 millions'), ('cent cinquante', '150')]
o=[]
for s in json.load(open('timings.json')):
    c=[]
    W=list(s['words']);k=0
    while k<len(W):   # fusionne les nombres écrits en lettres avant de couper les lignes
        for a,b in R:
            n=len(a.split());x=' '.join(w[2] for w in W[k:k+n])
            if x.lower().startswith(a) and (len(x)==len(a) or not x[len(a)].isalnum() and x[len(a)]!='-') and len(W[k:k+n])==n: W[k:k+n]=[[W[k][0],W[k+n-1][1],b+x[len(a):]]];break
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
