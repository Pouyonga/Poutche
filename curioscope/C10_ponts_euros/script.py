import json
P=[("Ce pont est à Venise. Et en mille neuf cent quatre-vingt-seize, il était caché sur le projet du billet de cinquante euros !",.25),
("Un journaliste l'a reconnu. Et il a fallu refaire les dessins.",.4),
("Alors, pourquoi les billets en euros montrent de faux ponts ?",.5),
("Des vrais, ce journaliste en a retrouvé cinq. Et l'un d'eux n'était même pas en Europe !",.35),
("Le plus fou ? Quinze ans plus tard, une petite ville a fait l'inverse. Ces faux ponts, elle les a construits. En vrai. Tous les sept !",.8),

("Regarde bien un billet en euros. D'un côté, une porte ou une fenêtre. De l'autre, un pont. Tu peux chercher son nom longtemps… Il n'en a pas. La Banque centrale européenne le dit elle-même : aucun de ces ponts n'existe réellement.",.4),
("Les portes et les fenêtres, c'est pour dire : on est ouverts. Et les ponts : on est reliés. Mais alors, pourquoi ne pas montrer un vrai pont ? L'Europe en a des milliers !",.6),
("Moi, c'est Lou. Lui, c'est Globi. Et aujourd'hui, on ouvre une enquête.",.6),

("Décembre mille neuf cent quatre-vingt-seize. L'Europe a organisé un grand concours, pour dessiner sa future monnaie. Quarante-quatre projets ! Et voici le gagnant : sept billets, sept ponts. Et normalement, sept ponts imaginaires.",.4),
("Avant de choisir, on a même montré les dessins à près de deux mille personnes, dans plusieurs pays. Presque personne n'y a reconnu un endroit précis. Tout va bien, donc ? Eh bien, non. On avait oublié quelqu'un… un vrai passionné.",.5),
("Russ Swan est britannique. Et son métier, c'est de diriger un magazine… sur les ponts ! Il est ravi. Il demande les images. Et là, il s'arrête sur le plus gros billet : le cinq cents.",.45),
("Ce pont, il l'a déjà vu. En vrai. En France. À peine six ou sept semaines plus tôt !",.5),
("À toi de jouer ! À gauche, le pont de Normandie. À droite, le pont du projet. Le même détail bizarre les trahit tous les deux : il manque un pilier. Où ça ? Tu as cinq secondes.",5.2),
("Ici ! Au même endroit, sur les deux.",.5),
("Swan envoie le dessin par fax au concepteur du pont de Normandie. La réponse arrive tout de suite : « C'est mon pont ! Je le reconnais. » Il se dit même prêt à le jurer devant un tribunal !",.7),
("Un faux pont qui est vrai… Et si les autres l'étaient aussi ?",.7),

("Swan fouille dans ses livres. Et il tombe sur le Rialto, à Venise. L'un des ponts les plus célèbres du monde. Pourtant, sur le billet de cinquante, personne ne l'a vu. Pourquoi ?",.4),
("Regarde. On enlève le toit.",.9),
("On enlève les boutiques.",.9),
("On enlève la rambarde.",1.3),
("Il reste une arche toute simple. Et d'après Swan, c'était exactement ça, le dessin du billet.",.9),

("Les autres tombent un par un. Le cent : le pont de Neuilly, à côté de Paris. Le dix : l'aqueduc de Ségovie, en Espagne.",.4),
("Et le cinq ? Des bateaux, posés côte à côte, avec des planches dessus. Un pont de bateaux ! Il y en a eu dans beaucoup de pays. En voici un à Cologne, en Allemagne. Mais Swan finit par trouver la gravure qui correspond. Une très vieille construction… en Inde !",.6),
("Le tout premier billet de l'Europe n'était même pas en Europe.",.7),
("Et le vingt ? Et le deux cents ? Swan n'en parle pas. Est-ce qu'ils étaient vraiment inventés ? Ou est-ce que leur modèle se cache encore quelque part ? Mystère !",.8),

("Le soir même, Swan est à la télévision britannique. Le lendemain, son histoire est en première page d'un grand journal américain. On en parle en Finlande, et jusqu'au Brésil.",.4),
("Et le dessinateur, Robert Kalina ? Il répond, en gros : « Je croyais que ces ponts étaient assez ordinaires. Apparemment, non. »",.6),

("Maintenant, il doit tout reprendre. Et c'est plus dur que tu ne le crois ! Parce qu'un faux pont, ça ne se dessine pas n'importe comment.",.4),
("La Banque centrale le raconte dans ce livret. Un : le pont ne doit ressembler à aucun monument existant. Deux : si on le construisait pour de vrai, il devrait supporter le poids des voitures !",.5),
("On consulte donc des ingénieurs. Pour des ponts… qui n'existent pas !",.45),
("Résultat : le cinq cents reçoit son pilier manquant. Et le cinq perd ses bateaux. À la place, un aqueduc romain, que personne ne peut reconnaître.",.7),

("Et ces faux ponts cachent un code. Plus le billet vaut cher, plus son pont est récent !",.4),
("Le cinq, c'est l'Antiquité. Le dix, l'art roman. Le vingt, le gothique. Le cinquante, la Renaissance. Le cent, le baroque. Le deux cents, le fer et le verre. Et le cinq cents, l'époque moderne. Celui-là, on ne le fabrique plus, mais il est toujours valable.",.5),
("Petit défi ! Voici trois ponts. Lequel est sur le billet le plus cher ? Trois secondes.",3.2),
("Le troisième ! Du métal et du verre : c'est le deux cents. Les vieilles pierres, à gauche, c'est le cinq. Et les pointes, au milieu, c'est le gothique : le vingt. Maintenant, tu peux dater un billet rien qu'avec son pont !",.8),

("D'accord. Mais pourquoi se donner autant de mal ? Le Rialto est magnifique ! Où est le problème ?",.5),
("Pour le comprendre, prends la place du chef. Tu as sept billets. Et quinze pays qui te regardent. Vas-y, choisis !",.4),
("Tu mets la tour Eiffel sur le cinquante ? Et un monument allemand sur le cent ? La France proteste : pourquoi l'Allemagne a le plus gros billet ? Et les Pays-Bas : au moins, vous, vous en avez un !",.6),
("Tu vois le piège ? Chaque vrai monument fait un content… et quatorze jaloux.",.6),
("Pour les pièces, l'Europe a trouvé une astuce : un côté commun, et un côté choisi par chaque pays. Mais un billet, lui, est le même partout.",.5),
("Et ce piège, les organisateurs l'avaient vu venir. Regarde ce rapport du jury. À l'époque, il est confidentiel. Il demande d'éviter « tout préjugé national ». Pas de héros. Pas de symbole. Pas de monument d'un pays.",.6),
("Voilà la réponse. Un vrai pont a toujours une adresse. Donc, il a un pays. Un faux pont, lui, n'est à personne. Alors, il peut être à tout le monde !",1.1),

("L'histoire pourrait s'arrêter là. Mais aux Pays-Bas, un graphiste regarde ses billets, et il a une idée. Robin Stam se demande : et si ces ponts devenaient vrais ?",.4),
("Au départ, c'est presque une blague. Sauf qu'à Spaïkenisse, près de Rotterdam, on construit un quartier entouré d'eau. Et il faut… exactement sept ponts !",.5),
("La ville dit oui. La Banque centrale européenne ne s'y oppose pas. Et les sept ponts sortent de terre, entre deux mille onze et deux mille treize.",.4),
("Même forme. Même couleur que les billets. Rouge pour le dix, orange pour le cinquante, violet pour le cinq cents. Le pont de ton billet, tu peux le traverser à pied !",.45),
("Et les bords du cinq et du vingt ? Ils ne sont décorés que d'un seul côté. Comme au cinéma !",.4),
("Même Robert Kalina a trouvé ça drôle. Enfin… il les trouve aussi un peu kitsch.",.45),
("Et d'après la ville, ils n'ont même pas coûté plus cher que prévu. Des ponts, il en fallait, de toute façon !",.6),
("Tu as remarqué ? Ces ponts avaient été inventés pour n'être dans aucun pays. Maintenant, ils sont tous les sept… dans le même !",1.0),

("Et ce n'est pas fini. Le quatorze décembre deux mille vingt-six, la Banque centrale européenne a choisi ses prochains billets. Près de dix millions de personnes ont donné leur avis en ligne ! Et le thème, c'est… des fleuves et des oiseaux.",.4),
("Un peu comme le billet de dix mille francs CFA. Lui, il montre déjà deux oiseaux : des touracos !",.45),
("Et au dos, surprise : de vrais bâtiments ! Mais bien choisis. Le Parlement européen, la Banque centrale… Des bâtiments qui appartiennent à toute l'Europe.",.45),
("Ces billets arriveront au début des années deux mille trente. Et tes billets d'aujourd'hui garderont leur valeur.",.6),
("Les faux ponts vont donc quitter nos poches. Mais pas le monde. On les avait inventés pour qu'ils ne soient à personne. Et maintenant… tu peux marcher dessus.",1.0),
("Et toi, quel vrai pont de ton pays mettrais-tu sur un billet ? Dis-le-moi en commentaire !",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(sum(len(p.split()) for p,_ in P),sum(len(p) for p,_ in P),len(P))
