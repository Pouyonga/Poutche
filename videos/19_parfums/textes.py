# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'100 € le flacon, environ 1 € de parfum'),(18,'Qui fabrique votre parfum'),(52,'Suspect n°1 : la marque'),(65,'Suspect n°2 : ceux qui font le parfum'),(89,'Suspect n°3 : la publicité'),(101,'La preuve'),(118,'Le plus gros morceau'),(130,'Où vont vos 100 €'),(142,'Marc et Nadia, même parfum'),(157,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Votre parfum de marque n'est pas fait par la marque"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Sur un flacon à 100 €, il y a environ 1 € de parfum. Et les parfums Montblanc, Lacoste, Coach ou Jimmy Choo ne sont pas fabriqués par ces marques : une même entreprise s'en charge, et elle ne possède pas d'usine.
Où passent les 99 autres euros ? La marque ? Ceux qui composent le parfum ? La publicité ? Nous avons ouvert un rapport annuel, une présentation aux investisseurs et une décision de 133 pages : trois suspects, une réponse, et trois réflexes avant votre prochain flacon.

{C}

📚 Sources principales
• Interparfums, rapport annuel 2025 (p. 11, 44, 64, 69, 97, 104 et 168) : https://media.interparfums-finance.fr/pdf/rapports-annuels/Interparfums-RA2025.pdf
• Givaudan, présentation aux investisseurs, juillet-octobre 2018 (p. 3) : https://www.givaudan.com/files/giv-2018-investor-presentation-jul-oct.pdf
• Conseil de la concurrence, décision n° 06-D-04 du 13 mars 2006 : https://www.autoritedelaconcurrence.fr/sites/default/files/commitments//06d04.pdf
• Commission européenne, communiqué IP/26/2574, 25 novembre 2026
• L'Oréal, communiqué du 7 juillet 2026 (licence Gucci)
• LVMH, document d'enregistrement universel 2023 (p. 25)
• Que Choisir, « Parfums, les prix s'envolent », 14 mai 2025, et article du 31 janvier 2012
• Règlement (CE) n° 1223/2009, article 19
Le détail des calculs est dans le commentaire épinglé.

La répartition des 100 € est un ordre de grandeur, calculé à partir de documents de 2006, 2018 et 2025. Prix Montblanc relevés le 23 décembre 2026.

Visuels des marques : rapport annuel Interparfums 2025. Vidéos d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs.

#Parfum #Interparfums #Consommation""",
"tags":["parfum","prix du parfum","parfum de marque","interparfums","montblanc parfum","lacoste parfum","jimmy choo parfum","coach parfum","givaudan","sephora","nocibé","marionnaud","que choisir","licence parfum","économie expliquée"],
"pinnedComment":"""Quel parfum portez-vous, et quel nom est écrit derrière la boîte ? 👇

Nos calculs, pour un flacon à 100 € en magasin :
• TVA 20 % : 100 € ÷ 1,20 = 83,30 € hors taxe, soit 16,70 € de taxe
• Prix de gros × 2 = prix en magasin (décision de 2006) : 50 € pour l'entreprise, 33,30 € pour le magasin
• Ces 50 €, partagés comme les comptes 2025 d'Interparfums : fabrication 35,3 % = 17,60 € ; publicité 21,3 % = 10,70 € ; redevance à la marque 8,4 % = 4,20 € ; autres frais et bénéfice = 17,50 €
• Le parfum : 4 à 6 % du coût de fabrication (Givaudan, 2018) = 0,70 à 1,06 €
Hypothèses : moyenne de toutes les marques d'Interparfums dans le monde, multiplicateur de 2006. Chaque flacon a ses propres chiffres.

• Marc : 3 × 66 € = 198 € pour 90 ml, soit 220 € les 100 ml
• Nadia : 115 € les 100 ml (Montblanc Legend Elixir, montblanc.com, 23 décembre 2026)"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V19 · Parfums (mardi 9 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
