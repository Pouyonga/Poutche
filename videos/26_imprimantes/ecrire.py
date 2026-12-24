import json
P=[
("[dramatic] Une imprimante Epson, soixante-neuf euros quatre-vingt-dix-neuf. Son jeu de cartouches grand format : cent un euros quatre-vingt-dix-neuf.",.4),
("Même marque. Même site. Et l'encre coûte plus cher que la machine.",.4),
("[curious] Le plus étonnant ? Cette encre, la même marque la vend aussi en bouteille. Et là, une page couleur revient à moins d'un centime.",.4),
("Alors, pourquoi l'encre en cartouche coûte-t-elle si cher ? Parce qu'elle est difficile à fabriquer ? À cause de la recherche ? Ou du magasin, qui prend sa part ?",.4),
("On a ouvert les comptes du géant américain H P. La réponse tient dans une phrase, prononcée par son patron de l'époque. Et elle concerne aussi votre bureau.",1.0),
# décor
("Commençons par votre ticket. Epson annonce trois cent cinquante pages en couleur, au maximum, avec ce jeu de cartouches.",.4),
("Cent deux euros, divisés par trois cent cinquante. Vingt-neuf centimes la page. Avant même d'avoir payé le papier.",.5),
("Soyons précis. Il existe un petit format, moins cher à l'achat. Mais il imprime moins longtemps.",.4),
("Chez Canon, même histoire. L'imprimante, quarante-neuf euros quatre-vingt-quinze. Le lot de cartouches grand format, soixante et un euros quatre-vingt-quinze.",.4),
("Et ce n'est pas nouveau. En deux mille vingt et un, Que Choisir reprenait ce calcul. Un millilitre d'eau de parfum ? Un euro trente-neuf. Un millilitre d'encre ? Deux euros quatre-vingt-deux.",.4),
("[whispers] L'encre coûtait deux fois plus cher que le parfum.",.9),
# suspect 1
("Premier suspect. L'encre serait chère à fabriquer.",.5),
("Pour le savoir, il suffit de regarder un autre rayon. Chez Epson toujours, il existe des imprimantes à réservoir. Pas de cartouche : on verse l'encre avec une bouteille.",.4),
("Le prix d'une bouteille ? Onze euros quatre-vingt-dix-neuf. Il en faut quatre. Quarante-huit euros environ.",.4),
("Et avec ces quatre bouteilles, Epson annonce jusqu'à sept mille cinq cents pages en couleur.",.5),
("Le calcul est brutal. En cartouche, vingt-neuf centimes la page. En bouteille, moins d'un centime.",.4),
("Et ce n'est pas nous qui le disons le mieux. C'est Epson. Un seul jeu de bouteilles remplace jusqu'à soixante-douze cartouches.",.5),
("Si l'encre était un trésor, la bouteille serait hors de prix. Elle ne l'est pas. Premier suspect, écarté.",.9),
# suspect 2
("Deuxième suspect. La recherche.",.5),
("C'est l'argument classique. Une goutte minuscule, une chimie précise, des années de travail. Tout cela existe vraiment.",.4),
("Mais combien ça coûte ? Ouvrons le rapport annuel de H P. En deux mille vingt-six, la recherche représente deux virgule six pour cent des ventes.",.4),
("Sur cent euros encaissés, moins de trois euros. Et ce chiffre compte aussi les ordinateurs. La recherche existe. Mais elle n'explique pas un prix pareil.",.9),
# suspect 3
("Troisième suspect. Le magasin.",.5),
("Il pourrait gonfler l'étiquette. Sauf que nos deux prix, au début de cette vidéo, ne viennent pas d'un magasin. Ils viennent du site d'Epson.",.4),
("Pas de rayon, pas de vendeur, pas d'intermédiaire. Et la cartouche reste plus chère que la machine.",.4),
("Trois suspects. Aucun ne tient. Et si on posait la question à l'envers ?",.5),
("[whispers] Et si ce n'était pas l'encre qui est trop chère… mais l'imprimante qui ne l'est pas assez ?",1.0),
# pistes : verrou
("Que Choisir l'écrit. Les imprimantes grand public sont vendues quasiment à prix coûtant. Quand on ne gagne rien sur la machine, il faut que vous reveniez.",.4),
("Et surtout, que vous ne partiez pas chez un autre. Car des cartouches compatibles existent. Selon les tests de Que Choisir, elles font économiser entre trente et soixante pour cent, dans la plupart des cas.",.5),
("Alors, la machine surveille. En Italie, l'autorité de la concurrence a examiné les imprimantes H P. Un logiciel reconnaît la cartouche. Si elle n'est pas d'origine, l'imprimante peut refuser d'imprimer.",.4),
("Le problème, pour l'autorité ? Les acheteurs n'étaient pas bien prévenus. L'amende : dix millions d'euros.",.5),
("Dans son rapport annuel, H P l'écrit à ses actionnaires, comme un risque. L'entreprise pourrait ne pas réussir à empêcher l'usage de cartouches imitées dans ses imprimantes.",.5),
("Il y a aussi l'abonnement. Vous payez chaque mois, et l'encre arrive chez vous. Pratique. Mais lisez les conditions.",.4),
("Quand vous résiliez, H P désactivera à distance les cartouches d'abonnement. Même s'il reste de l'encre dedans.",.5),
("Et en France ? Epson est poursuivi devant le tribunal de Nanterre. Le parquet lui reproche, entre autres, de bloquer l'impression alors que la cartouche n'est pas vide.",.4),
("Attention. Quand nous préparons cette vidéo, aucune condamnation n'est prononcée. L'audience était fixée au vingt-cinq février deux mille vingt-sept.",.9),
# la preuve
("[dramatic] Voici la preuve.",.5),
("Janvier deux mille vingt-quatre, à Davos. Le patron de H P à l'époque, Enrique Lores, explique son métier. « Nous perdons de l'argent sur la machine. Nous gagnons de l'argent sur les consommables. »",.6),
("Tout est là. L'imprimante, c'est l'appât. Le produit, c'est l'encre.",.5),
("Et les comptes le confirment. En deux mille vingt-six, l'impression rapporte seize milliards et demi de dollars à H P. Les consommables, l'encre et le toner, pèsent presque onze milliards.",.4),
("Deux dollars sur trois. Les imprimantes pour la maison ? Un milliard. Sept pour cent.",.5),
("Regardez aussi le bénéfice. Les ordinateurs de H P se vendent presque trois fois plus. Et pourtant, c'est l'impression qui gagne le plus.",.4),
("[curious] Et le client qui imprime peu, ou qui achète l'encre ailleurs ? Le même patron l'a dit. C'est un mauvais investissement.",.9),
# calcul
("Maintenant, votre portefeuille. Inès et Marc impriment la même chose. Une page couleur par jour, pendant quatre ans.",.4),
("Inès choisit la petite imprimante, à soixante-dix euros. Il lui faudra au moins quatre jeux de cartouches grand format. Total, quatre cent soixante-dix-huit euros.",.4),
("Marc choisit l'imprimante à réservoir. Deux cent soixante euros, hors promotion. Ça fait mal, le jour de l'achat. Mais l'encre livrée avec suffit pour les quatre ans.",.4),
("Même usage. Marc dépense deux cent dix-huit euros de moins.",.5),
("Soyons honnêtes. Si vous imprimez trois pages par mois, le réservoir n'a aucun intérêt. La petite imprimante, ou le magasin de photocopies, vous coûtera moins cher.",.9),
# gestes
("Alors, trois gestes avant d'acheter.",.4),
("Un. Oubliez le prix de l'imprimante. Regardez le prix de sa recharge, et divisez par le nombre de pages. C'est le seul vrai prix.",.4),
("Deux. Avant d'acheter des cartouches compatibles, vérifiez votre modèle exact, et les avis récents. Certaines machines les refusent.",.4),
("Trois. Abonné à l'encre ? Avant de résilier, achetez une cartouche normale. Sinon, votre imprimante s'arrête.",.6),
("[whispers] Une imprimante pas chère, ce n'est pas une bonne affaire. C'est le début de la facture.",.5),
("Et vous, combien avez-vous payé votre dernière cartouche ? Dites-le en commentaire.",.8),
("Mardi, on ouvre les comptes de Decathlon.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
