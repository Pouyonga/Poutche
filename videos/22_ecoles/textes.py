# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0, '25 % contre 80 %'), (13, 'De quelles écoles parle-t-on ?'), (25, 'Suspect n°1 : les professeurs'), (41, 'Suspect n°2 : les murs'), (49, 'Suspect n°3 : la publicité'), (63, 'Il manque près de 20 %'), (71, 'Vous payez aussi'), (83, 'La preuve'), (104, 'Lina et Hugo, bac + 3'), (119, 'Trois questions avant de signer')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE='Écoles de commerce privées : où part vraiment votre argent ?'
Y={"title":TITRE,"titles":[TITRE],
"description":"""Jusqu'à 10 000 € par an. Et pourtant, dans les groupes privés contrôlés par l'État, les salaires ne pèsent qu'environ 25 % des dépenses, contre 80 % à l'université.
Les professeurs ? Les bâtiments ? La publicité ? On a lu le rapport des inspecteurs, et la réponse y est écrite.

@C

📚 Sources principales
• Rapport IGAS-IGÉSR n° 2025-044R7, « Enseignement supérieur privé lucratif : 32 propositions pour réguler le secteur », juin 2026 : https://www.igas.gouv.fr/sites/igas/files/2026-06/Rapport%20IGAS-IGESR_Contr%C3%B4le%20ES%20priv%C3%A9s%20lucratifs%20%282026%29.pdf
• Sénat, rapport n° 350 (contrôles de la DGCCRF 2020-2022) : https://www.senat.fr/rap/l25-350/l25-3501.pdf
• L'Essentiel de l'Éco, 15 juillet 2026 (réponse de Galileo) : https://lessentieldeleco.fr/7829-enseignement-prive-lucratif-la-rentabilite-passe-avant-les-cours/
• 75 secondes, 14 juillet 2026 (Digital College) : https://www.75secondes.fr/etudes/galileo-40-du-chiffre-daffaires-depend-du-public-un-rapport-pointe-des-risques-structurels
• Droits d'inscription 2026-2027 : https://www.service-public.gouv.fr/particuliers/actualites/A18927

À savoir : le contrôle porte sur deux groupes privés à but lucratif (Galileo et Collège de Paris), pas sur toutes les écoles de commerce. Les 25 % ne comptent pas les intervenants payés à la facture. La marge de 21 % est celle d'un des groupes, avant investissements, impôts et dette. Vidéo préparée le 24 décembre 2026.

Images d'illustration : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#ÉcoleDeCommerce #Études #Budget""".replace("@C",C),
"tags":['école de commerce', 'école privée', 'études supérieures', 'parcoursup', 'frais de scolarité', 'galileo', 'collège de paris', 'alternance', 'apprentissage', 'mastère ou master', 'étudiant', 'prix école de commerce', 'argent'],
"pinnedComment":"""Combien ont coûté vos études ? 👇

Nos calculs, pour trois ans après le bac :
• Lina, université : 3 × (178 € d'inscription + 105 € de CVEC) = 849 €
• Hugo, école privée à 10 000 € par an (le maximum relevé par les inspecteurs) : 30 000 €
• Sur ces 30 000 €, environ 7 500 € de salaires, hors intervenants payés à la facture
En apprentissage, Hugo ne paierait rien : c'est le contrat qui finance l'école."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V22 · Écoles de commerce (vendredi 19 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
