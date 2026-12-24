# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'90 millions à payer, 4 en caisse'),(12,'Trois suspects'),(16,'Quand GiFi était devant Action'),(27,'Suspect n°1 : le logiciel'),(50,'Ce que disent 12 000 Français'),(63,'Suspect n°2 : Temu'),(78,'Suspect n°3 : les prix'),(85,'Deux paniers, deux résultats'),(111,'La preuve'),(124,'Ce qu’Action a compris'),(146,'Le cercle'),(160,'Et maintenant ?'),(169,'Carte cadeau, avoir : que faire'),(183,'La vraie raison')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="GiFi : pourquoi les clients sont partis"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""En 2022, GiFi gagnait encore de l'argent. En octobre 2026, l'enseigne ne pouvait plus payer ses dettes. On accuse souvent un logiciel. Mais une étude officielle montre que ses clients les plus fidèles partaient déjà avant la panne.
Nous avons vérifié trois suspects, documents à l'appui : le logiciel, Temu et les prix. Et nous avons comparé deux paniers chez GiFi et chez Action.

{C}

📚 Sources principales
• BODACC, annonce n° 1429 du 19 novembre 2026 : https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202602221429
• EY-Parthenon, enseignes préférées des Français 2026 : https://www.ey.com/fr_fr/insights/strategy/classement-des-enseignes-preferees-des-francais
• Action, communiqué du 29 janvier 2026 : https://company.action.com/pressreleases/la-croissance-du-nombre-de-clients-porte-les-ventes-nettes-daction-a-16-milliards-deuros-en-2025-161/
• Comptes de GIFI MAG : https://www.societe.com/societe/gifi-mag-478725625.html
Les autres sources et nos calculs sont dans le commentaire épinglé.

Informations arrêtées en décembre 2026 ; la procédure est en cours. Vidéo indépendante, sans lien avec les enseignes citées. Photos (Wikimedia Commons) : GiFi, Lionel Allorge ; Action, Fiver der Hellseher, Marianne Casamance et DimiTalen (CC BY-SA 4.0, recadrées et retouchées). Miniature : effet de nuit ajouté, ce magasin GiFi n'est pas présenté comme fermé. Vidéos d'illustration : Pexels. Voix et musique générées avec ElevenLabs.

#GiFi #Action #Business""",
"tags":["gifi","action","gifi redressement judiciaire","gifi fermeture","gifi magasin","philippe ginestet","temu","discount","magasin pas cher","action magasin","centrakor","carte cadeau gifi","pourquoi gifi","économie expliquée","business"],
"pinnedComment":"""Votre dernier achat chez GiFi, c'était quoi ? 👇

Avoir refusé ou commande jamais livrée (payée avant le 3 novembre 2026) : la déclaration au mandataire judiciaire se fait en principe jusqu'au 19 janvier 2027.

Autres sources :
• GIFI MAG, 90,8 M€ à payer et 3,7 M€ disponibles (France 3) : https://france3-regions.franceinfo.fr/occitanie/haute-garonne/toulouse/gifi-en-redressement-judiciaire-67-magasin-fermes-90-millions-d-euros-de-passif-et-pres-de-2-000-emplois-menaces-3444141.html
• Le changement de logiciel (Le Monde Informatique, 13 mars 2024)
• Magasins et dettes effacées (Yahoo Actualités, 4 février 2025)
• Arrivée de Temu : https://siecledigital.fr/2023/04/25/temu-lancement-france/
• Offres de reprise : https://lexpress-franchise.com/actualites/gifi-fondateur-ginestet-rachat-magasins/

Nos calculs (prix en ligne du 22 décembre 2026, modèles proches mais pas identiques) :
• Julie : 2 boîtes de 80 L + 2 bacs de 20 L environ. GiFi 2 × 9,95 + 2 × 3,99 = 27,88 € ; Action 2 × 9,98 + 2 × 3,99 = 27,94 €
• Karim : 4 boîtes de 13 L environ + 4 boîtes d'1 L. GiFi 4 × 7,99 + 4 × 1,99 = 39,92 € ; Action 4 × 3,62 + 4 × 0,79 = 17,64 €
• Fans de GiFi en 2020 : 7,2 % + 10,3 points = 17,5 %, soit −59 % en six ans"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V12 · GiFi (vendredi 15 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
