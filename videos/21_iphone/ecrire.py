import json
P=[
("[dramatic] « L'une des meilleures choses à faire pour rendre les gens accros à l'écosystème. »",.4),
("Cette phrase n'est pas d'un concurrent. Elle est d'un dirigeant d'Apple, dans un courriel à son patron, Tim Cook.",.4),
("Votre iPhone, vous pensez l'avoir payé une fois. L'iPhone dix-sept coûte mille cent dix-neuf euros.",.4),
("[curious] Mais en quatre ans, trois petites options d'Apple peuvent vous coûter mille deux cent trente-neuf euros. Plus cher que le téléphone.",.5),
("Alors, où Apple gagne-t-il le plus, une fois que vous avez payé ? Sur le chargeur et la coque ? Sur la casse ? Ou sur la batterie qui fatigue ?",.4),
("On a ouvert le rapport annuel d'Apple. La réponse tient en deux pourcentages. Et elle n'est pas dans la boîte.",1.0),
# suspect 1
("Premier suspect. Les accessoires.",.5),
("Vous ouvrez la boîte. Un téléphone, un câble. Et pas de chargeur. Chez Apple, l'adaptateur coûte dix-neuf euros.",.4),
("La coque en silicone ? Cinquante-neuf euros. Les écouteurs sans fil les moins chers ? Cent quarante-neuf euros.",.4),
("Total, deux cent vingt-sept euros. C'est cher. Mais vous payez une seule fois. Et rien ne vous oblige à acheter ceux d'Apple.",.5),
("Dans son rapport, Apple range les accessoires avec les montres et les écouteurs. En un an, ces ventes n'ont presque pas bougé. La croissance est ailleurs.",.9),
# suspect 2
("Deuxième suspect. La casse.",.5),
("Votre iPhone dix-sept tombe. L'écran est mort. Chez Apple, sans assurance, comptez quatre cent cinq euros.",.4),
("Prenons un modèle plus ancien, l'iPhone quinze. Écran et batterie, chez Apple, presque quatre cent quarante-huit euros. Chez un réparateur indépendant, on a trouvé cent soixante-dix-neuf euros.",.4),
("Deux fois et demie moins cher. Mais l'écran n'est pas présenté comme une pièce d'Apple. Et Apple prévient. Une pièce inconnue peut réduire la valeur de reprise de votre téléphone.",.5),
("La casse coûte donc très cher. Mais c'est un accident. On ne casse pas son écran tous les mois. Or Apple, lui, encaisse tous les mois.",.9),
# suspect 3
("Troisième suspect. La batterie, et le fameux iPhone ralenti.",.5),
("En deux mille vingt, Apple a accepté de payer vingt-cinq millions d'euros en France. Le motif exact ? Une pratique commerciale trompeuse, par omission.",.4),
("Apple n'avait pas prévenu ses clients qu'une mise à jour pouvait ralentir leur téléphone. L'amende punit ce silence. Elle ne prouve pas qu'Apple voulait vous en vendre un neuf.",.5),
("Et une batterie usée se remplace. Cent neuf euros pour un iPhone dix-sept. Avant de changer de téléphone, commencez par là.",.4),
("Trois suspects. Trois vraies dépenses. Mais aucune n'explique le plus gros.",1.0),
# la piste
("[whispers] Le plus gros commence par un message que vous connaissez peut-être.",.4),
("[dramatic] Votre stockage iCloud est presque saturé.",.6),
("Apple vous offre cinq gigaoctets pour sauvegarder vos photos. C'est écrit dans ce communiqué. Regardez la date. Juin deux mille onze.",.4),
("Quinze ans plus tard, l'iPhone dix-sept démarre à deux cent cinquante-six gigaoctets. Et le cadeau ? Toujours cinq.",.4),
("Forcément, ça déborde. Alors vous payez. Quatre-vingt-dix-neuf centimes par mois. Puis deux euros quatre-vingt-dix-neuf. Et qui résilie un abonnement qui garde ses photos ?",.5),
("Est-ce que ça compte, pour Apple ? Son rapport annuel répond. Les services ont augmenté, surtout grâce à la publicité et au stockage en ligne.",.9),
# commission
("Deuxième piste. Les abonnements que vous prenez dans une application.",.5),
("Prenez YouTube Premium. Dans l'application, sur iPhone, seize euros quatre-vingt-dix-neuf par mois.",.4),
("Sur le site, avec un simple navigateur, douze euros quatre-vingt-dix-neuf. Le même abonnement. Quatre euros d'écart. Quarante-huit euros par an.",.5),
("C'est Google qui fixe ce prix, pas Apple. Mais quand vous payez dans l'application, Apple prend une commission. En Europe, elle est de vingt-six pour cent, puis quinze après la première année.",.4),
("Et pendant longtemps, Apple limitait le droit des applications à vous dire que c'était moins cher ailleurs. En avril deux mille vingt-cinq, la Commission européenne lui a infligé cinq cents millions d'euros d'amende.",.9),
# google
("Troisième piste. La recherche. Celle-là, vous ne la payez pas. Quelqu'un la paie pour vous.",.4),
("Quand vous cherchez dans Safari, vous tombez sur Google. Ce n'est pas un hasard. Selon la justice américaine, Google a versé à Apple environ vingt milliards de dollars, pour la seule année deux mille vingt-deux.",.5),
("Le téléphone est vendu. Et il rapporte encore.",1.0),
# preuve
("Voici la preuve.",.5),
("Rapport annuel d'Apple, deux mille vingt-six. Sur les appareils, la marge brute est de trente-neuf pour cent. Sur les services, soixante-seize pour cent.",.5),
("Autrement dit, sur cent euros de téléphone, il reste trente-neuf euros à Apple. Sur cent euros de services, il en reste soixante-seize. Avant les salaires, la recherche et les impôts.",.5),
("Les services, c'est iCloud, la musique, l'assurance, la boutique d'applications, la publicité. Un quart des ventes. Mais quarante pour cent de la marge.",.5),
("[dramatic] Voilà la réponse. Ce qui rapporte le plus, à chaque euro, ce n'est pas l'objet dans votre poche. C'est ce que vous payez chaque mois pour continuer à vous en servir.",.6),
("Et pourquoi ne partez-vous pas ? Relisons ce courriel de deux mille treize.",.4),
("« Qui va acheter un téléphone Samsung, s'il a déjà acheté ses applications et ses films ? Il doit dépenser des centaines de plus, pour retrouver ce qu'il a aujourd'hui. »",.5),
("Tout est dit. Chaque achat rend le départ un peu plus cher.",.5),
("Soyons justes. Dans ce procès, la juge n'a pas retenu que les clients étaient enfermés. Les preuves ne suffisaient pas. Beaucoup restent, simplement, parce qu'ils sont contents.",.9),
# calcul
("Maintenant, votre portefeuille. Léa et Hugo ont le même iPhone dix-sept. Ils le gardent quatre ans.",.4),
("Léa dit oui à tout. Le stockage, deux cents gigaoctets. Cent quarante-trois euros. Apple Music. Cinq cent soixante-quinze euros. L'assurance AppleCare. Cinq cent vingt euros.",.4),
("Total, mille deux cent trente-neuf euros. Plus que son téléphone.",.5),
("Hugo, lui, sauvegarde ses photos sur son ordinateur. Il écoute sa musique gratuitement, avec de la publicité. Et il ne prend pas d'assurance.",.4),
("Et si chacun casse son écran une fois ? Léa ajoute vingt-neuf euros. Hugo, quatre cent cinq.",.4),
("Même dans ce cas, Hugo dépense huit cent soixante-trois euros de moins.",.5),
("Attention. Si vous cassez souvent votre téléphone, l'assurance peut valoir le coup. Au deuxième écran, elle devient rentable.",.8),
# gestes
("Alors, trois gestes, ce soir.",.4),
("Un. Ouvrez les réglages, touchez votre nom, puis abonnements. Tout est là. Supprimez ce que vous n'utilisez plus.",.4),
("Deux. Avant de vous abonner dans une application, regardez le prix sur le site. Deux minutes, et parfois quarante-huit euros par an.",.4),
("Trois. Le stockage déborde ? Vous pouvez sauvegarder votre iPhone sur un ordinateur. C'est gratuit, et c'est Apple qui l'explique.",.6),
("[whispers] Un iPhone ne s'achète pas une fois. Il s'achète un petit peu, tous les mois.",.5),
("Et vous, combien payez-vous à Apple chaque mois ? Vérifiez, et dites-le en commentaire.",.8),
("Vendredi, on ouvre les comptes des écoles de commerce : où va votre argent ?",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
