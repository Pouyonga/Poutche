# L'Envers du Business : fabrique de vidéos YouTube

Chaîne YouTube francophone d'analyse business : les modèles économiques cachés des grandes marques.
Signature : « On vous montre la preuve » (rapport annuel officiel montré à l'écran, surligné).
Style visuel : documentaire sombre (photos réelles ou d'illustration, Ken Burns, grain, ambre). Jamais d'animations « dessinées » ni de style vectoriel/emoji : le créateur les rejette.

## Comment travailler avec le créateur
- Il veut passer le moins de temps possible. Pour chaque vidéo : donner DANS LE CHAT une liste courte (5 éléments max) d'images/vidéos réelles à chercher, avec des liens de recherche directs (ex. https://www.pexels.com/search/videos/warehouse%20store/). Il les joint dans le chat ; Claude fait tout le reste.
- Tout le reste est généré : images d'illustration (Canva generate-image, puis create-design plein cadre + export JPG pour la pleine résolution), captures SEC, graphiques, voix, musique, montage, miniatures.
- Livrer dans le chat (SendUserFile) : la vidéo MP4, les 3 miniatures, le titre, la description YouTube.
- Une session par vidéo (économie de crédits). Regrouper les questions.
- Aucun chiffre sans source officielle vérifiée. Pas de logos ni de vraies personnes générés par IA ; tag « IMAGE D'ILLUSTRATION » sur les images IA.

## Fichiers
- `PLAN_EDITORIAL.md` : calendrier, formats gagnants, règles des miniatures.
- `fabrique/FICHE.md` : procédure complète pas à pas + format de `scenes.json`.
- `videos/00_exemple_mcdo/` : exemple complet et fonctionnel (à copier).
- `videos/NN_sujet/` : une vidéo = un dossier.

Mise en route d'un nouveau conteneur : `pip install -q soundfile scipy` (Playwright et ffmpeg sont déjà installés).
