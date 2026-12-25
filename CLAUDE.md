# L'Envers du Business : fabrique de vidéos YouTube

Chaîne YouTube francophone d'analyse business : les modèles économiques cachés des grandes marques.
**Direction (adoptée le 22 décembre 2026)** : « Ces marques de votre quotidien vous coûtent plus que vous ne le croyez, et voici le document qui le prouve. » À tenir de V12 à V16, puis point début février 2027 (clics et rétention, comparés à V06-V11).
Signature : « On vous montre la preuve » (rapport annuel officiel montré à l'écran, surligné).
Style visuel : documentaire sombre (photos réelles ou d'illustration, Ken Burns, grain). Police Poppins partout dans les vidéos ; une couleur d'accent par marque (`"marque"` dans `scenes.json`), ambre par défaut ; fond sombre et texte blanc fixes. Les miniatures gardent Anton. Jamais d'animations « dessinées » ni de style vectoriel/emoji : le créateur les rejette.

## Comment travailler avec le créateur
- Il veut passer le moins de temps possible. Pour chaque vidéo : donner DANS LE CHAT une liste courte (5 éléments max) d'images/vidéos réelles à chercher, avec des liens de recherche directs (ex. https://www.pexels.com/search/videos/warehouse%20store/). Il les joint dans le chat ; Claude fait tout le reste. **Donner cette liste AVANT de fabriquer, puis attendre les images : jamais de rendu sans elles.** Vérifier que les liens et les images conviennent aussi à la miniature.
- Tout le reste est fait ici : captures SEC, graphiques, voix, musique, montage, miniatures. **Pas de Canva IA** (le créateur ne paie pas Canva Pro, crédits épuisés) : les visuels viennent des rushes qu'il joint et des captures du rapport.
- Déroulé : il dit « vidéo N ». Regarder l'état dans le Kit ; si elle n'est pas faite, donner la liste à chercher en FIN de réponse (bien visible), puis fabriquer la vidéo et mettre à jour le Kit.
- **Kit** (seule page à tenir à jour, l'ancien catalogue n'est plus utilisé) : artefact « Kit L'Envers du Business », https://claude.ai/artifact/2HrkJzmobQ9yckRkoTbXEi ; une fiche `videos/<nom>` par vidéo et le calendrier `channel/plan` (voir `fabrique/FICHE.md`).
- Livrer dans le chat (SendUserFile) et dans le Kit : la vidéo MP4, la miniature, le titre, la description YouTube.
- **Bruitages sobres** (`fabrique/sons.py`, posés par `musique.py`) : seulement sur les moments forts (chiffre clé, preuve entourée, début de chapitre), jamais à chaque apparition.
- **Pas d'images répétées** : une photo 2 fois maximum, une vidéo 3 fois (à un autre moment du clip), 8 % du temps maximum. Pareil pour la marque ou son siège, tous angles confondus. S'il manque des images : tableau, courbe, répartition, document ou article, jamais la même photo.
- **Montrer les preuves** : chaque source citée par la voix (article, communiqué, rapport) est montrée à l'écran avec la phrase surlignée (`fabrique/capture_web.js`), pas seulement écrite en bas. Au moins 20 % du temps. **Toujours la vraie capture du vrai site**, là où se trouve l'information : jamais d'article réécrit ou remis en page dans une carte à nous (reproche fait à la vidéo Vinted). Varier les sites.
- **Un seul titre par vidéo** : jamais plusieurs titres à tester. Vouvoiement partout (titre, voix, textes).
- **Accroche** : la preuve la plus forte à l'écran dans les 10 premières secondes. Dans chaque vidéo, un moment « La preuve » toujours présenté de la même façon. Jamais la même image plus de 4 secondes dans cette ouverture, et le fait le plus surprenant dit tout de suite (défaut de Basic-Fit : la même façade environ 10 secondes).
- **Filtre avant chaque sujet** : (1) les Français ont-ils cette marque chez eux, ou y vont-ils ? (2) qu'est-ce que le spectateur y perd : argent, qualité ou confiance ? (3) un document officiel le montre-t-il ? Un seul « non » : proposer un autre angle ou un autre sujet.
- **Titre** : deux formats au choix, « la marque qui déçoit » (« pourquoi les clients sont partis ») ou « ce qu'on vous fait croire » (« qui fabrique vraiment… »). Éviter les titres neutres (« le business caché de… », « comment X est devenu… »). Jamais de titre faux : pas de « plus personne ne va chez X » si la marque a encore des millions de clients. Ne pas recopier le titre d'une autre chaîne.
- **Énigme** : posée dans la première minute, 2 ou 3 faux suspects écartés documents à l'appui, réponse dans le dernier quart. Ramener chaque partie au portefeuille du spectateur (un prix, un ticket), avec un calcul personnel par vidéo : deux profils de Français, deux résultats (hypothèses affichées à l'écran). La preuve la plus forte ouvre toujours la vidéo, mais sans donner la réponse.
- **Durée** : viser 12 à 15 minutes si les documents le permettent, sans remplissage ; sinon rester plus court. Fournir les sous-titres (`sous_titres.srt`) à importer dans YouTube Studio ; ne pas les incruster.
- **Avant tout rendu** : `fabrique/controle.py` doit passer.
- **Une seule passe par vidéo** : tout vérifier sur les aperçus avant le rendu. Une fois livrée, une vidéo n'est refaite que pour un chiffre faux ou un vrai problème technique ; un détail de finition se note pour la suivante.
- **Fin de vidéo** : annoncer la vidéo suivante en une seule phrase, isolée dans le dernier paragraphe (pour pouvoir la couper), après avoir vérifié dans le calendrier quelle vidéo sort juste après.
- Miniatures : modèle à suivre = `miniatures/generer.js` (Anton, bandeau, photo plein cadre, coin bas droit libre). **Couleurs de la marque**, plus de rouge et jaune par habitude (choix du créateur, 22 décembre 2026) : les ajouter dans `miniatures/couleurs.json` ; même police et même mise en page partout. Les miniatures déjà programmées ne changent pas. Vraie photo lumineuse, un sujet énorme, 2 à 4 mots, texte qui ne chevauche jamais le sujet (modèle `choc`). Les vérifier en petit (taille téléphone). Chercher l'émotion ou une scène qui étonne (Nike « −80 % », Basic-Fit « En pleine séance ») : pas de simple façade de magasin.
- Miniature, suite : un produit connu, abîmé ou dans une scène étonnante, avec 1 à 3 mots de jugement (« TROP CHER », « MÉRITÉ »), seulement si la vidéo le prouve. Vraies photos retouchées, jamais de logo généré par IA.
- **Nouveau style de miniature** (validé par le créateur le 25 décembre 2026, d'après l'étude des grandes chaînes : Thibaut Dcode, Corentin Mercadal, Brandeo) : la marque ou le produit en très grand, une seule chose étonnante qui lui arrive, 1 à 3 mots qui jugent sans répéter le titre, un seul bandeau blanc penché en bas à gauche avec le texte dans la couleur de la marque. Pas de chiffre en vedette ni de visage choqué de banque d'images. Vraie photo d'abord ; si elle est introuvable, scène en 3D réaliste avec Blender (`miniatures/3d/`, modèles : banques « L'appât ? », iPhone « Encore ? »), jamais d'IA. Remplace la recherche d'un visage dans les règles ci-dessus.
- **Une seule miniature par vidéo** (décidé par le créateur le 22 décembre 2026) : explorer au moins 3 idées sans les montrer, livrer la meilleure avec sa note sur 10 et la raison critère par critère (grille dans `fabrique/FICHE.md`, partie 7). Viser 10/10 ; en dessous de 9, recommencer. Ne jamais gonfler la note : si une photo manque, dire laquelle. Pas de « Tester et comparer » tant que les vidéos n'atteignent pas quelques milliers d'affichages.
- **Commentaire épinglé** : livrer avec chaque vidéo une question simple à épingler, qui parle du quotidien (« Lindt ou la marque du supermarché ? »).
- **Le clic d'abord** : une vidéo sans clic reste invisible (Black Friday : 1,1 % le premier jour). Soigner titre et miniature autant que la vidéo, et signaler les points faibles au créateur AVANT de livrer, pas après.
- **Sujets proches des Français** : préférer ce qu'ils vivent au quotidien. Si une marque est peu présente en France (Costco : 3 magasins), le dire au créateur avant de commencer et proposer un angle français.
- Toujours afficher la date de publication à côté du titre. Rythme : mardi et vendredi, 18 h.
- Une session par vidéo (économie de crédits). Regrouper les questions.
- Aucun chiffre sans source officielle vérifiée. Pas de logos ni de vraies personnes générés par IA ; tag « IMAGE D'ILLUSTRATION » sur les images IA.

## Fichiers
- `PLAN_EDITORIAL.md` : calendrier, formats gagnants, règles des miniatures.
- `fabrique/FICHE.md` : procédure complète pas à pas + format de `scenes.json`.
- `videos/06_vinted/` : modèle à suivre pour le montage (`00_exemple_mcdo` est ancien, ne plus le copier).
- `fabrique/musiques/` : 9 musiques réutilisables ; ne pas en générer d'autres sans accord (crédits ElevenLabs).
- `videos/NN_sujet/` : une vidéo = un dossier.

Mise en route d'un nouveau conteneur : `pip install -q soundfile scipy` (Playwright et ffmpeg sont déjà installés).
