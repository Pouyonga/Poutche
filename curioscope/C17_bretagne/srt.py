# sous_titres.srt à partir de timings.json (lignes de 45 caractères environ)
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
R=[('mille huit cent cinquante-six', '1856'), ('mille sept cent cinquante', '1750'), ('mille six cent quatre', '1604'), ("l'an cent cinquante", "l'an 150"), ('cinq cent soixante-sept', '567'), ('quatre cent soixante-dix', '470'), ('cent vingt-cinq ans', '125 ans'), ('douze mille hommes', '12 000 hommes'), ('du huitième siècle', 'du VIIIe siècle'), ('Au douzième siècle', 'Au XIIe siècle'), ('au seizième siècle', 'au XVIe siècle')]
o=[]
for s in json.load(open('timings.json')):
    c=[]
    W=list(s['words']);k=0
    while k<len(W):   # fusionne les nombres écrits en lettres avant de couper les lignes
        for a,b in R:
            n=len(a.split());x=' '.join(w[2] for w in W[k:k+n])
            if x.startswith(a) and len(W[k:k+n])==n: W[k:k+n]=[[W[k][0],W[k+n-1][1],b+x[len(a):]]];break
        k+=1
    # coupe équilibrée ; jamais après « , jamais avant » : ? !, jamais un mot seul
    G=[]
    for w in W:
        if G and (G[-1][2].endswith('«') or G[-1][2].endswith('« ut') or w[2][0] in '»:?!♪'): G[-1]=[G[-1][0],w[1],G[-1][2]+' '+w[2]]
        else: G.append(list(w))
    tot=len(' '.join(w[2] for w in G));n=-(-tot//62);cib=tot/n
    c=[];fait=0
    for k,w in enumerate(G):
        c.append(w);l=len(' '.join(x[2] for x in c))
        suiv=len(G[k+1][2])+1 if k+1<len(G) else 0
        if k+1<len(G) and k+2<len(G)+(n==1) and fait<n-1 and (l+suiv/2>=cib or (l>cib*.7 and w[2][-1] in ',:;')): o.append(c);c=[];fait+=1
    if c:o.append(c)
L=[]
for i,c in enumerate(o):
    t=' '.join(x[2] for x in c)
    e=c[-1][1]+.15; e=min(e,o[i+1][0][0]) if i+1<len(o) else e
    L.append(f'{i+1}\n{f(c[0][0])} --> {f(e)}\n{t}\n')
open('sous_titres.srt','w').write('\n'.join(L));print(len(L))
