# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'La phrase écrite par BNP Paribas'),(9,'Alors, qui paie ?'),(14,'Machine n°1 : l’argent qui attend'),(26,'Le calcul sur 1 500 €'),(40,'La preuve'),(49,'Machine n°2 : le crédit'),(63,'Machine n°3 : les frais'),(86,'Les frais que vous ne voyez jamais'),(92,'BoursoBank : gratuite et rentable'),(111,'Où partent 100 € de revenus'),(123,'Trois réflexes'),(137,'Ce que vous payez vraiment')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Ce que votre banque gagne avec votre compte gratuit"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Les Français laissent 553 milliards d'euros sur leurs comptes courants. Ils rapportent en moyenne 0,05 % par an à leurs propriétaires. Et à la banque ?
Nous avons ouvert les documents officiels de BNP Paribas, Société Générale et BoursoBank : trois machines à argent, et trois réflexes pour payer moins.

{C}

📚 Sources principales
• BNP Paribas, résultats du 4e trimestre 2025 (5 février 2026) : https://invest.bnpparibas/document/4t25-cp
• BNP Paribas, résultats du 3e trimestre 2026 (28 octobre 2026) : https://invest.bnpparibas/document/3t26-cp
• Société Générale, résultats 2025 (6 février 2026) : https://www.francetransactions.com/IMG/pdf/t4-2025-communique-presse-fr.pdf
• Observatoire des tarifs bancaires, rapport 2026 : https://www.vie-publique.fr/files/rapport/pdf/303892.pdf
• Banque centrale européenne, 17 décembre 2026 : https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.fr.html
Les autres sources et nos calculs sont dans le commentaire épinglé.

Chiffres relevés en décembre 2026. Cette vidéo n'est pas un conseil financier.
Vidéo indépendante, sans lien avec les banques citées. Photos : Banque centrale européenne. Vidéos d'illustration : Mixkit. Voix et musique générées avec ElevenLabs.

#Banque #Argent #Business""",
"tags":["banque","compte courant","compte gratuit","frais bancaires","boursobank","bnp paribas","société générale","banque en ligne","dépôts à vue","livret a","taux bce","crédit immobilier","commission d'intervention","relevé annuel de frais","comment les banques gagnent de l'argent","économie expliquée"],
"pinnedComment":"""Combien votre banque vous a-t-elle prélevé l'an dernier ? 👇 (c'est écrit sur le relevé annuel de frais, envoyé en janvier)

Autres sources :
• 553 milliards d'euros à 0,05 % (Banque de France, octobre 2026) : https://www.francetransactions.com/idees-recues/milliards-euros-dormants-compte-courant.html
• Taux immobilier à 3,66 % : https://www.mysweetimmo.com/2026/12/05/taux-de-credit-immobilier-le-taux-moyen-grimpe-a-366-en-novembre-selon-credit-logement/
• Frais d'incidents, UFC-Que Choisir (2018) : https://www.quechoisir.org/action-ufc-que-choisir-plafonnement-des-frais-d-incidents-bancaires-l-arbre-qui-cache-la-foret-n58313/
• Clients fragiles (Observatoire de l'inclusion bancaire) : https://www.lafinancepourtous.com/2026/07/06/inclusion-bancaire-48-millions-de-personnes-identifiees-en-situation-de-fragilite-financiere-fin-2025/
• Commission sur les paiements par carte : https://eur-lex.europa.eu/FR/legal-content/summary/fees-for-card-based-payments.html
• BoursoBank, 3e trimestre 2026 : https://www.boursobank-group.com/fr/espace-presse/communiques-de-presse/forte-croissance-et-rentabilite-record-pour-boursobank-au-troisieme-trimestre-2026
• Livret A : https://cercledelepargne.com/taux-de-remuneration-des-depots-bancaires

Nos calculs :
• 1 500 € × 0,05 % = 0,75 € ; 1 500 € × 2,75 % = 41,25 € (si tout était placé à la BCE)
• 553 Md€ × (2,75 % − 0,05 %) = 14,9 Md€ : un ordre de grandeur, avant tous les coûts, pas un bénéfice
• Société Générale en France, 2025 : 4 319 M€ d'intérêts et 4 077 M€ de commissions sur 9 227 M€ de revenus ; bénéfice 1 815 M€
• BoursoBank : 277 M€ ÷ 9,4 millions de clients ≈ 29 €"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V11 · Banques (mardi 12 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
