# Fiche : fabriquer une vidéo de A à Z

Durée de fabrication : environ 5 min de rendu par minute de vidéo (1080p). Une vidéo de 8 min prend donc environ 40 min, à lancer en arrière-plan.

## 0. Préparer
```bash
pip install -q soundfile scipy
mkdir -p videos/NN_sujet/assets && cd videos/NN_sujet
```

## 1. Recherche et vérification (rapport officiel)
```bash
python3 ../../fabrique/sec.py telecharger COST sec                         # 10-K ou 20-F le plus récent
python3 ../../fabrique/sec.py chercher sec "Membership fees \\$" "renewal rate"
```
Hors SEC (entreprise européenne) : rapport annuel PDF sur le site investisseurs, à lire avec l'outil PDF.
Noter chaque chiffre avec sa ligne exacte dans `SCRIPT.md`.

## 2. Script
`script.json` :
```json
{"voice_id": "998HqMPADqk0al83Y4Uy", "model_id": "eleven_v3", "voice_settings": {"stability": 0.0, "similarity_boost": 0.85, "use_speaker_boost": true}, "tempo": 1.06, "paragraphs": ["[dramatic] Accroche…", "Paragraphe 2…"], "pauses": [0.9, 0.35]}
```
Voix de la chaîne : « Maxime », la voix du créateur (aussi le réglage par défaut de `voix.py`), jamais une autre. Balises de jeu (`[dramatic]`, `[whispers]`, `[curious]`, `[pause]`) seulement aux moments forts. Vouvoiement partout.
**Rythme (validé par le créateur le 25 décembre 2026, pour les nouvelles vidéos)** : `"tempo": 1.06` ; pauses ordinaires de 0,3 à 0,4 s, pauses longues (0,8 à 1,2 s) seulement juste avant une révélation ; dans les calculs, dire le résultat et montrer le détail à l'écran. Viser 175 à 185 mots/min et ne jamais descendre sous 150 sur une minute entière. Le style reportage reste. Les vidéos déjà livrées ne sont pas refaites.
Écrire les nombres en toutes lettres quand la prononciation compte (« dix milliards »). Un paragraphe correspond à une respiration ; viser 2 000 à 2 500 mots (12 à 15 min) si les documents le permettent, moins sinon ; jamais de remplissage.
Plan : fait daté et énigme (première minute), contexte, 2 ou 3 faux suspects avec un document chacun, un calcul personnel (deux profils de Français, hypothèses affichées), réponse dans le dernier quart, ce que ça change pour le spectateur.

## 3. Voix
```bash
python3 ../../fabrique/voix.py .      # voice.wav + timings.json, et affiche la liste des phrases s0, s1, …
```
Le cache (`cache_voix/`) évite de repayer ElevenLabs si on relance sans changer le texte.

## 4. Visuels
- **Captures du rapport :**
  - `python3 ../../fabrique/sec.py capture sec assets/doc_X.png tableau "Titre du tableau" "Début de la ligne"`
  - `python3 ../../fabrique/sec.py capture sec assets/doc_Y.png phrase "phrase exacte"`
- **Articles et communiqués** (à faire pour chaque source citée par la voix) : VRAIE capture du site, jamais d'article réécrit ou remis en page.
  `node ../../fabrique/capture_web.js "https://…" assets/doc_presse.png "phrase exacte de la page"`
  Donne `doc_presse.png` (le passage, phrase surlignée) et `doc_presse_titre.png` (logo du site et titre). Montrer le titre, puis le passage avec `entourer`. Regarder chaque capture : pub, fenêtre restée ouverte, photo de presse au milieu.
  Texte trop petit (10-K de la SEC) : `LARGEUR=640` devant la commande. Lignes coupées en haut ou en bas : voir `videos/09_soldes/rogner.py`.
  Site bloqué ou payant : ne pas contourner ; prendre une autre source (site de la marque, BFM Bourse…) ou demander la capture au créateur dans la liste. Varier les sites dans une même vidéo.
- **Rushes réels :** le créateur les joint dans le chat. Les copier dans `assets/`.

## 5. Montage : `scenes.json`
Références de temps : `12.5` (en secondes), `"s3"` (début de la phrase 3), `"s3:fin"`, `"w:loyers"` (un mot), `"w:loyers#2"` (2e occurrence), `"s3/w:loyers"` (mot cherché à partir de la phrase 3), avec un décalage possible : `"s3-0.3"`.

Types de scène (chaque scène dure jusqu'au `start` de la suivante, avec un fondu de 0,5 s) :
| type | clés |
|---|---|
| `photo` | `src`, `zoom`:[début,fin], `centre`:[[x,y],[x,y]] (fractions), `bw`, `sat`, `warm`, `con`, `bri`, `assombrir`, `degrade_gauche`, `illustration`, `credit` |
| `video` | `src` (mp4), `debut` (s), mêmes réglages couleur, `credit` |
| `doc` | `src` (capture), `fond` (image floutée), `entourer` (temps), `monter` (temps) + `monter_px`, `dy`, `largeur` |
| `fond` | `fond` : image floutée sombre, pour les graphiques |

À la racine : `"marque": "vinted"` (couleur d'accent, liste `MARQUES` dans `montage.py`) ou `"accent": [r, v, b]`. La couleur `ambre` désigne toujours l'accent.

Options sur toutes les scènes : `"impact": true` (son grave à la transition), `"sujet": "siege"` (compte ensemble, dans `controle.py`, plusieurs photos du même sujet).

Éléments (`"elements": [...]`) :
- `texte` : `at`, `out`, `text`, `pos`, `size`, `weight` (black, bold, semibold, medium, kicker), `color` (blanc, ambre, gris, clair), `anchor`, `track`
- `compteur` : `at`, `value`, `decimals`, `prefix`, `suffix`, `pos`, `size`
- `bandeau` : `at`, `out`, `kicker`, `title` (bandeau bas : nom et date)
- `etapes` : `items`:[{`at`,`text`}], `dim_at`
- `stats` : `items`:[{`at`,`value`,`label`,`suffix`}], `y`
- `barres` : `at`, `kicker`, `title`, `items`:[{`at`,`value`,`label`,`unit`,`color`}]
- `tableau` : `at`, `kicker`, `title`, `colonnes`:[…], `lignes`:[{`at`,`cells`:[…],`fort`}] (4 lignes maximum ; `fort` = ligne en ambre)
- `courbe` : `at`, `duree`, `kicker`, `title`, `unit`, `decimals`, `points`:[{`label`,`value`}] (se trace toute seule ; 3 points ou plus, sinon `barres`)
- `repartition` : `at`, `kicker`, `title`, `unit`, `decimals`, `items`:[{`at`,`value`,`label`}] (« où vont tes 100 € » ; 4 parts maximum)
- `citation` : `at`, `out`, `text` (\n pour aller à la ligne), `author`
- `final` : `at`, `avant`, `at_fin`, `fin` (phrase en blanc + ambre)
- `source` : `text` (bas gauche, obligatoire sur chaque chiffre)

Modèle à suivre : `videos/06_vinted/` (`monter.py` écrit `scenes.json`, `cartes.py` dessine les cartes, et il passe `controle.py`). Ses clips MP4 ne sont pas dans git : s'inspirer du montage, ne pas le relancer. `videos/00_exemple_mcdo/` est ancien : ne plus le copier.

## 6. Contrôle, musique, aperçus, rendu
**Clips Mixkit : licence obligatoire à vérifier avant le montage.** Seuls les clips « Video Free License » sont permis ; « Restricted License » interdit une vidéo YouTube monétisée. Noter les numéros dans `mixkit.json`, puis `bash ../../fabrique/licences_mixkit.sh mixkit.json` : aucune ligne « ✗ » ne doit sortir (résultats gardés dans `fabrique/licences_mixkit.txt`). Tri rapide : le fichier 1080p répond pour un clip libre, erreur 403 pour un clip restreint. (Le 24 décembre 2026, Netflix et iPhone ont dû être remontés pour cette raison.)

```bash
python3 ../../fabrique/controle.py .                             # répétitions, preuves, bruitages : corriger jusqu'à « tout est bon »
python3 ../../fabrique/musique.py .                              # mix.wav (-14 LUFS), bruitages compris
python3 ../../fabrique/montage.py . --apercu 5 30 90 200          # apercus/planche.png, à regarder avant le rendu
python3 ../../fabrique/montage.py .                               # video.mp4 (à lancer en arrière-plan si plus de 2 min)
```

Musique : 9 pistes dans `fabrique/musiques/` (3 séries × tension, enquête, conclusion), déjà payées et réutilisables. La série change toute seule selon le numéro du dossier, et l'ambiance change aux scènes `"impact"`. Pour choisir soi-même, à la racine de `scenes.json` : `"musique": {"serie": 2, "plan": [[0, "tension"], ["s27", "enquete"], ["s111", "conclusion"]], "volume": 1.0}`.

Bruitages : posés tout seuls et sobrement d'après `scenes.json` (voir l'en-tête de `sons.py`) : un toutes les 6 s au maximum. Pour ajuster : `"son": "pop"` ou `"son": "aucun"` sur un élément, `"volume_bruitages": 0.8` à la racine.
Le rendu utilise tous les cœurs (un tronçon par cœur, puis assemblage).

### Format vertical (plus utilisé : pas de Shorts sur la chaîne)
`"format": [1080, 1920]` à la racine de `scenes.json` + élément `{"type": "soustitres", "at": 0}` (mots calés sur la voix). Exemple complet : `videos/06_vinted/shorts/faire.py`.

## 7. La miniature (une seule, notée sur 10)
Trouver l'idée de la miniature et le titre AVANT le script. Essayer au moins 3 idées, n'en livrer qu'une, avec sa note expliquée. 2 points par critère :

| Critère | La question |
|---|---|
| Histoire | La comprend-on en une seconde, sans lire ? |
| Émotion | Y a-t-il un visage ou une scène qui étonne ? |
| Marque | La reconnaît-on tout de suite ? |
| Lisibilité | Lit-on les 1 à 3 mots à 168 px de large ? |
| Curiosité | Complète-t-elle le titre, sans donner la réponse ni mentir ? |

En dessous de 9, recommencer. Ne pas gonfler la note : s'il manque une photo, dire laquelle. Repère : GiFi « Tous partis ? » = 8 (émotion 1, curiosité 1). Au bilan, comparer les notes aux taux de clics et corriger la grille.
Photos : libres de droits, prises par le créateur, ou publiées par la marque (à créditer). Jamais une photo de presse ou trouvée sur Google.

Outils : `miniatures/generer.js`, ou `miniatures.json` (modèles `choc` (à préférer), `photo_texte`, `pas_ca`, `preuve` ; voir l'en-tête de `miniatures.py` ; toujours mettre `"marque"` pour les couleurs), puis :
```bash
python3 ../../fabrique/miniatures.py .
```
Règles : une vraie photo, 2 à 4 mots, un seul élément graphique (cercle, croix, flèche), et un texte qui ne répète jamais le titre.

## 8. Livrer dans le chat
`video.mp4`, la miniature et sa note expliquée, `sous_titres.srt`, un seul titre, une question à épingler en commentaire et une description YouTube (3 lignes, les sources, des chapitres horodatés tirés de timings.json).
Les MP4 ne vont pas dans git (trop lourds) ; tout le reste oui.

### Mettre une vidéo dans le Kit
Le Kit est limité à 1 Go. S'il manque de place, y mettre une version de 40 Mo (deux passes, `-vf hqdn3d=3:2:4:3 -preset slow -b:v 760k`, qualité vérifiée sur V31) et envoyer la version complète dans le chat ; ne supprimer une ancienne vidéo du Kit qu'avec l'accord du créateur.
`python3 ../../fabrique/livrer.py . V09-soldes` (en arrière-plan, environ 1 min par minute de vidéo) écrit une version allégée `V09-soldes.mp4`, à envoyer dans le chat, et ses morceaux dans `kit/`.

Place : 1 Gio au total pour les « assets » du Kit, soit environ 6 vidéos. `list_assets` donne la place prise. Quand il reste moins de 300 Mio, proposer au créateur de retirer les vidéos déjà publiées, et ne rien supprimer sans son accord.
Le Kit a deux espaces séparés : les « assets » (1 Gio, chemins `/_blob/…`, V06 et suivantes) et les fichiers de la page (256 Mio, chemins `fichiers/…`, envoyés par `publish_files`, 4 morceaux de 12 Mo par appel ; V05 et V15). Supprimer dans l'un ne libère rien dans l'autre : regarder les chemins dans la fiche de la vidéo avant de proposer quoi retirer. Vidéo retirée : enlever `kitFiles.video` et mettre une `videoNote`. Ordre : fiche d'abord, fichiers ensuite. Le 24 décembre 2026, V11 et V14 à V20 ont été retirées (déjà programmées sur YouTube).
Un seul titre dans la fiche (`titles` = [`title`]), et mettre à jour `channel/plan` (état, titre).

**Playlists** (noms exacts sur YouTube depuis le 22 décembre 2026 ; ne plus recopier « Comment ils gagnent leur argent » ni « Les pièges de la conso ») :
- « Le vrai business des grandes marques » : comment une marque ou un secteur gagne son argent ;
- « Ce que vous payez vraiment » : soldes, Black Friday, loisirs, cadeaux, où va l'argent du spectateur.
- « Qui fabrique vraiment vos produits ? » (validée le 25 décembre 2026, à créer sur YouTube par le créateur) : V15, V16, V19, V23, V27 et les prochains sujets « qui fabrique ».

Le nom va dans le champ `playlist` et dans l'étape « Ajouter à la playlist » de `checklist`. `status` : `programmée` = prête, à programmer par le créateur ; `Programmée` = déjà programmée sur YouTube ; `publiée` = en ligne.

**Statistiques** : par vidéo dans `videos/<nom>/stats/<J28>` (`label`, `order`, `date`, `views`, `ctr`, `avgViewSec`, `note`…), pour toute la chaîne dans `channel/stats` (`items`, le plus récent en premier) et les totaux dans `channel/main` (vidéos longues seulement pour les vues).

Les fichiers du Kit (`fichiers/…`) sont pleins : 256 Mio maximum par version. Mettre les nouvelles vidéos en « assets » (`upload_asset`, 5 morceaux de 12 000 000 octets par appel) et écrire `/_blob/<id>` comme `path` dans la fiche `videos/<nom>`. Exemple : la fiche `videos/vinted`.
État au 24 décembre 2026 (après V20) : vidéos de V05 Lidl, V09 soldes et V10 Nike retirées avec l'accord du créateur. Il reste environ 7 Mo en assets et 12 Mo dans `fichiers/` : avant V21, lui demander quelle vidéo retirer (V11 banques, ou V06 Vinted une fois sortie). Si un envoi est refusé avec « markup body », les premiers octets du morceau ressemblent par hasard à du texte : avancer la coupe de 1 000 octets et renvoyer les deux morceaux voisins. Une même vidéo peut mélanger des morceaux des deux espaces (fiches `videos/roses` et `videos/parfums`).
État au 26 décembre 2026 (après V32) : V21 à V27 retirées avec l'accord du créateur (programmées sur YouTube, vérifié sur ses captures). Assets : environ 400 Mo utilisés sur 1 074, soit environ 670 Mo libres.

Fiche du Kit : remplir `kit.json` (modèle `videos/26_imprimantes/kit.json`), envoyer les morceaux, puis `python3 ../../fabrique/kit.py V26-imprimantes <plan jsonl> <blobs…>`.
