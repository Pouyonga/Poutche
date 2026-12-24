import json
P=[
("[dramatic] À l'université, quatre-vingts pour cent des dépenses paient des salaires. Dans ces écoles privées, environ vingt-cinq.",.4),
("Le chiffre vient d'un rapport officiel. Et les familles, elles, paient jusqu'à dix mille euros par an.",.4),
("[curious] Le plus étonnant ? Selon les inspecteurs de l'État, dans les groupes contrôlés, la qualité des cours est, je cite, une priorité de second rang.",.4),
("Alors, où part votre argent ? Dans les professeurs ? Dans les beaux bâtiments ? Dans la publicité ?",.4),
("On a lu les cent pages du rapport. La réponse y est écrite, noir sur blanc. Et elle n'est jamais dans la brochure.",1.0),
# décor
("D'abord, de qui parle-t-on ? Pas d'H E C, ni de toutes les écoles de commerce. On parle du privé à but lucratif : des écoles qui appartiennent à des groupes, avec des actionnaires.",.4),
("Quatre cent mille étudiants environ. Quinze pour cent des étudiants français.",.4),
("À la demande du gouvernement, deux inspections de l'État ont contrôlé deux de ces groupes. Galileo, et Collège de Paris. Avec, parmi les écoles visitées, l'E S G Lyon et Ascencia Business School.",.5),
("Leur rapport est sorti en juin deux mille vingt-six. Et il précise une chose. Les formations en commerce et management sont particulièrement rentables. Parce que ce sont celles qui coûtent le moins cher à produire.",.9),
# suspect 1
("Premier suspect. Les professeurs.",.5),
("Ce serait la bonne réponse. Celle qu'on espère. Alors, regardons ce tableau.",.4),
("Dans ces groupes privés, les salaires pèsent environ vingt-cinq pour cent des dépenses. À l'université, environ quatre-vingts.",.4),
("Attention, il faut être juste. Beaucoup d'intervenants ne sont pas salariés : ils envoient une facture. Avec les autres coûts directs des formations, il faut donc ajouter vingt-cinq à trente pour cent.",.4),
("Au mieux, un peu plus de la moitié des dépenses. Le reste n'entre pas dans la salle de cours.",.5),
("Et que trouve-t-on dans la salle ? Des matières découpées en blocs de quinze à vingt heures. Des formateurs qui changent souvent. Et parfois, plus de vingt pour cent d'absents.",.9),
# suspect 2
("Deuxième suspect. Les murs.",.5),
("Un campus en centre-ville, ça se paie. C'est vrai. Entre dix et seize pour cent des dépenses.",.4),
("Et les inspecteurs le reconnaissent : certains nouveaux campus ont nettement amélioré la vie des étudiants. Les murs coûtent cher. Mais ils n'expliquent pas tout.",.9),
# suspect 3
("Troisième suspect. La publicité.",.5),
("Les salons. Les affiches. Les annonces sur votre téléphone. Entre six et dix pour cent des dépenses.",.4),
("Prenez dix mille euros dépensés par l'école. Jusqu'à mille euros servent à trouver… l'étudiant suivant.",.4),
("Et parfois, on va trop loin. Entre deux mille vingt et deux mille vingt-deux, la répression des fraudes a contrôlé cent soixante-dix établissements privés. Plus de la moitié étaient en anomalie.",.4),
("Dans quatre écoles sur dix, le contrat contenait des clauses abusives ou illicites. Par exemple, il était plus facile pour l'école de rompre que pour l'étudiant.",.9),
# bascule
("Faisons les comptes. Salaires, formations, murs, publicité. Même en prenant le haut de chaque fourchette, on n'arrive pas à cent.",.5),
("[whispers] Il manque quelque chose. Près de vingt pour cent, au minimum.",.4),
("Dans ce reste, il y a les frais du siège, et le fonctionnement. Mais il y a surtout une somme qui n'est même pas dans ce tableau. Parce que ce n'est pas une dépense.",.9),
# argent public
("Avant d'y venir, un détail. Vous n'êtes peut-être pas étudiant. Vous n'avez peut-être pas d'enfant dans ces écoles. Et pourtant, vous payez.",.5),
("Dans les groupes contrôlés, l'argent public représente entre quarante et soixante-dix pour cent du chiffre d'affaires. Dans certaines écoles, quatre-vingt-dix.",.4),
("La raison ? L'apprentissage. L'étudiant ne paie rien. L'école est payée par un système financé par les entreprises et l'État.",.4),
("Galileo répond qu'il s'agit d'un bon emploi des fonds publics, au service de formations qui mènent à un métier. Les inspecteurs, eux, demandent des contrôles bien plus stricts.",.9),
# la preuve
("[dramatic] Voici la preuve.",.5),
("Page trois du rapport. Je lis. Un recours important à l'endettement, qui, combiné à l'exigence de rentabilité, conduit les écoles à devoir générer, chaque année, une trésorerie suffisante.",.6),
("En clair ? Pour grandir vite, ces groupes achètent des écoles. Beaucoup d'écoles. Souvent à crédit. Et ce crédit, il faut le rembourser.",.5),
("Collège de Paris a créé ou absorbé une cinquantaine d'entités en deux ans. Galileo a pris le contrôle d'E M Lyon en deux mille vingt-deux.",.4),
("Et il faut aussi que ça rapporte. Dans l'un des groupes contrôlés, la marge atteint vingt et un pour cent du chiffre d'affaires. Avant les investissements, les impôts et la dette.",.5),
("Sur cent euros encaissés, vingt et un. Voilà la somme absente du tableau. Votre argent ne paie pas seulement votre école. Il peut aussi servir à rembourser l'achat de la suivante.",.5),
("Et quand le crédit pèse trop lourd ? L'un des deux groupes contrôlés était en redressement judiciaire au moment du rapport. Selon la presse, trois mille étudiants d'une de ses écoles se sont retrouvés sans cours, en pleine année.",.9),
# calcul
("Maintenant, votre portefeuille. Lina et Hugo veulent tous les deux un bac plus trois en gestion.",.4),
("Lina va à l'université. Cent soixante-dix-huit euros d'inscription, plus cent cinq euros de vie étudiante. Sur trois ans, huit cent quarante-neuf euros.",.4),
("Hugo choisit une école privée à dix mille euros. Sur trois ans, trente mille euros. Trente-cinq fois plus.",.5),
("Et sur ces trente mille euros, combien pour les salaires ? Même si l'école dépensait tout, environ sept mille cinq cents. Hors intervenants payés à la facture.",.4),
("Soyons honnêtes. Certaines écoles privées ouvrent de vraies portes. Et en apprentissage, Hugo ne paierait rien. Mais le prix ne prouve pas la qualité.",.9),
# gestes
("Alors, trois questions, avant de signer.",.4),
("Un. Quel diplôme, exactement ? Un « mastère » n'est pas un master. Demandez si la formation donne le grade de licence, ou de master.",.4),
("Deux. Combien d'heures de cours, devant un professeur ? Et combien d'enseignants permanents ? Demandez les chiffres par écrit.",.4),
("Trois. Que se passe-t-il si je pars en janvier ? Lisez la clause d'annulation avant de verser le premier euro.",.6),
("[whispers] Une bonne école vous répond en une minute. Une mauvaise vous rappelle qu'il ne reste que deux places.",.5),
("Et vous, combien ont coûté vos études ? Dites-le en commentaire.",.8),
("Mardi, on ouvre une bouteille de Coca-Cola.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
