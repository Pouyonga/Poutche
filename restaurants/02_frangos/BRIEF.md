# Frango's, Sartrouville : pub test premium (privée, non officielle)
Retour du créateur sur la démo 1 : « ça fait un peu IA », il veut un rendu si pro qu'on n'imagine pas l'IA. Donc uniquement de vrais plans filmés.

## Le restaurant
- D'après son site (frangos-original.fr, lu le 26/12/2026) : poulet grillé à la portugaise (churrasco) mariné aux épices portugaises, sauce maison, burgers en pain biju, frites de patate douce, batatas à l'ail, pastéis de nata. Slogans : « Vas-y Frango's », « Balance la sauce mon Poussin », « Inspiré par les meilleurs, poulet meilleur ». Couleurs : noir, jaune, saumon. Ton joueur.
- D'après des annuaires, à confirmer : 168 avenue de la République ; cuisson au charbon ; note de 4,9 sur Google. Horaires contradictoires, aucun prix fiable : ne pas les montrer.

## Film (20 s, 1080x1920, 30 i/s)
| Temps | Plan réel | Voix |
|---|---|---|
| 0-3 s | Braise ou flammes, très serré, son de braise seul | Écoute. |
| 3-7 s | Poulet sur le gril, ralenti | Un poulet mariné aux épices du Portugal. Grillé. Sans se presser. |
| 7-10 s | Découpe ou peau croustillante, macro | La peau croustille. La chair reste tendre. |
| 10-13 s | Sauce versée ou étalée au pinceau | Et là… la sauce maison. |
| 13-16 s | Pastéis de nata | Garde une place pour le pastel de nata. |
| 16-20 s | Fond noir, nom en typographie sobre | Frango's. À Sartrouville. |

Direction : peu de texte, police fine, noirs profonds et braises chaudes, coupes sur le son, grain léger. Pas d'éclairs blancs, de gros textes jaunes ni de particules ajoutées. À la fin : « Projet de démonstration non officiel, images d'illustration ». Pas de photo, vidéo ni logo du restaurant sans son accord.
Voix : ElevenLabs, chaude, posée, sourire dans la voix ; comparer 3 ou 4 voix du compte sur une phrase courte.

## Droits
Mixkit : seuls les clips marqués « Free » sont permis en pub ; beaucoup sont en « Mixkit Restricted License ». Confirmé libre : https://mixkit.co/free-stock-video/flames-burning-inside-a-bbq-grill-2780/ (vertical, 1080x1920).

## Version 1 livrée (27/12/2026) : `frangos_demo.mp4`
20 s, 1080x1920, 25 i/s (cadence des rushes : pas d'images inventées pour monter à 30).
Écarts avec le découpage : aucun plan de sauce versée ni de pastel de nata libre pour la pub n'a été trouvé ; ces deux moments passent sur des flammes, avec le nom écrit. « La peau croustille » est devenu « Doré dehors. Tendre dedans. », car les morceaux filmés sont sans peau.
Voix : Marcel (`YV28ox2c5Cuh5rim0LrW`, eleven_v3), choisie parmi Adrien, Marcel, Guillaume et Théo (`audio/essais_voix/`). Bruits de feu et de gril : ElevenLabs. Guitare : synthétisée par `son.py`.

Refaire : `sh rushes.sh && python3 son.py audio/son.wav && python3 montage.py rendu audio/son.wav frangos_demo.mp4`

| Rush | Source, licence Coverr (pub autorisée, sans crédit), marqué non IA et non Premium, vérifié le 26/12/2026 |
|---|---|
| `feu` | https://coverr.co/videos/a-roaring-fire-whvghgknu6 |
| `retourne` | https://coverr.co/videos/flipping-chicken-on-grill-mfcwsi68ff |
| `pince` | https://coverr.co/videos/meat-on-the-grill-hva0fssgx4 |
| `fumee` | https://coverr.co/videos/smoke-coming-from-grilled-chicken-bhqgikkplr |
| `macro` | https://coverr.co/videos/grilling-chicken-skewers-wfxjzrlblp |
| `grille` | https://coverr.co/videos/cooking-on-the-barbecue-nbbw6okdfb |
| `braises` | https://coverr.co/videos/campfire-ppgi1yl9os |

Sites écartés : Mixkit, Pexels et Pixabay bloquent les accès automatiques (un humain peut y télécharger) ; Videezy interdit les scripts et l'usage commercial non approuvé ; clips Coverr « Premium » : payants.
