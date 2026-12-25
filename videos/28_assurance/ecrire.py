import json
P=[
("[dramatic] « Totalement anormal. » Ce n'est pas un client en colère qui parle. C'est le gendarme des assurances.",.35),
("Sur dix euros de cotisations, dit-il, seuls deux servent à couvrir les sinistres des clients. Voire moins.",.35),
("Et parmi les contrats visés, il y a celui qu'on vous propose avec chaque téléphone neuf.",.35),
("[curious] Alors, où passent les huit autres euros ?",.4),
("Les écrans cassés ? Les petites lignes ? Un courtier voyou ? On a trois suspects. Et une phrase, dans un rapport officiel, qui donne la réponse.",.9),
# décor
("D'abord, la scène. Vous la connaissez.",.3),
("Vous venez de choisir votre téléphone. Vous avez la boîte en main. Et là, on vous demande : « Et s'il tombe ? »",.35),
("Chez SFR, l'assurance va de deux à dix-neuf euros par mois, selon le modèle. Prenons la formule à quinze euros.",.35),
("Quinze euros, ça ne fait pas peur. Sur deux ans, cela fait trois cent soixante.",.35),
("Pour une assurance auto ou habitation, le même gendarme donne un autre chiffre. Sur dix euros, environ huit et demi reviennent aux clients. Ici, deux.",.35),
("Précision importante : il parle des assurances vendues avec un produit. Le téléphone, mais aussi le voyage. C'est un ordre de grandeur, pas le chiffre de SFR.",.9),
# suspect 1
("Premier suspect. Les écrans cassés.",.35),
("Réparer coûte cher, c'est vrai. L'écran d'un iPhone dix-sept, chez Apple : quatre cent cinq euros.",.35),
("On se dit donc que l'argent part en réparations. Mais relisez la phrase. Les réparations, les remplacements, les vols : tout cela, ce sont les deux euros.",.35),
("[whispers] Les huit autres ne réparent rien.",.9),
# suspect 2
("Deuxième suspect. Les petites lignes.",.35),
("On a ouvert une notice. Celle de SFR, avec l'assureur Chubb. Il faut être juste : la casse est couverte, et il n'y a aucune franchise à payer.",.35),
("Mais regardez ce qui ne l'est pas. Vous perdez votre téléphone ? Exclu. Il disparaît sans explication ? Exclu.",.35),
("On vous le vole, alors que vous l'aviez laissé visible dans un lieu public ? Exclu aussi. Pensez à la table d'un café.",.35),
("Et parfois, l'histoire devient absurde. Celle-ci est racontée par le médiateur de l'assurance, à propos d'un autre contrat.",.35),
("Un assuré fait tomber son téléphone dans le métro. Il l'envoie en réparation, comme son contrat le demande. Le colis arrive. [pause] Il est vide.",.4),
("L'assureur refuse. Et le médiateur lui donne raison : le contrat ne couvrait pas la perte pendant le transport.",.35),
("Les petites lignes expliquent pourquoi deux euros seulement reviennent aux clients. Elles ne disent pas qui garde le reste.",.9),
# suspect 3
("Troisième suspect. Le courtier voyou.",.35),
("Souvenez-vous de la Sfam. Trente euros de remise à la Fnac, contre une assurance présentée comme facile à résilier.",.35),
("En deux mille dix-neuf, amende de dix millions d'euros. En décembre deux mille vingt-quatre, son patron est condamné à deux ans de prison, dont seize mois ferme. Il a fait appel. Il reste donc présumé innocent.",.35),
("Le coupable idéal ? Presque. Car la société est en liquidation depuis avril deux mille vingt-quatre.",.35),
("Or, un an plus tard, en mars deux mille vingt-cinq, le gendarme des assurances tire encore la sonnette d'alarme. La Sfam n'est plus là. Le problème, si.",1.0),
# preuve
("[dramatic] Voici la preuve.",.4),
("Rapport du médiateur de l'assurance, page seize. Il cite le numéro deux du gendarme.",.35),
("« Il arrive que le produit constitue principalement une source de revenus pour la chaîne de distribution, et ne présente qu'un intérêt marginal pour le client. »",.5),
("La chaîne de distribution. En clair : ceux qui vous vendent le contrat.",.35),
("Et il fixe une limite à ne pas dépasser. Une commission de soixante-quinze pour cent.",.4),
("[whispers] Soixante-quinze pour cent. Sur dix euros, sept euros cinquante pour ceux qui vendent.",.35),
("Tous les contrats n'en sont pas là. Il vise les pires. Mais dès deux mille quinze, l'autorité européenne des assurances donnait une moyenne, pour l'assurance mobile : quarante pour cent.",.35),
("Quatre euros sur dix pour vendre. Deux pour vous dépanner. Le reste couvre la gestion, les taxes et la marge de l'assureur.",.4),
("Voilà pourquoi on insiste autant. En deux mille dix-sept, un délégué syndical de la Fnac le racontait à Que Choisir : cinq euros de commission pour le vendeur, dans certains magasins, à chaque contrat gardé plus d'un mois.",.35),
("Le vendeur n'est pas le méchant de l'histoire. Il est payé pour poser la question.",.35),
("Et la question marche si bien que certains signent sans le savoir. Dans l'assurance mobile, environ six réclamations sur dix portent sur ce point : le client dit qu'il n'a pas vraiment consenti.",.9),
# calcul
("Et vous, alors ? Faut-il la prendre ? Prenons Julie et Karim. Même téléphone, pendant deux ans.",.35),
("Julie paie l'assurance à quinze euros. Karim ne paie rien. Il met la même somme de côté.",.35),
("Personne ne casse son écran. Julie a dépensé trois cent soixante euros. Karim les a toujours.",.35),
("Maintenant, chacun le casse une fois. Julie ne paie rien de plus. Karim sort quatre cent cinq euros.",.35),
("L'assurance gagne. [pause] De quarante-cinq euros.",.4),
("Voilà le vrai calcul. Si vous cassez un téléphone tous les ans, elle peut valoir le coup. Sinon, vous payez surtout pour qu'on vous la vende.",.9),
# gestes
("Alors, trois réflexes.",.3),
("Un. Regardez ce que vous avez déjà. Au Crédit Agricole, par exemple, la carte Visa Premier couvre vos achats soixante jours, contre la casse accidentelle et le vol avec agression.",.35),
("Deux. Vous avez signé trop vite ? Vous avez trente jours pour renoncer, sans pénalité, si vous n'avez pas déclaré de sinistre.",.35),
("Trois. Ouvrez votre relevé bancaire. Cherchez une petite ligne, chaque mois, pour un téléphone que vous n'avez peut-être plus. Après un an, vous pouvez résilier quand vous voulez.",.6),
("[whispers] On vous demande toujours : « Et s'il tombe ? » Demandez plutôt : « Et vous, combien vous touchez ? »",.5),
("Et vous, votre téléphone est-il assuré ? Dites-nous combien vous payez, en commentaire.",.8),
("Mardi, on s'attaque au prix de vos œufs de Pâques.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),tempo=1.06,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
