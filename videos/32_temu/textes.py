# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
for k in T:
    if k['text'].count('«')>k['text'].count('»'): k['text']+=' »'
ch=[(0,'1 chargeur conforme sur 27'),(15,'Dans les colis : chargeurs et jouets'),(38,'Suspect n°1 : le vendeur'),(52,'Suspect n°2 : la douane'),(65,'Suspect n°3 : Temu'),(85,'La preuve : la phrase des conditions'),(103,'Ce que change la réforme'),(110,'Karim et Sophie : le calcul'),(124,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Temu : ce que l'Europe a trouvé dans vos colis"
Y={"title":TITRE,"titles":[TITRE],
"description":"""27 chargeurs achetés sur Temu, 27 passages au laboratoire : un seul respecte les normes européennes. C'est le résultat d'un test de Que Choisir. L'Europe a aussi fait commander sur Temu, puis a infligé une amende de 200 millions d'euros.
Le vendeur, la douane, Temu : qui laisse entrer ces produits, et qui est responsable ? On a lu les conditions d'utilisation de Temu, et une phrase vous concerne.

@C

📚 Sources principales
• Commission européenne, 28 mai 2026 (amende de 200 M€) : https://ec.europa.eu/commission/presscorner/detail/fr/ip_26_1178
• Commission européenne, 17 novembre 2026 (conclusions préliminaires) : https://ec.europa.eu/commission/presscorner/detail/fr/ip_26_2463
• Que Choisir, 30 octobre 2025 : https://www.quechoisir.org/enquete-temu-shein-petits-prix-maxi-risques-n172256/
• Temu France, conditions d'utilisation, version du 23 décembre 2026 (articles 13.2 et 13.6) : https://www.temu.com/fr/terms-of-use.html
• RappelConso, fiche du 9 décembre 2024 : https://rappel.conso.gouv.fr/fiche-rappel/16867/interne
• Douane française, petits colis : https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne
• Commission européenne, réforme des douanes : https://taxation-customs.ec.europa.eu/customs/eu-customs-reform_en
• PDD Holdings (maison mère de Temu), rapport annuel 2025, formulaire 20-F, sec.gov
• ici.fr (DGCCRF, 29 avril 2026) ; La Clé Publique, 1er novembre 2026

À savoir : l'amende sanctionne une mauvaise évaluation des risques par Temu, que l'entreprise conteste. Les conclusions de novembre 2026 sont provisoires. Les tests visent des catégories à risque, pas tout le catalogue ; les colliers Temu testés par Que Choisir étaient presque tous conformes. Les conditions de Temu disent « pour certains produits » : vous gardez la garantie légale et le droit de rétractation. Le calcul suppose que les frais sont entièrement répercutés sur le client.

Images : Pexels et Mixkit, images d'illustration ; photos des produits testés : Que Choisir. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Temu #Consommation #PouvoirDachat""".replace("@C",C),
"tags":['temu','temu avis','temu danger','temu amende','chargeur temu','colis temu','que choisir','jouets dangereux','commission européenne','rappel conso','douane','taxe petits colis','shein','achat en ligne',"pouvoir d'achat"],
"pinnedComment":"""Quelle est la pire chose que vous ayez reçue dans un colis ? 👇

Notre calcul, pour 20 € d'achats expédiés de Chine :
• Karim, 4 fois le même tee-shirt : 5 € de frais
• Sophie, 4 articles différents : 20 € de frais
Hypothèse : 3 € de douane + 2 € de traitement par catégorie d'article, entièrement répercutés sur le client.
Pour vérifier un produit : rappel.conso.gouv.fr"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V32 · Temu (vendredi 26 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
sc=json.load(open('script.json')); open('SCRIPT.md','w').write('# '+TITRE+'\n\n'+'\n\n'.join(re.sub(r'\[[^\]]+\]\s*','',p) for p in sc['paragraphs'])+'\n')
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
