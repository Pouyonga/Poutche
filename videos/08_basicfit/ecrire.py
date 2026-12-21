# Écrit script.json. (texte, pause après)
import json
P=[
("[dramatic] Le premier janvier. Des milliers de Français vont prendre la même résolution. [pause] Cette année, je me mets au sport.",.5),
("Ils vont s'inscrire. Ils vont y aller. Une fois, deux fois, trois fois. [whispers] Et puis, un jour, plus du tout.",.6),
("Sauf que l'abonnement, lui, continue.",.6),
("[curious] Chez Basic-Fit, ces abonnés ont même un nom. Un nom officiel, écrit noir sur blanc dans un document destiné aux investisseurs. [pause] Les abonnés dormants.",.6),
("Combien sont-ils ? Combien rapportent-ils ? Et surtout, est-ce que tout le modèle repose sur eux ? On a ouvert les comptes. [serious] Et la réponse est plus surprenante que le cliché.",1.0),

("Au départ de Basic-Fit, il y a un joueur de tennis. René Moos, un Néerlandais. En mille neuf cent quatre-vingt-quatre, il arrête sa carrière professionnelle, et il se met à gérer des clubs de tennis. Puis il y ajoute des salles de sport.",.5),
("En deux mille dix, son groupe rachète une petite chaîne à bas prix. Elle a vingt-huit clubs. Elle s'appelle Basic-Fit.",.5),
("Aujourd'hui, le groupe compte plus de deux mille deux cents clubs en Europe, et plus de six millions d'abonnements. Son premier pays, et de loin, c'est la France : environ neuf cents salles.",.6),
("Et tout ça, à partir de vingt-cinq euros. [curious] Alors, comment on gagne de l'argent à ce prix-là ?",.9),

("[dramatic] Premier secret : la salle qui ne se remplit jamais.",.7),
("Une salle Basic-Fit compte en moyenne trois mille trente-cinq abonnés. Trois mille. C'est la population d'une petite ville.",.5),
("[curious] Vous avez déjà vu trois mille personnes dans une salle de sport ? Moi non plus.",.5),
("La réponse est cachée dans le rapport annuel, dans un petit tableau du chapitre développement durable. Nombre de visites par abonné et par semaine : une virgule deux.",.6),
("Faites le calcul. Trois mille abonnés, une virgule deux visite par semaine : ça donne environ cinq cent vingt passages par jour. Sur vingt-quatre heures, parfois.",.5),
("Autrement dit, un jour normal, plus de huit abonnés sur dix ne viennent pas. [pause] Et c'est exactement pour ça que ça marche.",.6),
("Imaginez que tout le monde tienne sa résolution, et vienne trois fois par semaine. On passerait à mille trois cents personnes par jour. Dans la même salle. Avec les mêmes machines.",.6),
("C'est le principe du buffet à volonté. Le prix est bas parce que presque personne ne mange à volonté.",1.0),

("[dramatic] Deuxième secret : l'abonné qui ne coûte rien.",.7),
("Une salle de sport, c'est surtout des coûts fixes. Ouvrir un club, c'est un million trois cent mille euros en moyenne. Ensuite, il y a le loyer, l'électricité, les machines.",.4),
("Et très peu de personnel. Basic-Fit l'écrit : à peu près trois postes à temps plein par club.",.5),
("Que la salle soit vide ou pleine, la facture est presque la même. Donc au début, chaque abonnement sert à payer les murs. Selon Basic-Fit, un club commence à gagner de l'argent à partir de mille cinq cents abonnés.",.5),
("Et après ? [whispers] Après, regardez bien cette page.",.5),
("C'est la présentation aux investisseurs d'octobre deux mille vingt-six. On y lit : zéro coût supplémentaire. Et juste à côté : chaque abonné de plus génère de l'argent pur, à un coût marginal proche de zéro.",.7),
("Trois cents euros par an et par abonné. Trois cents abonnés de plus par club. Mille sept cents clubs. [serious] À l'arrivée, plus de cent cinquante millions d'euros. Sans pousser un seul mur.",1.0),

("[dramatic] Troisième secret : les dormants.",.7),
("Voici la page que presque personne n'a lue. Basic-Fit appelle abonné dormant quelqu'un qui n'a pas mis un pied dans un club depuis plus de six mois.",.4),
("Six mois. Et qui paie toujours.",.5),
("Leur part, en moyenne sur les douze derniers mois ? Onze virgule un pour cent. [pause] Un abonné sur neuf.",.6),
("Rapporté aux cinq virgule deux millions d'abonnés des clubs Basic-Fit, ça fait environ cinq cent soixante-quinze mille personnes. Plus que la ville de Lyon.",.6),
("[curious] Et combien ça rapporte ? Basic-Fit ne le dit pas. Alors on a fait le calcul, avec son propre chiffre : trois cents euros par an.",.5),
("On arrive à environ cent soixante-dix millions d'euros par an. C'est un ordre de grandeur, pas un chiffre officiel. Mais mettez-le à côté du bénéfice net de deux mille vingt-cinq.",.5),
("[serious] Quatorze millions. [pause] Les abonnés qui ne viennent plus paieraient douze fois le bénéfice de toute l'entreprise.",.8),
("Attention, ça ne veut pas dire que le bénéfice vient uniquement d'eux. Tous les abonnés paient les mêmes murs. Mais s'ils partaient tous demain, les coûts, eux, ne bougeraient presque pas. Et le bénéfice de l'an dernier aurait disparu.",1.0),

("[curious] Mais pourquoi on continue à payer un endroit où on ne va plus ?",.5),
("Deux économistes, Stefano DellaVigna et Ulrike Malmendier, ont suivi plus de sept mille sept cents membres de clubs de sport américains. Leur étude porte un titre magnifique : Payer pour ne pas aller à la salle.",.5),
("Résultat : avec un abonnement au mois, les gens venaient à peu près quatre fois par mois. La séance leur revenait à plus de dix-sept dollars. Avec un simple carnet, ils auraient payé dix.",.5),
("Huit abonnés sur dix auraient économisé de l'argent en payant à la séance.",.5),
("Et le détail le plus cruel : entre leur dernière séance et le jour où ils résilient, il s'écoulait en moyenne plus de deux mois. Deux mois payés… [whispers] pour rien.",.6),
("Leur explication principale tient en un mot : l'excès de confiance. On n'achète pas une salle de sport. On achète la personne qu'on espère devenir.",1.0),

("[serious] Bon. À ce stade, le coupable est tout trouvé. Basic-Fit voudrait que vous restiez sur votre canapé. [pause] Eh bien, c'est plus compliqué que ça.",.6),
("Regardez la même page, mais en entier. Début deux mille vingt-quatre, les dormants étaient quatorze virgule neuf pour cent. Ils sont onze virgule un aujourd'hui. Leur part baisse, et Basic-Fit s'en félicite.",.5),
("[curious] Pourquoi se réjouir de perdre des clients qui paient sans rien coûter ?",.5),
("Parce qu'un dormant, un jour, ouvre son relevé de compte. Et ce jour-là, il s'en va. Un abonné qui vient, lui, reste.",.5),
("Basic-Fit l'écrit dans son rapport : pour garder un abonné le plus longtemps possible, la clé, c'est de le faire venir régulièrement.",.5),
("Un abonné reste en moyenne vingt-quatre mois. À un peu plus de vingt-cinq euros par mois, ça fait environ six cents euros. Chaque mois gagné, sur cinq millions d'abonnés, c'est énorme.",.6),
("Alors le client idéal, ce n'est pas celui qui ne vient jamais. Et ce n'est pas non plus celui qui vient tous les jours. [whispers] C'est celui qui vient juste assez… pour ne pas résilier.",1.0),

("Et justement, résilier, parlons-en. Basic-Fit dit que ça prend trente secondes dans son application. Son patron assure que c'est fait exprès, pour créer de la confiance.",.4),
("C'est vrai, mais il manque une précision. En France, depuis juin deux mille vingt-trois, la loi oblige les entreprises à proposer la résiliation en ligne.",.5),
("Et la même année, l'État a annoncé une amende de soixante-huit mille cinq cents euros contre Basic-Fit, après une enquête dans le Nord. Parmi les reproches : des clients mal informés, notamment sur les conditions de résiliation.",.6),
("Surtout, trente secondes pour cliquer, ce n'est pas trente secondes pour partir. Regardez la page des tarifs. Contrat de cinquante-deux semaines, obligatoires.",.5),
("Et regardez le prix. Vingt-quatre euros quatre-vingt-dix-neuf… non pas par mois, mais toutes les quatre semaines. [curious] Vous voyez la différence ?",.5),
("Dans une année, il y a douze mois. Mais il y a treize fois quatre semaines. [pause] Donc treize paiements. Sur un an, avec l'inscription, on arrive à presque trois cent quarante-cinq euros.",.6),
("Dernier détail : mettre son abonnement en pause sans frais. Dans la formule la moins chère, c'est barré. C'est inclus seulement dans la plus chère.",1.0),

("[curious] Alors, est-ce que Basic-Fit se gave ? Regardons le résultat final.",.4),
("En deux mille vingt-cinq, un virgule quatre milliard d'euros de chiffre d'affaires. Et quatorze millions de bénéfice net. Un euro sur cent.",.5),
("Où passe le reste ? Dans les salles, les loyers, les machines. Et dans les intérêts d'une dette de plus d'un milliard d'euros, qui a servi à grandir vite, et à racheter une chaîne allemande, Clever Fit.",.5),
("Notre lecture ? Basic-Fit n'est pas une arnaque. À vingt-cinq euros, si vous y allez, c'est une très bonne affaire. [serious] Mais elle est bonne pour vous… parce qu'elle est mauvaise pour votre voisin.",1.0),

("Donc, avant de signer votre bonne résolution, trois choses à savoir.",.4),
("Un : divisez. Une séance par semaine, ça vous revient à un peu plus de six euros. Une séance par mois, à vingt-sept.",.5),
("Deux : si vous doutez, regardez la formule Flex. Elle coûte dix euros de plus toutes les quatre semaines, mais sans l'année obligatoire. D'après notre calcul, elle revient moins cher si vous arrêtez avant huit mois environ.",.5),
("Trois : mettez une alerte dans votre téléphone, un mois avant la fin de vos cinquante-deux semaines. Pas pour résilier. Juste pour vous poser la question.",.9),
("[dramatic] Basic-Fit ne vend pas du sport. Il vend un accès. [pause] Le sport, c'est vous qui devez l'apporter.",.8),
("Alors, soyez honnêtes, dites-le-moi en commentaire : votre dernière séance, elle remonte à quand ?",.5),
("Et abonnez-vous. C'est gratuit, et pour une fois, vous avez le droit de dormir. [curious] La prochaine fois, on s'attaque aux soldes. Et à la vraie question : qui gagne de l'argent quand tout est à moins cinquante ?",1.5),
]
json.dump({"voice_id":"998HqMPADqk0al83Y4Uy","model_id":"eleven_v3","voice_settings":{"stability":0.0,"similarity_boost":0.85,"use_speaker_boost":True},"tempo":1.0,"paragraphs":[p for p,_ in P],"pauses":[q for _,q in P]},open('script.json','w'),ensure_ascii=False,indent=1)
t=' '.join(p for p,_ in P);print(len(P),len(t.split()),len(t))
