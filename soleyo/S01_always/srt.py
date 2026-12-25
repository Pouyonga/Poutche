import json,re
T=json.load(open('timings.json')); ph=json.load(open('script.json'))['paragraphs']
R=[("mille neuf cent soixante-treize","1973"),("mille neuf cent soixante-quatorze","1974"),("mille neuf cent soixante-dix-neuf","1979"),("mille neuf cent quatre-vingt","1980"),("mille neuf cent quarante-six","1946"),("deux mille vingt-six","2026"),("deux mille sept","2007"),("vingt et un mars","21 mars"),("vingt-cinq août","25 août"),("vingt-quatre millions","24 millions"),("trois millions","3 millions"),("dix millions","10 millions"),("années quatre-vingt-dix","années 90"),("quinze pour cent","15 %"),("soixante-dix-neuf ans","79 ans"),("quatre-vingts ans","80 ans"),("vingt-sept ans","27 ans"),("dix-huit ans","18 ans")]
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
