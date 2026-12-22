# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'Une gagnante qui ne fait pas de soldes'),(12,'Secret n°1 : une opération de sauvetage'),(30,'Secret n°2 : à −50 %, il ne reste presque rien'),(53,'Les commerçants s’y retrouvent-ils ?'),(62,'Secret n°3 : ils ont commencé sans vous'),(68,'La fausse réduction'),(87,'Le vrai gagnant'),(116,'La personne qui a cousu le vêtement'),(123,'Qui gagne vraiment ?'),(129,'3 conditions pour gagner, vous aussi')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Soldes : qui gagne VRAIMENT de l'argent ?"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Un manteau à 100 € soldé à −50 % : une fois la TVA et le manteau payés, il reste moins de 3 € au magasin. Alors, qui gagne vraiment de l'argent pendant les soldes ?
On a ouvert les rapports annuels, les enquêtes et les sanctions officielles. Et le grand gagnant est une entreprise qui écrit noir sur blanc qu'elle ne fait pas de soldes.

{C}

📚 Sources
• The TJX Companies, rapport annuel (10-K), exercice clos le 31 janvier 2026 : https://www.sec.gov/Archives/edgar/data/109198/000010919826000008/tjx-20260131.htm
• H&M Group, rapport annuel 2025 : https://hmgroup.com/wp-content/uploads/2026/01/H-M-Hennes-Mauritz-AB-Full-year-report-2025.pdf
• CCI Paris Île-de-France, soldes d'hiver 2026 : https://www.cci-paris-idf.fr/sites/default/files/2026-01/soldes_hiver_2026.pdf
• Les règles des soldes (Que Choisir) : https://www.quechoisir.org/commerce/marketing-fidelisation/actualite-soldes-des-regles-specifiques
Les autres sources et les calculs sont dans le commentaire épinglé.

Le calcul du manteau est un ordre de grandeur de la chaîne, fait avec la marge brute moyenne de H&M. Chaque enseigne a ses propres marges.
Vidéo indépendante, sans lien avec les marques citées. Certaines images sont des illustrations. Articles cités : captures des sites d'origine, phrases surlignées par nos soins. Voix et musique générées avec ElevenLabs.

#Soldes #Mode #Business""",
"tags":["soldes","soldes hiver 2027","soldes 2027","qui gagne pendant les soldes","fausses promotions","shein amende","tk maxx","tjx","marge vêtements","vente à perte","prix barré","business model","modèle économique","économie expliquée"],
"pinnedComment":"""Quel est votre pire achat en soldes ? 😅 (le nôtre porte encore son étiquette) 👇

Autres sources :
• « Une pure folie », Alliance du commerce (FashionUnited, 3 février 2026) : https://fashionunited.fr/actualite/retail/soldes-dhiver-encore-un-mauvais-cru-pour-les-grandes-enseignes-de-mode/2026020340620
• 80 % de promotions avant les soldes, IFM (FashionUnited, 6 février 2026) : https://fashionunited.fr/actualite/retail/le-bilan-des-soldes-dhiver-2026-confirme-la-fin-dun-modele-commercial-obsolete/2026020640674
• 34 % des achats de mode en promotion, IFM : https://www.ecommerce-nation.fr/mode-premier-semestre-2025-etude-ifm/
• Shein, fausses promotions : https://www.quechoisir.org/actualite-fast-fashion-shein-champion-des-pratiques-commerciales-trompeuses-n168352/
• Shein, enquête et amende de 40 M€ : https://www.linfodurable.fr/entreprises/shein-ecope-dune-amende-record-pour-pratiques-commerciales-trompeuses-51939
• Boohoo, amende de 2,33 M€ : https://bourseinside.fr/economie/amende-de-233-me-pour-boohoo-comment-pres-de-la-moitie-de-ses-promotions-augmentaient-en-realite-les-prix/
• Coût d'un tee-shirt, Clean Clothes Campaign : https://www.echodumardi.com/actualite/la-repartition-du-cout-dun-t-shirt-fabrique-dans-les-pays-emergents/

Nos calculs :
• 100 € TTC ÷ 1,20 = 83,33 € hors taxes ; coût du manteau : 83,33 × (1 − 53,4 %) = 38,83 € ; reste 44,50 €
• À −50 % : 41,67 − 38,83 = 2,84 €
• À −70 % : 25 − 38,83 = −13,83 €
• Bénéfice net pour 100 € vendus : H&M 12 085 ÷ 228 285 ≈ 5,3 € ; TJX 5 494 ÷ 60 372 ≈ 9,1 €"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V09 · Soldes (mardi 5 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
