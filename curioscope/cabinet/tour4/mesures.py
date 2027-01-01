# mesures par formule à partir des chaînes TIRÉES AU SORT parmi celles trouvées (pas des meilleures)
import json,csv,statistics as S,collections,re
def sec(d):
    p=[int(x) for x in d.split(':')] if d and all(x.isdigit() for x in d.split(':')) else [0]
    return sum(x*60**i for i,x in enumerate(reversed(p)))
def jours(a):
    m=re.search(r'il y a (\d+) (\S+)',a or '')
    if not m: return None
    n,u=int(m[1]),m[2].rstrip('.')
    return n*(0.04 if u[0]=='h' or u.startswith('min') else 1 if u[0]=='j' else 7 if u.startswith('sem') else 30 if u[0]=='m' else 365 if u[0]=='a' else 1)
CH=json.load(open('releves/chaines.json')); F=collections.defaultdict(lambda:collections.Counter()); nom={}
L=set(json.load(open('releves/chaines_a_lire.json')))
for r in csv.DictReader(open('releves/recherches.csv'),delimiter='|'):
    if r['cid'] in L and sec(r['duree'])>=180: F[r['cid']][r['langue']+':'+r['formule']]+=1; nom[r['cid']]=r['chaine']
rows=[];per=[]
for c,d in CH.items():
    if d['abonnes'] is None or c not in F: continue
    f=F[c].most_common(1)[0][0]; v=[dict(x,j=jours(x['age']),s=sec(x['duree'])) for x in d['videos'] if x['vues'] is not None and sec(x['duree'])>=180]
    m=[x for x in v if x['j'] is not None and 7<=x['j']<=180]
    if len(m)<3: continue
    vv=[x['vues'] for x in m]; md=S.median(vv)
    for x in m: per.append([f,c,x['id'],x['vues'],x['j'],x['s'],d['abonnes'],x['titre'].replace('|','/')])
    rows.append(dict(formule=f,cid=c,chaine=nom[c],abonnes=d['abonnes'],nb_videos=d['nb_videos'],n=len(m),mediane=md,maxi=max(vv),meilleur=max(m,key=lambda x:x['vues'])['titre'].replace('|','/'),url='https://youtu.be/'+max(m,key=lambda x:x['vues'])['id'],duree_min=round(S.median(x['s'] for x in m)/60,1),part10k=round(sum(x>=10000 for x in vv)/len(vv),2)))
w=csv.DictWriter(open('releves/chaines_mesurees.csv','w',newline=''),rows[0].keys(),delimiter='|'); w.writeheader(); w.writerows(rows)
c=csv.writer(open('releves/videos_mesurees.csv','w',newline=''),delimiter='|'); c.writerow('formule cid id vues jours secondes abonnes titre'.split()); c.writerows(per)
O=[]
for f in sorted({r['formule'] for r in rows}):
    R=[r for r in rows if r['formule']==f]; P=[r for r in R if r['abonnes']<50000]; J=[r for r in P if (r['nb_videos'] or 999)<=100]
    if not P: continue
    pv=[x for x in per if x[0]==f and x[6]<50000]
    O.append([f,len(R),len(P),round(S.median(r['mediane'] for r in P)),round(100*sum(r['mediane']>=1000 for r in P)/len(P)),round(100*sum(r['maxi']>=10000 for r in P)/len(P)),round(100*sum(x[3]>=10000 for x in pv)/len(pv),1),len(pv),round(S.median(r['duree_min'] for r in P)),len(J),round(S.median([r['mediane'] for r in J] or [0])),round(100*sum(r['maxi']>=10000 for r in J)/max(1,len(J)))])
H='formule ch petites mediane_des_medianes %ch_mediane>=1000 %ch_avec_1_video>=10k %videos>=10k nvideos duree_med_min jeunes(<=100vid) mediane_jeunes %jeunes_1video>=10k'.split()
c=csv.writer(open('releves/formules_mesurees.csv','w',newline=''),delimiter='|'); c.writerow(H); O.sort(key=lambda o:-o[4]); c.writerows(O); print(' | '.join(H)); [print(' | '.join(map(str,o))) for o in O]
