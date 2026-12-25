# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'13 € en magasin, 6,41 € à l’usine'),(17,'Le géant du sport'),(28,'Suspect n°1 : ses propres usines'),(41,'Suspect n°2 : la France'),(57,'Suspect n°3 : la Chine'),(76,'La preuve'),(91,'Ce que l’étiquette peut taire'),(102,'Où vont vos 13 €'),(124,'Julie et Karim, deux tickets'),(138,'Trois gestes utiles')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Qui fabrique vraiment vos affaires Decathlon ?"
Y={"title":TITRE,"titles":[TITRE],
"description":"""Une chaussure Decathlon à 13 € en magasin. À la sortie de l'usine, elle a été payée 6,41 €. Alors, qui l'a fabriquée ?
Les usines de Decathlon ? Des ateliers en France ? La Chine ? On a ouvert les rapports officiels de l'entreprise. La réponse tient dans un seul tableau, page 35, et l'étiquette n'est pas obligée de vous la donner.

@C

📚 Sources principales
• Decathlon, rapport ESG 2025, pages 27, 34, 35 et 135 : https://contents.mediadecathlon.com/s1519963/k$df96d3e8172937a91e3aed7ed6e35d64/defaut.pdf
• Decathlon, plan de vigilance 2025, page 24 : https://contents.mediadecathlon.com/s1519949/k$628aa397837ffced8dbe01c4ec1195f1/defaut.pdf
• Decathlon, résultats annuels 2025, communiqué du 2 avril 2026
• Disclose, 4 février 2025, avec les réponses de Decathlon : https://disclose.ngo/fr/article/decathlon-la-fabrique-des-forcats-du-textile-au-bangladesh
• Douane française, le marquage de l'origine : https://www.douane.gouv.fr/fiche/le-marquage-de-lorigine-france

À savoir : le prix d'achat de la chaussure (6,41 €, modèle homme, 2021) et le salaire moyen (87 € par mois, 2020) viennent de documents internes obtenus par Disclose. Decathlon reconnaît des écarts avec ses règles chez ce fournisseur et dit qu'ils ont été corrigés. Le bénéfice par ticket est notre calcul : bénéfice moyen mondial de 2025 (910 M€ pour 16 869 M€ de ventes hors taxes) appliqué à un ticket français. Vidéo préparée le 25 décembre 2026.

Les usines filmées sont des images d'illustration : ce ne sont pas des usines identifiées de Decathlon. Images : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Decathlon #MadeIn #Consommation""".replace("@C",C),
"tags":['decathlon','quechua','kalenji','made in france','made in china','qui fabrique','usine decathlon','bangladesh','étiquette vêtement','origine des produits','sport pas cher',"pouvoir d'achat",'mulliez'],
"pinnedComment":"""Quel pays est écrit sur l'étiquette de votre dernier achat Decathlon ? 👇

Nos calculs :
• Une paire à 13 € : 2,17 € de TVA, 6,41 € pour l'usine, 4,42 € pour tout le reste
• Un ticket de 240 € : 40 € de TVA, environ 10,80 € de bénéfice pour Decathlon
Hypothèses : bénéfice moyen mondial de 2025, TVA à 20 %, prix d'usine de 2021 (Disclose)."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V27 · Decathlon (mardi 9 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
