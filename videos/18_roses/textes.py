# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'73,80 € le bouquet, 14,80 € de fleurs'),(17,'Le vrai prix d’une rose'),(42,'Suspect n°1 : le fleuriste'),(56,'Suspect n°2 : l’avion'),(77,'Suspect n°3 : l’hiver'),(87,'Le grand flou'),(102,'La preuve'),(122,'Le vrai responsable'),(138,'L’autre moitié de l’addition'),(157,'Thomas et Julie, même budget'),(175,'Trois réflexes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Saint-Valentin : ce qu'on ne vous dit pas sur vos roses"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Sur un bouquet à 73,80 €, il y a 14,80 € de fleurs. C'est Interflora qui l'écrit, dans un guide destiné à ses fleuristes. Et chaque année, avant la Saint-Valentin, la rose rouge double au marché de gros.
Le fleuriste ? L'avion ? L'hiver ? Nous avons ouvert la cote de Rungis, le guide d'Interflora et une réponse officielle du gouvernement : trois suspects, une réponse, et trois réflexes avant le 14 février.

{C}

📚 Sources principales
• Interflora, Guide pratique du fleuriste, 30 mai 2024 (p. 34 à 36) : https://lemessager.interflora.fr/wp-content/uploads/2024/06/Guide-pratique-du-fleuriste-Interflora-30052024_BD.pdf
• FranceAgriMer, cotations de la rose à Rungis : https://rnm.franceagrimer.fr/prix?ROSE
• Assemblée nationale, question écrite n° 15693, réponse du 8 septembre 2026
• Assemblée nationale, rapport n° 3209, 30 septembre 2026
• Que Choisir : « Saint-Valentin empoisonnée » (14 février 2025) et « Origine des fleurs, le grand flou » (20 mars 2025)
• RIVM (Pays-Bas), rapport 2025-0045, janvier 2026
• Étude Kantar pour FranceAgriMer et VALHOR, Saint-Valentin 2025
Le détail des calculs est dans le commentaire épinglé.

Les montants d'Interflora datent de 2024. Prix de Rungis : prix moyens hors taxes pour 10 tiges.

Vidéos d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs.

#SaintValentin #Roses #Fleurs""",
"tags":["saint valentin","roses","prix des roses","bouquet de roses","interflora","fleuriste","rungis","fleurs","pesticides fleurs","que choisir","rose rouge","14 février","livraison de fleurs","cadeau saint valentin","économie expliquée"],
"pinnedComment":"""Combien avez-vous mis dans votre dernier bouquet, et combien de jours a-t-il tenu ? 👇

Nos calculs :
• Le bouquet (guide Interflora 2024, commande en ligne) : 14,80 € de fleurs et accessoires + 22,10 € de marge du fleuriste + 13,90 € de marketing + 11,30 € de marge d'Interflora + 11,70 € de livraison = 73,80 €
• Rose rouge Red Naomi, 70 cm, Rungis 2026, les 10 : 13 € (20 janvier), 28 € (12 février), 14 € (24 février)
• Thomas : 14,80 € ÷ 3,08 € la rose (2,80 € + TVA 10 %) = 4,8 roses
• Julie : 73,80 € × 40 % = 29,60 € ÷ 1,54 € la rose = 19 roses
Hypothèses : tout le budget fleurs passe en roses, et le fleuriste de quartier garde le même partage que dans le guide. C'est un ordre de grandeur, chaque fleuriste a ses tarifs.

Autres sources :
• La rose, 57 % des dépenses à la Saint-Valentin : étude Kantar pour FranceAgriMer et VALHOR, 2025
• « Les prix s'envolent » : FranceAgriMer / DRAAF PACA, note technique n° 10, mars 2016
• Les 101 roses à 79,95 € : interflora.fr, relevé le 23 décembre 2026"""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V18 · Roses (vendredi 5 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
