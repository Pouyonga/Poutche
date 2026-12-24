# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0, '30 % que vous ne voyez pas'), (15, 'Est-ce vraiment plus cher ?'), (29, 'Suspect n°1 : le livreur'), (41, 'Suspect n°2 : les frais affichés'), (50, 'Suspect n°3 : le restaurant'), (64, "Alors, où est l'argent ?"), (80, 'La preuve'), (98, 'Emma et Karim, même burger'), (113, 'Trois gestes avant de commander')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Uber Eats : pourquoi votre burger coûte plus cher qu'au comptoir"
Y={"title":TITRE,"titles":[TITRE],
"description":"""30 % : c'est la part qu'Uber Eats affiche aux restaurants pour une commande livrée. Un chiffre que vous ne verrez jamais sur votre ticket.
Le livreur ? Les frais ? Le restaurant ? On a ouvert les comptes d'Uber pour comprendre pourquoi le même burger coûte plus cher sur l'application.

@C

📚 Sources principales
• Uber, rapport annuel 2025 (10-K), sec.gov
• Uber Eats, page tarifs pour les restaurants, relevée le 24 décembre 2026 : https://merchants.ubereats.com/fr/fr/pricing/
• CLCV, 10 mars 2020 (menus comparés) : https://www.clcv.org/articles/plateformes-numeriques-de-livraison-de-repas-cest-le-consommateur-qui-paye
• ARPE, analyse 2026 de l'activité des livreurs : https://www.arpe.gouv.fr/wp-content/uploads/2026/04/Rapport-ARPE-2026-_-indicateurs-dactivite-_-secteur-Livraison-_-vdef-1.pdf
• Startup Daily, 18 décembre 2026 (étude de l'ACCC, Australie) : https://www.startupdaily.net/topic/global-tech/the-competition-watchdog-chowed-down-on-uber-eats-and-doordash-their-takeaway-is-you-pay-more-and-restaurants-get-less/

À savoir : chaque restaurant fixe ses prix, et tous ne les augmentent pas sur l'application. Les contrats négociés par les grandes chaînes peuvent être différents. Le burger à 15 € est un exemple, avec une hausse de 20 % (moyenne proche de celle relevée en Australie). Vidéo préparée le 24 décembre 2026.

Images d'illustration : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#UberEats #Livraison #Budget""".replace("@C",C),
"tags":['uber eats', 'livraison repas', 'commission uber eats', 'deliveroo', 'livreur', 'burger', 'restaurant', 'uber one', 'frais de livraison', 'prix uber eats', "pouvoir d'achat", 'économiser', 'fast food'],
"pinnedComment":"""Quel est l'écart le plus fou que vous ayez vu entre l'application et le comptoir ? 👇

Nos calculs (un burger à 15 € au comptoir, une fois par semaine) :
• Emma, sur l'application : 18 € le burger + 4 € de frais = 22 €
• Karim, qui passe le chercher : 15 €
• Différence : 7 € par semaine, soit 364 € par an
Hypothèses : prix augmenté de 20 % sur l'application, 4 € de livraison et de service. Et le restaurant, lui, ne garde que 12,60 € sur les 18 €."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V25 · Uber Eats (mardi 2 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
