# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0, '1,54 € contre 0,79 € le litre'), (18, 'Deux étiquettes, même jour'), (30, 'Suspect n°1 : la taxe sur le sucre'), (49, 'Suspect n°2 : la recette'), (67, "Suspect n°3 : l'usine"), (84, 'Qui est le grand gagnant ?'), (103, 'La preuve'), (125, 'Deux familles, 97 € d’écart'), (139, 'Trois gestes au rayon')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE='Qui fabrique vraiment votre Coca-Cola ?'
Y={"title":TITRE,"titles":[TITRE],
"description":"""Même magasin, même jour : le Coca-Cola à 1,54 € le litre, le cola du magasin à 0,79 €. Et ce n'est sans doute pas Coca-Cola qui a rempli votre bouteille.
La taxe sur le sucre ? La recette ? L'usine ? On a ouvert les comptes de deux entreprises pour savoir qui gagne vraiment sur votre soda.

@C

📚 Sources principales
• The Coca-Cola Company, rapport annuel 2025 (10-K), sec.gov
• Coca-Cola Europacific Partners, rapport annuel 2025 (20-F), sec.gov
• Barème officiel des boissons sucrées 2026 : https://bofip.impots.gouv.fr/bofip/11575-PGP.html/identifiant=BOI-BAREME-000038-20251224
• Que Choisir, 2025 (taxe et mini-canettes) : https://www.quechoisir.org/actualite-inflation-alimentaire-coup-de-chaud-au-rayon-des-boissons-rafraichissantes-n167680/
• Consumer NZ, 16 janvier 2024 (dégustation à l'aveugle, 11 personnes) : https://www.consumer.org.nz/about-us/media-releases/pepsi-beats-coke-in-consumer-nz-s-blind-taste-test
• Coca-Cola, « Produit en France » : https://www.coca-cola.com/fr/fr/social/produit-en-france
• Prix, étiquettes et photos des produits : Open Food Facts et Open Prices, Carrefour, 29 mars 2026 (licence CC BY-SA)

Calculs de la chaîne : la part de la taxe (barème 2026), et les 20 centimes par litre (achats nets de l'embouteilleur, 4 543 M€, divisés par ses volumes, toutes boissons). Vidéo préparée le 24 décembre 2026 : les prix et le barème ont pu évoluer depuis.

Images d'illustration : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#CocaCola #Courses #Budget""".replace("@C",C),
"tags":['coca-cola', 'coca cola', 'cola', 'marque distributeur', 'carrefour', 'prix coca', 'taxe soda', 'taxe sucre', 'recette coca', 'pepsi', 'courses', "pouvoir d'achat", 'embouteilleur'],
"pinnedComment":"""Coca-Cola ou le cola du magasin ? 👇

Nos calculs (2,5 litres par semaine, soit 130 litres par an ; prix relevés dans un Carrefour le 29 mars 2026) :
• Les Martin, Coca-Cola à 1,54 € le litre : 200 €
• Les Bernard, cola du magasin à 0,79 € le litre : 103 €
• Différence : 97 €
Sur les 75 centimes d'écart par litre, la taxe sur le sucre en explique environ 15."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V23 · Coca-Cola (mardi 23 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
