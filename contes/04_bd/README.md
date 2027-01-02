# Style dessin animé à aplats (remplace le style papier)
Conte original, fiction. Scène de l'aveu du « Cahier de Lomé » : `livraison/aveu.mp4` (36 s).
- `film/perso.js` : personnages (visage, bras, vêtements, cheveux) ; `film/scene.js` : décors et plans.
- Contrôle : `./planche.sh <t0> <t1> <pas> <sortie.jpg> [colonnes]` (temps du film complet).
- Rendu : `cd film && node rendu.js film aveu 6161 7066 sortie.mp4` (25 i/s), puis ajouter le son.
