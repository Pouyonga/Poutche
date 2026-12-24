# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'L’encre plus chère que la machine'),(15,'Votre ticket : 29 centimes la page'),(33,'Suspect n°1 : la fabrication'),(52,'Suspect n°2 : la recherche'),(64,'Suspect n°3 : le magasin'),(76,'L’imprimante qui surveille'),(91,'L’abonnement et le procès Epson'),(103,'La preuve'),(124,'Inès et Marc, même usage'),(139,'Trois gestes avant d’acheter')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Imprimante : pourquoi l'encre coûte plus cher que la machine"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Une imprimante Epson à 69,99 €. Son jeu de cartouches grand format : 101,99 €. Et la même marque vend de l'encre en bouteille, à moins d'un centime la page.
La fabrication ? La recherche ? Le magasin ? Trois suspects, et une réponse donnée par l'ancien patron de HP lui-même.

{C}

📚 Sources principales
• HP Inc., rapport annuel 2026 (10-K) : https://www.sec.gov/Archives/edgar/data/47217/000004721726000057/hpq-20261031.htm
• Prix relevés le 24 décembre 2026 : epson.fr (XP-2200, cartouches 604XL, bouteilles 104, EcoTank ET-2910) et ldlc.com (Canon)
• The Register, 19 mars 2025 (« We lose money on the hardware, we make money on the supplies ») : https://www.theregister.com/2025/03/19/hp_printer_lawsuit_settled/
• The Register, 19 janvier 2024 (« bad investment ») : https://www.theregister.com/2024/01/19/hps_ceo_spells_it_out/
• Que Choisir, 25 octobre 2021 (encre et parfum, étude Which?) : https://www.quechoisir.org/actualite-encre-d-imprimante-un-produit-de-luxe-n95760/
• Que Choisir, guide des cartouches : https://www.quechoisir.org/guide-d-achat-cartouches-d-encre-n4015/
• Autorité italienne de la concurrence, décembre 2020 (10 millions d'euros) : https://en.agcm.it/en/media/press-releases/2020/12/PS11144
• Conditions HP Instant Ink : https://instantink.hpconnected.com/fr/fr/terms
• Association HOP, procès contre Epson : https://www.halteobsolescence.org/suite-proces-epson-imprimante/

Coût par page : calcul avec les rendements maximaux annoncés par Epson (350 pages couleur par jeu 604XL, 7 500 par jeu de bouteilles 104). En usage réel, on imprime souvent moins. Vidéo préparée le 24 décembre 2026 : les prix et la procédure contre Epson, présumé innocent, ont pu évoluer depuis.

Images d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Imprimante #Encre #Budget""",
"tags":["imprimante","cartouche d'encre","encre imprimante","prix cartouche encre","imprimante pas chère","epson","hp","canon","ecotank","instant ink","cartouche compatible","économiser","pouvoir d'achat"],
"pinnedComment":"""Combien avez-vous payé votre dernière cartouche ? 👇

Nos calculs (une page couleur par jour pendant 4 ans, soit 1 460 pages ; prix epson.fr hors promotion, 24 décembre 2026) :
• Inès, Epson XP-2200 : 69,99 € + 4 jeux 604XL à 101,99 € = 477,95 €
• Marc, EcoTank ET-2910, encre comprise : 259,99 €
• Différence : 217,96 €
Hypothèse : 350 pages par jeu, plus les cartouches de départ de l'imprimante. Si vous imprimez trois pages par mois, la petite imprimante reste moins chère."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V26 · Imprimantes (vendredi 5 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
