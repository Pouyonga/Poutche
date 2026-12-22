# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'Quatre boîtes sur dix'),(9,'Pourquoi paie-t-on ?'),(16,'Où finissent vos médicaments'),(38,'Ce que ça vous coûte'),(42,'Suspect n°1 : vous'),(65,'Suspect n°2 : les traitements hors de prix'),(77,'Suspect n°3 : l’automédication'),(90,'Et la vente à l’unité ?'),(107,'Le vrai responsable'),(124,'La preuve'),(140,'Hugo et Monique : ce qu’ils paient'),(152,'Ce qui peut changer'),(158,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Médicaments : 517 millions d'euros remboursés pour rien"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Chaque année, l'Assurance maladie rembourse environ 517 millions d'euros de médicaments que personne ne prend. Plus de la moitié de cette somme concerne des médicaments encore dans les dates.
Nous avons ouvert l'étude de l'Agence du médicament et le rapport de la Cour des comptes : trois suspects, un vrai responsable, et trois réflexes pour moins gâcher.

{C}

📚 Sources principales
• ANSM, Assurance maladie, Cyclamed, étude PERIMED (24 juin 2026) : https://ansm.sante.fr/uploads/2026/06/24/20260624-perimed-etude-2025.pdf
• Cour des comptes, La délivrance à l'unité des médicaments (novembre 2025) : https://www.vie-publique.fr/files/rapport/pdf/300841.pdf
• Service-Public, franchises médicales (16 septembre 2026) : https://www.service-public.gouv.fr/particuliers/actualites/A17166
• Assemblée nationale, adoption du budget de la Sécu 2027 (18 décembre 2026) : https://www.assemblee-nationale.fr/
Les autres sources et nos calculs sont dans le commentaire épinglé.

Les 517 millions sont une estimation officielle, calculée à partir de 85 kg de médicaments triés en 2025. Chiffres relevés en décembre 2026.
Cette vidéo n'est pas un avis médical : n'arrêtez aucun traitement et ne prenez aucun médicament périmé sans demander à votre médecin ou à votre pharmacien.

Photos : étude PERIMED ; Wikimedia Commons : flightlog, besopha, Jack Lawrence, NIAID, The Drug Users Bible (CC BY 2.0, https://creativecommons.org/licenses/by/2.0/, recadrées et retouchées), Tangopaso, Syd Storm, Retired electrician, U.S. Air Force (domaine public). Vidéos d'illustration : Mixkit. Voix et musique générées avec ElevenLabs.

#Médicaments #Pharmacie #Argent""",
"tags":["médicaments","pharmacie","gaspillage médicaments","médicaments périmés","médicaments à l'unité","sécurité sociale","assurance maladie","franchise médicale","cour des comptes","cyclamed","ansm","antibiotiques","remboursement médicaments","armoire à pharmacie","économie expliquée"],
"pinnedComment":"""Combien de boîtes entamées dans votre armoire à pharmacie ? 👇 (comptez, c'est souvent une surprise)

Autres sources :
• 42 boîtes vendues par habitant, 2 rapportées (Cyclamed, 26 juin 2026) : https://www.linfodurable.fr/medicaments-non-utilises-un-francais-sur-dix-les-jette-encore-la-poubelle-57554
• De 561 millions à 1,735 milliard d'euros (Cour des comptes, « Le bon usage des produits de santé », septembre 2025, p. 53)
• Des dates de péremption plus longues : https://www.vidal.fr/actualites/38368-medicaments-vers-des-dates-de-peremption-plus-longues.html
• La vente à l'unité aujourd'hui : https://www.vie-publique.fr/en-bref/300864-medicaments-lunite-une-pratique-developper
• Antibiotiques à l'unité dans le budget 2027 : https://pharmactu.fr/articles/plfss-2027-antibiotiques-delivrance-unite-statut-juridique

Nos calculs :
• 517 millions € ÷ 69 millions d'habitants ≈ 7,50 € ; × 4 = 30 €
• Prednisolone : boîte de 20, moins 8, 11 ou 13 comprimés prescrits en moyenne = 12, 9 ou 7 en trop
• Hugo : 2 ordonnances × 3 boîtes = 6 €. Monique : 5 boîtes × 12 mois = 60 € (franchise de 1 € par boîte, plafond de 70 € par an depuis le 1er octobre 2026 ; certaines personnes en sont exonérées)"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V14 · Médicaments (vendredi 22 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
