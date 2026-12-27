import json
P=[("Budget. Ticket. Tennis. Tu crois que ce sont des mots anglais ?",.2),
("Regarde ce dictionnaire français. Budget vient de « bougette » : un petit sac de cuir, en ancien français !",.25),
("Et tennis ? Du verbe « tenir ». « Tenez ! » C'est ce que criait le joueur, en lançant la balle.",.6),
("Alors, pourquoi l'anglais est rempli de mots français ?",.5),
("Dans un gros dictionnaire d'Oxford, plus d'un mot sur quatre vient du français.",.35),
("On accuse toujours le même homme : Guillaume le Conquérant, en mille soixante-six.",.3),
("Sauf que… les dates ne collent pas. La plus grosse vague de mots arrive environ trois cents ans après lui. Et la raison est très bizarre…",.8),

("Pour comprendre, on va jouer. Moi, c'est Lou. Lui, c'est Globi. La règle est simple : trois mots anglais. Deux viennent du français. Le troisième, c'est l'intrus. Tu as trois secondes pour le trouver !",.5),
("Première manche. Money, l'argent. Sky, le ciel. Mushroom, le champignon. Où est l'intrus ?",2.9),
("C'est sky ! Lui, il vient des Vikings.",.4),
("Money, c'est notre vieux mot « moneie » : la monnaie. Et mushroom ? C'est « mousseron » ! Un petit champignon, qu'on ramasse encore dans les prés.",.6),
("Mousseron… mushroom. Tu l'entends ?",.6),

("Deuxième manche, plus dure. Squirrel, l'écureuil. House, la maison. Curfew, le couvre-feu.",2.9),
("L'intrus, c'est house ! Un vrai mot de vieil anglais.",.4),
("Squirrel, c'est « escurel », l'écureuil d'autrefois. Et curfew… écoute bien. Couvre-feu. Curfew !",.5),
("Au Moyen Âge, c'était un signal, le soir. Il fallait couvrir le feu dans la cheminée. Aujourd'hui, le feu a disparu. Le mot est resté.",.6),

("Dernière manche. Attention, il y a un piège ! Water, l'eau. Mortgage, le crédit pour acheter une maison. Et Mayday, l'appel au secours des pilotes.",2.9),
("L'intrus, c'est water.",.35),
("Mortgage, coupe-le en deux : « mort », et « gage ». Un gage mort ! Pas très rassurant, pour un crédit…",.45),
("Et Mayday ? Rien à voir avec le mois de mai. C'est du français : « m'aider » ! Partout dans le monde, un pilote en danger appelle au secours… en français.",.8),

("Trois sur trois ? Bravo ! Mais certains mots ont fait encore plus fort : l'aller-retour ! Ils partent en Angleterre, ils changent de tête, et ils reviennent chez nous, déguisés.",.4),
("Desport, le vieux mot pour s'amuser, revient en « sport ». Étiquette, un billet qu'on affiche, revient en « ticket ». Et bougette, notre petit sac, revient en « budget ».",.45),
("En mille sept cent quatre-vingt-dix-huit, un journal de Paris est furieux. Des députés osent dire « budget » ! Il écrit : « Quelle barbarie ! » Il avait pourtant reconnu notre vieille bougette.",.8),

("Bon. Maintenant, on cherche le coupable. Qui a mis tous ces mots dans l'anglais ?",.4),
("Suspect numéro un : Guillaume, duc de Normandie. En mille soixante-six, il traverse la Manche. Il gagne la bataille de Hastings. Et il devient roi d'Angleterre.",.4),
("Il donne presque tous les postes importants à des Normands, qui parlent français. Le roi, les juges, les seigneurs : là-haut, on parle français. En bas, le peuple parle anglais.",.45),
("Et ces Normands ont même laissé leur accent ! Là où nous disons « gue », eux disaient souvent « we ».",.35),
("Regarde. Guerre… war. Garantie… warranty. Garde-robe… wardrobe. Et Guillaume ? William !",.8),

("Affaire classée ? Pas si vite ! On fait un test. Voici les cent mots les plus utilisés en anglais. Le vieil anglais et les Vikings en ont donné la plus grande partie. À ton avis, combien viennent d'ailleurs ?",2.2),
("Quatre ! D'après une étude, seulement quatre sur cent. The, and, you, I… Les mots de tous les jours sont restés bien anglais. Et à eux seuls, ces cent petits mots remplissent environ la moitié de tout ce qui s'écrit en anglais !",.45),
("Les murs de la maison sont anglais. C'est dans les placards que tu trouves du français, partout.",.7),
("Premier indice, donc : le peuple n'a jamais arrêté de parler anglais. Guillaume n'a pas remplacé la langue. Alors, comment tous nos mots sont entrés dedans ?",.6),

("Il y a une réponse que tout le monde raconte. C'est notre suspect numéro deux : le cochon !",.4),
("En anglais, le cochon vivant, c'est pig. Dans l'assiette, c'est pork. La vache, c'est cow. Dans l'assiette, beef : le bœuf !",.4),
("L'explication semble parfaite. Les paysans anglais gardent les animaux. Les seigneurs français les mangent. Chacun son mot !",.5),
("Mais qui a rendu cette histoire célèbre ? Un bouffon… dans un roman ! Ivanhoé, écrit en mille huit cent dix-neuf. Plus de sept cents ans après Guillaume.",.5),
("Pork et beef viennent bien du français, ça, c'est vrai. Mais longtemps, beef a aussi voulu dire l'animal vivant. Et mutton, le mouton, pareil. La jolie séparation, elle, est venue bien plus tard.",.7),

("Et voici le plus étrange. Le grand dictionnaire d'Oxford a étudié les textes. Avant Guillaume, l'anglais a à peine une poignée de mots français. Et juste après lui ? Presque pas plus !",.45),
("Le français est pourtant partout : chez le roi, chez les juges, dans les livres. Mais il reste à côté de l'anglais. Pas dedans.",.4),
("Le grand déluge arrive bien plus tard. Vers mille quatre cents !",.45),
("Alors, qu'est-ce qui s'est passé, à ce moment-là ? Une invasion ? Un nouveau roi français ?",.45),
("Non. Exactement le contraire.",1.1),

("Mille trois cent soixante-deux. Une loi reconnaît un gros problème : dans les tribunaux, on parle français… et les gens ne comprennent rien ! Imagine : on te juge, et tu ne sais même pas de quoi on t'accuse.",.45),
("La loi ordonne donc de parler anglais au tribunal. Et tu sais dans quelle langue elle est écrite, cette loi ? En français !",.7),
("Mille trois cent quatre-vingt-dix-neuf. Henri quatre devient roi d'Angleterre. C'est le premier, depuis Guillaume, dont la langue maternelle est l'anglais. Il a fallu plus de trois cents ans !",.6),
("Tu comprends, maintenant ? L'anglais s'est rempli de mots français… au moment où les puissants d'Angleterre ont arrêté de parler français !",1.0),
("C'est comme un déménagement. Pendant des siècles, ils ont vécu en français. Puis ils changent de maison, et ils passent à l'anglais. Mais ils emportent leurs meubles !",.45),
("Pour parler de justice, de gouvernement ou d'argent, l'anglais écrit manque de mots. Alors, ils gardent les leurs. Justice. Government. Money. Parliament.",.5),
("Et si tu parles deux langues, tu connais ça ! À Dakar, à Abidjan ou à Paris, tu commences ta phrase dans une langue… et tu prends un mot dans l'autre.",.7),

("Et ça, c'est une astuce en or pour tes cours d'anglais. Souvent, il existe deux mots pour la même chose. Le petit mot simple est anglais. Le mot chic vient du français !",.4),
("Pour toi, « commencer », c'est banal. Mais en anglais, on dit begin… et « commence », ça fait très sérieux. Une maison ? House. Une énorme maison de riche ? Mansion. Oui : notre « maison » a un cousin milliardaire !",.5),
("Et parfois, il n'y a presque rien à traduire. Table. Orange. Village. Forest. Fruit. Tu connais déjà beaucoup plus d'anglais que tu ne le crois ! Donc, si un mot te manque, tente le mot français avec l'accent. Ça marche étonnamment souvent. Mais pas toujours : « library », ce n'est pas la librairie. C'est la bibliothèque !",.7),

("Et il reste un endroit où le français n'est jamais parti. Le Parlement de Londres. Encore aujourd'hui, quand le roi approuve une loi, on prononce cette phrase : « Le Roy le veult. » Le roi le veut !",.45),
("Et regarde ses armoiries. En bas : « Dieu et mon droit ». En français, bien sûr.",.8),

("Voilà. Guillaume a ouvert la porte. Mais les mots français sont entrés en masse quand les puissants, eux, ont quitté le français.",.7),
("Et toi, quel mot t'a le plus surpris ? Et si tu parles une autre langue, donne-moi un mot qu'elle a pris au français. Dis-le-moi en commentaire !",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(sum(len(p.split()) for p,_ in P),sum(len(p) for p,_ in P),len(P))
