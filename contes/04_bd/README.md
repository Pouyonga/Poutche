# Le cahier de Lomé, version dessin animé
Conte original, fiction. Film entier (5 min 22), sous-titres, miniature et texte de publication dans `livraison/`. `livraison/aveu.mp4` est l'ancien extrait d'essai.
- `film/perso.js` : personnages (visage, bras, vêtements, marche, vue de dos). `film/decors.js` : marché, cour, rue, boutique, feu, animaux, objets. `film/film.js` : tous les plans. `film/scene.js` : outils de mise en scène et scène de l'aveu. `film/mini.js` : miniature.
- Contrôles : `voir.sh <sortie.jpg> <colonnes> film:12.5 film:40 …` (planche d'images), `planche.sh` (suite régulière), `bras.sh` (mouvements de bras trop brusques).
- Rendu : `rendre.sh <dossier>` (morceaux de 250 images, reprend où il s'est arrêté), puis assemblage ffmpeg.
- Son : `../03_anime/son.py` (voix déjà enregistrées, musique calculée), puis `son_voix_devant.py` (musique toujours loin sous la voix) et `son_plus.py` (bruitages ajoutés).
