# Fabriquer un film de La Cour aux Secrets

Modèle : `05_viande/` (8 min 15, adoré par le créateur). Créer `contes/NN_nom/` et y copier les scripts ; adapter les chemins. Tout est dessiné par code (Canvas 2D dans Chromium, 1920x1080, 25 images/s).

## Étapes
1. `texte.py` : répliques `(qui, texte avec [jeu], silence après)`. `enregistrer.py <prise>` : voix (ElevenLabs `eleven_v3`, 0,5 crédit par caractère, indications comprises). Adapter MAX, PLANCHER et V. Conteur = `00_test/voix.py` V['CONTEUR'] (Mbayo). Ne jamais refaire une scène déjà enregistrée sans compter.
2. `montage_voix.py` : pose les voix -> `voix.wav` (ignoré par git, à régénérer), `lignes.json` (minutage), `film/timing.js`, `sous_titres.srt`.
3. `film/persos.js` (distribution), `film/decors.js` (lieux), `film/objets.js` (accessoires), puis les plans (`histoire.js`, `acte2.js`, `acte3.js`, `fin.js` en dernier : tri des plans). `film/page.html` charge le tout.
4. `voir.sh <sortie.jpg> <colonnes> film:12.5 film:14 …` : planche de contrôle. Vérifier au moins une image par plan AVANT le rendu, puis une image par seconde sur le rendu.
5. `son.py <dossier>` : musique, ambiances et bruitages calculés, puis `04_bd/son_voix_devant.py` (musique au moins 20 dB sous chaque réplique).
6. `rendre.sh <dossier> <son.wav> <sortie.mp4>` en arrière-plan (adapter N = durée x 25 ; environ 10 à 20 min). Il reprend où il s'est arrêté : pour refaire un passage, effacer le morceau `cXXXXX.mp4` (250 images) et relancer.
7. `film/mini.js` + `rendu_mini.js image mini <n> - sortie.jpg` : 3 idées, une seule livrée.

## Écrire un plan
`pn(début, (u,t)=>{…})` : u = secondes depuis le début du plan, t = temps du film. Un plan dure 2 à 4 s ; gestes calés sur les mots.
- Temps : `M_('scene.i','mot',n)` (début d'un mot, n = occurrence), `D0/D1(id)` (début, fin de réplique), `FIN`.
- Décor : `D_(nom,t,zoom,px,py,flou)` ; gros plan = zoom 1.4 et flou 7 ; plan large = zoom 1.08 et flou 0.
- Personnages : `gros(nom,t,u,E,x,y,z,o)`, `perso(nom,x,y,z,E,t,o)`, `debout(nom,x,y,z,E,t,{pas,L})` (pieds en x,y). E(t) renvoie f (tête tournée), p (baissée), si/se (sourcils), oeil, sour, parle:1+ampl, larme, coul, trem, lean, g/d:{p:[x,y],pose,objet}.
- Animation : `G(t,[v0,[temps,valeur,durée],…])`, poses : `PO(t,[pose0,[temps,pose],…])`.
- Poses de mains : repos, index, poing, tient, plat, ouverte, paume, pince, plume. États prêts : `...JOINT`, `...HANCHE`, `...TENIR`.
- Effets : `silh(f,couleur,alpha)` (silhouette), `nuitP(f,a)` (nuit), `bulle`, `dit`, `suspect`, `barre`, `calend`, `titreC`, `cadreSouv`, `devantFlou`, `halo_`, `teinte`, `lampeB`.

## Pièges rencontrés
- Mains levées : rester à |x| ≥ 318 et y entre 90 et 200, sinon elles passent derrière les manches bouffantes.
- Ce qu'on tient devant soi (`o.devant`) est dessiné avant les bras : le faire assez grand pour dépasser.
- Un objet tenu se dessine avec `objet:Q=>…` (Q = position de la main), jamais à une position fixe.
- Un panneau calé sur le dernier mot d'une phrase arrive trop tard : le caler sur le premier mot du groupe.
- Texte à l'écran : jamais sur un visage ; au moins 110 de haut pour rester lisible sur téléphone.
- Un personnage couché tombe vers la gauche sur environ 700 points : prévoir la place.
- `t` et `mot` : deux fichiers ne doivent pas déclarer le même nom (`const`), sinon toute la suite ne se charge pas (les planches montrent alors la même image partout).

## Goûts du créateur
Aucun fond rayé. Musique toujours sous la voix. Bras naturels. Personnages vivants. Visages, vêtements et décors différents à chaque film. Ne pas écrire « pour les grands ». Il ne veut pas de texte technique : lui parler simplement, en le tutoyant.
On ne peut pas écouter le son ici : le dire, et donner les mesures.
