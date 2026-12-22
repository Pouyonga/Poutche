import json
P=[
("[dramatic] Quatre boîtes de médicaments sur dix. Rapportées en pharmacie, puis brûlées. Alors qu'elles n'étaient même pas périmées.",.5),
("Ce n'est pas une rumeur. C'est l'Agence du médicament qui l'écrit, avec l'Assurance maladie. Et le vingt-quatre juin deux mille vingt-six, elles ont mis un prix sur ce gâchis.",.4),
("Cinq cent dix-sept millions d'euros par an. Remboursés, pour des médicaments que personne n'a pris.",.6),
("Le plus étrange, c'est que plus de la moitié de cette somme correspond à des médicaments encore dans les dates. [curious] Alors, pourquoi est-ce qu'on paie pour des comprimés que personne n'avale ?",.6),
("Vous qui stockez trop ? Les traitements hors de prix ? L'automédication ? On a examiné chaque suspect, deux rapports officiels en main. Et le vrai responsable, vous l'avez déjà tenu entre vos mains. Des dizaines de fois.",1.0),
# contexte
("Une scène que vous connaissez. Vous avez mal au dos. Le médecin prescrit, le pharmacien délivre. Trois jours plus tard, ça va mieux. Et la boîte entamée va rejoindre les autres, dans l'armoire de la salle de bains.",.5),
("En France, il se vend environ quarante-deux boîtes de médicaments par habitant, chaque année. Deux finissent par revenir à la pharmacie. Sans avoir été terminées.",.5),
("Et là, que deviennent-elles ? Elles ne sont ni redonnées, ni revendues. Elles sont incinérées. La chaleur sert à éclairer et à chauffer des logements.",.5),
("Jusqu'ici, personne ne savait vraiment ce qu'on brûlait. Alors, entre avril et juillet deux mille vingt-cinq, l'Agence du médicament a fait ouvrir les cartons. Des équipes ont trié, à la main, près de trois mille boîtes, plaquettes et flacons. Plus de mille cent médicaments différents.",.5),
("Quatre-vingt-cinq kilos au total. C'est peu, face aux dix mille tonnes de médicaments inutilisés estimées en France. Les cinq cent dix-sept millions sont donc une estimation. Mais les auteurs le précisent : elle est plutôt basse.",.5),
("La Cour des comptes, avec une autre méthode, trouve même davantage. Entre cinq cent soixante et un millions, et un virgule sept milliard d'euros.",.5),
("Et cet argent, c'est le vôtre. Cinq cent dix-sept millions, ça fait environ sept euros cinquante par habitant. Trente euros par an, pour une famille de quatre. Et avec la part des complémentaires, la facture grimpe à sept cents millions.",1.0),
# suspect 1
("Premier suspect : vous.",.4),
("L'explication paraît évidente. Vous gardez tout, au cas où. Et un jour, c'est périmé.",.4),
("C'est en partie vrai. Dans les cartons, environ soixante pour cent des médicaments étaient périmés. Pour le paracétamol, on monte à soixante-dix-huit pour cent. On l'achète d'avance, on le range, on l'oublie.",.5),
("Mais maintenant, regardez l'argent. Les médicaments périmés : deux cent trente-quatre millions d'euros. Ceux qui ne le sont pas : deux cent soixante-dix-huit millions. Ce qui coûte le plus cher, ce n'est pas ce que vous avez oublié. C'est ce qui était encore dans les dates.",.5),
("Et même la date réserve une surprise. Prenez la cétirizine, contre les allergies. Même molécule, même dosage. Chez un fabricant, elle se conserve deux ans. Chez un autre, quatre ans.",.5),
("L'Agence du médicament pousse d'ailleurs les laboratoires à allonger ces durées. Soixante-treize médicaments sont sur la liste. Pour certains Dafalgan et Efferalgan, on pourrait passer de trois à cinq ans.",.4),
("En attendant, ne prenez jamais un médicament périmé sans demander à votre pharmacien. Mais vous voyez l'idée : le premier suspect n'explique pas tout.",.9),
# suspect 2
("Deuxième suspect : les médicaments hors de prix.",.4),
("On imagine des traitements à mille euros la boîte, jetés à la poubelle. Les enquêteurs les ont cherchés. Des boîtes à plus de trois cents euros, dans les cartons, ils en ont trouvé… [pause] zéro.",.5),
("Ce qui coûte cher, c'est l'ordinaire. L'asthme et les bronches : soixante-deux millions d'euros. Le diabète : quarante-huit. Les médicaments contre les caillots : quarante-quatre. Les antidouleurs : trente-neuf. Des boîtes banales. Celles que vous avez peut-être chez vous.",.9),
# suspect 3
("Troisième suspect : l'automédication. Tous ces médicaments qu'on achète seul, sans ordonnance.",.4),
("Là aussi, le rapport est clair. Quatre-vingt-deux pour cent de l'argent gâché concerne des médicaments sur ordonnance obligatoire.",.4),
("Repensez à la scène du début. Un médecin les a prescrits. Un pharmacien les a délivrés. La Sécu les a remboursés. Et ils ont fini au feu.",.6),
("Trois suspects. Aucun ne suffit. Alors, qu'est-ce qui relie le médecin, le pharmacien, le laboratoire… et votre armoire ?",1.0),
# la solution évidente
("Pour le comprendre, allez à l'hôpital. Là-bas, aucun patient ne reçoit une boîte. On lui apporte son comprimé, le bon jour, à la bonne heure. Le nombre exact.",.5),
("Dans votre pharmacie, c'est possible aussi. C'est même obligatoire pour certains produits très surveillés, comme la morphine. Et depuis deux mille vingt-deux, c'est autorisé pour tous les antibiotiques.",.4),
("Vous l'a-t-on déjà proposé ? Sans doute pas. La vente à l'unité représente zéro virgule zéro huit pour cent des dépenses de médicaments en ville.",.5),
("Pourtant, la Cour des comptes a chiffré l'économie possible : environ quatre cent cinquante millions d'euros par an. Mais elle a aussi chiffré l'addition. S'il fallait équiper les pharmacies en robots, l'investissement irait de un à quatre milliards.",.5),
("Une facture énorme. Mais ce n'est pas la seule raison du blocage. Il y en a une autre, beaucoup plus simple. Et elle se trouve dans ce rapport.",1.0),
# réponse
("[dramatic] Le vrai responsable, c'est la boîte.",.7),
("Regardez la prednisolone. Un anti-inflammatoire très courant. La boîte la plus vendue contient vingt comprimés. Or, le plus souvent, le traitement dure trois, quatre ou cinq jours. En moyenne, le médecin en prescrit huit, onze, ou treize.",.4),
("Vingt comprimés livrés, pour huit nécessaires. Vous repartez avec douze comprimés de trop. Vous n'avez rien demandé. C'est la boîte qui a décidé.",.4),
("Pour ce seul médicament, la Cour estime l'excédent à près de dix-sept millions d'euros. Sur trente-neuf.",.5),
("Et les antibiotiques ? En deux mille vingt-trois, la Haute Autorité de santé a raccourci certains traitements. Cinq jours, au lieu de sept. Les boîtes, elles, n'ont pas bougé. C'est la Cour qui l'écrit : aucun conditionnement n'a évolué en conséquence.",.5),
("Pourquoi personne ne change la boîte ? Voici la preuve.",.8),
("Cour des comptes, novembre deux mille vingt-cinq. Fondé exclusivement sur la boîte, le modèle économique de la distribution des médicaments n'incite pas à la maîtrise de leur vente et de leur consommation.",.6),
("Traduction : tout le monde est payé à la boîte. Le prix du fabricant est calculé boîte par boîte. La marge du grossiste dépend du prix de la boîte. Et le pharmacien touche, en plus de sa marge, un euro et deux centimes par boîte.",.5),
("Ce n'est pas un complot. Et les pharmaciens n'ont pas inventé ces règles tout seuls. Mais dans cette chaîne, celui qui vous en donne moins… gagne moins.",.5),
("L'Assurance maladie a pourtant essayé. À partir de deux mille vingt, elle a versé une prime aux pharmaciens qui adaptaient le nombre de boîtes à vos besoins. Le dispositif a pris fin en deux mille vingt-cinq. La Cour explique qu'il s'est heurté à leur mode de rémunération.",.6),
# calcul personnel
("Et vous ? Vous aussi, vous payez à la boîte. C'est la franchise médicale : un euro par boîte, retiré de vos remboursements.",.4),
("Prenons Hugo, trente ans. Deux ordonnances dans l'année, trois boîtes à chaque fois. Six euros.",.3),
("Et Monique, soixante-dix ans. Cinq traitements, une boîte de chaque par mois. Soixante boîtes. Soixante euros. Avant octobre, elle s'arrêtait à cinquante : le plafond est monté à soixante-dix.",.5),
("Que la boîte soit finie, ou à peine ouverte, c'est le même prix.",.8),
# et après
("Est-ce que ça peut changer ? La Cour demande que les pharmaciens soient payés pour leur conseil, et non plus selon le nombre de boîtes. Elle fixe une date : fin deux mille vingt-sept. Et le budget de la Sécu, adopté le dix-huit décembre, permet de rendre obligatoire la vente à l'unité pour certains antibiotiques. Lesquels ? La liste reste à fixer.",.6),
("En attendant, vous pouvez faire trois choses.",.4),
("Un. Avant d'aller à la pharmacie, ouvrez votre armoire. S'il vous reste une boîte de paracétamol, dites-le. Vous avez le droit de ne pas prendre celle qui est sur l'ordonnance. Et vous économisez un euro.",.4),
("Deux. Quand vous commencez un nouveau traitement, demandez s'il existe une petite boîte. La Cour a regardé un médicament du diabète, vendu par quatre-vingt-dix comprimés. Parmi les patients qui débutaient ce dosage, trois sur dix n'en ont pas repris une seule boîte dans les six mois.",.4),
("Trois. Ne gardez pas vos restes d'antibiotiques, et ne les reprenez jamais tout seul. Rapportez-les à la pharmacie. Et bien sûr, n'arrêtez aucun traitement sans en parler à votre médecin.",.9),
# chute
("[dramatic] Vous pensiez acheter un traitement. En réalité, on vous vend une boîte. Et ce qui reste dedans, vous l'avez déjà payé.",.7),
("Ce soir, ouvrez votre armoire à pharmacie. Combien de boîtes entamées ? Dites-le en commentaire.",.4),
("Et si vous voulez voir les documents que personne ne lit, abonnez-vous.",.6),
("La prochaine fois : que deviennent ces marques qui étaient partout ?",.8),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
