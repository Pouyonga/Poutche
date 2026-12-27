import json
P=[("Imagine. Un journaliste passe une matinée dans une école de Tokyo. Et quelque chose le dérange… mais il n'arrive pas à dire quoi.",.35),
("Au bout de quelques heures, il comprend. Dans cette école, il n'y a pas un seul enfant en surpoids. Aucun !",.45),
("Et ce n'est pas un hasard. Aux États-Unis, plus de quatre adultes sur dix sont obèses. En France, un sur huit. Au Japon ? Un sur vingt.",.4),
("Pourtant, les Japonais adorent les nouilles, les fritures… et ils ont des McDonald's partout. Alors, pourquoi les Japonais ne grossissent pas ?",.4),
("Moi, c'est Lou. Lui, c'est Globi. Aujourd'hui, on mène l'enquête. On a trois suspects. Et je te préviens : la réponse se cache sur une île… où tout a mal tourné.",.6),

("Suspect numéro un : les gènes. Peut-être que les Japonais sont simplement nés comme ça ?",.35),
("Pour le savoir, il faudrait prendre des Japonais, les installer dans un autre pays, et attendre. Eh bien, l'histoire l'a fait !",.35),
("Il y a plus de cent ans, des milliers de Japonais sont partis travailler à Hawaï, dans les champs de canne à sucre. Leurs descendants y vivent toujours. Ils ont presque les mêmes gènes que leurs cousins restés au Japon.",.35),
("Résultat ? À Hawaï, ils sont quatre fois plus souvent obèses. Quatre fois !",.4),
("Et le plus étrange, c'est cette étude, commencée en mille neuf cent soixante-cinq, sur plus de douze mille hommes. Ceux d'Hawaï ne mangeaient pas beaucoup plus de calories que ceux du Japon. Mais dans leur assiette, il y avait deux fois plus de gras.",.4),
("Donc ce n'est pas dans le sang. Suspect numéro un : innocent !",.6),

("Suspect numéro deux : la loi. Oui, la loi ! Au Japon, une fois par an, on mesure ton tour de taille.",.35),
("Depuis deux mille huit, entre quarante et soixante-quatorze ans, c'est le mètre ruban pour tout le monde. La limite : quatre-vingt-cinq centimètres pour les hommes, quatre-vingt-dix pour les femmes.",.35),
("Si tu dépasses, pas de prison, rassure-toi ! Tu as rendez-vous avec un conseiller. Par contre, ton entreprise, elle, peut payer une amende.",.4),
("Alors, c'est ça, le secret ? Des chercheurs ont suivi plus de soixante-quatorze mille hommes. Tu sais combien ces conseils leur ont fait perdre, en moyenne, au bout d'un an ?",.6),
("Moins de trois cents grammes. Le poids d'une pomme et demie ! Et quelques années plus tard, il ne restait presque plus rien.",.4),
("Suspect numéro deux : innocent, lui aussi.",.6),

("Reste le suspect numéro trois : l'assiette. Et là, ça devient intéressant.",.35),
("Regarde ces chiffres. En France, il y a environ trois mille quatre cents calories disponibles par jour et par personne. Au Japon, à peine plus de deux mille neuf cents. Presque cinq cents de moins, chaque jour ! C'est à peu près un Big Mac en moins… tous les jours de l'année.",.4),
("Même chose pour le gras : cent quarante-huit grammes par jour chez nous, quatre-vingt-sept au Japon. Et pourtant, attention : ils ne se privent pas. Ils mangent autrement. La preuve, en trois indices.",.35),
("Premier indice : un repas classique, c'est cinq petits plats au lieu d'un gros. Une soupe, du riz, du poisson, des légumes…",.35),
("Et on ne finit pas un plat avant de passer au suivant. Une gorgée de soupe, une bouchée de riz, une bouchée de poisson… et on recommence. On appelle ça manger en triangle.",.4),
("Deuxième indice : une vieille règle, apprise dès l'enfance. Hara hachi bu. En français : arrête-toi quand ton ventre est plein à quatre-vingts pour cent.",.35),
("Ce n'est pas bête du tout : ton corps met du temps à comprendre qu'il a assez mangé. Si tu te sens plein à table, c'est que tu as déjà trop mangé ! Fais le test ce soir : arrête-toi juste avant d'avoir le ventre plein. Tu vas voir, c'est plus difficile qu'on ne le croit.",.4),
("Troisième indice : les portions. Même au McDonald's ! Un grand soda américain est une fois et demie plus grand qu'un grand soda japonais. Là-bas, le grand est même plus petit… que le moyen américain. Et quand le verre est plus petit, tu bois moins, sans même y penser. Retiens bien ces mots : sans y penser. C'est la clé de l'enquête.",.6),

("Attends, attends… Et les sumos, alors ?",.35),
("Justement ! Les sumos sont la preuve que ça marche dans les deux sens. Pour grossir, ils font tout à l'envers : pas de petit déjeuner, un énorme repas à midi… et une sieste juste après.",.35),
("Ce sont pourtant des Japonais comme les autres. Change les habitudes, et tu changes le corps.",.6),

("Il y a aussi un indice que personne ne remarque, parce qu'il est sous tes yeux : les pieds !",.35),
("Un homme japonais fait en moyenne presque sept mille pas par jour. Une femme, presque six mille. Pas pour faire du sport : juste pour aller prendre le train !",.35),
("D'ailleurs, là où il y a beaucoup de trains, comme à Tokyo ou à Osaka, on marche plus. À la campagne, où tout le monde prend sa voiture, on marche moins.",.4),
("Et une étude géante, avec les téléphones de sept cent mille personnes, a montré quelque chose de surprenant. Dans les pays où il y a peu d'obésité, tout le monde marche à peu près autant. Il n'y a pas d'un côté les sportifs, et de l'autre ceux qui ne bougent jamais.",.6),

("Bon. De petits plats, une règle, des trains… Mais qui apprend tout ça aux Japonais ? Retournons dans notre école.",.35),
("Il est midi. Ici, pas de self, et pas de sandwich apporté de la maison. Des élèves enfilent une blouse blanche, et ce sont eux qui servent leurs camarades.",.35),
("Tout le monde mange la même chose. Un repas préparé sur place, d'environ six cent cinquante calories, calculé par une nutritionniste. Et devine qui goûte en premier, avant les enfants ? Le directeur de l'école ! Et pendant le repas, elle explique à quoi sert chaque aliment.",.35),
("Le journaliste demande à une fille de dix ans ce qu'elle préfère manger. Sa réponse ? Les légumes verts. Comme le brocoli ! Un garçon de onze ans, lui, adore le riz… parce qu'il paraît que ça rend fort. Le journaliste a cru à une blague…",.45),
("Est-ce que ça marche vraiment ? Des chercheurs ont comparé des collèges avec cantine et sans cantine. Pour l'ensemble des élèves, l'effet n'est pas clair. Mais chez les enfants des familles modestes, c'est net : jusqu'à un kilo de moins. Et l'effet dure encore plusieurs années après.",.4),
("Et le plus fou, c'est que tout ça est récent ! Il y a cent ans, beaucoup de Japonais mangeaient mal, et ne vivaient en moyenne que quarante-trois ans. C'est surtout après la guerre que le pays a appris à toute une génération à bien manger.",.6),

("Donc, si c'est une habitude, ça peut aussi se perdre. Et c'est là qu'on arrive sur notre île.",.35),
("Okinawa, tout au sud du Japon. Une île de rêve, célèbre dans le monde entier pour ses centenaires. Longtemps, on y vivait plus vieux que partout ailleurs dans le pays.",.35),
("Mais après la guerre, l'île est restée sous contrôle américain jusqu'en mille neuf cent soixante-douze. Les soldats sont arrivés… avec leurs hamburgers et leur viande en boîte.",.35),
("Petit à petit, l'assiette a changé. Plus de gras, moins de légumes. Et aujourd'hui, devine quelle région du Japon a l'indice de poids le plus élevé, sur quarante-sept ?",.55),
("Okinawa. L'île des centenaires. Pour l'espérance de vie, ses hommes sont même tombés de la quatrième à la vingt-sixième place du pays. Au Japon, ça a été un vrai choc.",.45),
("Réfléchis : c'est la même île, ce sont les mêmes familles, et la même loi. Une seule chose a vraiment changé : leur façon de vivre et de manger. Voilà notre preuve !",.6),

("Avant de finir, il faut être honeste. Le Japon n'est pas un paradis.",.35),
("D'abord, des Japonais grossissent aussi. Chez les hommes de quarante ans, près de quatre sur dix dépassent la limite fixée par leur pays, qui est plus sévère que la nôtre.",.35),
("Et chez les jeunes femmes, c'est l'inverse : une sur cinq est trop maigre. La pression pour rester mince peut faire du mal, elle aussi. Et puis, la France se défend bien : on vit en moyenne quatre-vingt-trois ans, et les Japonais presque quatre-vingt-cinq. À peine plus d'un an d'écart !",.6),

("Alors, pourquoi les Japonais ne grossissent pas, ou beaucoup moins que nous ? Pas grâce à leurs gènes. Pas grâce au mètre ruban.",.35),
("Mais parce que, dès l'école, tout les aide sans qu'ils y pensent : de petites portions, des repas variés, et un train à prendre à pied. Ce n'est pas une question de volonté. C'est une question de décor !",.45),
("Et toi, à la cantine, c'était comment : plutôt brocoli… ou plutôt frites ? Raconte-moi en commentaire !",.4),
("Et mercredi, on monte dans un avion : pourquoi les avions évitent-ils de survoler le Pacifique ?",.5)]
P=[(p.replace('honeste','honnête'),q) for p,q in P]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(sum(len(p.split()) for p,_ in P))
