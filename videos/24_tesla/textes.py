# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'8 500 € en une nuit'),(19,'Les prix baissent-ils vraiment ?'),(32,'Suspect n°1 : la batterie'),(45,'Suspect n°2 : Elon Musk'),(60,'Suspect n°3 : l’électrique'),(73,'Cette nuit de janvier'),(88,'La preuve'),(110,'Nadia et Thomas, même voiture'),(133,'Trois gestes avant de signer')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Tesla : ce que les propriétaires n'ont pas vu venir"
Y={"title":TITRE,"titles":[TITRE],
"description":"""8 500 € de moins, en une seule nuit : en janvier 2023, le prix de la Tesla Model 3 neuve s'effondre. Et la valeur de celles qui roulent déjà baisse avec lui.
La batterie ? Elon Musk ? L'électrique ? On a ouvert le rapport annuel de Tesla pour comprendre qui décide, vraiment, de ce que vaut votre voiture.

@C

📚 Sources principales
• Tesla, rapport annuel 2025 (10-K), déposé le 29 janvier 2026, sec.gov
• L'argus, 13 janvier 2023, mis à jour le 14 avril 2023 (prix de la Model 3) : https://www.largus.fr/actualite-automobile/tesla-model-3-2023-prix-et-equipements-de-la-berline-electrique-30024299.html
• Boursorama / Reuters, 13 janvier 2023 : https://www.boursorama.com/bourse/actualites/tesla-baisse-ses-tarifs-a-travers-le-monde-vers-une-guerre-des-prix-d0024a5ac924748b8f305fcbf70f4e90
• L'Automobiliste, 24 mars 2025 (étude AutoScout24, 8 pays) : https://lautomobiliste.fr/24/03/2025/tesla-occasion-baisse-des-prix/
• Tesla Mag, novembre et décembre 2026 (occasions et immatriculations, chiffres PFA) : https://www.tesla-mag.com/tesla-occasion-prix-baisse-novembre-2026/
• Geotab, 13 janvier 2026 (22 700 voitures électriques) : https://www.geotab.com/fr/espace-presse/etude-sante-batterie-ve-recharge-rapide/

À savoir : dans son rapport, Tesla parle du risque sur les voitures qu'elle loue ; le lien avec la vôtre est notre analyse. Nadia et Thomas sont des exemples : prix catalogue de la version de base, même revente à 30 000 € (médiane des Model 3 de 2023 vendues par Tesla en France, novembre 2026). D'autres facteurs jouent aussi : offre, demande, aides, état de la voiture. Ceci n'est pas un conseil d'achat. Vidéo préparée le 25 décembre 2026.

Images d'illustration : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Tesla #VoitureElectrique #Occasion""".replace("@C",C),
"tags":['tesla','model 3','tesla occasion','voiture électrique','décote tesla','prix tesla','model y','voiture électrique occasion','elon musk','batterie voiture électrique','leasing voiture',"pouvoir d'achat",'acheter une voiture'],
"pinnedComment":"""Votre voiture : achetée ou louée ? 👇

Nos calculs (deux Model 3 Propulsion identiques, revendues 30 000 €) :
• Nadia, décembre 2022 : payée 53 490 €, elle perd 23 490 €
• Thomas, avril 2023 : payée 36 990 € avec le bonus, il perd 6 990 €
• Différence : 16 500 €, pour quatre mois d'écart
Hypothèses : prix catalogue de la version de base, même état et même prix de revente."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V24 · Tesla (vendredi 26 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
