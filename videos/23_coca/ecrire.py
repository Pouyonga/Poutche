import json
P=[
("[dramatic] Même magasin. Même jour. Un Coca-Cola, un euro cinquante-quatre le litre. Le cola du magasin, soixante-dix-neuf centimes.",.4),
("Presque le double. Pour de l'eau, du sucre, des bulles et des arômes.",.4),
("[curious] Le plus étonnant ? L'entreprise Coca-Cola n'a sans doute jamais touché votre bouteille. Ce n'est pas elle qui l'a remplie.",.4),
("Alors, qui fabrique vraiment votre Coca ? Et pourquoi le payez-vous si cher ? À cause de la taxe sur le sucre ? De la recette ? De l'usine ?",.4),
("On a ouvert les comptes de deux entreprises. Celle qui remplit la bouteille. Et celle qui possède le nom. L'une des deux gagne deux fois plus que l'autre, sur chaque euro vendu.",1.0),
# ticket
("Commençons par l'étiquette. Un Carrefour, en région parisienne, le vingt-neuf mars deux mille vingt-six. Ces deux étiquettes ont été photographiées le même jour.",.4),
("Coca-Cola, un litre vingt-cinq. Un euro quatre-vingt-treize.",.4),
("Le cola Carrefour, un litre et demi. Un euro dix-neuf. La bouteille est plus grande. Et elle coûte moins cher.",.5),
("Au litre, l'écart est de soixante-quinze centimes. C'est lui, notre mystère. Où vont ces soixante-quinze centimes ?",.9),
# suspect 1
("Premier suspect. La taxe sur le sucre.",.5),
("Elle existe, et elle est lourde. En mars deux mille vingt-cinq, elle a presque doublé pour les sodas les plus sucrés.",.4),
("Voici le barème officiel. En deux mille vingt-six, trente-cinq euros soixante-trois pour cent litres. Donc, près de trente-six centimes par litre de Coca.",.4),
("Sur votre bouteille, cela fait quarante-cinq centimes. Ajoutez la T V A, dix centimes. Total pour l'État : cinquante-cinq centimes. Plus d'un quart du prix.",.5),
("[whispers] Vous le saviez, vous, que plus d'un quart de votre bouteille partait à l'État ?",.4),
("Sauf que le cola Carrefour paie la taxe, lui aussi. Il est un peu moins sucré, alors il paie moins. Vingt et un centimes le litre.",.4),
("Faites la différence. La taxe explique quinze centimes d'écart. Sur soixante-quinze. Il en reste soixante.",.9),
# suspect 2
("Deuxième suspect. La recette.",.5),
("La fameuse formule secrète. Alors, comparons les étiquettes. Chez Carrefour : eau gazéifiée, sucre, caramel, acide phosphorique, arômes naturels, caféine.",.4),
("Chez Coca-Cola ? Eau gazéifiée, sucre, caramel, acide phosphorique, arômes naturels, dont la caféine. Presque mot pour mot.",.5),
("Bien sûr, les arômes ne sont pas les mêmes. Le goût non plus. Et vous avez le droit de préférer l'original.",.4),
("Mais est-ce si net ? En Nouvelle-Zélande, une association de consommateurs a fait goûter neuf colas à l'aveugle, à onze personnes. Neuf disaient préférer Coca-Cola. Le gagnant ? Pepsi.",.4),
("La recette donne un goût. Elle ne suffit pas à expliquer un prix double.",.9),
# suspect 3
("Troisième suspect. L'usine.",.5),
("En France, elle a un nom : Coca-Cola Europacific Partners. Une autre entreprise, cotée en Bourse, dont la maison américaine ne possède qu'une minorité. Avec ses usines, ses camions, ses commerciaux.",.4),
("C'est elle qui mélange. C'est elle qui remplit. C'est elle qui vend aux magasins.",.4),
("Se gave-t-elle ? Ses comptes disent ceci. Vingt milliards neuf cents millions d'euros de ventes. Deux milliards huit cents millions de bénéfice d'exploitation.",.4),
("Treize pour cent. C'est bien. Mais elle doit payer l'eau, le sucre, le plastique, les machines, les livreurs. L'usine gagne de l'argent. Mais elle n'est pas la grande gagnante.",.9),
# bascule
("Alors, qui est le grand gagnant ? Regardez ce que l'usine achète.",.5),
("Dans son rapport annuel, l'embouteilleur l'écrit. Il achète la totalité de ses concentrés à une seule entreprise. The Coca-Cola Company, à Atlanta.",.4),
("Il n'a pas le choix du fournisseur. Et le prix ? La phrase est dans le rapport. Il n'y a aucune limite aux prix que la maison américaine peut lui demander.",.5),
("Pour les bouteilles françaises, ce concentré peut même venir du Var. À Signes, une usine appartient directement à la maison américaine. Ce qui en sort, ce n'est pas du Coca. C'est sa base.",.4),
("La facture ? En deux mille vingt-cinq, quatre milliards et demi d'euros. Pour les concentrés, surtout. Rapporté aux volumes, cela fait vingt centimes par litre.",.4),
("Vingt centimes le litre, pour des arômes. Et un nom.",.9),
# preuve
("[dramatic] Voici la preuve.",.5),
("Rapport annuel de The Coca-Cola Company, déposé aux États-Unis en février deux mille vingt-six. L'entreprise y explique son métier. Elle vend des concentrés, et des sirops. À des embouteilleurs.",.5),
("Ce sont eux qui ajoutent l'eau. Eux qui ajoutent le sucre. Eux qui remplissent les bouteilles.",.4),
("Et voici le résultat. Quand elle vend cent euros, produire lui en coûte moins de quarante. Il lui reste soixante et un euros soixante de marge brute.",.5),
("À la fin, une fois les bureaux et la publicité payés, son bénéfice d'exploitation atteint vingt-neuf pour cent des ventes. L'embouteilleur, lui, s'arrête à treize.",.5),
("Celui qui remplit la bouteille gagne treize. Celui qui possède le nom gagne vingt-neuf.",.5),
("Et ce nom, il faut l'entretenir. Cinq milliards quatre cents millions de dollars de publicité, en un an. Presque quinze millions de dollars par jour.",.4),
("[curious] Voilà nos soixante centimes. On ne peut pas les répartir au centime près : le magasin garde sa marge secrète. Mais ce qu'ils achètent, avant tout, ce ne sont pas des bulles. C'est une marque.",.9),
# calcul
("Maintenant, votre portefeuille. Deux familles boivent la même chose. Deux litres et demi de cola par semaine.",.4),
("Les Martin achètent du Coca-Cola. Un euro cinquante-quatre le litre. Sur un an, deux cents euros.",.4),
("Les Bernard achètent le cola du magasin. Soixante-dix-neuf centimes le litre. Sur un an, cent trois euros.",.4),
("Quatre-vingt-dix-sept euros d'écart. Pour le même volume.",.5),
("Soyons honnêtes. Si vous aimez vraiment le goût du Coca, personne ne vous oblige à changer. Mais au moins, vous savez ce que vous payez.",.9),
# gestes
("Alors, trois gestes au rayon.",.4),
("Un. Ne regardez que le prix au litre. Il est écrit en tout petit, sous le grand prix.",.4),
("Deux. Méfiez-vous des mini canettes. Que Choisir a calculé : trois euros douze le litre. Le double de la grande bouteille.",.4),
("Trois. Faites le test chez vous. Deux verres, sans étiquette. Si personne ne voit la différence, vous venez de gagner quatre-vingt-dix-sept euros.",.6),
("[whispers] Dans une bouteille de Coca, le plus cher, ce n'est pas ce que vous buvez. C'est ce que vous lisez dessus.",.5),
("Et vous, Coca-Cola ou le cola du magasin ? Dites-le en commentaire.",.8),
("Vendredi, on ouvre les comptes de Tesla.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
