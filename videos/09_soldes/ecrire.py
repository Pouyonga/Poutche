# Écrit script.json. (texte, pause après)
import json
P=[
("[dramatic] Cinq milliards et demi de dollars. C'est le bénéfice, en un an, d'une entreprise qui a écrit ceci dans son rapport annuel : chez nous, pas de soldes.",.5),
("Pas de soldes. Pas de coupons. [whispers] Et pourtant, c'est peut-être elle, la grande gagnante des soldes.",.6),
("Parce que quand vous voyez moins cinquante pour cent sur une vitrine, quelqu'un paie la différence. [curious] Le magasin ? La marque ? L'usine ? Ou vous, sans le savoir ?",.5),
("On a ouvert les rapports annuels, les enquêtes et les sanctions officielles. On va suivre l'argent, étiquette par étiquette.",1.0),

("[dramatic] Premier secret : les soldes sont une opération de sauvetage.",.7),
("On croit que c'est un cadeau. En réalité, c'est un moment où la loi autorise quelque chose d'interdit le reste de l'année : vendre à perte.",.5),
("Vendre à perte, c'est vendre un article moins cher que ce qu'il a coûté. Un commerçant n'a normalement pas le droit. Pendant les soldes, si.",.5),
("Mais il y a une condition. L'article doit déjà être en rayon, et déjà payé par le commerçant, depuis au moins trente jours. Interdit, aussi, d'acheter des produits juste pour les solder.",.5),
("Autrement dit, un article soldé, ce n'est pas une bonne surprise. C'est un article que personne n'a voulu au prix normal.",.6),
("Et il y en a beaucoup. Regardez H et M. Fin deux mille vingt-cinq, son stock représentait quinze virgule cinq pour cent de ses ventes de l'année. Des vêtements déjà payés, qui attendent.",.5),
("Or un manteau, c'est presque comme un yaourt. En janvier, il vaut encore quelque chose. En avril, il prend juste de la place.",.9),

("[dramatic] Deuxième secret : à moins cinquante, il ne reste presque rien.",.7),
("Faisons le calcul. Un manteau à cent euros. D'abord, la TVA : presque dix-sept euros partent à l'État. Il en reste quatre-vingt-trois.",.5),
("Ensuite, il faut payer le manteau lui-même. Pour l'estimer, on a pris la marge brute de H et M : cinquante-trois virgule quatre pour cent en deux mille vingt-cinq. Avec cette marge, le manteau a coûté environ trente-neuf euros.",.5),
("Au prix normal, il reste donc quarante-quatre euros pour payer le loyer, les vendeurs, l'électricité, et le bénéfice.",.5),
("Maintenant, le même manteau à moins cinquante. Vous payez cinquante euros. La TVA prend sa part. Le manteau, lui, a toujours coûté trente-neuf euros.",.5),
("[pause] Il reste moins de trois euros.",.7),
("Et à moins soixante-dix ? Le magasin perd presque quatorze euros à chaque vente. C'est un ordre de grandeur, chaque enseigne a ses propres marges. Mais la mécanique est la même partout.",.6),
("[curious] Alors pourquoi le faire ? Parce que le manteau est déjà payé. Entre récupérer vingt-cinq euros, et ne rien récupérer du tout, le choix est vite fait.",.5),
("Et puis, il y a la foule. Le président de l'Alliance du commerce, qui représente les grandes enseignes, l'a dit très franchement : se priver de cette espèce de communication gratuite, ce serait une pure folie.",.9),

("[curious] Alors, est-ce que les commerçants s'y retrouvent ? À Paris, la Chambre de commerce leur pose la question chaque année.",.4),
("Pendant les soldes d'hiver deux mille vingt-six, soixante-seize pour cent ont vu leurs ventes augmenter. Sur le papier, c'est une réussite.",.5),
("Mais attention : c'est le chiffre d'affaires, pas le bénéfice. Et quand on demande s'ils sont satisfaits, la moyenne tombe à cinquante-quatre pour cent. Chez les indépendants, quarante-deux.",.6),
("Donc la majorité des petites boutiques ne sont pas satisfaites de leurs soldes. Et pour comprendre pourquoi, il faut regarder ce qui se passe avant.",.9),

("[dramatic] Troisième secret : les soldes ont commencé sans vous.",.7),
("Avant même les soldes d'hiver deux mille vingt-six, près de huit entreprises de mode sur dix avaient déjà fait des ventes privées ou des promotions.",.5),
("Ventes privées, Black Friday, offres de Noël… Résultat, selon l'Institut français de la mode : sur les six premiers mois de deux mille vingt-cinq, un tiers des achats de vêtements se faisaient déjà en promotion.",.5),
("Et quand tout est en promo, tout le temps, le vrai prix, c'est lequel ? [pause] C'est là que certains ont trouvé une solution beaucoup plus rentable que les soldes. La fausse réduction.",.8),
("Entre octobre deux mille vingt-deux et août deux mille vingt-trois, la Répression des fraudes a relevé les prix de plusieurs milliers de produits sur le site de Shein. Le verdict tombe en juillet deux mille vingt-cinq.",.5),
("Cinquante-sept pour cent des annonces vérifiées n'offraient aucune baisse de prix. Dix-neuf pour cent, une baisse plus petite que promis. Et onze pour cent… étaient des hausses.",.6),
("[whispers] Vous avez bien entendu. Une promotion, qui augmente le prix.",.5),
("Amende : quarante millions d'euros. Et Shein n'est pas un cas isolé.",.5),
("En août deux mille vingt-six, c'est le tour de Boohoo, un site britannique. Cette fois, quarante-huit pour cent des annonces vérifiées étaient en réalité des augmentations. Presque une sur deux. Amende : deux virgule trois millions d'euros.",.6),
("Pensez-y. Le commerçant honnête, à moins cinquante, garde trois euros. Celui qui invente le prix barré, lui, ne perd rien. Il vend au prix normal, et vous repartez content.",1.0),

("[dramatic] Et maintenant, le vrai gagnant.",.7),
("Rappelez-vous l'entreprise du début. Elle s'appelle TJX. En Europe, vous la connaissez peut-être sous un autre nom : TK Maxx. Elle n'a pas de magasin en France, mais elle est en Allemagne, en Pologne, aux Pays-Bas, et depuis mars deux mille vingt-six, en Espagne.",.5),
("Son métier tient en une phrase de son rapport annuel. Acheter les fins de série des marques et des autres magasins. Les commandes annulées. Les surplus des usines.",.6),
("Vous voyez l'idée ? Une marque s'est trompée. Elle a trop produit, ou un client a annulé. Elle doit s'en débarrasser, vite. [pause] Et TJX est là, avec du cash, et plus de mille quatre cents acheteurs.",.5),
("Elle achète avec une grosse remise, et elle revend, selon elle, vingt à soixante pour cent sous le prix des magasins classiques. Tous les jours. Donc elle n'a pas besoin de soldes.",.5),
("[serious] Voici la phrase exacte. Notre pratique est de ne pas faire de promotions, comme les soldes ou les coupons.",.7),
("Le résultat ? Soixante milliards de dollars de ventes en un an. Et ces cinq milliards et demi de bénéfice.",.5),
("Pour comparer : sur cent euros vendus, H et M garde environ cinq euros. TJX, neuf.",.6),
("Il faut être précis : tout ne vient pas des invendus. Une partie est fabriquée spécialement pour elle, et elle l'écrit aussi. Mais le principe reste le même. [pause] Dans les soldes, celui qui vend à prix cassé souffre. Celui qui achète à prix cassé gagne.",1.0),

("[curious] Et il reste quelqu'un dont on ne parle jamais. La personne qui a cousu le vêtement.",.5),
("Selon une estimation de l'ONG Clean Clothes Campaign, sur un tee-shirt vendu vingt-neuf euros en Europe et fabriqué au Bangladesh, les ouvriers touchent zéro virgule six pour cent. Moins de vingt centimes.",.5),
("Plein tarif, ou à moins cinquante, pour eux, rien ne change. Ils n'ont pas de soldes. [pause] Ils n'ont que le petit prix.",1.0),

("Alors, qui gagne vraiment ? On récapitule. La petite boutique sauve ce qu'elle peut. La grande enseigne vide ses stocks, et fait venir du monde. Le tricheur encaisse, jusqu'à ce qu'il se fasse prendre. Et le déstockeur ramasse les erreurs de tous les autres.",.6),
("Et vous ? Vous pouvez gagner aussi. À trois conditions.",.4),
("Un : notez le prix avant. Le prix barré doit en principe être le plus bas des trente derniers jours. Une simple photo de l'étiquette suffit.",.5),
("Deux : cherchez le mot soldes. Hors saison, le mot est interdit. Une promo, un déstockage, une offre spéciale, ce ne sont pas des soldes, et la règle des trente jours en rayon ne s'applique pas.",.5),
("Trois : essayez avant d'acheter. En magasin, si la taille ne va pas, rien n'oblige à vous reprendre l'article. En ligne, vous avez quatorze jours pour changer d'avis.",.9),
("[dramatic] La meilleure affaire des soldes, ce n'est pas l'étiquette la plus rouge. [pause] C'est l'article que vous auriez acheté sans elle.",.8),
("Dites-le-moi en commentaire : quel est votre pire achat en soldes ? Et abonnez-vous. C'est gratuit, et ça, ce n'est pas un prix barré.",.8),
("[curious] La prochaine fois, on ouvre les comptes d'un géant qui vacille : Nike.",1.5),
]
json.dump({"voice_id":"998HqMPADqk0al83Y4Uy","model_id":"eleven_v3","voice_settings":{"stability":0.0,"similarity_boost":0.85,"use_speaker_boost":True},"tempo":1.0,"paragraphs":[p for p,_ in P],"pauses":[q for _,q in P]},open('script.json','w'),ensure_ascii=False,indent=1)
t=' '.join(p for p,_ in P);print(len(P),len(t.split()),len(t))
