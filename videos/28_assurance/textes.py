# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'« Totalement anormal »'),(12,'15 € par mois, 360 € en deux ans'),(27,'Suspect n°1 : les écrans cassés'),(35,'Suspect n°2 : les petites lignes'),(48,'Le téléphone du métro et le colis vide'),(58,'Suspect n°3 : le courtier voyou'),(72,'La preuve'),(88,'Pourquoi on insiste autant'),(94,'Julie et Karim : le calcul'),(112,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Assurance téléphone : ce que le vendeur ne vous dit pas"
Y={"title":TITRE,"titles":[TITRE],
"description":"""Sur 10 € de cotisations, 2 € seulement servent à couvrir les sinistres des clients, « voire moins ». C'est le gendarme des assurances qui le dit, à propos des contrats vendus avec un téléphone ou un voyage. Alors, où passent les 8 autres euros ?
Les écrans cassés, les petites lignes, un courtier voyou ? On a trois suspects, et une phrase dans un rapport officiel qui donne la réponse.

@C

📚 Sources principales
• ACPR, conférence du 6 mars 2024, citée par MoneyVox et l'AFP : https://www.moneyvox.fr/assurance/actualites/96771/assurances-voyage-et-telephonie-on-ne-voit-pas-du-tout-interet-du-client
• Médiation de l'assurance, rapport 2024, pages 15, 16 et 98 : https://www.mediation-assurance.org/wp-content/uploads/2025/08/Rapport_annuel_2024_LMA_page-simple.pdf
• SFR et Chubb, assurance mobile, tarifs et notice d'octobre 2025 : https://www.sfr.fr/offre-mobile/assurance-mobile
• EIOPA, rapport de 2015 sur l'assurance mobile, citée par Actuarial Post
• Boursorama avec l'AFP, 7 mars 2024
• Que Choisir, 21 septembre 2017, et enquête sur la Sfam
• KultureGeek, 14 juin 2019 ; France 3 Auvergne-Rhône-Alpes (appel d'Indexia)
• Apple, prix de réparation d'un écran d'iPhone 17
• Crédit Agricole, notice Visa Premier 2027, page 29

À savoir : les « 2 € sur 10 » concernent l'ensemble des assurances vendues avec un produit (téléphone, voyage), pas un opérateur en particulier. Les 40 % de commission sont une moyenne européenne de 2015 ; le seuil de 75 % vise les pires contrats. La répartition 4 € / 2 € / 4 € est donc un ordre de grandeur, calculé par nous. Les conditions de résiliation montrées sont celles du contrat SFR : relisez toujours le vôtre. Le dirigeant de la Sfam a fait appel de sa condamnation et reste présumé innocent. Vidéo préparée le 25 décembre 2026.

Images : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Assurance #Téléphone #PouvoirDachat""".replace("@C",C),
"tags":['assurance téléphone','assurance mobile','assurance smartphone','écran cassé','sfam','indexia','sfr','iphone','résilier assurance','assurance affinitaire','acpr','que choisir','arnaque assurance',"pouvoir d'achat"],
"pinnedComment":"""Votre téléphone est-il assuré ? Combien payez-vous par mois ? 👇

Notre calcul, sur deux ans :
• Julie, assurée à 14,99 € par mois : 360 €
• Karim, sans assurance : 0 € s'il ne casse rien, 405 € s'il casse son écran une fois
Hypothèses : formule SFR à 14,99 €, écran d'iPhone 17 réparé chez Apple."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V28 · Assurance téléphone (vendredi 12 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
