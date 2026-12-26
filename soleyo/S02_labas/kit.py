# fiche V02 du Kit SOLEYO : lit kit/index.html, y met la fiche (usage : python3 S02_labas/kit.py depuis soleyo/)
import json,glob,os,shutil
from PIL import Image
D="""La voix qui répond à Jean-Jacques Goldman dans « Là-bas », c'est celle de Sirima. Elle chantait dans le métro, à Châtelet, avec son ampli dans un chariot de supermarché. Deux ans après ce succès, et trois semaines après la sortie de son premier disque, son compagnon l'a tuée. Elle avait 25 ans et un petit garçon, Kym.

Dans la chanson, un homme veut partir et une femme le retient. Dans la vraie vie, c'était l'inverse.

☎️ Victime ou témoin de violences : 39 19, gratuit et anonyme. En cas d'urgence : 17.

⏱️ Chapitres
0:00 Tous les soirs, vers minuit
0:47 La fille du métro Châtelet
1:56 Goldman cherche une voix
2:59 Elle dit non aux maisons de disques
3:50 Derrière la porte
4:59 Neuf ans de prison
5:26 Qu'est devenu Kym ?
6:06 La place vide

💬 Et vous, saviez-vous qui était la voix de « Là-bas » ?

📚 Sources
« Elle s'appelait Sirima », documentaire de Pascale Thirode, France 3, 2021 (Zadig Productions, film-documentaire.fr)
Gala, 27 janvier 2022 (interview de Kym, témoignage du voisin), repris par Charts in France
sirima.net, transcriptions : OK Magazine (novembre 1987), Top 50 (avril 1988), Ici Paris (décembre 1989), Paroles et Musique (janvier 1990), coffret promotionnel CBS (1990), Secrets de chansons (2000)
Purepeople, 7 décembre 2026 (la condamnation)
Planet.fr, 11 octobre 2021 (les concerts)
Wikipédia, « Là-bas (chanson) » (Top 50, Céline Dion)
service-public.gouv.fr (39 19)

📷 Crédits photos
Sirima, Sirima et Jean-Jacques Goldman, images du clip « Là-bas » (1987) : droits réservés. Pour toute demande de crédit ou de retrait, écrivez à la chaîne.
Jean-Jacques Goldman, 2002 : Sandrine Joly (CC BY-SA 2.0)
Quai de Valmy : DimiTalen (CC0) ; canal Saint-Martin : Pierre Antoine, Chabe01 (CC BY-SA 4.0)
Châtelet-Les Halles : Chabe01 (CC BY-SA 4.0), Francois R THOMAS (CC BY-SA 2.0)
Isleworth : Daderot (CC0), John Myers (CC BY-SA 2.0)
Sri Lanka : Tuan Rahim (CC BY-SA 4.0), Daibo Taku (CC BY 3.0)
Céline Dion : Georges Biard (CC BY-SA 3.0)
Photos recadrées et retouchées. Licences : creativecommons.org/licenses
Clips : Mixkit, Pexels

Aucun extrait de la chanson n'est utilisé dans cette vidéo.

#Sirima #JeanJacquesGoldman #histoirevraie"""
v=dict(id="V02",slug="SOLEYO-V02-la-bas-sirima",titre_page="Elle chantait « Là-bas » avec Goldman. À 25 ans, elle a été tuée",date="Mercredi 30 décembre 2026",heure="19h00",playlist="L'histoire vraie de…",duree="7 min 05",miniA="V02_miniature.jpg",srt="V02_soustitres.txt",
 titres=["Elle chantait « Là-bas » avec Goldman. À 25 ans, elle a été tuée"],
 note="8,5/10. Histoire 2/2 : une star dans la lumière, une chanteuse dans l'ombre. Émotion 1,5/2 : une silhouette touche moins qu'un visage. Reconnaissance 1,5/2 : Goldman est reconnaissable, de profil. Lisibilité 2/2 : un seul mot. Curiosité 1,5/2 : qui est-elle ? Il manque une photo de Sirima libre de droits pour aller plus haut.",
 description=D,tags="sirima, là-bas, jean-jacques goldman, goldman là-bas, sirima goldman, là-bas goldman sirima, sirima histoire, elle s'appelait sirima, sirima a part of me, kym sirima, chanson française, années 80, top 50, histoire vraie chanson, féminicide, documentaire musique, soleyo",
 pin="Et vous, saviez-vous qui était la voix de « Là-bas » ? Écrivez son prénom : Sirima. ❤️\n\nVictime ou témoin de violences : 39 19, gratuit et anonyme.")
P=sorted(glob.glob('S02_labas/kit/SOLEYO-V02_*.mp4')); v['parts']=['p/'+os.path.basename(p) for p in P]; v['taille']=f"{round(sum(map(os.path.getsize,P))/1e6)} Mo" if P else ''
Image.open('S02_labas/miniature/miniature.png').convert('RGB').save('kit/V02_miniature.jpg',quality=93); shutil.copy('S02_labas/sous_titres.srt','kit/V02_soustitres.txt')
json.dump(v,open('S02_labas/kit.json','w'),ensure_ascii=False,indent=1)
h=open('kit/index.html').read(); i=h.index('<script id="data"'); j=h.index('</script>',i); k=h.index('>',i)+1
L=[x for x in json.loads(h[k:j]) if x['id']!='V02']+[v]; h=h[:k]+json.dumps(L,ensure_ascii=False).replace('</','<\\/')+h[j:]
open('kit/index.html','w').write(h); print([x['id'] for x in L],v['taille'],len(P),len(D),len(v['tags']),len(v['titres'][0]))
