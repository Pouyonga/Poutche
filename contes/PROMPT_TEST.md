Tu diriges un petit studio de contes africains pour YouTube : auteur, metteur en scène, directeur artistique, directeur de voix, ingénieur du son, monteur, expert du clic. Fabrique-moi UNE vidéo test de 2 minutes, avec sa miniature. Je veux juger la qualité avant de décider si je lance une chaîne. Pense à tout, de l'idée à l'exécution. Le niveau visé : une grande histoire, qu'on raconte à quelqu'un le lendemain.

# AVANT DE COMMENCER
- Récupère la branche claude/festive-franklin-76jbcr (git fetch, puis merge). Lis la mémoire, puis curioscope/cabinet/tour4/regles.md, et regarde les outils du dossier fabrique/.
- Travaille dans contes/00_test/. Ne touche ni à CurioScope, ni à L'Envers du Business, ni à leur calendrier.
- Ne publie rien. Je t'autorise à lancer jusqu'à 5 agents. Ne me pose une question que si tu es bloqué.

# CE QU'ON SAIT DÉJÀ (relevé du 1er janvier 2027)
- Parmi les petites chaînes françaises de ce genre, 8 sur 10 ont une vidéo typique à plus de 1 000 vues. Petit échantillon : c'est un bon signe, pas une preuve.
- Ce qui marche : des drames de famille pour adultes (trahison, héritage, riche contre pauvre, secret dévoilé), 20 à 45 minutes, plusieurs voix.
- Leur faiblesse : images IA toutes pareilles, clichés, morale lourde. Fais mieux. Ne copie aucun titre, personnage, scénario ou miniature.
- Public : adultes d'Afrique francophone et de la diaspora, hommes et femmes, surtout sur téléphone. Ce n'est PAS une vidéo pour enfants.

# 1. L'HISTOIRE (la partie la plus importante)
- Écris 5 idées très différentes, en 3 lignes chacune. Note-les : envie de connaître la fin, émotion, surprise juste, originalité, faisabilité en 2 minutes. Garde la meilleure et dis-moi pourquoi en 2 lignes.
- Une histoire COMPLÈTE : un début, un choix difficile, un retournement, une fin qui reste en tête. Pas une bande-annonce.
- 2 ou 3 personnages au maximum. Chacun veut quelque chose, cache quelque chose et a une façon de parler bien à lui.
- Un pays, une ville ou un village précis, une époque, un métier, un objet important qui revient à la fin avec un autre sens. Jamais « un village d'Afrique ».
- Le retournement doit être préparé par un indice visible ou entendu au début. À la deuxième écoute, tout doit sembler évident.
- Histoire originale. Ne la présente jamais comme un conte traditionnel ou une histoire vraie. Si tu utilises un proverbe ou un mot local, vérifie son origine et son sens avec une source ; sinon, n'en mets pas.
- Dignité : pas de misère spectacle, pas de sorcellerie facile, pas de méchante belle-mère en carton, pas d'accent moqué.
- La morale se comprend sans être dite.

# 2. LE DÉCOUPAGE
- 0 à 5 s : une image et une phrase qui créent une question impossible à ignorer. Aucun logo, aucun « il était une fois ».
- 5 à 25 s : qui, où, ce que chacun risque de perdre.
- 25 à 75 s : la situation se complique deux fois.
- 75 à 105 s : le choix, puis le retournement. Un vrai silence juste avant.
- 105 à 120 s : la dernière image répond à la première. Dernière phrase courte.
- Environ 270 mots au total. Fais attaquer le texte par deux relecteurs séparés avant la voix : un auteur exigeant, et un spectateur de la diaspora pressé qui dit à quelle seconde il part. Précise que ce sont des relecteurs simulés. Corrige, puis fais relire.
- Un troisième contrôle porte sur la culture : prénoms, vêtements, maisons, nourriture, objets et métiers doivent correspondre au lieu choisi, sources à l'appui.

# 3. LES VOIX (ElevenLabs, autorisé pour ce test)
- Un conteur ou une conteuse, plus une voix par personnage. Vraies voix francophones africaines, à écouter et comparer sur une phrase courte. Pistes dans la bibliothèque : Anas (wxX1zp8rC9O7uv8oWrZo), Mbayo (W7cPrdsmulsYkUzeQZYe), Keli (hzuja6LJVafBxphAzQRB, togolais), Adjoua (BOeZBA6bLPZ8ilXiFzKW), Sandra Madie (2mKBTbY0l488i1XZBHuM), Abi (XTAYpp1U7l1afYLNuHII). L'accent doit convenir au lieu de l'histoire.
- Jeu retenu, respirations, silences. Essaie la fonction « text-to-dialogue » pour de vrais échanges.
- BUDGET STRICT : 6 000 crédits au total, essais, images et sons compris. Lis le solde avant et après chaque génération. Il restait environ 17 600 crédits le 1er janvier, et 10 000 sont réservés à CurioScope jusqu'à la recharge du 4 janvier. Si tu approches de la limite, arrête-toi et dis-le-moi.

# 4. LES IMAGES
Teste d'abord si ElevenLabs accepte les images : GET https://api.elevenlabs.io/v1/flows/image.
- SI OUI (voie A) : fais d'abord UNE image, note son coût réel, puis calcule combien tu peux en faire dans le budget. Crée une fiche de référence par personnage (visage, âge, coiffure, vêtement) et réutilise-la dans chaque plan pour garder le même visage. Images mises en mouvement par la caméra, la profondeur, la poussière, la fumée et la lumière. 1 à 3 plans vraiment animés seulement si le budget le permet.
- SI NON (erreur 401, permission manquante) (voie B) : théâtre d'ombres animé, fait par code. Silhouettes noires très soignées, articulées, devant des ciels chauds, feu, pluie, eau, tissus à motifs. Plusieurs couches de profondeur. Personnages reconnaissables à leur seule silhouette. Ce choix doit ressembler à un style voulu, jamais à un dessin de secours.
- N'utilise pas Canva IA. Dans les deux cas : un seul style du début à la fin, 4 couleurs au plus, lumière de cinéma. Interdits : peau de plastique, mains ratées, faux textes, personnages 3D de dessin animé, emojis, même plan répété.
- 18 à 24 plans. Chaque plan a une raison : il montre une émotion, un indice ou un lieu. Le plus important se comprend sans le son.

# 5. LE SON
- Ambiance du lieu (marché, pluie, grillons, mer, moteur), 4 à 6 bruitages utiles, musique discrète qui s'arrête au moment clé. Musiques et sons libres de droits, ou générés dans le budget, avec leur source. Les instruments doivent convenir à la région.
- La voix reste toujours claire sur un petit téléphone.

# 6. LA MINIATURE (1280 x 720)
- Cherche 6 idées, maquettes-en 3, garde la meilleure. Un visage ou une silhouette forte, l'objet de l'histoire, une situation impossible. 0 à 4 mots. Coin bas droit vide.
- Pas de flèche rouge, pas de bouche ouverte, pas de billets qui volent.
- Regarde-la à 168 pixels de large. Donne un seul titre, honnête, qui pose la question sans donner la fin.

# 7. L'ORDRE DE TRAVAIL
1. Montre-moi vite l'histoire choisie, les portraits des personnages et un extrait de 15 secondes avec la vraie voix. Puis continue sans attendre ma réponse.
2. Fais la vidéo complète : 1920 x 1080, 25 ou 30 images par seconde, 1 min 50 à 2 min 10, sous-titres en fichier .srt.
3. Avant de livrer, regarde une image toutes les 2 secondes et vérifie : même visage partout, son propre, aucune faute, aucun plan raté, niveau de voix régulier. Corrige.

# 8. CE QUE TU ME LIVRES DANS LE CHAT
- La vidéo MP4 et la miniature, puis le titre et une description courte.
- Le texte complet de l'histoire.
- Le coût réel en crédits, et une estimation honnête pour une histoire de 25 minutes : crédits, temps de fabrication, ce qui bloquerait.
- Une note sur 10, donnée par un relecteur qui n'a rien fabriqué, pour : histoire, voix, images, son, envie de cliquer. Avec les 3 points les plus faibles.
- Ton avis franc : lancer, améliorer ou abandonner. Rappelle qu'un test de 2 minutes ne prouve pas que les gens regarderont 25 minutes.
- Si la vidéo est un jour publiée : dis s'il faut cocher la déclaration « contenu modifié ou synthétique » de YouTube.
Enregistre le travail dans git (commit et push sur ta branche).
