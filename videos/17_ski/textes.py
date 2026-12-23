# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'+ 40 %, inflation déduite'),(17,'Les prix de cet hiver'),(35,'Suspect n°1 : l’électricité'),(46,'Suspect n°2 : les actionnaires'),(68,'Suspect n°3 : les taxes'),(81,'Qui décide du prix ?'),(97,'Le vrai responsable'),(105,'La preuve'),(124,'Les skieurs sont revenus'),(138,'Deux couples, deux additions'),(149,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Forfait de ski : pourquoi vous payez si cher"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""En dix-sept ans, la journée de ski a pris 40 % en France, inflation déjà retirée. L'électricité ? Les actionnaires ? Les taxes ?
Nous avons ouvert le rapport de la Cour des comptes, les chiffres des exploitants et les comptes de la Compagnie des Alpes : trois suspects, une réponse, et trois réflexes pour payer moins.

{C}

📚 Sources principales
• Domaines skiables de France, Indicateurs et analyses 2026 : https://www.domaines-skiables.fr/news/indicateurs-et-analyses-2026/
• Cour des comptes, Les stations de montagne face au changement climatique (février 2024) : https://www.ccomptes.fr/fr/publications/les-stations-de-montagne-face-au-changement-climatique
• Interview de Laurent Reynaud, délégué général de Domaines skiables de France (7 février 2026) : https://www.mon-sejour-en-montagne.com/tutos/salaire-taxes-remontees-mecaniques-comment-sont-fixes-les-prix-des-forfaits-de-ski/
• Compagnie des Alpes, résultats 2025-2026 : https://news.compagniedesalpes.com/resultats-annuels-2025-2026/?lang=fr
• Alti-Mag, tarifs 2026-2027 : https://www.alti-mag.com/tarifs-forfaits-de-ski
Les autres sources et nos calculs sont dans le commentaire épinglé.

Prix relevés en décembre 2026, pour des adultes, au tarif public. Vérifiez-les sur le site de la station avant d'acheter.

Vidéos d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs.

#Ski #Forfait #Montagne""",
"tags":["ski","forfait de ski","prix forfait ski","station de ski","3 vallées","chamonix","tignes","val d'isère","compagnie des alpes","remontées mécaniques","vacances au ski","ski pas cher","cour des comptes","vacances de février","économie expliquée"],
"pinnedComment":"""Combien avez-vous payé votre dernière journée de ski, et dans quelle station ? 👇

Autres sources :
• Chamonix, de 83 à 104 € (11 mai 2026) : https://www.mon-sejour-en-montagne.com/actualites/les-prix-des-forfaits-de-ski-en-hausse-pour-l-hiver-2026-2027-dans-une-grande-station-des-alpes/
• 56,1 millions de journées de ski (23 septembre 2026) : https://www.domaines-skiables.fr/news/bilan-de-la-saison-dhiver-202526-la-france-redevient-premieres-destination-mondia/
• Tignes et la taxe de la montagne (8 décembre 2026) : https://www.domaines-skiables.fr/news/stations-de-ski-rentables/
• Skier moins cher le samedi : https://www.alti-mag.com/alti-guide/forfaits-de-ski-qui-baissent-le-samedi
• Les 3 Vallées, Family Flex : https://www.les3vallees.com/fr/guide/tous-les-forfaits-de-ski/forfaits-journees

Nos calculs :
• De 26,40 € (2009, en euros constants) à 37 € (2026) = + 40 %, soit 10,60 € par jour ; × 4 personnes × 6 jours = 254 €
• Recettes : 58,6 millions × 26,40 € ≈ 1,55 milliard ; 56,1 millions × 37 € ≈ 2,08 milliards = + 34 %
• Sophie et Marc : 421 € × 2 = 842 €. Nadia et Karim : 191 € × 2 = 382 €
• Family Flex : (421 − 345) × 2 = 152 €, à partir de 3 personnes dont un enfant"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V17 · Forfait de ski (mardi 2 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
