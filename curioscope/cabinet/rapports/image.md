# Direction artistique et miniatures de CurioScope
Relevé du 27 décembre 2026. Aucun fichier du dépôt n'a été modifié.

## 1. Le verdict
**Le parti pris s'appelle « La pièce manquante ».** Le monde de CurioScope est une vieille carte de classe, pliée, claire, en papier. À chaque vidéo, un morceau a été découpé. Sous le papier, on voit un trou rouge vif. La vidéo sert à retrouver la pièce. À la fin, elle se remet en place d'un coup sec.

- C'est une image : un trou se voit en une demi-seconde, sans lire.
- C'est aussi un scénario : le trou ouvre la question, la pièce la referme.
- Ça marche hors des cartes : un mot découpé dans une page, une prise découpée dans un mur, une couleur découpée dans une affiche de film.
- C'est l'inverse des concurrents relevés : eux font du satellite sombre avec un pays rouge. Nous, du papier clair avec un vide.

Maquettes faites et regardées en taille téléphone (168 x 94) :
- `images/A_chine.jpg` : la Chine coupée en 5 bandes, « IL EN FAUT 5 »
- `images/B_gauche.jpg` : la Grande-Bretagne sortie de son trou et retournée, « À L'ENVERS »
- `images/C_beef.jpg` : BEEF découpé dans le papier, bleu blanc rouge dessous, « MADE IN FRANCE »
- `images/test_telephone.jpg` : nos maquettes au milieu de vraies miniatures concurrentes
- `images/piece_manquante.mp4` : 3,5 secondes animées, faites avec Playwright et ffmpeg
- `images/maquettes.js` : le code des quatre

## 2. Ce que montrent les images
### Nos miniatures C02 à C07
| Vidéo | Ce qu'on voit | Faiblesse |
|---|---|---|
| C02 TikTok | visage étonné, téléphone, croix, drapeau, 3 mots | 5 éléments. « INTROUVABLE EN CHINE » répète le titre |
| C03 1er janvier | portrait de Charles IX, calendrier, flèche | « C'EST SA FAUTE ! » : on ne sait ni qui, ni de quoi |
| C04 café ou thé | tasse, roi, thé, « IL AVAIT TORT ! » | même défaut : le spectateur ne connaît pas ce roi |
| C05 Chine | visage coupé jour et nuit, « 9H / 9H » | la meilleure idée des six, mais aucun signe de la Chine, et la Grande Muraille est illisible en petit |
| C06 Japonais | femme, nouilles, soleil rouge | la plus nette. À garder |
| C07 Pacifique | avion, mer, « INTERDIT ? » | aucun océan reconnaissable, on dirait un orage. Le mot suggère aussi une interdiction |

Point commun : police Anton, blanc et jaune, gros contour noir, « ?! ». C'est propre, mais très courant (voir la planche des concurrents : texte blanc et mot rouge ou jaune presque partout). **Si on cache le nom de la chaîne, rien ne dit CurioScope.** Dans les vidéos, les cartes bleu nuit avec un pays rouge ont le même problème.

### Nos anciennes réussites
| Miniature | Vues | Clics (vos captures) | Ce qu'elle montre |
|---|---|---|---|
| [Chine vs USA](https://youtu.be/5fS1Qt5jKtI) | 1 606 | 7,8 % | deux dirigeants, rouge contre bleu |
| [-stan](https://youtu.be/4ox_DdPYTYc) | 1 621 | 7,0 % | une carte **beige et jaune**, le mot « -STAN » |
| [Guinée](https://youtu.be/cQcZlfo8v54) | 2 084 | 5,9 % | carte, 3 drapeaux, explorateur dessiné |
| [Carburant](https://youtu.be/iuB7O9JD2Wo) | 1 849 | inconnu | avion, flèche rouge, « LE CARBURANT EST LÀ ? » |
| [Villes vertes](https://youtu.be/qwp-o0VIdI4) | 993 | inconnu | image coupée en deux, gris contre vert |

Leur texte est parfois coupé par le bord (-stan et Guinée) et elles sont peu soignées. Mais **on comprend le sujet sans le titre**. Nos nouvelles sont plus propres et moins claires.

À ne pas conclure trop vite : TikTok est à 1,3 % après 8 heures et 531 affichages seulement. Ce chiffre ne condamne pas encore sa miniature.

### Vingt miniatures concurrentes ouvertes
Mesures sur ces 20 images. Le choix penche vers la géographie : ce n'est pas une statistique de tout YouTube.
- **15 sur 20 ont une carte** comme sujet principal ou comme élément fort.
- **2 sur 20 seulement** ont un grand visage réel : [Noirs d'Argentine](https://youtu.be/8Ih01jNLiQI) (3,3 M, 12,6 fois la médiane) et [Côte d'Ivoire](https://youtu.be/qBRv7jx9udI) (135 000, 58,7 fois). Dans les deux cas, le visage **est** le sujet. Aucun visage étonné de banque d'images.
- **3 mots** en médiane dans le texte principal, de 2 à 6.
- Clarté moyenne : 98 sur 255 pour eux, 114 pour nos C02 à C07, 169 pour les maquettes. Leur mur est sombre.
- Les étiquettes jaunes en trop n'empêchent pas le succès, mais elles disparaissent sur téléphone.

| Miniature hors norme | Vues | Fois la médiane | L'idée visuelle à retenir |
|---|---|---|---|
| [Île qui parle anglais](https://youtu.be/QiM3ptvDWiM) | 210 000 | 60 | une tache jaune, une flèche, « PAS LE ROYAUME-UNI » |
| [Côte ouest d'Australie](https://youtu.be/4VKDP0TkZnQ) | 168 000 | 48 | une bande rouge, presque rien d'autre |
| [La même, en anglais](https://youtu.be/I5QMtbO-DNk) | 12 M | 24 | même idée, chez la chaîne qui l'a sortie avant |
| [Écosse vide](https://youtu.be/D3TpQLGR81U) | 120 000 | 34 | forme rouge, bord blanc lumineux |
| [Ville espagnole en France](https://youtu.be/-IU9Yg-GYXU) | 104 000 | 30 | une forme jaune et « QUOI ? » |
| [Deux Congo](https://youtu.be/kxR0dCGTMJQ) | 85 000 | 37 | drapeau dans la forme du pays, en relief |
| [Gambie](https://youtu.be/_JXb7eYmFjk) | 54 000 | 23,5 | un pays coincé dans un autre |
| [Drapeaux africains](https://youtu.be/ZWFjab97Khs) | 30 000 | 41 | la répétition montre l'énigme |
| [Ville suisse](https://youtu.be/jsLOww9_1Wk) | 7 800 | 29 | un chiffre géant : « 4,5 KM » |
| [Départements mal foutus](https://youtu.be/U10o62X2N-Q) | 18 000 en 11 h | 45,6 | carte claire et petite mascotte |
| [Avions cargo la nuit](https://youtu.be/UTNgOIlrAjA) | 140 000 | 12 | un seul avion, une seule question |
| [Objets du quotidien](https://youtu.be/submUBCs8cA) | 580 000 | 29 | fond **blanc**, foule d'objets |
| [Noms de famille](https://youtu.be/zWjVjLcrIrE) | 387 000 | 19 | fond **blanc** aussi |
| [Mongol d'Europe](https://youtu.be/AAlse-9YQwI) | 14 000 | 9,7 | le pays sort de la carte dans une bulle |

**La leçon** : ces images montrent *une chose anormale à un endroit précis*. Les nôtres montrent *quelqu'un d'étonné*. L'étonnement doit venir du spectateur.

**Prouvé** : les vues, la présence de cartes, la clarté mesurée. **Probable** : une anomalie visible aide plus qu'un visage sans lien avec le sujet. **Pari** : le papier clair nous distinguera assez pour gagner des clics. Le sujet et le titre pèsent aussi dans ces succès.

## 3. L'identité
### Palette « carte de classe »
| Nom | Code | Rôle |
|---|---|---|
| Mer de classe | `#17B3C1` | fond des cartes |
| Papier terre | `#FFF0CC` | terres, pages |
| Papier étiquette | `#FFF9EA` | fond des textes |
| Encre | `#0E1B3D` | tout le texte |
| Rouge du trou | `#FF3D1F` | **réservé au trou** |
| Rouge de texte | `#D92A0F` | un seul mot par étiquette |
| Jaune Globi | `#FFD23F` | surligneur, anneau, trajets |
| Trait de carte | `#C49A5A` | frontières, plis |
Bleu `#2B4BB3`, violet `#7A3FF2`, vert `#0F9D74`, orange `#FF8A1F` : seulement pour comparer plusieurs pièces.

Contrastes calculés (formule WCAG) :
| Couple | Contraste | Emploi |
|---|---|---|
| encre sur étiquette | 16,1 | texte courant |
| encre sur terre | 15,0 | noms de lieux |
| encre sur jaune | 11,7 | surlignage |
| encre sur mer | 6,6 | noms de mers |
| rouge de texte sur étiquette | 4,7 | mot fort |
| blanc sur mer | 2,5 | **interdit pour du texte** |
| trou sur mer | 1,4 | **bord blanc de 5 px obligatoire**, sinon le trou se perd pour un daltonien |

### Polices, toutes libres (licence OFL)
- **Bricolage Grotesque**, graisse 800, largeur 75 % : titres et miniatures. Elle garde les accents et a l'air imprimée, pas « YouTube ». Paquet npm `@fontsource-variable/bricolage-grotesque`, fichier « standard » (il contient graisse et largeur). Testée.
- **Poppins** (déjà dans `fabrique/polices`) : petits noms, sources, sous-titres.
- Anton quitte CurioScope et reste sur L'Envers du Business. Les deux chaînes ne se ressemblent plus.

### La matière
Plis verticaux à 25, 50 et 75 % de la largeur, un pli horizontal au milieu, grain de papier à 50 %. Toute pièce a un bord blanc de 9 px et une ombre vers le bas à droite. La lumière vient toujours d'en haut à gauche.

### Le garde-fou contre l'effet « dessiné »
Le papier est la scène, **le réel est la preuve**. Au moins 60 % du temps reste en vrais clips, photos, œuvres et captures. Les cartes papier prennent 15 à 25 %, Lou et Globi 5 % au plus. Pas d'emoji, pas d'icône vectorielle, pas de crâne.

## 4. Règles de miniature, à mesurer avant de livrer
Format 1280 x 720.
1. **Un trou ou une pièce déplacée, un seul.** Trou et pièce réunis couvrent 25 à 55 % de l'image.
2. **Trois éléments au plus** : le fond, l'anomalie, l'étiquette. Une photo compte pour un.
3. **2 à 4 mots**, 16 signes au plus, sans répéter le titre. « ?! » interdit.
4. **Taille du texte : 125 px au moins, 140 à 165 conseillés**. Une seule étiquette, penchée de 2 degrés, 52 % de la largeur au plus.
5. **Zone de durée vide** : rien d'utile dans le rectangle x > 1060 et y > 620. Marge de 24 px ailleurs. Dans la maquette B, le bas de l'Angleterre y entre encore un peu : à remonter de 40 px avant usage.
6. **Clarté moyenne entre 135 et 195**. Les trois maquettes sont à 145, 169 et 190.
7. **Test téléphone** : réduire à 168 x 94, regarder 1 seconde. On doit nommer le sujet et dire ce qui cloche. Sinon, recommencer.
8. **Test du titre caché** : sans le titre, on sait de quel pays ou objet on parle.
9. **Visage réel seulement s'il est le sujet** (un roi, un champion, un témoin). Il passe alors dans le trou ou sur la pièce, 35 % de la hauteur au moins. Plus de visage étonné de banque d'images.
10. **L'image dit vrai** : ce qu'elle montre arrive dans la vidéo avant 60 secondes.

Couples titre et miniature :
| Sujet | Titre | Étiquette | Image |
|---|---|---|---|
| Heure en Chine | inchangé | IL EN FAUT 5 | 5 bandes qui s'écartent |
| Anglais à gauche | inchangé | À L'ENVERS | île sortie du trou, retournée |
| Anglais et mots français | inchangé | MADE IN FRANCE | BEEF découpé |
| Prises électriques | inchangé | QUI A TRICHÉ ? (à changer si le scénario ne le prouve pas) | vrai mur photographié, trou en forme de prise, vraie fiche qui n'entre pas |
| Films sans couleurs | inchangé | VOLÉES | vraie photo grise, trou en couleurs vives |

La liste des mots est à relire après chaque scénario : l'étiquette ne promet que ce qui est prouvé.

## 5. Les cinq plans signature
Coordonnées pour 1920 x 1080, 30 images par seconde. Rebond = `1+2.2(x-1)^3+1.2(x-1)^2`. Playwright rend les images, ffmpeg les assemble en MP4, et `montage.py` les lit comme un clip normal (`type: video`).

### Plan 1 : LE TROU (ouverture, entre 0:00 et 0:08, 3,5 s)
0 à 0,5 s : carte papier fixe, la forme manque, rouge dessous. 0,5 à 0,95 s : la pièce apparaît au-dessus et monte de 50 px, son ombre s'agrandit. 1,35 à 1,95 s : elle se coupe, se retourne ou s'éloigne, selon le sujet. À 2,05 s, l'étiquette se pose en 0,12 s. Son : silence de 0,3 s, puis froissement et coup sec.
Code : contour Natural Earth par `d3-geo`, `clipPath` rempli de rouge, contour flou décalé de (12, 22) pour la profondeur, bord blanc de 5 px, `feDropShadow` sur la pièce. **Déjà codé** : `piece_manquante.mp4`.

### Plan 2 : LA PLONGÉE DANS LE PAPIER (passage carte vers réel, 1,6 s, 2 à 3 fois par vidéo)
La caméra avance vers un trou : échelle de 1 à 9 sur son centre, accélération douce. **Dans le trou, le vrai clip joue déjà.** À la fin, il remplit l'écran.
Code : la page rend la carte avec le trou transparent en PNG RGBA, 48 images. Puis `ffmpeg -i clip.mp4 -framerate 30 -i carte_%03d.png -filter_complex "[0:v][1:v]overlay=0:0"`. C'est notre transition maison. Aucune autre transition voyante.

### Plan 3 : LE CALQUE (comparer, 4 à 6 s, 1 fois par vidéo)
Un pays est découpé, glissé sur un autre et tourné. Il garde son bord blanc et devient transparent à 65 %. Une étiquette arrive avec le rapport calculé (« X fois »). Exemple : la France posée sur la Chine.
Code : `geoAzimuthalEqualArea` pour les deux formes, centrée sur chacune, **même échelle** (les surfaces restent justes). Glissement de 0,9 s, rebond, étiquette à 1,2 s. Le chiffre vient de `geoArea`, puis d'une source officielle montrée à l'écran.

### Plan 4 : LA PIÈCE À CONVICTION (preuve, 4 à 7 s, 3 à 6 fois par vidéo)
La vraie capture du vrai site, entière, est posée sur la carte papier assombrie de 35 %. Elle est tenue par deux morceaux d'adhésif, penchée de 1 degré, et occupe 80 % de la largeur. À la phrase citée, elle se redresse et grossit de 1,12 fois. Le surligneur jaune `#FFD23F` passe de gauche à droite en 0,5 s. L'étiquette du bas dit qui parle et quand.
Code : les fichiers `d_*.png` et `d_*.json` actuels suffisent. Seuls le fond et l'adhésif changent. La capture n'est jamais réécrite.

### Plan 5 : LE DÉCLIC (réponse, dernier quart, 2,5 s, une seule fois)
On revient au plan 1. La pièce descend, tourne et entre dans le trou : 0,7 s de chute, écrasement à 0,97, retour à 1. Les plis de toute la carte disparaissent en 0,4 s, et l'étiquette de la réponse se pose. Son : un clac net, puis 0,5 s de silence.
Si la réponse contredit la croyance, **la pièce attendue n'entre pas**. Une autre prend sa place.
Code : le plan 1 joué à l'envers avec d'autres durées.

**Entre les plans** : les trajets sont un fil jaune de 10 px qui se tire (`stroke-dasharray` et `stroke-dashoffset`), avec une vraie photo d'avion ou de bateau détourée au bout. Jamais d'icône.

## 6. Lou et Globi
- Ils restent, tels que dessinés, avec leur petit rôle. **Jamais en miniature.**
- Ils deviennent des **découpages posés sur la carte** : bord blanc de 9 px, même ombre que les pièces, 38 % de la hauteur au plus (Lou en fait environ 74 % dans C07). Ils cessent d'être « collés » sur l'image.
- **Lou tient la pièce** : elle pose la question au plan 1 et la remet au plan 5.
- **Globi est la règle du jeu** : son anneau jaune se détache et entoure un lieu. C'est notre seul cercle à l'écran. Le cercle rouge disparaît.
- Quatre passages au plus, 3 à 5 s chacun : question, faux suspect, surprise, réponse. Pas de présentation par leurs noms avant 0:45.
- Logo de chaîne proposé : un disque turquoise, un trou rouge en forme de point d'interrogation, l'anneau jaune autour. Les deux personnages sont trop fins pour un rond de 48 px.

## 7. Ce qui change, ce qui reste
| Reste | Change |
|---|---|
| Lou et Globi, voix Victoire, tutoiement | leur taille et leur matière |
| vraies captures, clips, œuvres | le fond et le surligneur des captures |
| Natural Earth et `d3-geo` | bleu nuit et rouge deviennent papier et turquoise |
| une seule miniature | visage obligatoire devient visage si utile |
| jaune `#FFD23F` | Anton contour noir devient étiquette Bricolage |
| 8 à 12 minutes | textes géants posés partout : un mot fort toutes les 15 s au plus, sur étiquette |

**Votre accord est nécessaire sur un point** : la règle actuelle demande un vrai visage sur la miniature. Je propose de la lever. Regardez `test_telephone.jpg` avant de décider.

## 8. Essai et seuils
1. **Premier essai conseillé : la Chine, 6 janvier.** Garder la vidéo et le titre, changer seulement la miniature. Les 5 bandes sont déjà dans la vidéo (`k_bandes`). Il faut votre accord. Sinon, commencer au 16 janvier.
2. Appliquer le style à quatre vidéos de suite avant de juger. Une seule ne prouve rien.
3. Juger à partir de 1 000 affichages, pas avant. Repère interne : nos réussites sont entre 5,9 et 7,8 %, mesurées sur leur vie entière.
   - moins de 3 % : changer l'image, garder le titre
   - 3 à 5 % : garder, noter ce qui gêne
   - plus de 5 % : garder la recette
   Ces seuils sont un choix de travail, pas une règle de YouTube.
4. Si, après quatre vidéos, la médiane des clics ne dépasse pas celle de C02 à C07, le trou reste dans les vidéos et on revient à la photo en miniature.

## 9. Trois raisons d'échouer, et la parade
1. **« Ça ressemble à une vidéo pour enfants. »** Risque réel avec le papier et deux personnages. Parade : photos et documents à 60 %, personnages réduits, encre foncée, aucun visage dessiné en miniature.
2. **« Le trou lasse. »** Parade : trois variantes à alterner (pièce déplacée, pièce coupée, photo réelle au fond du trou). Pas deux fois la même de suite.
3. **« Le trou ne dit rien sur le sujet. »** Sur les prises ou les films, la forme doit être reconnue seule. Si le test du titre caché échoue, on prend une photo plein cadre avec l'étiquette papier.

À surveiller aussi : les frontières disputées (Sahara occidental, Taïwan, Cachemire, Crimée). Natural Earth fait des choix. Les vérifier à chaque carte et écrire « carte simplifiée ».

Temps de travail pour vous : aucun, à part un oui ou un non sur les images. Un fichier commun `papier.js` évitera de recoder ces plans à chaque vidéo.
