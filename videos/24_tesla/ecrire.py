import json
P=[
("[dramatic] Huit mille cinq cents euros. C'est ce que cette voiture a perdu, en une seule nuit. En janvier deux mille vingt-trois. Sans accident. Sans rouler un seul kilomètre.",.4),
("La veille, la Tesla Model trois est affichée cinquante-trois mille quatre cent quatre-vingt-dix euros. Le lendemain, la même, exactement la même : quarante-quatre mille neuf cent quatre-vingt-dix.",.4),
("[curious] Imaginez que vous l'ayez signée en décembre. Votre voisin a la même voiture que vous. Il l'a payée huit mille cinq cents euros de moins.",.4),
("Et ce n'était que le début. Aujourd'hui, des propriétaires découvrent, au moment de revendre, que leur Tesla vaut beaucoup moins que prévu.",.4),
("Alors, qui a fait fondre sa valeur ? La batterie qui s'use ? L'image d'Elon Musk ? Ou tout simplement l'électrique, qui se revend mal ?",.4),
("On a ouvert le rapport annuel de Tesla. La réponse y est écrite, noir sur blanc, au milieu des risques. Et elle vous concerne, même si vous n'achetez jamais de Tesla.",1.0),
# décor
("D'abord, est-ce vrai ? AutoScout24, un site d'annonces, a comparé les prix dans huit pays d'Europe, dont la France.",.4),
("Février deux mille vingt-quatre. Une Model trois d'occasion s'affiche trente-cinq mille cinq cent soixante-quatre euros, en moyenne. Un an plus tard : vingt-sept mille six cents.",.4),
("Presque huit mille euros de moins. En douze mois.",.4),
("Et ça continue. En novembre deux mille vingt-six, le site Tesla Mag retrouve soixante Tesla d'occasion, vendues par Tesla en France, déjà en vente un mois plus tôt. Cinquante-neuf ont baissé.",.4),
("Deux mille six cents euros de moins, pour la moitié d'entre elles au moins. Soyons justes : ce sont celles qui n'avaient pas trouvé d'acheteur. Mais la direction est claire.",.9),
# suspect 1
("Premier suspect. La batterie.",.5),
("C'est la grande peur. Une batterie qui s'use, comme celle d'un vieux téléphone. Et une facture énorme au bout.",.4),
("Sauf que quelqu'un a mesuré. L'entreprise Geotab a suivi plus de vingt-deux mille voitures électriques. Résultat : deux virgule trois pour cent de capacité perdue par an, en moyenne.",.4),
("Au bout de huit ans, il reste environ quatre-vingt-deux pour cent. La batterie vieillit, oui. Mais lentement. Elle ne perd pas huit mille euros en une nuit.",.4),
("Premier suspect, écarté.",.9),
# suspect 2
("Deuxième suspect. Elon Musk.",.5),
("Ses prises de position ont fâché une partie des clients. AutoScout24 le note aussi : une vague de communication négative sur la marque.",.4),
("Ça a pu jouer. Mais regardez les dates. La première grande baisse, c'est janvier deux mille vingt-trois. Deux ans avant son entrée au gouvernement américain.",.4),
("Et surtout, en France, les clients sont revenus. Novembre deux mille vingt-cinq : mille cinq cent quatre-vingt-onze Tesla neuves. Novembre deux mille vingt-six : neuf mille deux cent onze. Presque six fois plus.",.4),
("La marque se vend très bien. Et les Tesla d'occasion baissent encore, le même mois. L'image n'explique pas tout.",.9),
# suspect 3
("Troisième suspect. L'électrique en général.",.5),
("On dit souvent qu'une voiture électrique se revend mal. C'est vrai, les prix ont baissé. Toutes marques confondues : moins sept virgule trois pour cent en un an.",.4),
("Mais les Tesla ? Moins dix-huit virgule trois. Plus de deux fois plus.",.4),
("Même marché. Mêmes bornes. Mêmes craintes. Donc, il y a autre chose. Quelque chose que Tesla décide, seule.",.9),
# bascule
("Revenons à cette nuit de janvier. Le site de L'argus raconte la suite.",.4),
("Janvier : la Model trois passe de cinquante-trois mille quatre cent quatre-vingt-dix à quarante-quatre mille neuf cent quatre-vingt-dix euros. Avril : quarante et un mille neuf cent quatre-vingt-dix.",.4),
("Onze mille cinq cents euros de moins, en trois mois. Et L'argus ajoute un détail : en janvier, Tesla revenait juste au tarif d'un an plus tôt. Les prix étaient montés, puis redescendus.",.4),
("Comme un billet d'avion. Sauf qu'un billet d'avion, vous ne le revendez pas.",.5),
("Chez un concessionnaire classique, la remise se négocie, souvent en silence. Chez Tesla, le prix est public. Il change sur le site, pour tout le monde, le même jour.",.4),
("Maintenant, mettez-vous à la place d'un acheteur d'occasion. Si la neuve coûte quarante-deux mille euros, combien donnez-vous pour la vôtre, qui a deux ans ? Forcément moins.",.9),
# preuve
("[dramatic] Voici la preuve.",.5),
("Rapport annuel de Tesla, déposé en janvier deux mille vingt-six. Chapitre des risques. Tesla y parle des voitures qu'elle loue, et de ce qu'elles vaudront à la fin.",.4),
("Première phrase : cette valeur dépend de plusieurs facteurs. L'offre, la demande, l'économie. Et le prix des voitures neuves.",.5),
("Deuxième phrase. Je traduis. Nous avons ajusté nos prix, et nous pourrions encore le faire. Ce qui peut affecter la valeur résiduelle de nos véhicules.",.6),
("[whispers] La valeur résiduelle. C'est le prix de votre voiture, le jour où vous la revendez.",.5),
("Tesla l'écrit à ses actionnaires, pour ses propres voitures en location. Mais la vôtre est la même, sur le même marché.",.4),
("Et à la caisse ? En deux ans, les ventes de voitures de Tesla sont passées de soixante-dix-huit milliards et demi de dollars à moins de soixante-six. Baisser les prix lui coûte cher, à elle aussi.",.4),
("[curious] Voilà la réponse. Ce qui a fait fondre votre Tesla, ce n'est pas la route. C'est le prix de la neuve. Et ce prix, une seule entreprise le décide.",.9),
# calcul
("Maintenant, votre portefeuille. Nadia et Thomas ont la même Model trois.",.4),
("Nadia signe en décembre deux mille vingt-deux. Cinquante-trois mille quatre cent quatre-vingt-dix euros. Trop chère pour le bonus écologique.",.4),
("Thomas attend le mois d'avril. Quarante et un mille neuf cent quatre-vingt-dix euros. Et le bonus lui retire encore cinq mille euros. Il paie trente-six mille neuf cent quatre-vingt-dix.",.4),
("Aujourd'hui, ils revendent. Une Model trois de deux mille vingt-trois se vend autour de trente mille euros.",.4),
("Thomas a perdu sept mille euros. Nadia, vingt-trois mille cinq cents.",.5),
("[whispers] Même voiture. Même usure. Quatre mois d'écart. Et seize mille cinq cents euros de différence.",.9),
# honnêteté
("Soyons honnêtes. Ces baisses ont fait des heureux. Celui qui achète aujourd'hui paie bien moins qu'en deux mille vingt-deux. Et rouler à l'électrique, chargé à la maison, reste économique.",.4),
("Le problème, ce n'est pas la voiture. C'est le moment où vous l'achetez.",.9),
# gestes
("Alors, trois gestes, valables pour toutes les voitures électriques.",.4),
("Un. Avant d'acheter une occasion, regardez le prix de la neuve, le jour même, aides comprises. En septembre deux mille vingt-six, une Model trois neuve démarrait à trente-six mille neuf cent quatre-vingt-dix euros. L'occasion de Tesla, elle, tournait autour de trente et un mille.",.4),
("Deux. Vous avez peur de la revente ? Regardez la location. À la fin, vous rendez les clés, et la perte de valeur n'est plus pour vous. Mais vérifiez les kilomètres, et les frais de remise en état.",.4),
("Trois. Si vous achetez d'occasion, demandez un certificat de santé de la batterie. C'est un simple test, et c'est votre meilleur argument, le jour où vous revendrez.",.6),
("[whispers] Une voiture perd de la valeur quand elle roule. Une Tesla peut en perdre pendant que vous dormez.",.5),
("Et vous, achetez-vous votre voiture, ou la louez-vous ? Dites-le en commentaire.",.8),
("Mardi, on ouvre l'addition d'Uber Eats.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
