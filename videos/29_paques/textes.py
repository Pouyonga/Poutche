# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'Cacao −50 %, chocolat +16 %'),(14,'L’addition de Pâques'),(28,'Suspect n°1 : le cacao'),(42,'Ce que valent les fèves d’un lapin'),(53,'Suspect n°2 : les taxes'),(67,'Suspect n°3 : votre supermarché'),(79,'La preuve'),(94,'Le lapin reposé en rayon'),(110,'Sophie et Marc : 24 € de chocolat'),(123,'Trois gestes avant la chasse')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Le cacao a chuté. Pourquoi vos œufs de Pâques restent chers ?"
Y={"title":TITRE,"titles":[TITRE],
"description":"""Le cacao a perdu la moitié de sa valeur depuis janvier 2025. Le chocolat, lui, a augmenté de 16 % en France. Alors, qui garde la différence ?
Le prix du cacao, les taxes, votre supermarché ? On a suivi l'argent, documents à l'appui. La réponse tient dans une phrase, prononcée par Lindt devant ses investisseurs.

@C

📚 Sources principales
• Banque mondiale, prix des matières premières, 2 décembre 2026 : https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Pink-Sheet-December-2026.pdf
• Insee, indice des prix du chocolat : https://www.insee.fr/fr/statistiques/serie/011815140
• Lindt & Sprüngli, présentation du 21 juillet 2026, partie 17 : https://www.lindt-spruengli.com/media/1qzbfo1p/half-year-results-2026-transcript.pdf
• Lindt & Sprüngli, communiqué du 21 juillet 2026 : https://www.lindt-spruengli.com/media/l5nhjcnj/media-release-half-year-results-2026.pdf
• Que Choisir, relevés de prix du 1er avril 2026 et du 31 mars 2025
• Public Sénat, 17 février 2026, auditions de Carrefour et d'Aura Retail
• impots.gouv.fr, TVA sur le chocolat, BOI-TVA-LIQ-30-10-10
• 24 heures, Blick, Just Food et Le Tribunal du Net, 2026

À savoir : le coût des fèves (environ 20 centimes) est notre calcul, pour un lapin au lait de 100 g à 30 % de cacao, au cours de novembre 2026 (5,34 $ le kilo), sans la transformation. Le prix de 4,38 € est un relevé moyen de Que Choisir de mars 2025. Lindt explique avoir payé son cacao plus cher et attend l'effet de la baisse en 2027. Vidéo préparée le 25 décembre 2026.

Images : Pexels, Mixkit et photos libres. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Pâques #Chocolat #PouvoirDachat""".replace("@C",C),
"tags":['chocolat de pâques','oeufs de pâques','prix du chocolat','cacao','prix du cacao','lindt','kinder','ferrero','milka','lapin en chocolat','inflation','supermarché',"pouvoir d'achat",'que choisir'],
"pinnedComment":"""Pour vos œufs de Pâques : grande marque, ou marque du supermarché ? 👇

Nos calculs :
• Un lapin au lait de 100 g : environ 20 centimes de fèves de cacao, 73 centimes de TVA
• Avec 24 € : 400 g de Kinder Surprise à 60 € le kilo, ou 1,2 kg de canard Lidl à 19,90 € le kilo
Hypothèses : 30 % de cacao, cours de novembre 2026, prix relevés par Que Choisir."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V29 · Œufs de Pâques (mardi 16 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
