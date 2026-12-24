import json
P=[
("[dramatic] En dix-sept ans, la journée de ski a pris quarante pour cent. Et l'inflation est déjà retirée.",.5),
("Ce chiffre ne vient pas d'un skieur en colère. Il vient des exploitants de remontées mécaniques eux-mêmes. Vingt-six euros quarante en deux mille neuf, ramenés en euros d'aujourd'hui. Trente-sept euros l'hiver dernier.",.5),
("Le plus étrange, c'est qu'en deux mille neuf, les pistes françaises battaient leur record de fréquentation. Un record jamais égalé depuis.",.4),
("Moins de skieurs, et un prix qui grimpe. [curious] D'habitude, quand des clients s'en vont, on baisse les prix, non ?",.6),
("L'électricité ? Les actionnaires ? Les taxes ? On a ouvert les rapports, et on a examiné chaque suspect. La réponse, c'est un responsable du secteur qui la donne. En une phrase. Et elle est assise juste à côté de vous.",1.0),
# contexte
("D'abord, les prix de cet hiver. Une journée aux Trois Vallées, c'est quatre-vingt-quatre euros vingt. À Chamonix, le forfait le plus complet passe à cent quatre euros, en caisse.",.5),
("Et ailleurs ? Le site Alti-Mag a relevé les tarifs de cent trente-huit domaines. En moyenne, un adulte paie quarante euros quatre-vingt-dix-neuf la journée.",.5),
("Mais attention, ça, c'est le prix affiché. Avec les tarifs enfants, les forfaits à la semaine et les promotions, une journée rapporte en réalité trente-sept euros. C'est ce chiffre-là qu'on va suivre.",.5),
("Si ce prix avait simplement suivi l'inflation depuis deux mille neuf, il serait resté à vingt-six euros quarante. Vous payez donc dix euros soixante de plus. Par jour, et par personne.",.4),
("Pour une famille de quatre, sur six jours de ski, ça fait deux cent cinquante-quatre euros.",.5),
("Soyons justes : la France reste moins chère que ses voisins. La Cour des comptes a comparé les grandes stations. Cinquante-six euros la journée en France, quatre-vingt-un en Suisse, et cent soixante-quatre aux États-Unis.",.4),
("Mais moins cher qu'ailleurs, ça n'explique pas pourquoi ça monte. Alors, à qui la faute ?",1.0),
# suspect 1
("Premier suspect : l'électricité.",.4),
("Tout le monde s'en souvient. En deux mille vingt-deux, la facture d'énergie explose. Et une station de ski, ce sont des moteurs qui tournent toute la journée.",.4),
("Sauf que depuis, la facture est redescendue. La Compagnie des Alpes, qui exploite La Plagne, Les Arcs ou Val-d'Isère, l'écrit dans son rapport annuel. En un an, sa facture d'électricité a baissé de plus de trente pour cent.",.4),
("Et la même année, dans ses stations, chaque journée de ski a rapporté six virgule six pour cent de plus.",.5),
("Le magazine Alpine Mag le rappelle aussi : les forfaits augmentaient déjà plus vite que le coût de la vie, avant la crise. L'électricité a joué. Mais elle n'explique pas tout.",.9),
# suspect 2
("Deuxième suspect : les actionnaires.",.4),
("La Compagnie des Alpes, c'est la Bourse de Paris. Et l'an dernier, c'était une année record. Sur cent euros encaissés dans ses stations, il en reste presque quarante, une fois payés les salaires, l'énergie et l'entretien.",.4),
("Quarante euros, ça paraît énorme. Mais ce n'est pas encore du bénéfice. Il faut en déduire les télésièges, les dameuses, les crédits et les impôts.",.4),
("Le syndicat des domaines skiables donne une moyenne. Chez les exploitants privés, à la fin, il reste sept euros cinquante sur cent. Une moyenne ancienne, d'ailleurs : elle date de deux mille huit à deux mille douze. Mais il la publie toujours.",.5),
("Et qui est le premier actionnaire de la Compagnie des Alpes ? La Caisse des Dépôts. Une institution publique. Elle possède près de quarante-trois pour cent du groupe.",.5),
("Il y a même un test grandeur nature. À Tignes, depuis deux mille vingt-six, l'exploitant est entièrement public. Et la journée sur le domaine relié à Val-d'Isère, cet hiver ? Soixante-dix-huit euros. L'une des plus chères de France.",.5),
("Les actionnaires prennent leur part, c'est vrai. Mais sans eux, le prix ne s'effondre pas.",.9),
# suspect 3
("Troisième suspect : les taxes.",.4),
("Là, vous en payez beaucoup. Dix pour cent de TVA. Plus une taxe spéciale sur les remontées mécaniques : jusqu'à trois pour cent pour la commune, et deux pour cent pour le département. Au total, avec les autres impôts, environ vingt et un euros sur cent.",.5),
("Mais cette taxe de la montagne, elle date de mille neuf cent quatre-vingt-cinq. Elle ne peut pas expliquer, à elle seule, une hausse depuis deux mille neuf.",.4),
("Gardez quand même un détail en tête. C'est un pourcentage. Donc plus votre forfait monte, plus la commune touche.",.6),
("Trois suspects. Aucun ne suffit. Alors, qui décide vraiment du prix ?",1.0),
# qui décide
("En France, le forfait de ski n'est pas un prix comme les autres. La loi en a fait un service public. L'exploitant propose un tarif, et c'est la commune qui l'approuve.",.5),
("Enfin, en théorie. Regardez ce qui s'est passé à Chamonix, cette année.",.4),
("Le vingt-sept janvier, l'exploitant envoie ses nouveaux prix à la mairie. En mars, il y a les élections municipales. Et personne ne répond.",.4),
("Or, sans réponse au bout de deux mois, les tarifs s'appliquent tout seuls. Quand les nouveaux élus arrivent, ils trouvent la hausse trop importante. Trop tard. En caisse, la journée passe de cent à cent quatre euros.",.5),
("Trois hivers plus tôt, elle était à quatre-vingt-trois. Vingt-cinq pour cent de hausse, en trois ans.",.5),
("Pour se justifier, l'exploitant parle de ses investissements. Et là, on s'approche du vrai mécanisme.",1.0),
# réponse
("[dramatic] Le vrai responsable, c'est la place vide. Celle d'à côté, sur votre télésiège.",.7),
("Une station de ski, c'est comme un avion. Que le télésiège monte plein ou à moitié vide, il coûte presque pareil. Les mêmes moteurs. Les mêmes pisteurs. Les mêmes contrôles.",.5),
("Alors, que se passe-t-il quand des skieurs s'en vont ? Voici la preuve.",.8),
("Février deux mille vingt-six. Laurent Reynaud, délégué général des domaines skiables de France, répond à une interview. S'il y a moins de monde, cela pèse plus sur les skieurs.",.6),
("Et la Cour des comptes dit la même chose. Pour faire face à la baisse du nombre de journées de ski, de nombreuses stations ont fait le choix d'augmenter le prix des forfaits.",.6),
("Traduction : quand un skieur s'en va, ceux qui restent paient sa part.",.8),
("Et ce n'est pas tout. Pour garder ces clients, il faut du neuf. Un télésiège moderne, c'est neuf millions d'euros. Chaque année, les stations françaises investissent plus de cinq cents millions. Presque un tiers de leur chiffre d'affaires.",.5),
("Un skieur part, le prix monte. Le prix monte, il faut un télésiège plus rapide pour le justifier. Et le télésiège, il faut bien le payer.",.6),
("Le calcul a marché. Depuis le record de deux mille neuf, les stations ont perdu des skieurs. Et pourtant, elles encaissent environ un tiers de plus. Inflation déduite.",.7),
# le retour
("Mais il reste un problème. Les skieurs sont revenus.",.6),
("L'hiver dernier, cinquante-six millions de journées de ski. La troisième meilleure saison de l'histoire. La France est repassée numéro un mondial.",.5),
("Dans la même interview, Laurent Reynaud expliquait que si la fréquentation remontait, on pourrait imaginer que le tarif ne bouge pas. Voire qu'il baisse.",.5),
("Elle est remontée. Et cet hiver, le prix affiché ? Plus trois virgule trois pour cent, en moyenne. Un peu plus que l'inflation.",.6),
("[dramatic] Quand les skieurs partent, le prix monte. Et quand ils reviennent… il monte aussi.",1.0),
# calcul personnel
("Concrètement, ça donne quoi pour vous ? Prenons deux couples, six jours de ski.",.4),
("Sophie et Marc choisissent les Trois Vallées. Six cents kilomètres de pistes. Huit cent quarante-deux euros, rien que pour les forfaits.",.4),
("Nadia et Karim vont aux Karellis, en Maurienne. Soixante kilomètres de pistes. Trois cent quatre-vingt-deux euros. Quatre cent soixante euros d'écart.",.4),
("Le plaisir n'est pas le même, évidemment. Mais posez-vous la question : en six jours, combien de kilomètres allez-vous vraiment skier ?",.8),
# conseils
("Et la bonne nouvelle, c'est que la place vide peut aussi jouer pour vous.",.4),
("Un. Skiez le samedi. Les vacanciers sont sur la route, et les pistes se vident. En ligne, les Trois Vallées descendent à soixante-sept euros trente. À Valmeinier, la journée passe de cinquante-quatre euros quatre-vingt-dix, à vingt-sept euros quarante.",.4),
("Deux. N'achetez pas en caisse le matin même. À Chamonix, une journée peut descendre à quarante-neuf euros en ligne, en période creuse.",.4),
("Trois. En famille, cherchez le forfait qui aligne tout le monde sur le tarif enfant. Aux Trois Vallées, il existe dès trois personnes. Pour deux parents, sur six jours, c'est cent cinquante-deux euros d'économie.",.9),
# chute
("[dramatic] Vous pensiez acheter une journée de ski. Vous payez aussi la place vide, à côté de vous.",.7),
("Et vous, combien avez-vous payé votre dernière journée de ski ? Dites-le en commentaire, avec le nom de la station.",.4),
("Et si vous voulez voir les documents que personne ne lit, abonnez-vous.",.6),
("La prochaine fois : ce qu'on ne vous dit pas sur vos roses de la Saint-Valentin.",.8),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
