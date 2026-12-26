import json,re
T=json.load(open('timings.json')); ph=json.load(open('script.json'))['paragraphs']
R=[('vingt-six septembre deux mille quatorze', '26 septembre 2014'), ('treize février deux mille quinze', '13 février 2015'), ('vingt-sept mars deux mille vingt-cinq', '27 mars 2025'), ('deux mille vingt-cinq', '2025'), ('deux mille vingt-trois', '2023'), ('deux mille vingt-six', '2026'), ('deux mille dix-neuf', '2019'), ('deux mille quatorze', '2014'), ('deux mille treize', '2013'), ('deux mille quinze', '2015'), ('deux mille vingt', '2020'), ('cinq cent cinquante mille', '550 000'), ('entre vingt-six et trente-trois ans', 'entre 26 et 33 ans'), ('cinquante minutes', '50 minutes')]
def net(s):
    s=re.sub(r'\[[a-z ]+\]\s*','',s)
    for a,b in R: s=re.sub(a,b,s,flags=re.I)
    return s
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
C=[]
for s in T:
    txt=net(' '.join(w[2] for w in s['words'])); n=-(-len(txt)//84); mots=txt.split(); a,b=s['start'],s['end']
    L=[];cur=''
    for w in mots:
        if cur and len(cur)+len(w)+1>max(42,len(txt)/n+6): L.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    L.append(cur); tot=sum(map(len,L)); t=a
    for l in L: d=(b-a)*len(l)/tot; C.append([t,t+d,l]); t+=d
for i,c in enumerate(C[:-1]): c[1]=min(max(c[1],c[0]+1),C[i+1][0]-.02) if C[i+1][0]>c[0]+.3 else c[1]
def pli(l):
    if len(l)<=42: return l
    m=min((abs(i-len(l)/2),i) for i,ch in enumerate(l) if ch==' ')[1]; return l[:m]+'\n'+l[m+1:]
open('sous_titres.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{pli(l)}\n' for i,(a,b,l) in enumerate(C)))
