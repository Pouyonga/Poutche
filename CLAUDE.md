# L'Envers du Business : fabrique de vidéos YouTube

Chaîne YouTube francophone d'analyse business : les modèles économiques cachés des grandes marques.
Signature : « On vous montre la preuve » (rapport annuel officiel montré à l'écran, surligné).
Style visuel : documentaire sombre (photos réelles ou d'illustration, Ken Burns, grain, ambre). Jamais d'animations « dessinées » ni de style vectoriel/emoji : le créateur les rejette.

## Comment travailler avec le créateur
- Il veut passer le moins de temps possible. Pour chaque vidéo : donner DANS LE CHAT une liste courte (5 éléments max) d'images/vidéos réelles à chercher, avec des liens de recherche directs (ex. https://www.pexels.com/search/videos/warehouse%20store/). Il les joint dans le chat ; Claude fait tout le reste. **Donner cette liste AVANT de fabriquer, puis attendre les images : jamais de rendu sans elles.** Vérifier que les liens et les images conviennent aussi à la miniature.
- Tout le reste est fait ici : captures SEC, graphiques, voix, musique, montage, miniatures. **Pas de Canva IA** (le créateur ne paie pas Canva Pro, crédits épuisés) : les visuels viennent des rushes qu'il joint et des captures du rapport.
- Déroulé : il dit « vidéo N ». Regarder l'état dans le catalogue ; si elle n'est pas faite, donner la liste à chercher en FIN de réponse (bien visible), puis fabriquer la vidéo et mettre à jour le catalogue.
- Catalogue (artefact) : slug `16d74b74-6916-4691-af13-9bdd73d1fc61`, source `catalogue/index.html`.
- Livrer dans le chat (SendUserFile) et dans le catalogue : la vidéo MP4, les 3 miniatures, le titre, la description YouTube.
- **Bruitages obligatoires** (`fabrique/sons.py`, posés automatiquement par `musique.py`) : whoosh, pop, impact, ching, marqueur à chaque apparition.
- Miniatures : modèle à suivre = `miniatures/generer.js` (Anton jaune/blanc, bandeau rouge, photo plein cadre, coin bas droit libre). Vraie photo lumineuse, un sujet énorme, 2 à 4 mots, texte qui ne chevauche jamais le sujet (modèle `choc`). Les vérifier en petit (taille téléphone).
- Catalogue (artifact « Catalogue des vidéos ») : toujours afficher la date de publication à côté du titre. Rythme : mardi et vendredi, 18 h.
- Une session par vidéo (économie de crédits). Regrouper les questions.
- Aucun chiffre sans source officielle vérifiée. Pas de logos ni de vraies personnes générés par IA ; tag « IMAGE D'ILLUSTRATION » sur les images IA.

## Fichiers
- `PLAN_EDITORIAL.md` : calendrier, formats gagnants, règles des miniatures.
- `fabrique/FICHE.md` : procédure complète pas à pas + format de `scenes.json`.
- `videos/00_exemple_mcdo/` : exemple complet et fonctionnel (à copier).
- `videos/NN_sujet/` : une vidéo = un dossier.

Mise en route d'un nouveau conteneur : `pip install -q soundfile scipy` (Playwright et ffmpeg sont déjà installés).
