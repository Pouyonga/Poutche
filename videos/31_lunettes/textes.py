# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
for k in T:
    if k['text'].count('«')>k['text'].count('»'): k['text']+=' »'
ch=[(0,'« Tous les fabricants m’en empêchent »'),(11,'340 € la paire, ou zéro'),(21,'Suspect n°1 : l’opticien'),(35,'Suspect n°2 : la marque de luxe'),(49,'Suspect n°3 : la fabrication'),(60,'La preuve : un seul groupe'),(71,'L’amende de 125 millions'),(97,'Pourquoi personne ne se fâche'),(104,'Marc et Nadia : le calcul'),(117,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Ray-Ban, Prada, Oakley : à qui achetez-vous vraiment vos lunettes ?"
Y={"title":TITRE,"titles":[TITRE],
"description":"""« J'aimerais pratiquer les prix Internet, mais tous les fabricants m'en empêchent. » Cette phrase est celle d'un responsable des achats chez des opticiens, dans une décision officielle de 305 pages.
Une paire de lunettes simple coûte en moyenne 340 € en France. L'opticien, la marque de luxe, la fabrication : qui décide vraiment du prix ? On a ouvert la décision et les comptes du groupe qui fabrique Ray-Ban, Prada et Oakley.

@C

📚 Sources principales
• Autorité de la concurrence, décision 21-D-20 du 22 juillet 2021 (pages 74, 109, 115, 134 et 138) et son communiqué : https://www.autoritedelaconcurrence.fr
• Autorité de la concurrence, décision 22-D-16 (Essilor), communiqué du 8 novembre 2022
• EssilorLuxottica, document d'enregistrement universel 2025 (pages 10, 12, 14, 56, 102 et 133)
• Drees, Les dépenses de santé en 2025, édition 2026 (pages 151 à 153)
• Drees, prix moyens et prix limites de l'optique, cités par Je-Simule : https://www.je-simule.fr/guides/verres-progressifs-senior-2026-classe-a-reste-a-charge
• SignalConso et DGCCRF, 21 avril 2025
• Service-Public, Lunettes et lentilles : https://www.service-public.gouv.fr/particuliers/vosdroits/F33950
• France Assos Santé, fiche C.2.3 ; Acuité ; FashionNetwork avec l'AFP

À savoir : les pratiques reprochées à Luxottica vont de 2005 à 2014, et celles reprochées à Essilor de 2009 à 2020. La cour d'appel a confirmé les deux amendes le 12 décembre 2024 ; le groupe s'est pourvu en cassation. Une vingtaine de distributeurs ont dit n'avoir reçu aucune remarque sur leurs prix. Les prix de 340 € et 609 € sont des moyennes de 2021, hors 100 % santé. EssilorLuxottica possède Ray-Ban et Oakley, et fabrique les lunettes Prada sous licence.

Images : Pexels et Mixkit, images d'illustration. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par les marques citées.

#Lunettes #RayBan #PouvoirDachat""".replace("@C",C),
"tags":['lunettes','ray-ban','prada','oakley','essilorluxottica','luxottica','essilor','opticien','prix des lunettes','100 % santé','mutuelle','lunettes pas cher','générale d’optique','verres progressifs',"pouvoir d'achat"],
"pinnedComment":"""Combien avez-vous payé votre dernière paire de lunettes ? 👇

Notre calcul, pour une correction simple et une bonne mutuelle :
• Marc, prix libre : 340 €, dont environ 95 € de sa poche
• Nadia, 100 % santé : 95 € au maximum, dont 0 € de sa poche
Hypothèses : prix moyens et part moyenne des ménages (28 %) selon la Drees."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V31 · Lunettes (mardi 23 mars 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
