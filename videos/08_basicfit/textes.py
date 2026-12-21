# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'La résolution que presque tout le monde lâche'),(16,'Un tennisman et 28 clubs'),(27,'Secret n°1 : la salle qui ne se remplit jamais'),(46,'Secret n°2 : l’abonné qui ne coûte rien'),(65,'Secret n°3 : les dormants'),(87,'Pourquoi on paie quand même'),(100,'Là où ça se complique'),(120,'Résilier, et le 13e paiement'),(141,'Basic-Fit se gave ?'),(154,'Avant de signer : 3 choses à savoir'),(164,'Ce que Basic-Fit vend vraiment')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
IP='https://corporate.basic-fit.com/docs/Basic-Fit%20Investor%20Presentation%20BFIT%20October%202026.pdf?a=696LP6FeBvsgFlbfQGSlfe'
AR='https://corporate.basic-fit.com/docs/Annual%20Report%202025%20Basic-Fit%20N.V..pdf?a=6s8OLgbFvb17FZcYXu2K4c'
Y={"title":"Basic-Fit : le business des abonnés qui ne viennent pas",
"titles":["Basic-Fit : le business des abonnés qui ne viennent pas","1 abonné Basic-Fit sur 9 ne vient plus… et il paie toujours","Pourquoi Basic-Fit gagne de l'argent quand tu restes sur ton canapé"],
"description":f"""Chez Basic-Fit, un abonné sur neuf n'a pas mis un pied dans une salle depuis plus de 6 mois. Et il paie toujours. Ce chiffre n'est pas une rumeur : il est dans un document officiel de l'entreprise.
On a ouvert les comptes de Basic-Fit : la salle qui ne doit jamais être pleine, l'abonné qui ne coûte rien, le 13e paiement… et pourquoi l'entreprise veut quand même réveiller ses dormants.

{C}

📚 Sources
• Basic-Fit, présentation aux investisseurs, octobre 2026 (dormants p. 8, « zero incremental cost » p. 31) : {IP}
• Basic-Fit, rapport annuel 2025 : {AR}
• DellaVigna et Malmendier, « Paying Not to Go to the Gym » (American Economic Review, 2006) : https://eml.berkeley.edu/%7Eulrike/Papers/gym.pdf
Les autres sources et les calculs sont dans le commentaire épinglé.

Les montants « dormants » sont une estimation de la chaîne, pas un chiffre publié par Basic-Fit. Tarifs relevés le 21 décembre 2026 sur basic-fit.com, hors promotion.
Vidéo indépendante, sans lien avec Basic-Fit. Photos des clubs : Basic-Fit. Voix et musique générées avec ElevenLabs.

#BasicFit #Musculation #Business""",
"tags":["basic fit","basic-fit","abonnement basic fit","résilier basic fit","basic fit prix","basic fit avis","salle de sport","bonnes résolutions","bonnes résolutions 2027","comment basic fit gagne de l'argent","business model","modèle économique","économie expliquée"],
"pinnedComment":f"""Sois honnête : ta dernière séance, elle remonte à quand ? 😅 👇

Autres sources :
• René Moos sur la résiliation, conférence du 21 octobre 2026 : https://stockanalysis.com/quote/ams/BFIT/transcripts/654782-q3-2026-tu/
• Résiliation en ligne obligatoire (Institut national de la consommation) : https://www.inc-conso.fr/content/vous-pouvez-resilier-votre-contrat-dabonnement-en-quelques-clics
• Amende de 68 500 €, Nord, juillet 2023 : https://www.economiematin.fr/basic-fit-dgccrf-sanction-manquements-droits-consommateurs-contrats · https://www.gouache.fr/ressources/articles-avocats-les-pratiques-commerciales-de-basic-fit-epinglees-par-la-dgccrf/
• Tarifs et conditions : https://www.basic-fit.com/fr-fr/home

Nos calculs :
• Dormants : 11,1 % × 5,19 M d'abonnés ≈ 575 000 ; × 300 € par an ≈ 170 M€
• Passages : 3 035 × 1,2 ÷ 7 ≈ 520 par jour
• Première année Comfort : 13 × 24,99 € + 19,99 € = 344,86 €
• Flex : 34,98 € toutes les 4 semaines, moins cher que l'annuel jusqu'à 9 paiements (≈ 8 mois)"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V08 · Basic-Fit (vendredi 1er janvier 2027, 18 h)\n\n## Titres\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
sc=json.load(open('script.json')); open('SCRIPT.md','w').write('# Basic-Fit : le business des abonnés qui ne viennent pas\n\n'+'\n\n'.join(re.sub(r'\[[^\]]+\]\s*','',p) for p in sc['paragraphs'])+'\n')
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
