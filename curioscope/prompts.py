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
(16,"Mer 10 février","japon","Pourquoi le Japon a deux électricités ?","",
"Une même ville, une même rivière : d'un côté du pont l'électricité n'est plus la même.",
"Le spectateur vérifie chez lui : lire la petite étiquette d'un chargeur et trouver le « 50/60 Hz ».",
"Deux horloges identiques partent ensemble, une sur chaque rive, et ne donnent plus la même heure.",
"Une vraie prise, une vraie étiquette de chargeur ou une vraie horloge, photographiée de près, coupée en deux.",
"Couper la phrase de fin qui annonce une autre vidéo. L'expérience des horloges dépend du type d'horloge : le dire. Vérifier chaque chiffre sur les coupures de 2011.",
"Demande-moi une photo nette de l'étiquette d'un chargeur, prise avec mon téléphone (numéro de série caché)."),
(17,"Sam 13 février","madagascar","Madagascar est en Afrique. Sa langue, d'Asie. Pourquoi ?","",
"On compte jusqu'à cinq dans deux langues séparées par un océan, et cela se ressemble.",
"Le spectateur doit reconnaître des mots malgaches parmi des mots d'Asie et d'Afrique.",
"L'île s'allume village par village quand un mot se répand, puis d'autres mots arrivent d'Afrique sans éteindre les premiers.",
"Une vraie photo qui étonne (pirogue à balancier, rizière de Madagascar que l'on croit en Asie), avec 1 à 3 mots.",
"« 30 femmes » est le milieu d'une fourchette de 3 à 746 : montrer la fourchette. Donner les deux avis sur l'arrivée. Recouper les nombres en maanyan de l'ouverture. Ne jamais dire que les Malgaches « ne sont pas africains ».",
"Une vraie voix malgache qui compte jusqu'à cinq et dit 6 mots. Prépare-moi un message court, avec demande d'accord, AVANT la voix. Si je ne trouve personne, cherche un enregistrement libre."),
(18,"Mer 17 février","jumeau","La France a un jumeau à l'autre bout du monde","",
"Une côte que l'on croit bretonne, puis le nom du vrai pays.",
"Trois paires de photos : France, ou l'autre bout du monde ?",
"Deux cartes de France avec le même calcul, à trente ans d'écart : le jumeau a bougé.",
"Une vraie photo d'un paysage que tout le monde prendrait pour la France. Piste : PAS EN FRANCE.",
"Le gagnant change selon les seuils choisis : le dire clairement, ou changer la question du titre. Refaire tourner les calculs du dossier avant d'écrire.",
"Rien à demander, sauf une photo de côte française si elle manque pour le jeu."),
(19,"Sam 20 février","phares","Pourquoi les phares t'éblouissent ?","À faire seulement si la cause est réécrite avec le règlement en vigueur. Sinon, propose-moi le sujet suivant.",
"Un phare énorme en pleine image, avec un tampon AUX NORMES.",
"Le spectateur doit dire laquelle de deux voitures va l'éblouir quand la route penche.",
"La même maquette, le même œil : on penche la route d'un seul degré.",
"Un vrai phare allumé photographié de près, avec de vraies traces de pluie ou d'insectes. Aucun logo de marque.",
"La phrase « ton œil est absent du banc d'essai » est fausse (point de mesure B50L). Cause plus modeste : quelques points mesurés, voiture immobile et à plat. Relire la version en vigueur du règlement ONU 48.",
"Demande-moi une photo d'un phare allumé, le soir, voiture à l'arrêt et plaque cachée."),
(20,"Mer 24 février","turc","Kuaför : pourquoi la Turquie a gardé ce mot français ?","Sujet provisoire : si une vidéo récente a bien marché, propose-moi d'abord sa suite.",
"Le spectateur lit une vraie enseigne à voix haute et entend un mot français.",
"Cinq enseignes turques à deviner à l'oreille.",
"Deux portes : l'une chasse des mots, l'autre est restée grande ouverte.",
"Une vraie enseigne KUAFÖR photographiée dans la rue, un peu usée.",
"Le mot est attesté en 1929, la chasse aux mots commence en 1932 : ne pas dire qu'il a « survécu ». « Kuaför nommait autre chose que berber » est contredit par le dictionnaire officiel.",
"Une vraie voix turque pour cinq mots. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
(21,"Sam 27 février","midway","Pourquoi cette île de 40 habitants est le plan B de 44 000 vols ?","Sujet provisoire, et proche de la vidéo sur le Pacifique : si une vidéo récente a bien marché, propose-moi d'abord sa suite.",
"Un pare-brise se fissure en plein océan, et il n'y a qu'une seule piste.",
"Le spectateur est aux commandes : où atterrir ?",
"On éteint les pistes une par une et le grand vide apparaît sur la carte.",
"La vraie piste avec un vrai albatros au premier plan, plus gros que l'avion.",
"114 dollars par vol (notre calcul) contre 0,63 dollar dans un article : à résoudre ou à couper. Revérifier la décision américaine la veille. Ne pas répéter la vidéo 7 sur le Pacifique.",
"Rien à demander."),
(22,"Mer 3 mars","youtube_pays","Pourquoi YouTube ne paie pas dans 87 pays ?","Elle remplace les indicatifs +33 et +221 (accord du créateur, 27 décembre 2026). Le dossier du sujet est sur une autre branche : fais aussi git fetch origin claude/sharp-pascal-m6r348 && git merge --no-edit FETCH_HEAD",
"La vraie liste officielle de YouTube : le Groenland y est. Monaco, non. La Côte d'Ivoire et Haïti, non plus.",
"Oui ou non ? Le spectateur devine, pays par pays, si une chaîne de ce pays peut s'inscrire. Il cherche aussi le sien.",
"La carte du monde s'éteint : les 87 pays absents passent au noir un par un, avec un compteur.",
"Un vrai objet qui dit l'argent (bouton de lecture, pièce, portefeuille vide) et 1 à 3 mots. Piste : 87 PAYS À ZÉRO, seulement si la vidéo le nuance. Ne pas copier « 41 PAYS EXCLUS » ni la carte d'Afrique de BadrKid.",
"Aucune raison officielle trouvée : le dire à l'écran, séparer faits et hypothèses ; sans piste solide, changer le titre. Recompter la liste la veille. Dire « une chaîne basée dans ce pays », jamais « personne n'y gagne rien ». Russie suspendue, Chine et Iran : autres histoires, ne pas mélanger. Vérifier Monaco avant l'ouverture. Ne pas expliquer comment tricher sur son pays.",
"La vraie voix d'une personne qui crée des vidéos à Abidjan, Douala, Cotonou, Lomé ou Port-au-Prince. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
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
(25,"Sam 13 mars","nguyen","Nguyen : pourquoi autant de monde porte ce nom ?","Sujet provisoire, le moins bien noté : si une vidéo récente a bien marché, propose-moi d'abord sa suite.",
"Le même nom partout sur un interphone.",
"Le spectateur compte un signe qu'il ne sait pas lire sur une vraie pierre gravée.",
"La vraie stèle, un caractère qui s'allume à chaque nom, et un compteur.",
"De vraies étiquettes de sonnette ou de boîte aux lettres, le même nom sur chacune. Aucun vrai locataire : étiquettes faites par nous.",
"La stèle de 1442 est postérieure à 1232 : elle prouve « déjà là », jamais « d'où ». La réponse du titre reste en partie ouverte : le dire. Ne pas la confondre avec la vidéo 14 sur les noms : autre ouverture, autre jeu.",
"La vraie voix d'une personne vietnamienne qui prononce le nom. Prépare-moi un message court, avec demande d'accord, AVANT la voix."),
]
DEB="git fetch origin claude/tender-brahmagupta-7qkdwk && git merge --no-edit FETCH_HEAD"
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

Vérifie que l'ouverture, le jeu et les couleurs sont différents des deux vidéos précédentes.

J'autorise plusieurs agents en parallèle (Workflow). Une seule prise de voix. Un seul titre. Ne me pose une question que si tu es bloqué.
À la fin, livre tout dans le chat et dans le Kit CurioScope, dis-moi les points faibles, mets la liste à jour et sauvegarde (commit et push)."""
out=[]
for n,d,cle,t,note,*r in V:
    p=f"Fais la vidéo CurioScope numéro {n} : « {t} », pour le {d} 2027 à 17 h. Prends le temps qu'il faut : je veux un travail d'experts, de l'idée à la miniature et à la rétention.\n"+(note+"\n" if note else "")+"\n"
    p+=corps(n,f"Le dossier du sujet est curioscope/cabinet/sujets/{cle}.json, et ses corrections obligatoires sont dans curioscope/LISTE_VIDEOS.md : elles passent avant le dossier.",*r)
    out.append(dict(n=n,date=d,titre=t,etat="provisoire" if "rovisoire" in note else ("sous condition" if n==19 else "à lancer"),prompt=p))
p=f"""Choisis puis fais la prochaine vidéo CurioScope libre (numéros 26 à 30, du 17 au 31 mars 2027, 17 h). Je te joins les captures ou les fichiers de YouTube Studio.

D'abord, sans rien fabriquer : regarde ce qui a marché (vues engagées, durée regardée, clics), cherche ce que les gens tapent et ce qui réussit sur de petites chaînes, puis donne-moi 3 sujets notés sur 100, dont une suite de notre meilleure vidéo. Sous 65, on ne fait pas. Attends mon choix.

Ensuite :
{DEB}
Lis en entier curioscope/PROMPT_VIDEO.md et suis ses 7 étapes sans en sauter une. Avant d'écrire, ajoute au dossier : une ouverture, un jeu, un moment fort, une idée de miniature et une touche humaine propres à ce sujet, différents des deux vidéos précédentes, et la liste des pièges.

La miniature ne doit pas faire IA : vraie photo de préférence, dessin permis s'il donne envie de cliquer, jamais d'image générée. Une seule, notée sans la gonfler : sous 9/10, recommence.

J'autorise plusieurs agents en parallèle (Workflow). Une seule prise de voix. Un seul titre.
À la fin, livre tout dans le chat et dans le Kit CurioScope, dis-moi les points faibles, mets la liste à jour, ajoute le prompt ciblé de cette vidéo dans curioscope/prompts.py et sauvegarde (commit et push)."""
out.append(dict(n="26 à 30",date="17 au 31 mars",titre="Vidéo libre, choisie avec tes résultats",etat="à partir du 17 janvier",prompt=p))
json.dump(out,open('prompts.json','w'),ensure_ascii=False,indent=1)
open('PROMPTS.md','w').write("# Un prompt ciblé par vidéo (fabriqué par prompts.py)\n\n"+"\n\n".join(f"## {o['n']} · {o['date']} · {o['titre']} ({o['etat']})\n\n```\n{o['prompt']}\n```" for o in out)+"\n")
print(len(out),[len(o['prompt']) for o in out])
