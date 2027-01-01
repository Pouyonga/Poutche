# chaînes à lire : toutes les chaînes vues (vidéos >=3 min), priorité équilibrée entre formules ; tirage fixe
import csv,json,random,collections
def s(d):
    p=[int(x) for x in d.split(':')] if d and all(x.isdigit() for x in d.split(':')) else [0]
    return sum(x*60**i for i,x in enumerate(reversed(p)))
by=collections.defaultdict(dict)
for r in csv.DictReader(open('releves/recherches.csv'),delimiter='|'):
    if s(r['duree'])>=180 and r['cid'].startswith('UC'): by[r['langue'],r['formule']].setdefault(r['cid'],[]).append(r)
random.seed(1); G=[]
for k,c in sorted(by.items()):
    ids=sorted(c); random.shuffle(ids); n=26 if k[0]=='fr' else 12; G.append(ids[:n])
L=list(dict.fromkeys(g[i] for i in range(45) for g in G if i<len(g))); print(len(L))  # tour à tour entre formules; json.dump(L,open('releves/chaines_a_lire.json','w'))
