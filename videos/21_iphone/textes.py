# Écrit youtube.json, YOUTUBE.md, SCRIPT.md et sous_titres.srt
import json,re
T=json.load(open('timings.json')); st={i:s['start'] for i,s in enumerate(T)}; mmss=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
ch=[(0,'« Rendre les gens accros »'),(14,'Suspect n°1 : les accessoires'),(31,'Suspect n°2 : la casse'),(47,'Suspect n°3 : la batterie ralentie'),(61,'iCloud : 5 Go, comme en 2011'),(78,'Les abonnements dans les applications'),(91,'Google paie pour vous'),(100,'La preuve'),(113,'Pourquoi on reste'),(123,'Léa et Hugo, même iPhone'),(145,'Trois gestes')]
C='\n'.join(f"{mmss(0 if i==0 else st[i])} {n}" for i,n in ch)
TITRE="iPhone : tout ce que vous payez après l'achat"
Y={"title":TITRE,"titles":[TITRE],
"description":f"""Un iPhone 17 coûte 1 119 €. En quatre ans, trois options d'Apple peuvent vous coûter 1 239 € de plus.
Le chargeur ? L'écran cassé ? La batterie ralentie ? Trois suspects, et une réponse écrite dans le rapport annuel d'Apple : deux pourcentages, 39 % et 76 %.

{C}

📚 Sources principales
• Apple, rapport annuel 2026 (formulaire 10-K), sec.gov : marge brute des appareils 39,3 %, des services 76,2 %
• Epic Games c. Apple, jugement du 10 septembre 2021 (courriel de 2013, page 47 ; enfermement non retenu, page 51)
• États-Unis c. Google, jugement du 5 août 2024, paragraphe 299 (environ 20 milliards de dollars versés à Apple en 2022, monde entier)
• Commission européenne, 23 avril 2025 (500 millions d'euros) : https://ec.europa.eu/commission/presscorner/detail/fr/ip_25_1085
• Apple, commissions dans l'Union européenne, août 2026 : https://www.apple.com/uk/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/
• Que Choisir, 8 février 2020 (25 millions d'euros) : https://www.quechoisir.org/actualite-iphone-ralentis-25-millions-d-euros-d-amende-pour-apple-n75643/
• iCloud, 6 juin 2011 : https://www.apple.com/newsroom/2011/06/06Apple-Introduces-iCloud/
• Prix, relevés le 24 décembre 2026 : apple.com/fr, support.apple.com/fr-fr/iphone/repair, apps.apple.com/fr, certideal.com
• YouTube Premium sur le site : https://iphonesoft.fr/2025/07/17/youtube-premium-lite-7-99euro-alternative-moins-chere-france
• Pièces inconnues : https://support.apple.com/fr-fr/102658
• Sauvegarder sur un ordinateur : https://support.apple.com/fr-fr/108771

La marge brute se calcule avant les salaires, la recherche et les impôts. Vidéo préparée le 24 décembre 2026 : les prix ont pu changer depuis.

Images d'illustration : Pexels, Mixkit. Voix et musique générées avec ElevenLabs. Cette vidéo n'est ni sponsorisée ni validée par Apple.

#iPhone #Apple #Budget""",
"tags":["iphone","iphone 17","prix iphone","apple","icloud","stockage icloud saturé","applecare","apple music","réparation iphone","batterie iphone","abonnement iphone","business apple","économiser","pouvoir d'achat"],
"pinnedComment":"""Et vous, combien payez-vous à Apple chaque mois ? (Réglages > votre nom > Abonnements) 👇

Nos calculs sur quatre ans (prix apple.com/fr, 24 décembre 2026) :
• Léa : iCloud+ 200 Go 143,52 € + Apple Music 575,52 € + AppleCare+ 519,96 € = 1 239 €, puis 29 € pour un écran cassé = 1 268 €
• Hugo : aucune option, un écran cassé = 405 €
• Différence : 863 €
Hypothèse : prix constants pendant quatre ans, hors accessoires et batterie."""}
json.dump(Y,open('youtube.json','w'),ensure_ascii=False,indent=1)
open('YOUTUBE.md','w').write('# V21 · iPhone (mardi 16 février 2027, 18 h)\n\n## Titre\n'+'\n'.join('- '+t for t in Y['titles'])+'\n\n## Description\n'+Y['description']+'\n\n## Tags\n'+', '.join(Y['tags'])+'\n\n## Commentaire épinglé\n'+Y['pinnedComment']+'\n')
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
