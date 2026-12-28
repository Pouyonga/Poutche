# Fabrique les prompts ciblés, un par vidéo : PROMPTS.md (relecture) et prompts.json (onglet « Prompts » du Kit)
import json
V=[
(13,"Sam 30 janvier","rats","Plus grand que la France et sans rats : pourquoi ?","",
"Dès la première image, un vrai rat, énorme, traité comme un hors-la-loi : ici, en avoir un chez soi est interdit.",
"Un jeu de surveillance : le spectateur doit repérer le rat dans une vraie photo de ferme ou de grange avant la fin du compte à rebours.",
"La grange qui se remplit de rats en papier, puis la même animation avec les vrais chiffres officiels le long de la frontière.",
"Un vrai rat brun photographié et détouré, sur fond uni, avec une étiquette. Piste : ILLÉGAL ICI. Pas de rat mort, pas de poison.",
"La cause est à réécrire : les raisons officielles sont plusieurs, ne pas en garder une seule. L'Alberta agit dès 1950, la Saskatchewan seulement en 1963. Trouver les surfaces officielles avant de garder « plus grand que la France ». La photo de rat du dossier vient de Bogotá : le dire ou la remplacer.",
"Rien à demander, sauf si une photo de grange ou de rat manque."),
(14,"Mer 3 février","noms","Ndiaye, Diarra, Traoré : pourquoi ces noms sont partout ?","Elle doit sortir avant le Ramadan (vers le 8 février).",
"Une vraie liste officielle de députés du Sénégal, le même nom de famille surligné encore et encore, avec un compteur.",
"Le spectateur cherche son propre nom, ou celui d'un ami, dans un tableau de correspondances entre deux pays.",
"Deux vraies listes, Dakar et Bamako : les étiquettes se détachent, se retournent et montrent le nom équivalent de l'autre côté.",
"De vraies étiquettes de nom photographiées, toutes identiques (NDIAYE, NDIAYE, NDIAYE). Pas de carte découpée si la photo suffit.",
"La cause du grand nombre de Ndiaye n'est pas prouvée : le dire à l'écran. Ne jamais dire qu'une frontière change un nom. Noms de famille seuls, jamais de personne privée. Ton de respect : ce sont des familles vivantes.",
"La vraie voix d'une personne sénégalaise ou malienne qui dit son nom et le salut lié à son nom. Prépare-moi un message WhatsApp court, avec demande d'accord, AVANT la voix."),
(15,"Sam 6 février","gauche","En 1912, on a voulu faire rouler la France à gauche : pourquoi ?","",
"La vraie page de 1912 qui dit de prendre à gauche, surlignée : on croit lire une loi anglaise, elle est française.",
"Le spectateur prend le volant : assis à droite, derrière une charrette, il doit dire quand il peut doubler.",
"On ne déplace pas le volant, on déplace la route entière sous la voiture.",
"Un vrai volant ou une vraie voiture de 1912, photo libre d'un musée ou d'une archive, avec 1 à 3 mots.",
"« A failli » exagère : projet adopté à une voix en commission, refusé en masse par les communes. Dire « la majorité des constructeurs ». Retrouver la page de La Vie automobile de 1910 (p. 250-251) et une deuxième source sur la place du volant. Sans elle, propose-moi le sujet suivant.",
"Rien à demander."),
(16,"Mer 10 février","paris","Tu crois Paris immense ? Pourquoi Toulouse est plus grande","Lis d'abord curioscope/cabinet/rapports/controle_paris_septante_bretagne.md : ce second contrôle passe avant le dossier.",
"Les vraies formes de Paris et de Toulouse, découpées à la même échelle : Paris se pose dans Toulouse, et il reste de la place. Dire « en surface » tout de suite. Ne pas ouvrir sur Arles : une autre vidéo le fait déjà.",
"Combien de fois Paris tient-elle dans Marseille ? Le spectateur parie avant de voir les formes se poser (surfaces officielles à vérifier).",
"L'ancien mur de Thiers se pose sur la limite d'aujourd'hui, et les deux tracés se répondent.",
"Paris découpée en papier, posée à côté de Toulouse, à la même échelle, reconnaissable en une seconde. Piste : SI PETITE ?",
"Ne dis ni « jamais bougé » ni « petites retouches » : environ un quart du Paris actuel a été ajouté après 1860 (bois de Boulogne et de Vincennes, zone autour du mur). La vraie question : pourquoi Paris n'a plus avalé de villes voisines. Le périphérique n'est pas la cause : le mur vient avant. Pour le pourquoi, lire en entier l'historien Bellanger et dire « une explication d'historien », pas « la cause prouvée ». Ne pas aligner les dates du mur vers 1:30. 185 communes de métropole plus grandes que Paris : c'est notre compte, à refaire.",
"Un habitant dont la rue sépare Paris de la banlieue : une photo ou sa voix, avec son accord."),
(17,"Sam 13 février","bretagne","Bretagne, Grande-Bretagne : laquelle a donné son nom à l'autre ?","Lis d'abord curioscope/cabinet/rapports/controle_paris_septante_bretagne.md : ce second contrôle passe avant le dossier.",
"« La première Bretagne n'était pas en France » : l'étiquette quitte la France et se pose sur l'île.",
"Placer trois noms, Armorique, Britannia et Petite Bretagne, sur une carte sans aucun mot.",
"Le nom traverse la Manche avec des bateaux, puis la carte se renomme toute seule.",
"Une étiquette BRETAGNE attachée par une ficelle aux deux terres. Elle ne donne pas la réponse.",
"La fuite devant les Saxons est l'explication classique, mais une historienne doute d'une migration de masse : donner les deux avis, sans nier les arrivées. Trouver une source solide sur « Grande ». « Grande » ne veut pas dire « glorieuse ». Éviter l'ADN et la Loire-Atlantique. D'autres vidéos sur des noms de pays suivent (Ghana et Bénin, puis Guinée) : garder une construction bien à elle.",
"Un Breton qui lit un nom de lieu. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(18,"Mer 17 février","youtube_pays","Groenland oui, Monaco non : où peut-on monétiser sa chaîne YouTube ?","Une seule vidéo de ce genre : on parle de la carte du monde, pas de gagner de l'argent sur YouTube.",
"La vraie liste officielle de YouTube, posée sur une carte : le Groenland y est, Monaco n'y est pas.",
"Oui ou non ? Le spectateur devine, pays par pays, si une chaîne basée là-bas peut s'inscrire.",
"Les pays absents s'éteignent un par un sur la carte, avec un compteur jusqu'à 87.",
"Une carte en papier avec deux étiquettes, OUI et NON. Pas de billets, pas de bouton YouTube. Ne pas copier « 41 PAYS EXCLUS ».",
"Aucune raison officielle : le dire tôt, séparer faits et hypothèses. Dire « pas dans la liste », jamais « personne n'est payé » : Google affiche des moyens de paiement YouTube pour des pays absents. Recompter la liste la veille. Revérifier le seuil de 8 000 heures du 1er février. Russie, Chine et Iran : autres histoires. Ne pas expliquer comment tricher sur son pays.",
"La vraie voix d'une personne qui crée des vidéos à Abidjan, Douala, Cotonou, Lomé ou Port-au-Prince. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(19,"Sam 20 février","septante","Pourquoi tu dis soixante-dix, et pas septante ?","Lis d'abord curioscope/cabinet/rapports/controle_paris_septante_bretagne.md : ce second contrôle passe avant le dossier.",
"Une surprise française : en 1945, l'école conseillait encore « septante » pour apprendre à calculer.",
"80 en Belgique : huitante ou quatre-vingts ? Le spectateur parie (quatre-vingts).",
"La carte du début du XXe siècle s'allume : on disait « septante » dans tout l'est de la France.",
"Une vraie ardoise d'écolier avec 70 = ?",
"Texte de 1945 introuvable : le citer d'après le linguiste Mathieu Avanzi et l'Académie, ne pas le montrer comme lu. Au Moyen Âge, « septante » était minoritaire (environ 10 %) : ne pas dire que les deux vivaient à égalité, ni que la France l'a « abandonné ». Vaugelas ne décide pas seul. Ajouter le rôle des patois, puis de l'école. Ne pas dire « les Français ont changé » ni « ça vient des Gaulois ». Ouvrir par la France, pas par la Belgique : une autre chaîne a presque le même titre.",
"Un Belge, un Suisse et un Français lisent le nombre 97. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(20,"Mer 24 février","japon","Pourquoi le Japon a deux électricités ?","",
"Une même ville, une même rivière : d'un côté du pont l'électricité n'est plus la même.",
"Le spectateur vérifie chez lui : lire la petite étiquette d'un chargeur et trouver le « 50/60 Hz ».",
"Deux horloges identiques partent ensemble, une sur chaque rive, et ne donnent plus la même heure.",
"Une vraie prise, une vraie étiquette de chargeur ou une vraie horloge, photographiée de près, coupée en deux.",
"Couper la phrase de fin qui annonce une autre vidéo. L'expérience des horloges dépend du type d'horloge : le dire. Vérifier chaque chiffre sur les coupures de 2011.",
"Demande-moi une photo nette de l'étiquette d'un chargeur, prise avec mon téléphone (numéro de série caché)."),
(21,"Sam 27 février","madagascar","Madagascar est en Afrique. Sa langue, d'Asie. Pourquoi ?","",
"On compte jusqu'à cinq dans deux langues séparées par un océan, et cela se ressemble.",
"Le spectateur doit reconnaître des mots malgaches parmi des mots d'Asie et d'Afrique.",
"L'île s'allume village par village quand un mot se répand, puis d'autres mots arrivent d'Afrique sans éteindre les premiers.",
"Une vraie photo qui étonne (pirogue à balancier, rizière de Madagascar que l'on croit en Asie), avec 1 à 3 mots.",
"« 30 femmes » est le milieu d'une fourchette de 3 à 746 : montrer la fourchette. Donner les deux avis sur l'arrivée. Recouper les nombres en maanyan de l'ouverture. Ne jamais dire que les Malgaches « ne sont pas africains ».",
"Une vraie voix malgache qui compte jusqu'à cinq et dit 6 mots. Prépare-moi un message court, avec demande d'accord, AVANT la voix. Si je ne trouve personne, cherche un enregistrement libre."),
(22,"Mer 3 mars","jumeau","La France a un jumeau à l'autre bout du monde","ATTENTION, le 3 mars est une date LIBRE et ce sujet n'est que le secours. Avant de fabriquer, demande-moi les captures de YouTube Studio et propose-moi la suite de la vidéo qui a le mieux marché. Fais le jumeau seulement si je le choisis et si une vraie photo convient pour la miniature.",
"Une côte que l'on croit bretonne, puis le nom du vrai pays.",
"Trois paires de photos : France, ou l'autre bout du monde ?",
"Deux cartes de France avec le même calcul, à trente ans d'écart : le jumeau a bougé.",
"Une vraie photo d'un paysage que tout le monde prendrait pour la France. Piste : PAS EN FRANCE.",
"Le gagnant change selon les seuils choisis : le dire clairement, ou changer la question du titre. Refaire tourner les calculs du dossier avant d'écrire.",
"Rien à demander, sauf une photo de côte française si elle manque pour le jeu."),
(23,"Sam 6 mars","ghana","Pourquoi le Ghana et le Bénin portent le nom d'un royaume étranger ?","Ce jour-là, le Ghana fête les 70 ans de son indépendance : la date ne bouge pas.",
"Le nom GHANA se décolle du pays et part vers le nord-ouest, là où était le vrai empire.",
"Le spectateur pose lui-même le nom au bon endroit sur la carte.",
"Le nom sous le nom : trois étiquettes collées l'une sur l'autre, que l'on soulève.",
"Une vraie photo (timbre, pièce ou affiche de l'indépendance) avec une étiquette qui n'est pas à sa place.",
"Couper la phrase de fin qui annonce une autre vidéo. Ton de respect pour une fête nationale. Dire ce qui est choix politique et ce qui est légende.",
"Une vraie voix ghanéenne ou béninoise qui dit le nom de son pays et ce qu'il représente. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(24,"Mer 10 mars","gares","Pourquoi les gares françaises mentaient sur l'heure ?","La date est exacte : nuit du 10 au 11 mars 1911. Elle ne bouge pas.",
"Deux horloges de la même gare, dehors et dedans, qui ne donnent pas la même heure.",
"Le spectateur a un train à prendre : court-il, ou a-t-il le temps ?",
"La nuit où deux aiguilles reculent et tombent enfin d'accord.",
"Une vraie horloge de gare ancienne, énorme, un peu usée, avec un détail impossible.",
"Vérifier dans les textes officiels les minutes exactes de chaque heure avant l'animation. Aucune horloge à l'écran ne doit contredire la voix.",
"Demande-moi une photo d'une horloge de gare près de chez moi, sans visage."),
(25,"Sam 13 mars","nice","Pourquoi Nice est devenue française ?","Deux vidéos de chaînes moyennes ont marché, mais les petites chaînes ont échoué sur ce sujet : l'ouverture et la miniature décident de tout.",
"Garibaldi, le héros qui a fait l'Italie, est né… à Nice. Et c'est en faisant l'Italie que sa ville devient française.",
"Italienne ou française ? Des noms de rues et de plats de Nice : le spectateur parie.",
"Le marché sur une vraie carte : l'armée française part vers l'Italie, et Nice et la Savoie glissent vers la France.",
"Une vraie plaque de rue de Nice en deux langues, ou une vraie photo de Nice avec l'étiquette ITALIE ? en papier. Une seule idée, 0 à 3 mots.",
"Dire « royaume de Piémont-Sardaigne » : l'Italie n'existe pas encore en mars 1860. Traité signé avant le vote : le montrer. 99 % des votants, mais environ 84 % des inscrits. La fraude est une accusation : donner les deux avis. Relire les chiffres chez un historien. La vidéo de Paris (10 février) parle déjà de 1860 : ne pas refaire la même ouverture.",
"Une personne de Nice qui lit une plaque de rue en niçois. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(26,"Mer 17 mars","turc","Kuaför : pourquoi la Turquie a gardé ce mot français ?","Sujet provisoire : si une vidéo récente a bien marché, propose-moi d'abord sa suite.",
"Le spectateur lit une vraie enseigne à voix haute et entend un mot français.",
"Cinq enseignes turques à deviner à l'oreille.",
"Deux portes : l'une chasse des mots, l'autre est restée grande ouverte.",
"Une vraie enseigne KUAFÖR photographiée dans la rue, un peu usée.",
"Le mot est attesté en 1929, la chasse aux mots commence en 1932 : ne pas dire qu'il a « survécu ». « Kuaför nommait autre chose que berber » est contredit par le dictionnaire officiel.",
"Une vraie voix turque pour cinq mots. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(27,"Sam 20 mars","guinee","Guinée, Cameroun, Gabon : d'où viennent vraiment ces noms ?","C'est la version longue de notre vidéo Guinée de 2025, qui reste en ligne : nouvelle question, nouvelles images. Si la vidéo Ghana et Bénin n'a pas marché au bout de 7 jours, dis-le moi et propose de la reculer.",
"Trois objets sans aucun mot : des crevettes, un manteau, un lion. Trois pays se cachent derrière.",
"Associer chaque objet au bon pays avant la réponse.",
"Les objets glissent sur la côte et deviennent les noms, sur une vraie carte ancienne libre de droits.",
"Une vraie crevette énorme posée sur une carte du Cameroun, avec 1 à 3 mots.",
"L'origine de « Guinée » est discutée (mot berbère ou ville de Djenné) : la garder pour la fin et montrer les deux pistes. Ne jamais dire « les marins ont inventé tous ces noms ». Trouver une source d'historien pour chaque nom. Ne raconter ni le Ghana ni le Bénin.",
"La vraie voix d'une personne du Cameroun, du Gabon ou de Guinée qui dit le nom de son pays. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
]
DEB="git fetch origin claude/tender-brahmagupta-7qkdwk && git merge --no-edit FETCH_HEAD\ngit fetch origin claude/sharp-pascal-m6r348 && git merge --no-edit FETCH_HEAD"
REG="""MINIATURE, règles de la chaîne : police curioscope/polices/Bricolage-800-etroit.ttf (jamais Anton), étiquette jaune ou crème penchée, 0 à 3 mots, 3 éléments au plus, coin bas droit libre pour la durée. Montre la vraie chose dont parle le titre, reconnaissable en une seconde. Avant de me la donner, fais-la juger par l'expert miniatures du cabinet (un agent qui ne l'a pas fabriquée), en tout petit, à côté des trois dernières : donne-moi SA note, pas la tienne."""
def corps(n,avant,ouv,jeu,fort,mini,pieges,hum):
    return f"""Commence par récupérer le travail déjà fait :
{DEB}

Lis en entier curioscope/PROMPT_VIDEO.md et suis ses 7 étapes sans en sauter une, avec les leçons et la règle « ça ne doit pas faire IA ». {avant} Le modèle de fabrication est le dernier dossier terminé dans curioscope/ (sinon C11_riches_ouest/).

CE QUI EST PROPRE À CETTE VIDÉO (des pistes à améliorer, pas des ordres, sauf les pièges)
- Ouverture : {ouv}
- Jeu : {jeu}
- Moment fort : {fort}
- Miniature : {mini} Dessin ou illustration permis s'il ne fait pas IA et donne envie de cliquer. Jamais d'image générée. Une seule miniature, notée sans la gonfler : sous 9/10, recommence.
- Pièges à corriger avant la voix : {pieges}
- Touche humaine : {hum}

{REG}

Vérifie que l'ouverture, le jeu et les couleurs sont différents des deux vidéos précédentes.

J'autorise plusieurs agents en parallèle (Workflow). Une seule prise de voix. Un seul titre. Ne me pose une question que si tu es bloqué.
À la fin, livre tout dans le chat et dans le Kit CurioScope, dis-moi les points faibles, mets la liste à jour et sauvegarde (commit et push)."""
# programmées ou déjà lancées (16 à 20, le 27 décembre) : leur prompt n'est plus montré (relevé du créateur, 27 décembre 2026)
FAIT={13,14,15,16,17,18,19,20}
out=[]
for n,d,cle,t,note,*r in V:
    if n in FAIT: continue
    if n==22: out.append(None); continue   # date libre, prompt plus bas
    p=f"Fais la vidéo CurioScope numéro {n} : « {t} », pour le {d} 2027 à 17 h. Prends le temps qu'il faut : je veux un travail d'experts, de l'idée à la miniature et à la rétention.\n"+(note+"\n" if note else "")+"\n"
    p+=corps(n,f"Le dossier du sujet est curioscope/cabinet/sujets/{cle}.json, et ses corrections obligatoires sont dans curioscope/LISTE_VIDEOS.md : elles passent avant le dossier.",*r)
    out.append(dict(n=n,date=d,titre=t,etat="provisoire" if "rovisoire" in note else "à lancer",prompt=p))
def libre(quoi,secours=""): return f"""Choisis puis fais {quoi}. Je te joins les captures ou les fichiers de YouTube Studio.

D'abord, sans rien fabriquer : regarde ce qui a marché (vues engagées, durée regardée, clics), cherche ce que les gens tapent et ce qui réussit sur de petites chaînes, puis donne-moi 3 sujets notés sur 100, dont une suite de notre meilleure vidéo. Sous 65, on ne fait pas. Règle de dosage : sur 8 vidéos, au moins 3 proches des Français, 2 au plus qui parlent d'abord à un autre public, jamais deux de suite. {secours}Attends mon choix.

Ensuite :
{DEB}
Lis en entier curioscope/PROMPT_VIDEO.md et suis ses 7 étapes sans en sauter une. Avant d'écrire, ajoute au dossier : une ouverture, un jeu, un moment fort, une idée de miniature et une touche humaine propres à ce sujet, différents des deux vidéos précédentes, et la liste des pièges.

La miniature ne doit pas faire IA : vraie photo de préférence, dessin permis s'il donne envie de cliquer, jamais d'image générée. Une seule, notée sans la gonfler : sous 9/10, recommence.

{REG}

J'autorise plusieurs agents en parallèle (Workflow). Une seule prise de voix. Un seul titre.
À la fin, livre tout dans le chat et dans le Kit CurioScope, dis-moi les points faibles, mets la liste à jour, ajoute le prompt ciblé de cette vidéo dans curioscope/prompts.py et sauvegarde (commit et push)."""
sec="Sujet de secours, déjà préparé : « La France a un jumeau à l'autre bout du monde » (66/100, dossier curioscope/cabinet/sujets/jumeau.json), seulement si une vraie photo convient pour la miniature. Son gagnant change selon les seuils choisis : refaire les calculs et le dire. "
out[out.index(None)]=dict(n=22,date="Mer 3 mars",titre="Date libre : la suite de ta meilleure vidéo",etat="à lancer vers le 20 février",prompt=libre("la vidéo CurioScope numéro 22, pour le mercredi 3 mars 2027 à 17 h",sec))
out.append(dict(n="28 à 30",date="24, 27 et 31 mars",titre="Vidéo libre, choisie avec tes résultats",etat="à lancer vers le 10 mars",prompt=libre("la prochaine vidéo CurioScope libre (numéros 28 à 30, les 24, 27 et 31 mars 2027, à 17 h)")))
json.dump(out,open('prompts.json','w'),ensure_ascii=False,indent=1)
open('PROMPTS.md','w').write("# Un prompt ciblé par vidéo (fabriqué par prompts.py)\n\n"+"\n\n".join(f"## {o['n']} · {o['date']} · {o['titre']} ({o['etat']})\n\n```\n{o['prompt']}\n```" for o in out)+"\n")
print(len(out),[len(o['prompt']) for o in out])
