# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'Le rayon « Ouvrez le portefeuille »'),(14,'56 millions de visites'),(23,'Suspect n°1 : les petits prix'),(43,'Suspect n°2 : le restaurant'),(55,'Suspect n°3 : vous'),(73,'La preuve'),(83,'Le chemin, réglé dans les détails'),(104,'Et en France ? Le plan de Caen'),(117,'Ce que répond Ikea'),(128,'Marc et Nadia, même bibliothèque'),(145,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="IKEA : pourquoi vous repartez avec plus que prévu"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Chez Ikea, un rayon porte un surnom : « Ouvrez le portefeuille ». C'est un directeur de magasin Ikea qui le dit.
Vous veniez pour une bibliothèque, vous repartez avec des bougies et une plante en plastique. À cause des petits prix ? Du restaurant ? De votre manque de volonté ? Trois suspects, une réponse écrite par Ikea, et une solution imprimée sur le plan du magasin.

{C}

📚 Sources principales
• The New Yorker, « House Perfect », 3 octobre 2011 : https://www.newyorker.com/magazine/2011/10/03/house-perfect
• Ikea Australie, « What is the layout of an IKEA store? » : https://www.ikea.com/au/en/customer-service/knowledge/articles/873gg66g-gcec-4bc0-b07c-6e34d29d6111.html
• Musée Ikea, l'histoire du hot-dog : https://ikeamuseum.com/en/explore/the-story-of-ikea/do-you-speak-hot-dog/
• NYU Stern, étude sur les achats non prévus (supermarché américain) : https://www.stern.nyu.edu/experience-stern/faculty-research/hui-mobilead-increase-spending
• Points de Vente, 24 novembre 2026 : chiffres d'Ikea France
• Republik Retail / Joko, panier et fréquence d'achat 2024 : https://www.republik-retail.fr/strategie-retail/enseignes/ameublement-dans-un-marche-sous-tension-quels-acteurs-tirent-vraiment-leur-epingle-du-jeu.html
• Plans des magasins de Caen, Vitrolles, Toulon, Clermont-Ferrand et Paris Nord : ikea.com/fr
• The Local, réponse d'Ikea, 23 janvier 2011 : https://www.thelocal.se/20110123/31590
• Ingka, poisson d'avril, 1er avril 2025 : https://www.ingka.com/newsroom/ikea-to-build-two-kilometre-long-store-that-is-impossible-to-get-lost-in/
• Conditions de retour (365 jours) : https://www.ikea.com/fr/fr/customer-service/returns-claims/return-policy/
La visite du magasin de Malmö date de 2011 ; les plans des magasins français sont ceux en ligne en décembre 2026. Prix relevés sur ikea.com/fr le 23 décembre 2026.

Photo de la miniature et photos des produits : ikea.com. Vidéos d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par Ikea.

#Ikea #Consommation #Budget""",
"tags":["ikea","ikea france","magasin ikea","plan ikea","raccourci ikea","ikea billy","achat impulsif","courses ikea","astuces ikea","ikea restaurant","marketing magasin","économiser","business ikea","économie expliquée"],
"pinnedComment":"""Quel est l'objet le plus inutile que vous ayez rapporté de chez Ikea ? 👇

Nos calculs (prix ikea.com/fr, 23 décembre 2026) :
• Les deux : bibliothèque Billy blanche, 59,99 €
• Marc ajoute : sac 1 € + bougies 3,99 € + serviettes, housse de coussin, boîte et plante à 2,99 € chacune = 16,95 €
• 16,95 € × 3,5 = 59,33 € par an
Hypothèse : Marc craque de la même façon à chaque visite. 3,5 est le nombre moyen d'achats par client Ikea en 2024 (Joko, transactions bancaires).

Le raccourci : cherchez les pointillés « Passage court » sur le plan de votre magasin, sur ikea.com/fr."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V20 · IKEA (vendredi 12 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
