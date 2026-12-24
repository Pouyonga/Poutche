import json
P=[
("[dramatic] Vingt-trois février deux mille vingt-trois. Auchan, Casino, Super U, Intermarché, Monoprix : cinq enseignes rappellent leurs yaourts en pot de verre. Le même jour.",.4),
("Et ce jour-là, une sixième marque les rejoint. La Laitière.",.5),
("Six marques. Un seul problème : un risque de morceaux de verre. Et sur les six fiches officielles… le même numéro d'usine.",.6),
("Pourtant, en rayon, la grande marque coûte en général bien plus cher. [curious] Si tout sort de la même usine, où part la différence ?",.6),
("Une recette au rabais ? Une petite usine que personne ne connaît ? Un magasin qui se sacrifie pour vous ? On a vérifié chaque piste, documents officiels en main. Et la réponse, un industriel l'a donnée devant le Sénat.",1.0),
# contexte
("D'abord, une précision. Ces pots ont été retirés de la vente en deux mille vingt-trois. Le but n'est pas de vous faire peur. C'est de suivre le numéro.",.5),
("Ce numéro, vous l'avez chez vous. Sur le lait, le fromage, le jambon, cherchez un petit ovale. En haut, FR, pour la France. Et au milieu, une sorte d'adresse.",.4),
("Prenons celui des yaourts. Cinquante-neuf, c'est le département : le Nord. Cent soixante-cinq, c'est la commune : Cuincy. Zéro trente, c'est l'établissement. Et sur la fiche de La Laitière, le nom apparaît : Lactalis Nestlé.",.6),
("Un cas isolé ? Non. En novembre deux mille vingt-six, Yoplait rappelle ses Panier aux fruits. Un goût piquant, à cause de levures. Sans risque pour la santé, précise la fiche. Le lendemain, Auchan et Aldi rappellent des yaourts aux fruits. Même défaut. Même numéro. L'usine est à Vienne, en Isère.",.5),
("Le comté râpé Entremont, et celui de Carrefour ? Même numéro. La crème Yoplait, et la crème Pâturages d'Intermarché ? Même numéro. La bûche de chèvre Président, et celles de Carrefour, de Super U, de Casino, de Monoprix ? Encore le même numéro.",.5),
("Attention : un rappel, c'est une photo à un instant donné. Un magasin peut changer d'usine. Mais ces fiches prouvent une chose. Sous deux étiquettes, il y a parfois la même usine.",.8),
("Et ça vous concerne à chaque passage en caisse. D'après le rapport du Sénat de mai deux mille vingt-six, les marques de magasin pèsent trente-six pour cent des ventes. Et elles coûtent, en moyenne, vingt-cinq à trente-cinq pour cent de moins que les grandes marques.",.4),
("Un test diffusé sur TF1 trouve le même écart. Dix euros vingt-neuf pour le panier de grandes marques. Sept euros neuf pour celui du magasin.",.5),
("Prenons Sonia et Marc. Sonia n'achète que des grandes marques : soixante euros de produits par semaine. Marc prend les mêmes, en marque du magasin. Il paie entre trente-neuf et quarante-cinq euros. Au bout d'un an, l'écart va de sept cent quatre-vingts à presque mille cent euros.",.5),
("Jusqu'à mille euros par an, pour des produits qui sortent parfois des mêmes usines. [curious] Qu'est-ce qu'on paie, au juste ?",1.0),
# suspect 1
("Premier suspect : la recette.",.4),
("C'est la première idée qui vient. Si c'est moins cher, c'est forcément moins bon. Alors on a comparé deux yaourts à la vanille, en pot de verre, sur le site d'Auchan.",.4),
("La Laitière : quatre-vingt-dix pour cent de lait entier, neuf virgule cinq pour cent de sucre. Le yaourt Auchan : quatre-vingt-sept pour cent de lait entier, sept virgule neuf pour cent de sucre. Et des deux côtés, un arôme naturel de vanille.",.5),
("Ce n'est donc pas la même recette. Le magasin écrit son propre cahier des charges. Mais cherchez le yaourt au rabais… La différence se joue à quelques grammes.",.5),
("Est-ce vrai pour tout ? Non. En deux mille vingt-cinq, le magazine Soixante Millions de consommateurs a étudié quatre-vingts produits de marques de magasin. Chez Leclerc, il critique la présence de certains additifs. Leclerc conteste la méthode. La leçon, c'est que ça se vérifie produit par produit.",.5),
("Mais sur nos deux yaourts, difficile de voir trente pour cent d'écart. Le premier suspect n'explique pas tout.",.9),
# suspect 2
("Deuxième suspect : la petite usine inconnue.",.4),
("Et là, surprise : c'est souvent vrai. Selon les industriels de l'alimentaire, quatre-vingts pour cent des marques de magasin viennent de petites et moyennes entreprises, ou d'entreprises de taille intermédiaire.",.4),
("Certains supermarchés ont même leurs propres usines. C'est le cas d'Intermarché, avec Agromousquetaires.",.5),
("Mais les géants aussi sont dans le jeu. Dix-huit février deux mille vingt-six, au Sénat. Deux responsables de Sodiaal prêtent serment. Sodiaal, c'est la coopérative laitière de Yoplait et de Candia.",.4),
("On leur demande ce que pèsent les marques de magasin. Réponse : dans leurs ventes aux grandes surfaces françaises, la moitié. Une moitié en grandes marques. L'autre moitié, en marques de distributeur. Du lait, de l'emmental, du beurre, de la crème.",.5),
("[curious] Mais pourquoi fabriquer un produit qui vous fait concurrence, juste à côté, en moins cher ?",.4),
("Un autre industriel a répondu à huis clos. Si nous voulons que les grandes surfaces distribuent nos marques nationales, nous n'avons pas d'autre choix que de fabriquer leurs produits. [pause] Et il ajoute : nous sommes dans l'obligation de faire tourner nos outils industriels.",.5),
("Une usine à l'arrêt coûte cher. Alors elle tourne, pour tout le monde. Mais ça ne nous dit toujours pas où part la différence.",.9),
# suspect 3
("Troisième suspect : le magasin généreux.",.4),
("L'idée est séduisante. Le supermarché gagnerait moins sur sa propre marque, pour protéger votre pouvoir d'achat. Alors, regardons les marges.",.4),
("Selon le Sénat, la marge du magasin tourne autour de trente-cinq pour cent sur sa propre marque. Et entre vingt-cinq et trente pour cent sur les grandes marques. En proportion, il gagne donc plus avec la moins chère.",.5),
("Soyons justes : trente-cinq pour cent d'un petit prix, ça peut faire moins d'argent que vingt-cinq pour cent d'un gros. Et cette marge doit encore payer les salaires, l'énergie, les magasins. Mais ça ne ressemble pas à un sacrifice.",.5),
("Et il y a plus surprenant. Regardez cette courbe, publiée dans le rapport. En juin deux mille sept, tout part de cent. En juin deux mille vingt-cinq, les grandes marques sont à cent vingt. Les marques de magasin, à cent quarante-deux.",.5),
("Autrement dit, le produit que vous prenez pour faire des économies a augmenté deux fois plus vite que l'autre. Il reste moins cher. Mais l'écart s'est réduit.",.9),
("Récapitulons. La recette n'explique pas tout. L'usine est parfois la même. Et le magasin ne se sacrifie pas. Alors, où part la différence ?",1.0),
# réponse
("[dramatic] Dans l'étiquette.",.7),
("Une première partie est facile à comprendre. La grande marque paie sa publicité, ses recherches, ses nouveautés. Celle du magasin n'a pas ces frais : en général, elle sort donc moins chère de l'usine. Et elle arrive souvent après. Un représentant des industriels laitiers l'a dit au Sénat : lorsqu'un produit plaît, il bascule en duplication sous marque de distributeur, à la saison suivante.",.5),
("Mais il y a une autre partie, dont on parle beaucoup moins. Qui décide du prix de la grande marque, en rayon ? Ce n'est pas la grande marque. [pause] C'est le supermarché. Il fixe les deux prix.",.6),
("Et parfois, il choisit de creuser l'écart. Voici la preuve.",.8),
("Audition au Sénat, tome deux, page six cent quarante-deux. Le même représentant raconte ce qu'il a vécu dans une PME. Le distributeur avait volontairement positionné une marge extrêmement élevée sur un produit de marque. Alors que son prix de vente industriel était du même niveau que celui du produit équivalent du magasin.",.6),
("Traduction : à la sortie de l'usine, les deux produits étaient vendus à peu près au même prix. C'est en rayon que l'un est devenu cher. Et l'autre, une bonne affaire.",.5),
("Un témoignage, ce n'est pas une statistique. Et cet homme parle au nom des industriels. Mais un distributeur, lui aussi, reconnaît que sa marque lui sert aussi à négocier. Leur existence, écrit-il, nous permet de maîtriser des processus de fabrication, qui nous servent ensuite, à négocier avec les industriels.",.6),
("Le supermarché occupe donc trois places à la fois. Il est votre vendeur. Il est le client de l'usine. Et il est le concurrent de la marque qu'il vend.",.9),
# et vous
("Alors, que faire devant le rayon ? Trois réflexes.",.4),
("Un. Retournez le produit, et lisez l'ovale. Si le numéro est le même que sur la grande marque, les deux sortent du même établissement. Ça marche pour les produits laitiers, la viande, le poisson. Pas pour les pâtes, ni pour le café.",.4),
("Deux. Comparez les deux listes d'ingrédients. Même usine ne veut pas dire même recette. Dix secondes suffisent.",.4),
("Trois. Regardez le prix au kilo, pas le prix du paquet. Et vérifiez à chaque fois : une grande marque en promotion peut passer sous celle du magasin.",.9),
# chute
("[dramatic] Vous pensiez choisir entre deux usines. Parfois, vous choisissez seulement entre deux étiquettes. Et c'est le même magasin qui écrit les deux prix.",.7),
("Ce soir, ouvrez votre frigo, et cherchez l'ovale. Quel numéro trouvez-vous ? Dites-le en commentaire.",.4),
("Et si vous voulez voir les documents que personne ne lit, abonnez-vous.",.6),
("La prochaine fois : où part vraiment le prix de votre forfait de ski ?",.8),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
