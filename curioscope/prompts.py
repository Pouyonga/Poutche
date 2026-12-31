# Fabrique les prompts complets, un par vidéo : PROMPTS.md (relecture) et prompts.json (onglet « Prompts » du Kit)
# Une vidéo lancée ou faite : ajouter son numéro dans FAIT, relancer, republier prompts.json dans le Kit.
import json
FAIT = {23}

RECUP = """git fetch origin claude/wonderful-noether-2nst07 && git merge --no-edit FETCH_HEAD
Regarde aussi, sans les fusionner, les branches origin/claude/* qui contiennent un dossier curioscope/C22_ à C30_ (git ls-tree) : ce sont les vidéos faites depuis."""

LIRE = """Lis en entier curioscope/PROMPT_VIDEO.md et suis ses 7 étapes. Lis aussi curioscope/cabinet/rapports/labo_faits.md, labo_clic.md, v2_retention.md et v2_miniatures.md, et les corrections de curioscope/LISTE_VIDEOS.md.
Modèle de fabrication : curioscope/C21_madagascar/. En cas de désaccord : ce prompt, puis LISTE_VIDEOS.md, puis le dossier du sujet."""

MINI = """- Au moins 6 idées, 3 maquettes. Une seule chose énorme, 0 à 3 mots, fond simple, coin bas droit libre pour la durée.
- Vraie photo libre de droits et créditée de préférence. Dessin permis s'il ne fait pas IA et donne envie de cliquer. Jamais d'image générée, jamais de visage.
- Police curioscope/polices/Bricolage-800-etroit.ttf, jamais Anton.
- Différente des dernières (curioscope/cabinet/miniatures_recentes/, plus celles des vidéos faites depuis) : pas deux réveils (20), pas un grand mot blanc suivi de « ? » sur ciel bleu (21).
- Jugée à 168 pixels de large, à côté des trois précédentes et de vraies concurrentes, par un agent qui ne l'a pas fabriquée. Donne-moi SA note, pas la tienne. Sous 9/10, recommence, 3 tours au plus ; ensuite, livre la meilleure et dis ce qui manque."""

RYTHME = """- 8 à 9 minutes, sans remplissage. Repère : 3 minutes regardées par vue engagée.
- Au moins 20 % du temps sur de vraies preuves : captures des vrais documents, phrase entourée, lisible au téléphone.
- Une image 2 fois au plus, un changement de forme toutes les 60 à 90 secondes, 6 clips d'illustration au plus, aucun plan vague.
- Ouverture, jeu, couleurs et moment fort différents des deux vidéos précédentes.
- Lou et Globi agissent dans les jeux, sans se présenter. Bruitages rares, musiques existantes seulement.
- Bannis : « ce n'est pas tout », « tu ne vas pas y croire », « plongeons dans », « trois suspects », les rafales de phrases de deux mots, l'annonce de la vidéo suivante."""

CONTROLE = """AVANT LA VOIX, cinq relecteurs séparés :
1. Faits : il rouvre chaque source. Un fait clé sans deux sources sérieuses sort de la vidéo.
2. Rétention : il note chaque promesse et sa seconde de paiement, puis retire chaque bloc dont l'absence ne gêne pas. La vraie réponse arrive après 70 %.
3. Un Français qui ne connaît rien au sujet : à quelle seconde part-il, et pourquoi ?
4. {regard} Dis-moi que ce relecteur est simulé.
5. Direction artistique : qu'est-ce qui fait IA ici ?
Corrige tout ce qui est « bloquant » ou « important », puis fais relire.
Vérifie le solde ElevenLabs avant la voix : voix « Victoire », une seule prise. Teste d'abord les mots étrangers.
AVANT DE LIVRER : fabrique/controle.py doit passer. Un relecteur neuf regarde des images de toute la vidéo et vérifie textes, sous-titres, chapitres, crédits et son."""

LIVRER = """Dans le chat et dans le Kit CurioScope : vidéo MP4, une miniature avec sa note, un seul titre, description avec chapitres, sources, limites et crédits, tags, sous-titres .srt, commentaire à épingler, date et heure.
Dis-moi honnêtement les trois points les plus faibles. Mets à jour la ligne de cette vidéo dans LISTE_VIDEOS.md, puis commit et push.

J'autorise plusieurs agents en parallèle (Workflow). Ne me pose une question que si tu es bloqué."""

HUM = """- Commence par me donner un message WhatsApp court : {qui} Avec son accord écrit pour YouTube.
- Continue le travail en attendant et laisse la place prête. Sans réponse au moment du rendu, livre sans.
- Un enregistrement trouvé en ligne n'entre dans le montage que si sa licence le permet. Attention à CC BY-SA : l'associer à une vidéo peut obliger à partager toute la vidéo sous cette licence."""

V = [
dict(n=23, date="Sam 6 mars", jour="samedi 6 mars 2027", cle="ghana", dossier="C23_ghana_benin", etat="à lancer",
 titre="Pourquoi le Ghana et le Bénin portent le nom d'un royaume étranger ?",
 note="Ce jour-là, le Ghana fête les 70 ans de son indépendance : la date ne bouge pas.",
 but="""Le spectateur doit finir en se disant : « Un nom de pays ne dit pas toujours où tu es. Il dit parfois ce que tu veux devenir. »
C'est une enquête sur deux étiquettes posées loin de leur origine, pas un cours sur les empires.
Public : les Français d'abord, puis le Bénin, le Ghana et toute l'Afrique francophone. Ton de fête et de respect, jamais moqueur.""",
 ouv="""- 0 à 4 s : l'étiquette GHANA se décolle du pays et file vers le nord-ouest. « Le Ghana porte le nom d'un empire… qui n'était pas au Ghana. »
- 4 à 9 s : la preuve entourée, le débat du parlement de Londres, 11 décembre 1956 : « an ancient kingdom, in what is now French territory ».
- 9 à 13 s : même surprise pour le Bénin : le royaume des célèbres bronzes était au Nigeria.
- 13 à 17 s : la question du titre.
- 17 à 23 s : ce qu'on croit : une erreur de carte. Ce qui casse l'idée : des députés en ont débattu, et l'un d'eux a protesté.
- 23 à 30 s : une seule promesse : « Sous le nom Bénin, il y a un vieux décret français. Sa date change tout. » Rappelle-la une fois avant de la payer.
- 30 à 45 s : le jeu commence : pose toi-même l'étiquette GHANA au bon endroit sur une carte muette.""",
 plan="""1. La mesure : distance entre le Ghana d'aujourd'hui et l'ancien empire (sud de la Mauritanie, ouest du Mali). « Notre calcul ».
2. Le vrai Ghana, en 60 secondes au plus : « ghana » était le titre du roi, et sa capitale n'est toujours pas identifiée avec certitude. Le dossier s'y attarde trop : c'est là que les gens partent.
3. La dispute, une seule scène avec des personnages, avant 3 min 30 : le député Braimah demande pourquoi prendre le nom d'une nation vaincue. On vote.
4. Pourquoi ce nom : Nkrumah, « non par romantisme, mais comme une inspiration pour l'avenir ».
5. Changement de forme, le deuxième trou : le Dahomey devient Bénin en 1975. Le spectateur parie sur la raison.
6. Après 70 %, le retournement : le mot Bénin était déjà là en 1893.
7. Contre-exemple court : le Mali, lui, est bien sur une partie de son ancien empire.
8. La réponse en deux phrases, les étiquettes reviennent, une question simple.""",
 fort="« Le nom sous le nom » : trois étiquettes collées l'une sur l'autre. On soulève BÉNIN 1975, dessous DAHOMEY 1894, dessous BÉNIN 1893. Silence, puis le vrai document.",
 faits="""Relus à la source le 28 décembre 2026 :
- Débat britannique du 11 décembre 1956 : nom choisi « in accordance with local wishes », royaume « in what is now French territory south of the Sahara » (api.parliament.uk/historic-hansard).
- « La colonie du Bénin est créée par décret du 10 mars 1893, avant d'être étendue et organisée, en 1894, sous le nom de Dahomey » (Digithèque MJP, mjp.univ-perp.fr/constit/bj1841.htm ; Journal officiel du 17 mars 1893, p. 1378).
- Boycott du 3 août 1956 et phrase de Braimah : MyJoyOnline, 3 août 2020, d'après un livre.
Pièges à corriger avant la voix :
- « Royaume étranger » : le nom Bénin est passé par le golfe du Bénin. Le dire, sinon le titre semble trompeur.
- Deux raisons existent pour 1975 : un nom plus large que celui d'un seul royaume, et la gloire de l'Afrique d'avant la colonisation. Montrer les deux, n'en choisir aucune.
- Phrase de Braimah : « selon un livre qui cite les débats ». Ne pas reprendre comme vraie sa version, le Songhaï vainqueur du Ghana.
- Le lien entre les Akan et l'ancien Ghana : « ils pensaient que », jamais un fait.
- Essaie d'ouvrir le Journal officiel sur Gallica et l'ordonnance de 1975.
- Ne raconte pas la Guinée, le Cameroun ni le Gabon : c'est la vidéo du 20 mars.""",
 qui="une personne du Bénin ou du Ghana dit le nom de son pays, puis en une phrase ce que ce nom représente pour elle.",
 regard="Un regard béninois ou ghanéen exigeant : fierté, mots justes, clichés.",
 mini="""A. Un vrai timbre : des timbres de la Côte-de-l'Or auraient été réimprimés « GHANA » pour l'indépendance de 1957 (à vérifier, avec les droits). Un nom posé sur un autre : exactement notre sujet.
B. Une vraie photo du Ghana, énorme et reconnaissable, avec une étiquette qui n'est pas à sa place : « PAS LÀ ! ».
C. Un vrai bronze du royaume du Bénin libre de droits, avec l'étiquette « NIGERIA »."""),

dict(n=24, date="Mer 10 mars", jour="mercredi 10 mars 2027", cle="gares", dossier="C24_gares", etat="faite, dans le Kit",
 titre="Pourquoi les gares françaises mentaient sur l'heure ?",
 note="La date est exacte : l'écart disparaît dans la nuit du 10 au 11 mars 1911. Elle ne bouge pas.",
 but="""Le spectateur doit finir en se disant : « La gare mentait. Mais elle t'attendait. »
C'est une histoire de voyageur pressé, pas un cours sur les fuseaux horaires.
Public : tous ceux qui ont déjà couru pour un train. Point faible connu : rien ne prouve que les gens cherchent ce sujet. Le clic dépend donc surtout de la miniature et du mot « mentaient ».""",
 ouv="""- 0 à 5 s : tu cours vers une vieille gare. Dehors, 8 h 02. Tu passes la porte : 7 h 57.
- 5 à 11 s : la preuve entourée, un guide de voyage de 1907 : cinq minutes d'écart, exprès.
- 11 à 14 s : la question du titre.
- 14 à 21 s : « Ton train est à huit heures. Raté, ou pas ? Décide maintenant. »
- 21 à 30 s : une seule promesse : « Le jour où la France arrête, elle vote une loi où il manque un mot. Tu vas le trouver. »
- 30 à 45 s : première réponse : non, tu n'as pas raté ton train. Et le mensonge était imprimé dans le guide.
La vidéo 20 montrait déjà deux horloges identiques : ici, on suit UN voyageur, UN billet et UNE porte.""",
 plan="""1. La règle du quai : seule l'heure de l'intérieur commande le départ.
2. Avant : chaque ville a son midi. 50 secondes au plus, carte animée. C'est le premier endroit où les gens partent.
3. Trois heures sur le même trottoir, à Brest : la ville, Paris, le quai. Le spectateur choisit la bonne.
4. La raison donnée à l'époque : « donner des jambes aux voyageurs attardés ». Lien avec toi : ton réveil avancé de cinq minutes.
5. Le retournement drôle : cinq minutes de moins que Paris, c'est presque l'heure du méridien de Rouen. Même à Marseille.
6. La loi du 9 mars 1911 : le jeu du mot absent. La réponse est Greenwich.
7. Après 70 %, la nuit où tout s'aligne (moment fort).
8. Aujourd'hui, c'est l'inverse : on rejoue l'ouverture avec les règles du TGV. Cette fois, il est parti.""",
 fort="La nuit du 10 au 11 mars 1911 : dehors on recule de 9 minutes, dedans de 4 seulement. 9 moins 4 égale 5, l'écart disparaît. Musique coupée, un tic par minute.",
 faits="""Relu le 28 décembre 2026 : SNCF Connect écrit « jusqu'à 2 minutes avant le départ » pour le TGV INOUI. À relire la semaine de la fabrication.
Refaits par le calcul : Rouen est à environ 1 degré 15 à l'ouest de Paris, soit 5 minutes ; quand il est midi à Paris, il est environ 11 h 33 à Brest et 12 h 20 à Nice.
Sources principales, à rouvrir dans un navigateur : l'Annuaire Marchal de 1907, p. 1025 et 1026 (ekeving.se), et Lucien Baillaud, « Les chemins de fer et l'heure légale », 2006 (journals.openedition.org/rhcf/416). Je n'ai pas pu les rouvrir aujourd'hui.
Pièges à corriger avant la voix :
- « Mentaient » : l'écart était connu et imprimé. Le dire dans la première minute.
- Le mot Greenwich est absent de la loi, mais son titre parle des fuseaux horaires. Ne jamais dire que la loi cache tout.
- Brest et Nice : écrire « notre calcul » à l'écran, ce ne sont pas des relevés d'époque.
- « Le méridien de Rouen », jamais « une heure calculée à Rouen ».
- Une autre source donne la nuit du 18 au 19 mars. Suivre les textes officiels et essayer d'ouvrir le Journal officiel sur Gallica.
- Personne ne sait qui a eu l'idée : le dire, ne pas promettre de coupable.
- La gare de l'ouverture est une reconstitution : l'écrire.
- Aucune horloge à l'écran ne doit contredire la voix : contrôler chaque cadran, image par image.""",
 qui="un cheminot, un ancien chef de gare ou un proche raconte en une phrase le train qu'il a raté de peu. Demande-moi aussi une photo d'une vieille horloge de gare près de chez moi, sans visage.",
 regard="Un passionné de trains très pointilleux : dates, gares, vocabulaire.",
 mini="""A. Une vraie horloge de gare ancienne, énorme, à qui il manque une part de cinq minutes, comme une tarte. « 5 MIN CACHÉES ».
B. Un vrai billet de train ancien en carton, énorme, avec « RATÉ ? ».
C. Une vraie porte de gare ancienne avec une seule horloge au-dessus et une étiquette « FAUX »."""),

dict(n=25, date="Sam 13 mars", jour="samedi 13 mars 2027", cle="nice", dossier="C25_nice", etat="à lancer",
 titre="Pourquoi Nice est devenue française ?",
 note="Deux vidéos sur ce sujet ont bien marché, mais plusieurs petites chaînes ont échoué : l'ouverture et la miniature décident de tout.",
 but="""Le spectateur doit finir en se disant : « On leur a demandé leur avis… une fois le traité signé. »
C'est l'histoire d'un échange entre deux souverains, vue depuis la rue d'une ville.
Public : les Français, surtout ceux qui ont de la famille italienne ou des vacances sur la Côte d'Azur.""",
 ouv="""- 0 à 4 s : « Garibaldi, le héros de l'Italie, est né à Nice. Et ce jour-là, en 1807… Nice était française ! »
- 4 à 9 s : la preuve entourée : un vrai document sur sa naissance, ou une vraie carte de l'époque.
- 9 à 12 s : la question du titre.
- 12 à 18 s : ce qu'on croit : la France a pris Nice par la guerre, ou les habitants l'ont demandé.
- 18 à 25 s : ce qui casse l'idée : l'armée française se battait POUR l'Italie, et le traité est signé avant le vote.
- 25 à 30 s : une seule promesse : « Il y a un chiffre énorme dans ce vote : 99 %. Tu vas voir ce qu'il cache. »
- 30 à 45 s : le jeu : une année s'affiche, tu réponds « France » ou « pas France ». 1800, 1820, 1861.
Si la naissance de Garibaldi en ville française n'a pas deux sources sérieuses, trouve une autre ouverture aussi forte.""",
 plan="""1. La ville qui change de camp : résultat du jeu. Elle n'est pas « devenue », elle est REdevenue française.
2. Le marché : à Plombières, en 1858, Napoléon III promet son armée au royaume de Piémont-Sardaigne contre l'Autriche. Une seule scène, comme une négociation.
3. La guerre, 30 secondes : pas de liste de batailles.
4. Changement de forme : le vote. Le spectateur reçoit son bulletin, puis découvre la date du traité.
5. Le 99 % ouvert en deux : la part des votants, puis la part des inscrits.
6. Les deux avis sur ce vote : adhésion réelle, ou vote sous pression. Montrer les deux.
7. Après 70 %, la vraie réponse : un échange. Garibaldi fait l'Italie… et perd sa ville.
8. Le bout oublié : Tende et La Brigue, françaises seulement en 1947.
9. La réponse en deux phrases, retour à la plaque de rue de l'ouverture.""",
 fort="Le marché sur une vraie carte ancienne : l'armée française glisse vers l'Italie et, au même rythme, Nice et la Savoie glissent vers la France.",
 faits="""ATTENTION : ce dossier est le moins solide de la liste, surtout Wikipédia et Herodote. Commence par une vraie enquête et rends-moi une note. Sous 65/100, arrête et propose deux autres sujets.
Chiffres du comté de Nice à retrouver chez un historien : 30 712 inscrits, 25 743 oui, 160 non, 30 nuls, 4 779 abstentions. L'addition tombe juste : environ 99 % des votants, mais environ 84 % des inscrits.
Pistes : Henri Courrière, Cahiers de la Méditerranée ; Paul Guichonnet ; archives des Alpes-Maritimes ; dossier de l'académie de Nice (de nouveau ouvert après le 4 janvier).
Pièges à corriger avant la voix :
- En mars 1860, le royaume d'Italie n'existe pas encore : dire « royaume de Piémont-Sardaigne ».
- La fraude est une accusation, pas un fait établi. Donner les deux avis, sans trancher.
- Montrer la date du traité (24 mars 1860) et celles du vote (15 et 16 avril).
- La date de prise de possession varie selon les sources (12 ou 14 juin) : s'en passer.
- Aucun parti pris sur les revendications d'aujourd'hui, aucune moquerie.
- La vidéo sur Paris (10 février) parle déjà de 1860 : ne pas refaire la même ouverture ni les mêmes plans.""",
 qui="une personne de Nice lit une plaque de rue en niçois, puis dit si dans sa famille on se sentait plutôt d'ici ou d'Italie.",
 regard="Un Niçois et un Italien, tous les deux exigeants : langue, fierté, histoire.",
 mini="""A. Une vraie chaise bleue de la Promenade des Anglais, énorme, avec une vraie étiquette de prix : « ÉCHANGÉE ».
B. Une vraie plaque de rue en deux langues, énorme, avec un mot qui étonne.
C. Un bulletin « OUI » énorme, inspiré d'un vrai bulletin de 1860, avec « 99 % ».
Pas de « ITALIE ? » : ce serait la copie de la miniature Madagascar (« ASIE ? »), sortie deux semaines plus tôt."""),

dict(n=26, date="Mer 17 mars", jour="mercredi 17 mars 2027", cle="chocolatine", dossier="C26_chocolatine", etat="à lancer",
 titre="Pourquoi le Sud-Ouest dit chocolatine, et pas le reste de la France ?",
 note="""C'est notre essai « opinion impopulaire, mais prouvée ». L'opinion : les deux camps ont tort de croire qu'il existe un seul bon mot. On la prouve, sans se moquer d'aucun camp. Les notes de départ (78 pour les faits, 74 pour le clic) n'ont pas été relues par le cabinet : refais-les. Sous 65, arrête et dis-le-moi.""",
 but="""Le spectateur doit finir en se disant : « Avant d'être une viennoiserie du Sud-Ouest, chocolatine était un bonbon parisien. »
C'est l'enquête d'un mot qui disparaît puis revient, pas un énième match « on dit comment ? ».
Public : toute la France, puis le Québec, la Belgique et la Suisse. Aucun accent imité, aucune moquerie.""",
 ouv="""- 0 à 3 s : la viennoiserie énorme, seule. « Dis son nom à voix haute. »
- 3 à 9 s : la preuve entourée : dans un journal de 1853, un confiseur de Paris vend des « chocolatines ».
- 9 à 13 s : la question du titre.
- 13 à 19 s : ce qu'on croit : un vieux mot du Sud-Ouest, ou un reste des Anglais en Aquitaine.
- 19 à 26 s : ce qui casse l'idée : en 1853, ce mot n'est pas une viennoiserie. C'est un bonbon.
- 26 à 30 s : une seule promesse : « Et l'endroit où ce mot gagne le plus largement n'est pas en France. »
- 30 à 45 s : le jeu : devine la frontière sur une carte muette avant qu'elle s'allume.""",
 plan="""1. La carte se remplit : il n'y a pas deux camps. Petit pain au Nord et en Alsace, croissant au chocolat dans l'Est, couque en Belgique.
2. La légende anglaise, testée par les dates : Bordeaux quitte la couronne anglaise en 1453, avant l'arrivée du chocolat en Europe.
3. Le bonbon de 1853, vendu par Perron, rue Vivienne, dans toute la France. Le mot n'avait pas de région.
4. Changement de forme : le même mot devient un médicament à la quinine pour enfants, contre le paludisme. Puis il disparaît.
5. Le débat jusqu'à l'Assemblée : l'amendement de mai 2018, rejeté. Une scène, 30 secondes, aucun parti pris.
6. Après 70 %, la réponse : le mot revient du côté de Bordeaux, pour la viennoiserie, quand elle se répand. Le reste de la France dit déjà autre chose. Pourquoi là ? Dire franchement ce qu'on ne sait pas.
7. Le Québec paie la promesse, puis l'opinion : aucun camp n'a le seul vrai mot. Retour à la viennoiserie : « Et toi, tu dis quoi ? »""",
 fort="La même étiquette « chocolatine » se décolle du bonbon, se colle sur la boîte de médicament, tombe dans le noir, puis se repose sur la viennoiserie.",
 faits="""Relus le 30 décembre 2026 :
- André Thibault (francaisdenosregions.com, 13 janvier 2017) : publicité Perron du Journal des débats, 15 novembre 1853 ; le bonbon entre dans le Larousse du XIXe siècle ; médicament à la quinine, attesté en 1906 ; le sens disparaît vers la Seconde Guerre mondiale ; au Québec, le mot n'apparaît pas avant 1988 et atteint 90 % par endroits.
- Mathieu Avanzi (1er septembre 2016) : enquête de plus de 10 000 réponses, avec cartes. Des volontaires en ligne, pas un sondage représentatif.
- Public Sénat (27 mai 2018) : amendement « chocolatine » rejeté.
- Wiktionnaire : des « chocolatines » vendues avec petits pains et croissants dans Le Courrier français du Sud-Ouest, édition Bordeaux, 18 et 19 mai 1946.
Pièges à corriger avant la voix :
- Ifop 2019 (84 % pain au chocolat, 16 % chocolatine) : rapport PAS lu, le site n'a pas répondu. À lire avant de citer un seul chiffre. 16 % est national, jamais « 16 % du Sud-Ouest ».
- Jamais « le Sud-Ouest est seul » : le Québec le dit aussi.
- Ne pas dire que la viennoiserie descend du bonbon : Thibault pense qu'il n'y a peut-être aucun lien. Le mot a pu être formé deux fois (chocolat + -ine, comme amandine).
- Première trace de la viennoiserie : Thibault écrit 1960, le Wiktionnaire cite 1946. Remonter au journal. Dire « la plus ancienne trace trouvée », jamais « l'invention du mot ».
- L'enseigne bordelaise de 1790 : personne ne sait ce que le mot y désignait. La citer honnêtement ou pas du tout.
- Pistes allemande (Schokoladencroissant) et gasconne (chocolatina) : hypothèses. Légende anglaise : trouver une source qui la raconte.
- La vidéo « septante » (20 février) utilise aussi les cartes d'Avanzi : autre mise en scène. Demander l'accord avant de montrer une carte entière, ou la refaire en citant la source.""",
 qui="deux personnes, une du Sud-Ouest et une d'une autre région (ou du Québec), disent en une phrase comment elles commandent cette viennoiserie.",
 regard="Un regard exigeant du Sud-Ouest, puis un regard québécois : clichés, moqueries, mots justes.",
 mini="""A. La viennoiserie énorme, une vraie étiquette de boulangerie plantée dedans avec « CHOCOLATINE » barré d'un trait.
B. La viennoiserie cassée en deux, chocolat visible, une moitié par camp, avec « FAUX ? ».
C. Un vrai bonbon au chocolat ancien à côté de la viennoiserie, même étiquette sur les deux.
Pas de « 16 % » tant que le rapport Ifop n'est pas lu. Pas de carte de France : déjà beaucoup vue sur ce sujet."""),

dict(n=27, date="Sam 20 mars", jour="samedi 20 mars 2027", cle="guinee", dossier="C27_guinee", etat="à lancer",
 titre="Guinée, Cameroun, Gabon : d'où viennent vraiment ces noms ?",
 note="C'est la version longue de notre vidéo Guinée du 28 mai 2025 (2 084 vues, 5,9 % de clics). L'ancienne reste en ligne : nouvelle question, nouvelles images.",
 but="""Le spectateur doit finir en se disant : « Un pays entier porte le nom d'une petite bête trouvée dans un fleuve. »
C'est une enquête par objets, pas une liste d'étymologies. Chaque nom est un regard venu de la mer, et des peuples vivaient déjà là avec leurs propres noms : le montrer.
Public : la France, le Cameroun, le Gabon, la Guinée et tous ceux qui aiment les cartes.""",
 ouv="""- 0 à 4 s : trois vrais objets, sans un mot : une crevette, un manteau à capuche, une question. « Derrière chacun, il y a un pays. »
- 4 à 9 s : la preuve entourée : une vraie carte ancienne où se lit le nom du fleuve, le « Rio dos Camarões ».
- 9 à 13 s : la question du titre.
- 13 à 18 s : ce qu'on croit : les pays ont choisi leur nom, ou il vient d'une langue locale.
- 18 à 25 s : ce qui casse l'idée : des marins ont nommé ce qu'ils voyaient depuis leur bateau.
- 25 à 30 s : une seule promesse : « Et pour la Guinée, personne n'est d'accord. Tu vas choisir ton camp. »
- 30 à 45 s : le jeu : relie chaque objet à son pays avant la réponse.""",
 plan="""1. Le Cameroun et la crevette. Le détail qui étonne : l'animal exact.
2. Le Gabon et le manteau : le spectateur cherche la forme sur la vraie côte, avant de voir le tracé.
3. Le retournement : le fleuve avait déjà un nom. Qui vivait là, et comment l'appelait-on ? Une seule scène, avec une source solide.
4. Changement de forme : la Sierra Leone, 40 secondes. Des lions… ou le bruit de l'orage ? Seulement si les sources tiennent.
5. Pourquoi les noms sont restés : cartes copiées, puis colonies, puis pays indépendants. C'est la vraie question, celle que les autres vidéos sautent.
6. Après 70 %, la Guinée : deux pistes à égalité, un mot berbère ou la ville de Djenné. Le spectateur vote.
7. La réponse en deux phrases, retour aux trois objets, qui ont maintenant un nom.""",
 fort="Les objets glissent sur une vraie carte ancienne libre de droits, se posent sur la côte et deviennent des mots.",
 faits="""ATTENTION : ce dossier de départ repose presque seulement sur Wikipédia. Trouve une source d'historien ou de dictionnaire sérieux pour CHAQUE nom avant d'écrire. Rends-moi une note ; sous 65/100, arrête et propose deux autres sujets.
Relus le 28 décembre 2026, sur Wikipédia seulement, donc à confirmer :
- Cameroun : du « Rio dos Camarões », la rivière des crevettes, nom donné au fleuve Wouri. L'animal serait une « crevette fantôme », pas une crevette de supermarché : l'écrire si l'image montre autre chose.
- Gabon : du portugais « gabão », un manteau à capuche, pour la forme de l'estuaire du Komo.
- Guinée : le mot serait passé par le portugais depuis un terme berbère ; la piste de Djenné existe aussi.
Pièges à corriger avant la voix :
- Ne jamais dire « les marins ont inventé tous ces noms ».
- Des sens anciens du mot Guinée parlent de couleur de peau : le dire sobrement, avec la source, sans en faire un effet.
- Ne pas traiter ces côtes comme vides, ni faire des navigateurs des héros.
- Ne raconte ni le Ghana ni le Bénin (vidéo du 6 mars). Regarde sa construction pour ne pas refaire les étiquettes qui se décollent.
- Une vidéo sur tous les noms de pays d'Afrique a déjà bien marché : trois noms racontés en profondeur, pas un catalogue.""",
 qui="une personne du Cameroun, du Gabon ou de Guinée dit le nom de son pays et ce qu'on lui a raconté sur son origine.",
 regard="Un regard camerounais, gabonais ou guinéen exigeant : respect, mots justes, clichés.",
 mini="""A. Une vraie crevette énorme sur fond uni, avec « UN PAYS ? » ou « C'EST UN PAYS ».
B. La crevette posée sur une vraie carte ancienne, le mot CAMEROUN à demi caché.
C. Un vrai vieux manteau à capuche dont la forme répond à celle de la côte."""),

dict(n=30, date="Mer 31 mars", jour="mercredi 31 mars 2027", cle="ognon", dossier="C30_ognon", etat="à lancer",
 titre="Ces fautes d'orthographe qui n'en sont plus depuis 1990",
 note="""Deuxième essai « opinion impopulaire, mais prouvée ». L'opinion : écrire « ognon » n'est pas une faute. Avant de fabriquer, regarde les chiffres de la chocolatine (17 mars) s'ils existent déjà, et dis-moi en trois lignes ce qu'ils changent. Le mot « ognon » n'attire personne dans un titre : le garder pour la miniature et la preuve.""",
 but="""Le spectateur doit finir en se disant : « Mes arrière-arrière-grands-parents pouvaient écrire ognon, et c'est nous qui avons oublié. »
C'est une enquête sur une règle qui change, pas une leçon de grammaire ni un procès des profs.
Public : tous ceux qui ont eu une dictée, en France et en Afrique francophone. Ne jamais se moquer de ceux qui font des fautes, ni de ceux qui y tiennent.""",
 ouv="""- 0 à 3 s : une vraie feuille, le mot « ognon », un stylo rouge qui s'approche. « Faute ? »
- 3 à 9 s : la preuve entourée : le Journal officiel du 6 décembre 1990, « ognon (au lieu de oignon) ».
- 9 à 13 s : la question : comment une faute peut-elle cesser d'en être une ?
- 13 à 19 s : ce qu'on croit : on a simplifié la langue parce que plus personne ne sait écrire.
- 19 à 26 s : ce qui casse l'idée : en 1798, le dictionnaire de l'Académie écrivait déjà « ognon ».
- 26 à 30 s : une seule promesse : « Et pour nénufar, c'est encore pire : l'intrus, c'est le ph. »
- 30 à 45 s : le jeu : cinq mots écrits, tu mets le stylo rouge ou tu passes. Garde ton score.""",
 plan="""1. À quoi sert ce i qu'on ne prononce pas ? Il « mouillait » le g. Montaigne et montagne, roignon et rognon : les autres l'ont perdu, l'oignon l'a gardé.
2. Le va-et-vient d'un seul mot, édition par édition : oignon, ognon en 1798, les deux en 1835 et 1878, oignon en 1935.
3. Changement de forme : 1835, quand « j'avois » est devenu « j'avais ». Chateaubriand approuve, mais continue d'écrire comme avant.
4. 1990 : ce que le texte change vraiment, et ce qu'il ne change pas. Rien n'est obligatoire, les deux formes restent admises.
5. Le camp d'en face, dit honnêtement : un recruteur ou un lecteur verra quand même une faute ; une langue écrite est aussi un héritage.
6. Après 70 %, la vraie réponse avec nénufar : l'Académie l'a toujours écrit avec un f, sauf dans son édition de 1932-1935. L'orthographe est une décision, et on peut la reprendre.
7. Retour au score du jeu, puis à la feuille : le stylo rouge repart sans rien barrer. « Et toi, tu l'écris comment ? »""",
 fort="Le i d'oignon tombe, revient, retombe au fil des vraies pages de dictionnaires qui se tournent, avec l'année qui change.",
 faits="""Relus à la source le 31 décembre 2026 :
- Journal officiel, documents administratifs, 6 décembre 1990 : « ognon (au lieu de oignon) », « nénufar (au lieu de nénuphar) ». Note du même texte : « L'Académie a toujours écrit nénufar, sauf dans la huitième édition (1932-1935). »
- Même document, présentation de Maurice Druon : l'orthographe actuelle « doit rester admise » ; comparaison avec 1835 et anecdote de Chateaubriand.
- Académie française, courrier des internautes : oignon de 1718 à 1762, ognon en 1798, les deux en 1835 et 1878, oignon en 1935, ognon accepté aujourd'hui.
- Académie française : une recommandation, sans caractère impératif.
Pièges à corriger avant la voix :
- Ne jamais dire que « oignon » est devenu faux, ni que la nouvelle orthographe est obligatoire.
- Le Bulletin officiel du 3 mai 2012 dirait qu'on ne peut sanctionner aucune des deux formes : page refusée, PAS lue. À ouvrir avant de le dire. Vérifier aussi les programmes en vigueur.
- « 1835 : les deux formes » : oignon y est l'entrée, avec « quelques-uns écrivent ognon ». Le montrer tel quel.
- Ne pas expliquer pourquoi le ph de nénuphar est arrivé sans une vraie source.
- « L'orthographe difficile est un choix pour trier les gens » : non vérifié, à laisser de côté.
- Tous les mots du jeu doivent être dans le texte de 1990 (exemples lus : charriot, combattivité, évènement, relai, imbécilité).
- Aucun ministre ni parti d'aujourd'hui : la polémique de 2016 en une phrase, pas plus.""",
 qui="une personne raconte en une phrase le mot sur lequel elle fait toujours la faute.",
 regard="Une professeure de français exigeante, attachée à l'orthographe : exactitude, respect, nuance.",
 mini="""A. Un vrai oignon coupé en deux, énorme, barré d'un trait de stylo rouge, avec « SANS I ».
B. Une vraie copie d'écolier, le mot « ognon » entouré, avec « JUSTE ».
C. Un vrai nénuphar et une étiquette « NÉNUFAR » plantée dedans, sans autre mot."""),
]

def complet(v):
    return f"""Fais la vidéo CurioScope numéro {v['n']} : « {v['titre']} », pour le {v['jour']} à 17 h. Je veux un travail d'experts, de l'idée à la miniature et à la rétention.
{v['note']}

# 1. RÉCUPÉRER LE TRAVAIL
{RECUP}
{LIRE}
Dossier du sujet : curioscope/cabinet/sujets/{v['cle']}.json. Dossier à créer : curioscope/{v['dossier']}/.

# 2. LE BUT
{v['but']}

# 3. L'OUVERTURE (45 secondes, 115 à 125 mots)
{v['ouv']}
Interdit dans cette partie : biographie, cours d'histoire, présentation de Lou et Globi.

# 4. LE CHEMIN DE L'ENQUÊTE (améliore-le, mais garde la vraie réponse après 70 %)
{v['plan']}
MOMENT FORT : {v['fort']}

# 5. LES FAITS
{v['faits']}

# 6. LA VOIX HUMAINE (à demander AVANT la voix off)
{HUM.format(qui=v['qui'])}

# 7. LA MINIATURE (autant de soin que la vidéo)
Pistes à départager, ou à battre :
{v['mini']}
{MINI}

# 8. IMAGES, SON, RYTHME
{RYTHME}

# 9. LES CONTRÔLES
{CONTROLE.format(regard=v['regard'])}

# 10. LIVRER
{LIVRER}"""

def libre(quoi, secours, dossier):
    return f"""Choisis avec moi, puis fais {quoi}. Je te joins mes captures ou mes fichiers de YouTube Studio. S'il en manque, demande-les d'abord : vues, clics (CTR), durée regardée et courbe de rétention de chaque vidéo publiée depuis le 26 décembre 2026.

# 1. RÉCUPÉRER LE TRAVAIL
{RECUP}
{LIRE}

# 2. CE QUE DISENT MES CHIFFRES (sans rien fabriquer)
- Classe mes vidéos par vues engagées, clics et minutes regardées. Une vidéo de 3 jours ne se compare pas à une vidéo de 3 semaines.
- Sépare ce qui est prouvé de ce qui est un hasard : sous 100 vues engagées, écris « trop tôt pour conclure ».
- Dis-moi en une phrase POURQUOI la meilleure a marché : le sujet, le titre, la miniature ou l'ouverture ?

# 3. TROIS SUJETS, PAS UN DE PLUS
- Au moins une suite directe de ma meilleure vidéo : même curiosité, autre question. Jamais la même vidéo refaite.
- Pour chacun : ce que les gens tapent sur YouTube, deux réussites et deux échecs de petites chaînes (vues, abonnés, date, lien), deux documents solides, une idée de miniature en une phrase.
- Une note sur 100 : faits, clic, demande, rétention, originalité. Sous 65, on ne fait pas. Ne gonfle rien.
- Dosage : sur 8 vidéos, au moins 3 proches des Français, 2 au plus qui parlent d'abord à un autre public, jamais deux de suite.
- Pas de sujet déjà fait ou déjà prévu dans LISTE_VIDEOS.md.
{secours}
Donne-moi ta recommandation, puis ARRÊTE-TOI et attends mon choix.

# 4. LE DOSSIER, APRÈS MON CHOIX
Crée curioscope/cabinet/sujets/<sujet>.json et le dossier {dossier}. Écris avant tout le reste : la phrase que le spectateur doit retenir, l'ouverture seconde par seconde, une seule promesse, un jeu, un moment fort, les pièges, une voix humaine à demander, trois idées de miniature. Tout doit être différent des deux vidéos précédentes.

# 5. L'OUVERTURE (45 secondes, 115 à 125 mots)
0 à 3 s : l'anomalie, comprise sans le son. 3 à 8 s : la preuve entourée. 8 à 12 s : la question du titre. 12 à 18 s : ce que tout le monde croit. 18 à 25 s : le fait qui le casse. 25 à 30 s : une seule promesse. 30 à 45 s : un geste ou un jeu, et une première petite réponse.
Ensuite : chaque partie donne une petite réponse et ouvre la suivante. La vraie réponse arrive après 70 %.

# 6. LA VOIX HUMAINE (à demander AVANT la voix off)
{HUM.format(qui="une personne concernée par le sujet dit quelques mots ou raconte un souvenir en une phrase.")}

# 7. LA MINIATURE (autant de soin que la vidéo)
{MINI}

# 8. IMAGES, SON, RYTHME
{RYTHME}

# 9. LES CONTRÔLES
{CONTROLE.format(regard="Une personne du pays ou du métier dont on parle : respect, mots justes, clichés.")}

# 10. LIVRER
{LIVRER}"""

SEC = "- Sujet de secours pour cette date : « La France a un jumeau à l'autre bout du monde » (66/100, curioscope/cabinet/sujets/jumeau.json). Seulement si une vraie photo de Nouvelle-Zélande peut passer pour la Bretagne. C'est un jumeau de CLIMAT, hors d'Europe : le dire avant 0:45. Le gagnant change selon les réglages : refaire les calculs et l'afficher.\n"
QUAND = "entre le 17 et le 21 janvier, avec tes chiffres"

out = [dict(n=22, date="Mer 3 mars", titre="Date libre : la suite de ta meilleure vidéo", etat="à lancer " + QUAND + ", ou vers le 20 février",
            prompt=libre("la vidéo CurioScope numéro 22, pour le mercredi 3 mars 2027 à 17 h", SEC, "curioscope/C22_<sujet>/"))]
out += [dict(n=v['n'], date=v['date'], titre=v['titre'], etat=v['etat'], prompt=complet(v)) for v in V]
fin = [out.pop()]  # le 30 passe après les vidéos libres 28 et 29
out.append(dict(n="28 et 29", date="24 et 27 mars", titre="Vidéos libres, choisies avec tes résultats", etat="à lancer " + QUAND,
            prompt=libre("la prochaine vidéo CurioScope libre (numéros 28 et 29, pour les 24 et 27 mars 2027 à 17 h ; prends la première date encore vide)", "", "curioscope/C28_<sujet>/ (ou C29_)")))
out += fin
out = [o for o in out if o['n'] not in FAIT]
if __name__ == "__main__":
    import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
    json.dump(out, open('prompts.json', 'w'), ensure_ascii=False, indent=1)
    open('PROMPTS.md', 'w').write("# Un prompt complet par vidéo (fabriqué par prompts.py)\n\n" + "\n\n".join(
        f"## {o['n']} · {o['date']} · {o['titre']} ({o['etat']})\n\n````\n{o['prompt']}\n````" for o in out) + "\n")
    for o in out: print(o['n'], len(o['prompt']))
