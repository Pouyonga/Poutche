"""Scores /100 et simulations, à partir de releves/echecs_videos.csv (base nettoyée).
Groupes faits sur les TITRES, jamais sur les vues. Tirage : une chaîne au hasard, puis 15 de ses vidéos."""
import csv,re,math,random,statistics as S,collections as C
L=lambda f:list(csv.DictReader(open('releves/'+f),delimiter='|'))
t={r['id']:r['titre'] for r in L('videos_mesurees.csv')}; nom={r['cid']:r['chaine'] for r in L('echecs_chaines.csv')}
V=[(r['formule'],r['cid'],int(r['vues']),int(float(r['jours'])),int(float(r['secondes'])),t[r['id']].lower()) for r in L('echecs_videos.csv')]
lieu=r"fran[cç](e|ais)|paris|marseille|lyon|toulouse|nice\b|nantes|montpellier|strasbourg|bordeaux|lille|rennes|reims|toulon|grenoble|dijon|angers|n[iî]mes|clermont|le havre|saint-[eé]tienne|brest|tours\b|limoges|amiens|metz|perpignan|besan[cç]on|orl[eé]ans|rouen|mulhouse|caen|nancy|bretagne|breton|normand|corse|alsace|lorraine|auvergne|provence|occitanie|picardie|creuse|cantal|loz[eè]re|ard[eè]nn?|camargue|landes|jura|vosges|alpes|pyr[eé]n[eé]es|loire|gironde|savoie|ventoux|millau|calais|dunkerque|roubaix|m[eé]tro|tgv|rer\b|p[eé]riph|la d[eé]fense|versailles|cannes|avignon|biarritz|pau\b|guyane|r[eé]union|martinique|guadeloupe|mayotte|polyn[eé]sie|nouvelle-cal[eé]donie|hexagone|monaco|outre-mer"
enq=r"coupable|menteur|\b(ment|mentent)\b|qui (a|l'a|est)|assassin|meurtr|suspect|d[eé]tective|enqu[eê]te|[eé]nigme"
HORS={'Top Projets','Secret Africain Moderne'}           # Algérie, Côte d'Ivoire
def g(cond,mini=3):
  d=C.defaultdict(list)
  for v in V:
    if cond(v): d[v[1]].append(v)
  return {c:l for c,l in d.items() if len(l)>=mini and nom[c].strip() not in HORS}
f=lambda *k:(lambda v:v[0] in k)
GEO=('villes_villages','geo_cartes','ingenierie_catastrophes')
# nom : (groupe, minutes par vidéo prévues, faisabilité /15 [production.md], concurrence /10 [jugement, demande.md], risque /5 [regles.md], refus)
F={
'La France vue sur la carte':(g(lambda v:v[0] in GEO and re.search(lieu,v[5])),10,14,6,5,''),
'Documentaire raconté, 30 min':(g(lambda v:v[0] in('histoire',)+GEO and 1200<=v[4]<=3600),30,10,5,5,''),
'Mots et langue':(g(f('mots_langue')),10,14,7,5,''),
'Tous les types de…':(g(f('types_expliques')),10,13,6,3,''),
'Enquête, qui est le coupable ?':(g(lambda v:v[0]=='quiz' and re.search(enq,v[5])),10,11,5,3,''),
'« Et si », ta vie si':(g(f('et_si_ta_vie')),10,11,2,3,''),
'Peur et mystère':(g(f('horreur_mystere')),22,10,4,3,''),
'Animaux':(g(f('animaux')),10,7,5,5,''),
'Géopolitique, armée':(g(f('geopolitique_armee')),15,10,4,3,''),
'Sport raconté':(g(f('sport')),12,9,5,3,''),
'France d’autrefois':(g(f('france_avant')),20,9,3,5,''),
'Cartes du monde':(g(lambda v:v[0]=='geo_cartes' and not re.search(lieu,v[5])),10,14,2,5,''),
'Quiz ordinaire':(g(lambda v:v[0]=='quiz' and not re.search(enq,v[5])),10,13,3,3,''),
'Histoire pour dormir':(g(f('dormir')),75,9,2,3,''),
'Espace':(g(f('espace')),12,12,4,5,''),
'Pourquoi, culture générale':(g(f('culture_g_pourquoi')),8,14,2,5,''),
'Marques et faillites':(g(f('marques_faillites')),12,12,3,3,''),
'Contes africains animés':(g(f('contes_africains')),25,4,5,1,'hors de portée'),
'Crime':(g(f('crime')),25,8,4,1,'risque'),
'Récits de famille':(g(f('recits_famille')),30,10,3,1,'risque'),
'Reddit lu':(g(f('reddit')),40,10,2,0,'interdit'),
'Santé des seniors':(g(f('sante_senior')),15,10,3,0,'interdit'),
'Célébrités':(g(f('celebrites_royaute')),25,6,4,0,'interdit')}
P=[(4.6,1.67),(8,2.9),(35,5.95),(75,7.5)]                # minutes vues par vue engagée : 1er point mesuré chez nous, les autres sont des hypothèses (longs.md)
def minu(d):
  for (a,x),(b,y) in zip(P,P[1:]):
    if d<=b: return x+(y-x)*(math.log(d/a)/math.log(b/a))
  return P[-1][1]
def score(k):
  G,d,fa,co,ri,_=F[k]; n=len(G); ok=sum(S.median(v[2] for v in l)>1000 for l in G.values())
  r=[sum(v[2]>=10000 for v in l if 7<=v[3]<=45)/max(1,sum(7<=v[3]<=45 for v in l)) for l in G.values() if any(7<=v[3]<=45 for v in l)]
  s=30*min(1,(ok+.36*8)/(n+8)/.6); de=20*min(1,(sum(r)+.15*8)/(len(r)+8)/.4); h=20*minu(d)/7.5
  return n,ok,len([1 for l in G.values() for _ in l]),S.median(v[2] for l in G.values() for v in l),sum(1 for l in G.values() for v in l if v[2]>=10000)/sum(map(len,G.values())),s,de,h,fa,co,ri,s+de+h+fa+co+ri
if __name__=='__main__':
  R=sorted(((score(k),k) for k in F),key=lambda x:-x[0][-1])
  w=csv.writer(open('releves/scores.csv','w'),delimiter='|'); w.writerow('formule|chaines|chaines_mediane_sup_1000|videos|mediane|part_10k|reussite30|demande20|heures20|faisabilite15|concurrence10|risque5|total|refus'.split('|'))
  for s,k in R:
    w.writerow([k,*[round(x,2) for x in s],F[k][5]]); print(f"{k:32}",*[round(x,2) if x<1 else round(x) for x in s],F[k][5])
  random.seed(1); w=csv.writer(open('releves/simulations.csv','w'),delimiter='|'); w.writerow('formule|cas|vues_15|heures_15|part_engagee'.split('|'))
  print()
  for k in [k for s,k in R if not F[k][5]][:9]:
    G=[F[k][0][c] for c in sorted(F[k][0])]; T=[]
    for _ in range(20000):
      l=random.choice(G); T.append([random.choice(l)[2] for _ in range(15)])
    tot=sorted(map(sum,T)); z=[tot[int(len(tot)*p)] for p in(.1,.5,.9)]; m=minu(F[k][1])
    for c,x,e in zip(('mauvais','moyen','bon'),z,(.24,)*3): w.writerow([k,c,x,round(x*e*m/60),e])
    print(k,[(x,round(x*e*m/60)) for x,e in zip(z,(.24,)*3)],'≥1 à 10k:',round(sum(max(a)>=10000 for a in T)/200),'% ; 3000h moyen:',round(sum(sum(a)*.24*m/60>=3000 for a in T)/200),'%','min/vue',round(m,1))
