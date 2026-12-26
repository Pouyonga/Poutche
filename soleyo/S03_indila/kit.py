# fiche V03 du Kit SOLEYO : lit kit/index.html, y met la fiche (usage : python3 S03_indila/kit.py depuis soleyo/)
import json,glob,os,shutil
from PIL import Image
D="""Le premier clip en français à dépasser le milliard de vues sur YouTube, c'est « Dernière danse » d'Indila. Et pourtant, depuis 2014, elle n'a sorti qu'un seul album. On a même écrit qu'elle n'avait jamais donné un seul concert. C'est faux, et une photo le montre.

A-t-elle craqué ? N'avait-elle plus d'idées ? Sa réponse, elle l'a donnée plusieurs fois.

⏱️ Chapitres
0:00 Un milliard de vues
0:44 La voix que personne ne connaît
1:20 Trois ans pour dix chansons
2:25 « Jamais un seul concert » ?
3:20 Craqué, ou plus d'idées ?
3:55 Ses chansons vivent sans elle
4:41 Sa réponse
5:21 Le pont de Bir-Hakeim

💬 Et vous, vous préférez une artiste qu'on voit partout, ou une artiste qu'on attend ?

📚 Sources
Le Parisien, 27 janvier 2014 et 7 mai 2025
Charts in France (Pure Charts), 2015, 2019, 2021, 2023 et 2025
France Inter, 22 mai 2023
Terrafemina, 2014 (d'après Télé Star) ; Booska-P
Purepeople, 13 février 2015 ; Purebreak, 2015 (d'après RTL)
24life.ro, adpm.ro et InfoMusic.ro, décembre 2014 (concert de Bucarest)
Sortir à Paris, novembre 2025 (d'après Billboard France et Luminate)
Le MAGue, août 2026 ; NRmagazine, 25 septembre 2026

📷 Crédits photos
Indila : Suzanne Schols (CC BY 2.0, aussi sur la miniature), Delsaut (CC BY-SA 4.0), Benoît Prieur (CC BY-SA 4.0), ActuaLitté (CC BY-SA 2.0)
Stromae : Georges Biard, Steffen Schmitz (CC BY-SA 3.0) ; Céline Dion : Georges Biard (CC BY-SA 3.0)
Soprano : Thesupermat (CC BY-SA 4.0) ; Youssoupha : ByaduniaEspoir (CC BY-SA 4.0)
Britney Spears : Glenn Francis (CC BY-SA 4.0)
Aya Nakamura : droits réservés
Sala Palatului : Britchi Mirela (CC BY-SA 4.0)
Rungis : Myrabella (CC BY-SA 3.0), Syced (CC0)
Bir-Hakeim : Pierre Blaché (CC0), Falcon Photography (CC BY-SA 2.0)
Photos recadrées et retouchées. Licences : creativecommons.org/licenses
Clips : Mixkit

Aucun extrait de chanson ou de clip n'est utilisé dans cette vidéo.

#Indila #DernièreDanse #histoirevraie"""
v=dict(id="V03",slug="SOLEYO-V03-indila",titre_page="Indila : 1 milliard de vues, et 12 ans sans album",date="Dimanche 3 janvier 2027",heure="19h00",playlist="L'histoire vraie de…",duree="6 min 05",miniA="V03_miniature.jpg",srt="V03_soustitres.txt",
 titres=["Indila : 1 milliard de vues, et 12 ans sans album"],
 note="9/10. Histoire 2/2 : un deuxième album tamponné « jamais sorti ». Émotion 2/2 : visage suppliant, mains ouvertes. Reconnaissance 1,5/2 : plus connue par la voix que par les traits. Lisibilité 1,5/2 : « 2e album » devient petit sur un téléphone. Curiosité 2/2 : pourquoi n'est-il jamais sorti ?",
 description=D,tags="indila, dernière danse, indila dernière danse, indila mini world, tourner dans le vide, indila love story, indila sos, que devient indila, indila nouvel album, indila concert, skalpovich, chanson française, 1 milliard de vues, histoire vraie chanson, documentaire musique, soleyo",
 pin="Vous préférez une artiste qu'on voit partout, ou une artiste qu'on attend ? 🎤\n\nEt votre premier souvenir de « Dernière danse », c'est quoi ?")
P=sorted(glob.glob('S03_indila/kit/SOLEYO-V03_*.mp4')); v['parts']=['p/'+os.path.basename(p) for p in P]; v['taille']=f"{round(sum(map(os.path.getsize,P))/1e6)} Mo" if P else ''
Image.open('S03_indila/miniature/miniature.png').convert('RGB').save('kit/V03_miniature.jpg',quality=93); shutil.copy('S03_indila/sous_titres.srt','kit/V03_soustitres.txt')
json.dump(v,open('S03_indila/kit.json','w'),ensure_ascii=False,indent=1)
h=open('kit/index.html').read(); i=h.index('<script id="data"'); j=h.index('</script>',i); k=h.index('>',i)+1
L=[x for x in json.loads(h[k:j]) if x['id']!='V03']+[v]; h=h[:k]+json.dumps(L,ensure_ascii=False).replace('</','<\\/')+h[j:]
open('kit/index.html','w').write(h); print([x['id'] for x in L],v['taille'],len(P),len(D),len(v['tags']),len(v['titres'][0]))
