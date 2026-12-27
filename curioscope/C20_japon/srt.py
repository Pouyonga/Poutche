# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('Le onze mars','Le 11 mars'),('mille neuf cent soixante-cinq', '1965'), ('mille neuf cent soixante', '1960'), ('mille neuf cent quarante-neuf', '1949'), ('mille neuf cent quarante-six', '1946'), ('deux mille dix-huit', '2018'), ('deux mille vingt-huit', '2028'), ('deux mille trente et un', '2031'), ('deux mille onze', '2011'), ('deux mille douze', '2012'), ('Dix mille milliards', '10 000 milliards'), ('cinquante-huit milliards', '58 milliards'), ('quatre cent cinquante euros', '450 euros'), ('Quatre cents mètres', '400 mètres'), ('cinq cents kilomètres', '500 kilomètres'), ('cent vingt-cinq', '125'), ('cent trente ans', '130 ans'), ('vingt-cinq pays', '25 pays'), ('du vingt-cinq,', 'du 25,'), ('treize heures douze', '13 h 12'), ('treize heures.', '13 h.'), ('cinquante coups', '50 coups'), ('soixante hertz', '60 hertz'), ('cinquante hertz', '50 hertz'), ('Cinquante et soixante', '50 et 60'), ('Soixante, cinquante', '60, 50'), ('Cinquante, soixante', '50, 60'), ('cinquante.', '50.'), ('soixante.', '60.'), ('soixante ?', '60 ?')]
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
