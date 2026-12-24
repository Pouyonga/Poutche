# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'18,6 millions pour un nom'),(12,'Qui se cache derrière ?'),(19,'Les marques de vos parents'),(35,'Suspect n°1 : les usines'),(51,'Suspect n°2 : les stocks'),(65,'Suspect n°3 : les magasins'),(76,'Ce qu’on achète vraiment'),(98,'Sauter : une marque à louer'),(107,'La preuve : Thomson'),(126,'Est-ce de moins bonne qualité ?'),(132,'Julie et Marc : qui paie la panne ?'),(148,'Trois réflexes avant d’acheter')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Thomson, Brandt, Camaïeu : qui se cache vraiment derrière ?"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Brandt, Vedette, Sauter et De Dietrich ont été repris pour 18,6 millions d'euros. Dans le lot : aucune usine et aucun salarié. Camaïeu ? « On n'a racheté que le nom. » Et Thomson est une marque qu'on loue.
Pourquoi payer des millions pour le nom d'une entreprise qui a coulé ? Trois suspects, une réponse, et ce que ça change pour votre garantie.

{C}

📚 Sources principales
• Cafom, reprise de Brandt (16 mars 2026) : https://cafom.com/ashymuzu/2026/03/CP_CAFOM_Brandt_vDEF.pdf
• Cafom, résultats semestriels (30 juin 2026) : https://cafom.com/ashymuzu/2026/07/Communique-de-Presse-Resultats-semestriels-CAFOM-2025-2026.pdf
• Amica, rapport n° 12/2026 sur la marque Sauter (29 juin 2026, en polonais) : https://biznes.pap.pl/download/attachment/54550130/DOC.20260629.54550130.zal01_Raport_biezacy_12-2026.pdf
• Thomson, information sur la licence : https://www.mythomson.com/fr/information-sur-la-licence
• Que Choisir, les conséquences pour les clients de Brandt (16 décembre 2025) : https://www.quechoisir.org/actualite-liquidation-judiciaire-de-brandt-les-consequences-pour-les-clients-n173290/
Les autres sources et notre calcul sont dans le commentaire épinglé.

Vendre un produit sous licence est légal et courant : cela ne dit rien de sa qualité. Informations relevées en décembre 2026. Les marques et logos cités appartiennent à leurs propriétaires ; cette vidéo n'est liée à aucun d'eux. Les usines, magasins et appareils abîmés montrés sont des images d'illustration, sans lien avec ces marques.

Vidéos d'illustration : Mixkit et banques d'images libres. Voix et musique générées avec ElevenLabs.

#Brandt #Thomson #Camaïeu""",
"tags":["brandt","thomson","camaieu","vedette","sauter","de dietrich","marques disparues","cafom","habitat","naf naf","san marina","électroménager","licence de marque","faillite","garantie légale","économie expliquée"],
"pinnedComment":"""Quelle marque de vos parents avez-vous encore chez vous ? 👇 (allez voir l'étiquette : qui la fabrique aujourd'hui ?)

Autres sources :
• Ce que Cafom a racheté, et pas racheté : https://www.appareils-menagers.net/brandt-ce-que-cafom-a-rachete-pour-186-millions-deuros-et-ce-quil-na-pas-rachete
• Liquidation de Brandt : https://www.publicsenat.fr/actualites/economie/liquidation-de-brandt-un-gachis-insupportable-selon-le-senateur-du-loiret-christophe-chaillou
• Camaïeu, « on n'a racheté que le nom » : https://www.letemps.ch/economie/la-marque-camaieu-symbole-du-declin-du-pret-a-porter-renait-de-ses-cendres
• Camaïeu aux enchères : https://www.lejournaldesentreprises.com/breve/la-marque-camaieu-remportee-aux-encheres-par-celio-2050778
• San Marina : https://www.lejournaldesentreprises.com/breve/le-lorrain-chaussea-rachete-la-marque-san-marina-2061274
• Naf Naf : https://www.lejournaldesentreprises.com/article/le-groupe-beaumanoir-relance-naf-naf-dans-les-magasins-la-halle-2144946
• Télés Thomson : https://www.clubic.com/actualite-623296-faillite-de-streamview-thomson-repart-avec-le-meme-capitaine-sous-un-nouveau-pavillon.html
• Coordonnées sur les produits : règlement (UE) 2023/988, articles 9 et 11

Notre calcul (hypothèses) : un lave-linge à 500 €. Julie : panne à 14 mois, couverte par la garantie légale de 2 ans due par le vendeur, donc 0 €. Marc : panne à 3 ans, garantie du fabricant perdue avec la faillite, il rachète un appareil, donc 500 € (une réparation peut coûter moins cher)."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V15 · Marques disparues (mardi 26 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
