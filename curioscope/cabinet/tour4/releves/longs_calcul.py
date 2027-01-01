# longs : groupes relus a la main (petites chaines, titres francais), vues et heures potentielles. usage : python3 longs_calcul.py (depuis n'importe ou)
import csv,statistics as S,collections,os
R=os.path.dirname(os.path.abspath(__file__))+'/'
G={
'dormir, fiction':'UC0fms UCXr9 UC1p3 UCBCS UCvUs UCDDW UCt3x',
'dormir, histoire et science':'UC6KO UClP6 UCPwR UC1ay UCiwh UCUDN UCAdR UCxUj UCDq6 UC6Pm UCb8M UC6iG UCe_fx UCY4X UCtG_ UCo4N UC7JG',
'documentaire histoire/nature 20-60':'UCO_L UCgrX UCM1z UCEtJ UCDoz UCZVV UCWM4 UC82F UCtcm UCnYM UChe45 UC0GN UCMKz UCZ4H UCY2Y',
'recits de vie racontes':'UCdW6 UCMBd UC022 UCziE UCKKV UCVV_ UCq-c UCsj-a UCODQ UCCNS UCckoh UCr1em UCNUP UC-6tY UCFh7 UCHOj UCgUtW UC-YOV UCR91 UChmD',
'reddit en francais':'UC0Mty UCBN8 UCbwWB UC0CeR UChImv UCXwiB UC06i UCuUd UC-AOQ UC_-8i UCT3i UCB3_',
'horreur racontee':'UCOh5 UCZVp UCpja UC3PL UCuBI UC0Mty UCBN8 UCXwiB UC06i UCuUd',
'affaires criminelles':'UCfgX UCRgP UCn4_ UCGRC UCbE7 UC2p3 UC3pog UC5IF UCrytq UC_C7 UCIxp UC5iY UCBc3',
'films et contes africains':'UCzmU UCo-J UCUn5 UCJFZ UCnxr UCLtC UCOgL UCzeW UC2Ro UCC-L',
}
def ret(m): # part regardee : basse, centrale, haute
    return (.28,.36,.44) if m<12 else (.22,.28,.39) if m<25 else (.13,.17,.25) if m<45 else (.05,.10,.15)
T=[r for r in csv.DictReader(open(R+'videos_mesurees.csv'),delimiter='|') if int(r['abonnes'])<50000]
A=[r for r in csv.DictReader(open(R+'chaines_mesurees.csv'),delimiter='|')]
def ligne(nom,cids,lo=0,hi=999):
    V=collections.defaultdict(list)
    for r in T:
        m=int(r['secondes'])/60
        if r['cid'] in cids and lo<=m<hi: V[r['cid']].append((int(r['vues']),m))
    V={c:v for c,v in V.items() if len(v)>=3}
    md={c:S.median(x[0] for x in v) for c,v in V.items()}; al=[x for v in V.values() for x in v]
    h=[sorted(S.median(x[0]*x[1]*ret(x[1])[k]/60 for x in v) for v in V.values()) for k in (0,1,2)]
    q=sorted(md.values()); vu=S.median(q)
    print(f"{nom:36} ch {len(V)} vid {len(al)} duree {S.median(x[1] for x in al):.0f} | mediane {vu:.0f} (quartiles {q[len(q)//4]:.0f}-{q[3*len(q)//4]:.0f}) | ch<300 {100*sum(x<300 for x in q)/len(q):.0f}% | vid<300 {100*sum(x[0]<300 for x in al)/len(al):.0f}% vid>=10k {100*sum(x[0]>=10000 for x in al)/len(al):.0f}% | heures/video basse-centrale-haute {S.median(h[0]):.0f}-{S.median(h[1]):.0f}-{S.median(h[2]):.0f} ; 1er quart. {h[1][len(q)//4]:.1f}")
for n,p in G.items():
    c={a['cid'] for a in A if any(a['cid'].startswith(x) for x in p.split()) and int(a['abonnes'])<50000}
    ligne(n,c); 
ligne('ambiances',{a['cid'] for a in A if a['formule']=='fr:ambiance' and float(a['duree_min'])>=60 and int(a['abonnes'])<50000})
temoin={a['cid'] for a in A if a['formule'] in ('fr:pourquoi_cartes','fr:mots','fr:histoire','fr:villes','fr:ingenierie','fr:animaux') and int(a['abonnes'])<50000}
ligne('temoin savoir 6-12 min',temoin,6,12); ligne('meme savoir 20-60 min',temoin,20,60)
print('--- meme comparaison, chaines de moins de 5 000 abonnes et 100 videos au plus')
pt={a['cid'] for a in A if a['cid'] in temoin and int(a['abonnes'])<5000 and a['nb_videos'] and int(a['nb_videos'])<=100}
ligne('savoir 6-12 min',pt,6,12); ligne('savoir 20-60 min',pt,20,60)
print('--- dans une meme chaine : 20 min et plus contre 4-15 min (3 videos de chaque au moins)')
for filt,nom in ((None,'toutes formules fr'),(temoin,'savoir seul')):
    V=collections.defaultdict(list)
    for r in T:
        if r['formule'].startswith('fr:') and (filt is None or r['cid'] in filt): V[r['cid']].append((int(r['secondes'])/60,int(r['vues'])))
    q=[]
    for v in V.values():
        s=[b for a,b in v if 4<=a<15]; l=[b for a,b in v if a>=20]
        if len(s)>2 and len(l)>2: q.append((S.median(l)+1)/(S.median(s)+1))
    q.sort(); print(nom,'chaines',len(q),'rapport median',round(S.median(q),2),'long gagne',sum(x>1 for x in q),'quartiles',round(q[len(q)//4],2),round(q[3*len(q)//4],2))
