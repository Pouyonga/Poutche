# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'« De temps en temps »'),(15,'La facture depuis 2014'),(32,'Suspect n°1 : les films'),(58,'Suspect n°2 : l’inflation et l’État'),(75,'Suspect n°3 : les tricheurs'),(95,'Ce que Netflix a observé'),(119,'La preuve'),(133,'Est-ce légal ?'),(152,'Sarah et Karim, même abonnement'),(168,'Trois gestes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="Netflix : pourquoi vous payez toujours plus"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""En 2014, l'offre Standard de Netflix coûtait 8,99 € par mois. Aujourd'hui : 14,99 €, après cinq hausses.
À cause des films, qui coûtent plus cher ? De l'inflation et de l'État ? De ceux qui partageaient leur mot de passe ? Trois suspects, et une réponse écrite noir sur blanc par Netflix, dans une lettre à ses actionnaires.

{C}

📚 Sources principales
• Netflix, lettre aux actionnaires du 20 octobre 2026 : https://www.sec.gov/Archives/edgar/data/0001065280/000106528026000290/ex991_q326.htm
• Netflix, lettre du 23 janvier 2024 (« occasionally ask our members to pay a little extra ») : https://www.sec.gov/Archives/edgar/data/1065280/000106528024000029/ex991_q423.htm
• Netflix, lettre du 18 octobre 2023 (hausse en France) : https://www.sec.gov/Archives/edgar/data/1065280/000106528023000272/ex991_q323.htm
• Netflix, rapport annuel 2025 (10-K), sec.gov
• Prix et conditions en France, relevés le 24 décembre 2026 : https://help.netflix.com/fr/node/24926/fr
• Insee, indice des prix à la consommation, série 011814630 : https://www.insee.fr/fr/statistiques/serie/011814630
• Que Choisir, 23 avril 2025 : https://www.quechoisir.org/actualite-tarifs-de-netflix-et-ca-continue-encore-et-encore-n166124/
• Hausses de 2014 à 2025 : Lyon Capitale, Puremédias, Que Choisir, Clubic
• CB News, 20 septembre 2026 (308 millions d'euros investis en France) : https://www.cbnews.fr/node/103229
• Ariase, 27 août 2026 (résiliations, estimation Spliiit) : https://www.ariase.com/streaming/actualite/netflix-est-devenu-tres-cher-pourtant-ses-abonnes-sont-ceux-qui-resilient-le-moins
• Italie : Movimento Consumatori, 3 avril 2026, et Il Sole 24 Ore, 8 octobre 2026
• Allemagne : verbraucherzentrale.de, 5 juin 2025

« Où vont vos 14,99 € » est une estimation : TVA à 20 %, puis moyennes mondiales du rapport annuel de Netflix appliquées à un prix français. Netflix ne publie pas ce détail pour la France. Vidéo préparée le 24 décembre 2026 : les prix et la procédure italienne ont pu évoluer depuis.

Images d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par Netflix.

#Netflix #Abonnement #Budget""",
"tags":["netflix","prix netflix","netflix augmentation","abonnement netflix","netflix france","netflix avec pub","résilier netflix","netflix essentiel","partage de compte netflix","streaming","économiser","business netflix","pouvoir d'achat"],
"pinnedComment":"""La dernière fois que vous avez résilié une plateforme, c'était laquelle ? 👇

Nos calculs (prix help.netflix.com, 24 décembre 2026) :
• Sarah, Standard toute l'année : 14,99 € × 12 = 179,88 €
• Karim, Standard 4 mois sur 12 : 14,99 € × 4 = 59,96 €
• Différence : 119,92 € par an
Hypothèse : quatre mois suffisent à Karim pour voir ses séries.

Si le Standard avait suivi l'inflation depuis 2014 : 11,18 € au lieu de 14,99 € (Insee, septembre 2014 à novembre 2026)."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V13 · Netflix (mardi 19 janvier 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
