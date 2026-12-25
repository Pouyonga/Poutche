import json
P=[
("[dramatic] Regardez ces deux chiffres. Depuis janvier deux mille vingt-cinq, le cacao a perdu la moitié de sa valeur. Et dans les magasins français, le chocolat a pris seize pour cent.",.5),
("Le premier chiffre vient de la Banque mondiale. Le second, de l'Insee. Deux sources officielles, et deux courbes qui se tournent le dos.",.4),
("[curious] Alors, qui garde la différence ?",.5),
("Dans quelques jours, vous allez acheter des œufs, des lapins, des poules. L'an dernier, l'un d'eux coûtait cent euros le kilo.",.4),
("Le cacao ? Les taxes ? Votre supermarché ? On a trois suspects. Et une phrase, dans un document de Lindt, qui change tout.",1.0),
# décor
("D'abord, l'addition. Depuis quatre ans, Que Choisir relève les prix des chocolats de Pâques.",.4),
("Neuf pour cent de hausse en deux mille vingt-trois. Cinq pour cent l'année suivante. Puis quatorze. Puis quatre.",.4),
("En tout, trente-six pour cent en quatre ans. Sur la même période, l'inflation, c'est quatorze.",.4),
("Et les grandes marques sont devant. L'an dernier : Ferrero Rocher, plus dix pour cent. Milka, plus huit. Lindt et Kinder, plus sept.",.4),
("À chaque fois, on vous a donné la même explication. Le cacao.",.9),
# suspect 1
("Premier suspect. Le cacao.",.5),
("Et au départ, c'est vrai. Les récoltes ont été mauvaises en Afrique de l'Ouest. Début deux mille vingt-trois, le kilo de fèves valait moins de trois dollars. Deux ans plus tard, presque onze.",.4),
("Puis tout s'est retourné. En mars deux mille vingt-six, il était retombé à trois dollars vingt-quatre.",.4),
("Soyons précis : depuis, il est remonté. Cinq dollars trente-quatre en novembre. Mais cela reste moitié moins qu'au sommet.",.4),
("Les fabricants ont une réponse : le délai. Le chocolat de Pâques est fait avec du cacao acheté des mois plus tôt, parfois au plus haut. C'est exact.",.4),
("Mais savez-vous combien il y a de cacao dans votre lapin ? Prenons un lapin au lait de cent grammes. On a fait le calcul.",.4),
("[pause] Une vingtaine de centimes.",.5),
("Vingt centimes de fèves, au cours de novembre. Au plus haut, c'était environ quarante. Or le lapin Lindt de cent grammes coûtait déjà, en deux mille vingt-cinq, quatre euros trente-huit.",.4),
("[whispers] Retirez ces vingt centimes. Le lapin reste au-dessus de quatre euros.",.5),
("Il y a aussi le lait, le sucre, l'usine, l'emballage, le transport. Mais la fève, à elle seule, n'explique pas l'étiquette.",.9),
# suspect 2
("Deuxième suspect. Les taxes.",.5),
("Et là, il y a une vraie bizarrerie. Un lapin en chocolat noir est taxé à cinq et demi pour cent. Le même lapin, au lait : vingt pour cent.",.4),
("C'est écrit noir sur blanc par l'administration fiscale. Sur votre lapin à quatre euros trente-huit, la TVA pèse soixante-treize centimes. Plus de trois fois le cacao.",.4),
("Surprenant ? Oui. Coupable ? Non. Ces taux n'ont pas changé. Ils n'expliquent donc pas la hausse.",.9),
# suspect 3
("Troisième suspect. Votre supermarché.",.5),
("Le dix-sept février deux mille vingt-six, Carrefour et Intermarché sont interrogés au Sénat. Et ils accusent les grandes marques.",.4),
("Un directeur de Carrefour raconte : des industriels demandent huit à plus de dix pour cent de hausse, alors que le cacao a perdu trente à quarante pour cent en quelques mois.",.4),
("La centrale d'achat d'Intermarché parle de hausses abusives. Et elle donne deux noms : Lindt et Ferrero.",.4),
("Bien sûr, les supermarchés prêchent pour leur paroisse. Mais un relevé leur donne plutôt raison. L'an dernier, les chocolats à leur marque sont restés stables. Ceux des grandes marques ont pris cinq pour cent. À nuancer : l'année d'avant, c'était l'inverse.",.9),
# preuve
("[dramatic] Voici la preuve.",.5),
("Juillet deux mille vingt-six. Lindt présente ses résultats aux investisseurs. Et explique ses hausses de prix.",.4),
("La plupart, dit le groupe, avaient été décidées en deux mille vingt-cinq. Avec une exception.",.5),
("Je traduis : « L'exception, c'était Pâques, où nous avons augmenté les prix pour la saison deux mille vingt-six. »",.6),
("Pâques. Au moment même où le cacao touchait son plus bas.",.5),
("Résultat du semestre : des prix en hausse de onze virgule huit pour cent. Des volumes en baisse de sept et demi. Et une marge qui ne recule pas. Elle monte un peu : de onze à onze virgule deux.",.4),
("Lindt se défend : le groupe dit avoir payé son cacao plus cher, et ne profiter de la baisse qu'en deux mille vingt-sept. C'est sa version, et elle est écrite dans le même document.",.9),
# retournement
("Mais l'histoire ne s'arrête pas là. Car à Pâques, il s'est passé quelque chose que toutes les marques redoutent.",.4),
("[curious] Les clients ont reposé le lapin.",.5),
("En Allemagne, un commerçant l'a retiré de ses rayons. Trop cher, disait-il. En Suisse, plus d'un mois après Pâques, il en restait des piles. Même à moins soixante-quinze pour cent.",.4),
("Et devinez la suite. Lindt a baissé des prix. En Suisse, jusqu'à vingt pour cent sur certains chocolats.",.4),
("Fin septembre, le groupe a cité les pays où il a ajusté ses tarifs : l'Allemagne, la Suisse, l'Autriche. La France n'est pas dans cette liste.",.5),
("[whispers] Voilà la réponse. Le prix de votre lapin ne suit pas seulement le cacao. Il suit ce que vous acceptez de payer.",.4),
("Là où les clients ont dit non, le prix a baissé.",.9),
# calcul
("Et pour vous, qu'est-ce que ça change ? Prenons deux familles, et le même budget : vingt-quatre euros. C'est la dépense moyenne d'un foyer à Pâques, selon le Syndicat du chocolat.",.4),
("Sophie achète des Kinder Surprise. Plus de soixante euros le kilo. Avec son budget, elle repart avec quatre cents grammes, pas plus.",.4),
("Marc prend le canard en chocolat au lait de Lidl. Moins de vingt euros le kilo. Il repart avec un kilo deux cents.",.4),
("Trois fois plus de chocolat, pour le même prix. Et ce canard à petit prix, c'est lui qui arrive en tête du test de Que Choisir. Le lapin à cent euros le kilo ? Dernier.",.9),
# gestes
("Alors, trois gestes avant la chasse aux œufs.",.4),
("Un. Ne regardez pas le prix. Regardez le prix au kilo. Il est obligatoire, en tout petit, sur l'étiquette du rayon.",.4),
("Deux. Comparez avec une simple tablette. Au kilo, un Kinder Surprise coûte six fois plus cher qu'une tablette au lait de marque distributeur.",.4),
("Trois. Si vous pouvez, attendez le lendemain. Après Pâques, un lapin invendu ne vaut plus le même prix. Le chocolat, lui, n'a pas changé.",.6),
("[whispers] Vous pensiez subir le prix du cacao. En réalité, à chaque passage en caisse, c'est vous qui votez.",.5),
("Et chez vous, à Pâques : grande marque, ou marque du supermarché ? Dites-le-nous en commentaire.",.8),
("Vendredi, on ouvre les comptes de Lidl.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
