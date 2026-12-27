# Prompt maître : une vidéo CurioScope d'expert

À coller dans une nouvelle session, en changeant seulement le numéro.

---

**Fais la vidéo CurioScope numéro [N]. Prends le temps qu'il faut : je veux un travail d'experts, de l'idée à la miniature.**

Commence par récupérer le travail déjà fait :
`git fetch origin claude/tender-brahmagupta-7qkdwk && git merge --no-edit FETCH_HEAD`
Lis ensuite `curioscope/LISTE_VIDEOS.md` (sujet, date, titre), `curioscope/PROMPT_VIDEO.md` (la méthode), `curioscope/cabinet/rapports/v2_retention.md`, `v2_miniatures.md`, et le dossier du sujet dans `curioscope/cabinet/sujets/`. Le modèle de fabrication est `curioscope/C11_riches_ouest/`.

J'autorise l'utilisation de plusieurs agents en parallèle (outil Workflow) pour le cabinet et l'agence. Ne me pose une question que si tu es bloqué.

## Étape 1. Le cabinet (avant d'écrire)
1. **Le vérificateur** rouvre les sources d'origine. Un fait clé sans deux sources sérieuses sort de la vidéo. Les légendes sont dites comme des légendes.
2. **Le chercheur** regarde ce qui existe déjà en français et en anglais : vues, abonnés, date, succès et échecs. Il dit ce que nous faisons de différent.
3. **Le spectateur sévère** répond : est-ce que je clique ? est-ce que je l'envoie à quelqu'un ?
4. Si le sujet tombe sous 65/100, le dire et proposer le suivant de la liste.

## Étape 2. Le texte
- 8 à 10 minutes, 7 000 à 8 000 signes, « tu », phrases courtes, un chiffre à la fois.
- **0 à 45 s** : l'anomalie se voit sans le son ; une preuve entourée avant 8 s ; la question du titre avant 13 s ; ce que tout le monde croit ; le fait qui le casse ; une seule promesse.
- Un jeu ou un geste avant 1 min 15, puis un changement de forme toutes les 60 à 90 secondes.
- Chaque partie donne une petite réponse et ouvre la suivante. **La vraie réponse arrive après 70 %.**
- Dire honnêtement la limite. Finir par un retour à la première image et une question simple.
- Interdits : « trois suspects », « Moi, c'est Lou », la réponse dès l'ouverture, l'annonce de la vidéo suivante, une phrase qui résume la phrase d'avant.
- Le français du quotidien et l'Afrique francophone doivent pouvoir se reconnaître dans la vidéo.

## Étape 3. L'agence attaque le texte (avant la voix)
Quatre relecteurs séparés : faits, rétention, trois spectateurs différents, direction artistique. Corriger tout ce qui est « bloquant » ou « important ». Refaire une relecture si le texte a beaucoup changé.

## Étape 4. Voix, images, montage
- Vérifier d'abord le solde ElevenLabs. Voix « Victoire », réglages de `script.py`. **Une seule prise.**
- Images : vraies captures des sources avec la phrase entourée, vraies photos libres de droits avec leur crédit, animations en papier faites pour ce sujet. Jamais la même image plus de 2 fois, jamais plus de 4 secondes sans mouvement dans l'ouverture.
- Un « moment fort » que l'on ne trouve dans aucune autre vidéo sur le sujet.
- Lou et Globi dans des petits rôles utiles. Bruitages rares, 9 musiques existantes.

## Étape 5. La miniature
- Au moins 6 idées, 3 maquettes, regardées à 168 pixels de large à côté de vraies miniatures concurrentes.
- Une seule chose énorme, fond simple, 0 à 3 mots, sans visage, coin bas droit libre. Elle pose la question et ne donne jamais la réponse.
- Note sur 10 critère par critère, sans la gonfler. Sous 9, recommencer ; si une photo manque, dire laquelle.

## Étape 6. Le contrôle final (avant de livrer)
- `fabrique/controle.py` doit passer. Regarder des images de toute la vidéo, pas seulement du début.
- Un agent qui n'a rien fabriqué regarde les planches et le texte : fautes, texte illisible, image qui contredit la voix, répétitions.
- Vérifier durée, son, sous-titres.

## Étape 7. Livrer
Dans le chat et dans le Kit CurioScope : vidéo MP4, miniature avec sa note, un seul titre, description avec chapitres et sources, tags, sous-titres, commentaire à épingler, date et heure. Dire les points faibles honnêtement. Mettre à jour `LISTE_VIDEOS.md`, puis commit et push.

**Une promesse à ne jamais faire :** personne ne peut garantir qu'une vidéo sera virale. Le but est d'enlever toutes les raisons de ne pas cliquer et de partir.

## Leçons de la vidéo 11
- Miniature : une ville vue du ciel devient une texture illisible en petit. Deux gros objets identiques, deux étiquettes, un mot : c'est plus clair.
- Crédit photo : toujours en texte clair sur bandeau sombre.
- Captures : vérifier que la phrase entourée n'est pas coupée à droite et que la bande jaune ne mange pas les lignes voisines.
- Chapitres : prendre le moment où la voix le dit, pas le début du paragraphe suivant.

## Leçons de la vidéo 13
- Animaux : iNaturalist (photos CC BY et CC0, créditées) donne de vrais animaux, souvent pris sur place, bien plus vivants qu'une banque d'images.
- Miniature : le sujet qui touche le panneau (la patte posée dessus) relie l'image et le mot. Regarder le détourage agrandi, et vérifier en petit qu'aucun morceau ne ressemble à une lettre ou à un autre objet.
- Miniature : une mise en scène comprise d'un coup d'œil (le rat pris en photo par la police) vaut mieux qu'un bel animal sur fond uni. La faire noter par un œil neuf, à côté des vraies concurrentes, à chaque version.
- Preuve : ne pas afficher la page avant que la voix donne la surprise. Surligner toute la phrase traduite, pas deux mots.
- Vieux documents : recadrer les passages voisins au vocabulaire blessant.
- Lou et Globi : sur un décor de la vidéo, jamais sur un fond uni vide.
- `controle.py` : un graphique dessiné dans une animation se déclare avec `analyse=True` dans `monter.py`.

## Règle du créateur : ça ne doit pas « faire IA »
Il veut se démarquer des vidéos IA qui circulent partout.
- **Miniature (ce qui compte le plus pour lui)** : vraie photo de préférence, libre de droits, créditée, avec ses petits défauts. Un dessin ou une illustration est permis s'il ne fait pas IA et s'il donne envie de cliquer (choix du créateur, 27 décembre 2026) : trait ou papier avec du caractère, pas d'aspect lisse ni de modèle tout fait. Jamais d'image générée. Modèle en photo : `C11_riches_ouest/miniature/photo.py`. Effacer numéros de rue, plaques et visages.
- **Images** : aucune image ni vidéo générée par IA. Vraies captures, vraies photos et œuvres créditées, cartes et papiers découpés faits pour le sujet.
- **Clips d'illustration** : 6 au maximum, jamais un clip vague (coucher de soleil flou, personne qui marche) quand un document, un objet ou une carte peut dire la même chose.
- **Humain** : au moins une vraie trace humaine par vidéo quand c'est possible (voix d'une personne concernée avec son accord, photo prise par le créateur, objet réel).
- **Texte** : pas de phrases toutes faites (« et ce n'est pas tout », « tu ne vas pas y croire », « plongeons dans », « le plus fou ? »), pas de rafales de trois phrases de deux mots, pas de question à chaque paragraphe. Des détails précis, un avis, une hésitation honnête, un peu d'humour.
- **Voix** : la réécouter en entier avant livraison si un humain est disponible ; signaler les passages plats. Dire franchement au créateur que la voix est synthétique.
- **Variété** : ouverture, jeu, couleurs dominantes et moment fort différents de la vidéo précédente.
- **Contrôle final** : le relecteur neuf répond aussi à « qu'est-ce qui fait IA ici ? » avec les temps, et on corrige avant de livrer.
