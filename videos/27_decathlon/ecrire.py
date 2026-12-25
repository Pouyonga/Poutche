import json
P=[
("[dramatic] Treize euros. C'est le prix de cette chaussure, chez Decathlon. Et à la sortie de l'usine, Decathlon l'a payée six euros quarante et un.",.4),
("Ce chiffre n'était pas public. Il vient de documents internes, obtenus par le média Disclose.",.4),
("[curious] Alors, qui l'a fabriquée ? Pas Decathlon. Une usine du Bangladesh, dont vous n'avez jamais entendu le nom.",.4),
("Votre tente, votre sac à dos, le maillot de vos enfants. La marque est française. Mais qui les fabrique vraiment ?",.4),
("Les usines de Decathlon ? Des ateliers en France ? Ou tout simplement la Chine ?",.4),
("On a ouvert les deux rapports officiels de l'entreprise. La réponse tient dans un seul tableau. Et ce que l'étiquette a le droit de ne pas vous dire va vous étonner.",1.0),
# décor
("D'abord, la taille du géant. En deux mille vingt-cinq, Decathlon a vendu un milliard deux cent trente millions de produits. En un an.",.4),
("Cela fait trente-neuf articles par seconde. Jour et nuit.",.4),
("Et presque tout porte une marque maison. Quechua pour la montagne. Tribord pour l'eau. Des noms inventés et dessinés par Decathlon.",.4),
("Dessinés, oui. Mais dessiner une tente, ce n'est pas la coudre.",.9),
# suspect 1
("Premier suspect. Les usines de Decathlon.",.5),
("Elles existent. Le rapport le dit : l'entreprise possède des sites de production, où sont fabriqués certains de ses articles.",.4),
("Certains. Combien d'usines, à votre avis, pour plus d'un milliard de produits ? Neuf, en deux mille vingt-quatre. Et en deux mille vingt-cinq… six.",.4),
("Six usines à elle, dans le monde entier. Quatre en Chine. Deux en France.",.4),
("Premier suspect, presque écarté.",.9),
# suspect 2
("Deuxième suspect. La France.",.5),
("Car il y a bien deux ateliers français. Un à Lille. L'autre à Chamonix, chez Simond, la marque d'alpinisme.",.4),
("C'est beau. Mais regardez ce graphique, page cent trente-cinq du rapport. Il montre ce que Decathlon achète, métier par métier.",.4),
("Le textile : trente-sept virgule six pour cent. Les vélos : treize virgule cinq. Les chaussures : treize virgule deux. Et Simond ? Zéro virgule un pour cent.",.4),
("Un euro sur mille. À Lille, on assemble aussi des vélos. Mais la part totale de la France, elle, n'est écrite nulle part dans ce rapport.",.9),
# suspect 3
("Troisième suspect. La Chine.",.5),
("C'est la réponse que tout le monde donne. Et elle n'est pas fausse. Decathlon a quarante bureaux de production dans le monde. Dix sont en Chine. C'est le premier pays, de loin.",.4),
("Mais dix sur quarante, ce n'est pas tout. Le rapport compte quarante-cinq pays et régions de production.",.4),
("Le Vietnam. Le Bangladesh. La Turquie. Le Portugal. L'Inde. La Roumanie. Presque un quart des pays du monde.",.4),
("Et la part exacte de chaque pays ? On l'a cherchée dans les deux rapports. On ne l'a pas trouvée.",.9),
# preuve
("[dramatic] Voici la preuve.",.5),
("Rapport officiel deux mille vingt-cinq, page trente-cinq. Un petit tableau, tout à droite.",.4),
("Sites de production dont Decathlon est propriétaire : six.",.5),
("Et juste au-dessus, les autres. Les fournisseurs. Six cent soixante-seize. Deux cent trente-cinq. Deux cent quatre-vingt-dix-neuf.",.5),
("Au total, mille deux cent dix entreprises.",.6),
("[whispers] Voilà qui fabrique vos affaires. Mille deux cent dix sociétés, dans quarante-cinq pays. Et la liste de leurs noms ? On ne l'a trouvée dans aucun des deux rapports.",.4),
("Disclose l'écrit plus durement : Decathlon refuse de donner le nom de ses partenaires de fabrication.",.9),
# étiquette
("Bon. Il reste l'étiquette. Elle, au moins, doit vous dire d'où vient le produit ?",.4),
("[pause] Non.",.4),
("La Douane française l'explique sur son site. Marquer l'origine d'un produit n'est pas obligatoire. Il y a des exceptions, surtout dans l'alimentaire. Mais pas pour une tente, ni pour un tee-shirt.",.4),
("Si une marque l'écrit, ce doit être vrai. Si elle ne l'écrit pas, c'est permis. Et c'est vrai pour toutes les marques, pas seulement celle-ci.",.9),
# prix
("Maintenant, revenons à notre chaussure. Treize euros en rayon. Où va votre argent ?",.4),
("Deux euros dix-sept de TVA. Six euros quarante et un pour l'usine. Il reste quatre euros quarante-deux, pour le bateau, le magasin, les salaires, et le bénéfice.",.4),
("Et chez ce fournisseur, au Bangladesh, un ouvrier gagnait en moyenne quatre-vingt-sept euros par mois, en deux mille vingt. Dix heures par jour, six jours par semaine, selon Disclose.",.4),
("[whispers] Un mois de travail. Moins de sept paires.",.5),
("Decathlon a répondu. L'entreprise reconnaît des écarts avec ses règles, sur le temps de travail et la paie. Elle dit qu'ils ont été corrigés.",.4),
("Et elle rappelle qu'elle contrôle ses usines. C'est vrai. Mais là aussi, regardez les chiffres.",.4),
("Deux mille vingt-quatre : huit cent quarante-deux contrôles sociaux. Deux mille vingt-cinq : cinq cent cinquante-quatre. Un tiers de moins.",.4),
("Soyons justes. Le nombre d'usines suivies a un peu baissé. Et près de quatre-vingt-quatorze pour cent des usines contrôlées sont bien notées, d'après Decathlon.",.9),
# calcul
("Et vous, dans tout ça ? Prenons deux clients. Julie s'achète la paire à treize euros. Karim équipe toute la famille : deux cent quarante euros.",.4),
("Sur cent euros de ventes, Decathlon garde un peu plus de cinq euros de bénéfice, en moyenne, dans le monde.",.4),
("Sur le ticket de Julie : cinquante-huit centimes. Sur celui de Karim : dix euros quatre-vingts. Et la TVA ? Quarante euros.",.4),
("[curious] Surprenant, non ? Sur votre ticket, l'État gagne presque quatre fois plus que Decathlon.",.4),
("La force du modèle, ce n'est pas de gagner beaucoup sur vous. C'est de gagner un peu, plus d'un milliard de fois. Résultat : neuf cent dix millions d'euros de bénéfice.",.9),
# gestes
("Alors, faut-il arrêter d'y aller ? Non. Peu d'enseignes équipent une famille à ce prix-là. Mais voici trois gestes.",.4),
("Un. Retournez l'étiquette. Le pays est souvent écrit en tout petit. S'il n'y est pas, demandez-le au magasin.",.4),
("Deux. Vous voulez du français ? Cherchez les mots « fabriqué en France ». Pas « conçu en France », ni un petit drapeau. Fabriqué.",.4),
("Trois. Avant de racheter, faites réparer. Decathlon compte mille sept cent quarante-six ateliers dans le monde. Et l'affaire la moins chère, c'est celle que vous gardez.",.6),
("[whispers] Decathlon ne vous le cache pas vraiment. Il l'écrit. À la page trente-cinq, là où personne ne va lire.",.5),
("Et chez vous, qu'est-ce qui est écrit sur l'étiquette ? Allez voir, et dites-nous le pays en commentaire.",.8),
("Vendredi, on s'attaque à l'assurance de votre téléphone.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
