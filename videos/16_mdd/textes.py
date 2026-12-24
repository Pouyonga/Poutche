# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'Six marques, un seul numéro d’usine'),(16,'Lire le petit ovale'),(29,'Yoplait, Entremont, Président : même histoire'),(48,'Ce que ça change en caisse'),(61,'Suspect n°1 : la recette'),(80,'Suspect n°2 : la petite usine inconnue'),(101,'Suspect n°3 : le magasin généreux'),(124,'Où part la différence'),(136,'La preuve'),(152,'Trois réflexes en rayon')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Marques distributeurs : qui fabrique vraiment ce que vous achetez ?"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Le 23 février 2023, Auchan, Casino, Super U, Intermarché et Monoprix rappellent leurs yaourts en pot de verre. Le même jour, La Laitière aussi. Sur les six fiches officielles, le même numéro d'usine.
Alors pourquoi la grande marque coûte-t-elle en moyenne plus cher ? Trois suspects, un rapport du Sénat, et trois réflexes pour votre prochain passage en rayon.

{C}

📚 Sources principales
• Rappel Conso, fiches officielles : https://rappel.conso.gouv.fr/fiche-rappel/9457/interne (La Laitière) et https://rappel.conso.gouv.fr/fiche-rappel/9439/interne (Auchan)
• Sénat, commission d'enquête sur les marges, rapport n° 632, tome I (19 mai 2026) : https://www.senat.fr/rap/r25-632-1/r25-632-11.pdf
• Sénat, tome II, auditions (La preuve : page 642) : https://www.senat.fr/rap/r25-632-2/r25-632-21.pdf
Les autres sources et nos calculs sont dans le commentaire épinglé.

À savoir : ces rappels sont terminés ou datés, et un magasin peut changer de fabricant. Même usine ne veut pas dire même recette. Informations relevées en décembre 2026.

Photos de produits : fiches Rappel Conso. Vidéos d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs.

#MarqueDistributeur #Supermarché #PouvoirDachat""",
"tags":["marque distributeur","marques distributeurs","mdd","qui fabrique","supermarché","la laitière","yoplait","auchan","carrefour","leclerc","intermarché","estampille sanitaire","rappel conso","pouvoir d'achat","économie expliquée"],
"pinnedComment":"""Ouvrez votre frigo et cherchez le petit ovale : quel numéro trouvez-vous ? 👇

Les autres fiches (https://rappel.conso.gouv.fr/fiche-rappel/NUMÉRO/interne) :
• Yaourts en verre, 23 février 2023 : Casino 9423, U 9434, Pâturages 9432, Monoprix 9463
• Yaourts aux fruits, novembre 2026 : Yoplait 24071, Auchan 24083, Milsani (Aldi) 24078
• Comté râpé : Entremont 14391, Carrefour 14395
• Crème fleurette : Yoplait 3727, Pâturages 12025
• Bûche de chèvre : Président 8105, Carrefour 8111, U 8094

Autres sources :
• Ingrédients relevés sur auchan.fr le 22 décembre 2026
• Panier à 10,29 € contre 7,09 € : https://mcetv.ouest-france.fr/2026/marques-de-distributeur-votre-panier-coute-30-moins-cher-quavec-les-grandes-marques/

Notre calcul :
• Sonia et Marc : 60 € de produits emballés par semaine, écart de 25 à 35 % (rapport du Sénat, p. 209) = 15 à 21 € par semaine, soit 780 à 1 092 € par an"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V16 · Marques distributeurs (vendredi 29 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
