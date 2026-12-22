# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'Nike s’effondre : les chiffres'),(11,'2021 : Nike est au sommet'),(24,'Erreur n°1 : quitter les magasins'),(39,'Hoka et On prennent la place'),(53,'Erreur n°2 : toujours les mêmes chaussures'),(72,'Erreur n°3 : les promotions'),(91,'« Nous avons perdu notre obsession du sport »'),(102,'La preuve : la Chine et Converse'),(120,'Le nouveau patron a-t-il échoué ?'),(139,'Nike va-t-il disparaître ?'),(148,'Notre lecture')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
SEC='https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000320187&type=10-K'
RD='https://www.retaildive.com/news/'
Y={"title":"Pourquoi Nike s'effondre","titles":["Pourquoi Nike s'effondre"],
"description":f"""Le 17 décembre 2026, Nike annonce des ventes en baisse de 11 %, et de 29 % en Chine. En deux ans, son bénéfice annuel a fondu de 45 %. En Bourse, l'action a perdu plus de 80 % depuis son sommet de 2021.
On accuse Hoka, On ou la mode. Nous avons relu six ans de documents officiels : le coup le plus dur, c'est Nike qui se l'est donné.

{C}

📚 Sources principales
• Nike, résultats du 2e trimestre 2027 (17 décembre 2026) : https://about.nike.com/en/newsroom/releases/nike-inc-reports-fiscal-2027-second-quarter-results
• Nike, rapports annuels 2021 à 2026 (10-K) : {SEC}
• Reuters via Boursorama, 18 décembre 2026 : https://www.boursorama.com/bourse/actualites/nike-manque-les-estimations-de-chiffre-d-affaires-le-recul-record-en-chine-assombrissant-le-redressement-de-hill-764ae72f9a422574932c46e0fd3bf593
Les autres sources et nos calculs sont dans le commentaire épinglé.

L'exercice de Nike se termine fin mai : « 2026 » va de juin 2025 à mai 2026. Cours de l'action relevé le 21 décembre 2026. Cette vidéo n'est pas un conseil en investissement.
Vidéo indépendante, sans lien avec Nike. Photos et vidéos d'illustration. Voix et musique générées avec ElevenLabs.

#Nike #Sneakers #Business""",
"tags":["nike","nike s'effondre","nike crise","nike 2026","nike bourse","action nike","nike chine","hoka","on running","air force 1","jordan","dunk","converse","elliott hill","sneakers","business model","modèle économique","économie expliquée"],
"pinnedComment":f"""Votre dernière paire de baskets, c'était quelle marque ? 👟 👇

Autres sources :
• Nike lâche des enseignes (26 mars 2021) : {RD}report-nike-drops-dsw-urban-outfitters-macys-in-quest-for-more-dtc-sale/597415
• « Une erreur », et l'aveu de John Donahoe (22 mars 2024) : {RD}nike-pivots-dtc-wholesale-strategy-flat-sales-earnings/711102/
• Innover sur Zoom (12 avril 2024) : https://www.nbcnewyork.com/news/business/money-report/nike-ceo-blames-remote-work-for-innovation-slowdown-saying-its-hard-to-build-disruptive-products-on-zoom/5314938/
• La pire séance en Bourse (28 juin 2024) : https://www.aljazeera.com/economy/2024/6/28/nike-stock-plunges-on-surprise-forecast-of-drop-in-sales
• Les conférences d'Elliott Hill (transcriptions officielles) : https://investors.nike.com
• Le retour sur Amazon (22 mai 2025) : https://www.boursorama.com/bourse/actualites-amp/nike-s-apprete-a-augmenter-ses-prix-la-semaine-prochaine-et-envisage-de-vendre-a-nouveau-sur-amazon-32367984d0d09639059be111b42a6db3
• Hoka (Deckers) : https://ir.deckers.com/news-events/press-releases/detail/656/deckers-brands-reports-fourth-quarter-and-full-fiscal-year-2026-financial-results
• On : https://press.on-running.com/on-announces-fourth-quarter-and-full-year-results-and-the-filing-of-its-annual-report-on-form-20-f-for-2025

Nos calculs :
• Bénéfice : 5,70 → 3,11 Md$ entre les exercices 2024 et 2026 = −45 %
• Action : 177,51 $ (5 novembre 2021) → 32,39 $ (21 décembre 2026) = −82 %
• Chine, bénéfice d'exploitation : 3 243 → 1 278 M$ = −61 %
• Hoka + On ≈ 2,6 + 3,6 Md$ (3 014 M CHF à environ 1,2 $), contre 46,4 Md$ pour Nike"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V10 · Nike (vendredi 8 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
sc=json.load(open('script.json')); open('SCRIPT.md','w').write('# Pourquoi Nike s’effondre\n\n'+'\n\n'.join(re.sub(r'\[[^\]]+\]\s*','',p) for p in sc['paragraphs'])+'\n')
f=lambda t:f'{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}'
out=[]
for s in T:
    w=s['text'].split(); n=max(1,-(-len(s['text'])//84)); L=len(s['text']); parts=[]; cur=''
    for x in w:
        if cur and len(cur)+len(x)+1>max(L/n+8,30) and len(parts)<n-1: parts.append(cur); cur=x
        else: cur=(cur+' '+x).strip()
    parts.append(cur); a=s['start']; d=s['end']-a
    for p in parts: b=a+d*len(p)/sum(map(len,parts)); out.append((a,b,p)); a=b
def deux(p):
    if len(p)<=44: return p
    i=min((m.start() for m in re.finditer(' ',p)),key=lambda i:abs(i-len(p)/2)); return p[:i]+'\n'+p[i+1:]
open('sous_titres.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{deux(p)}\n' for i,(a,b,p) in enumerate(out)))
print(len(Y['description']),len(Y['pinnedComment']),sum(map(len,Y['tags'])),len(out)); print(C)
