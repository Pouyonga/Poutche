import json
P=[
("[dramatic] Trente pour cent. C'est ce qu'Uber Eats affiche, sur sa page tarifs pour les restaurants. Trente pour cent, sur chaque commande livrée.",.4),
("Et ce chiffre, vous ne le verrez jamais sur votre ticket.",.4),
("[curious] Votre ticket montre la livraison. Il montre les frais de service. Mais il ne montre pas le plus gros. Et souvent, vous le payez sans le savoir.",.4),
("Alors, pourquoi votre burger coûte-t-il plus cher sur l'application qu'au comptoir ? À cause du livreur ? Des frais affichés ? D'un restaurant trop gourmand ?",.4),
("On a ouvert les comptes d'Uber. On a lu l'étude de l'État sur les livreurs. Et la réponse se cache à un endroit que personne ne regarde : le prix du menu.",1.0),
# décor
("D'abord, est-ce vrai ? En mars deux mille vingt, l'association de consommateurs C L C V compare quatre applications de livraison, en France.",.4),
("Résultat : le prix du menu en ligne est toujours plus élevé que sur place. Leur exemple : un menu sandwich à six euros quatre-vingt-dix sur place. Neuf euros vingt sur Uber Eats. Et la livraison n'est pas encore comptée.",.4),
("L'étude date un peu. Alors, prenons la plus récente. Décembre deux mille vingt-six, en Australie. Le gendarme de la concurrence a comparé, lui aussi.",.4),
("Sur les plats relevés, dix-huit à vingt-trois pour cent plus chers. Là encore, avant les frais.",.5),
("Tous les restaurants ne le font pas. Mais quand le prix monte, qui touche la différence ?",.9),
# suspect 1
("Premier suspect. Le livreur.",.5),
("Il pédale sous la pluie, il apporte le repas chaud. On se dit que l'argent est pour lui.",.4),
("En avril deux mille vingt-six, une autorité de l'État a publié les chiffres. Chez Uber Eats, une course rapporte au livreur quatre euros quatre-vingt-dix, en moyenne.",.4),
("Elle dure presque quatorze minutes. Et avant la suivante, il attend encore quatorze minutes, sans être payé.",.4),
("Depuis deux mille vingt et un, son revenu horaire en course a baissé de vingt-deux pour cent. Sans compter l'inflation.",.5),
("Si votre burger coûte plus cher, ce n'est pas parce que le livreur s'enrichit. Premier suspect, écarté.",.9),
# suspect 2
("Deuxième suspect. Les frais affichés.",.5),
("La livraison. Les frais de service. Ils existent, et ils piquent. Mais regardez bien où ils sont : en bas du ticket. Après le prix du burger.",.4),
("Ils expliquent pourquoi la commande coûte plus cher. Ils n'expliquent pas pourquoi le burger, lui, a déjà augmenté.",.9),
# suspect 3
("Troisième suspect. Le restaurant.",.5),
("Après tout, c'est lui qui fixe le prix. Alors, il en profite ?",.4),
("Faisons le calcul. Un burger à quinze euros au comptoir. Sur l'application, le restaurant l'affiche à dix-huit. Vingt pour cent de plus.",.4),
("L'application prend trente pour cent. Il lui reste douze euros soixante.",.5),
("[whispers] Vous payez trois euros de plus. Et lui touche deux euros quarante de moins.",.4),
("Pour retrouver ses quinze euros, il devrait afficher le burger à vingt et un euros quarante-trois. En Australie, plus d'un petit commerce sur cinq déclare perdre de l'argent sur ces applications.",.9),
# bascule
("Trois suspects. Aucun n'a l'argent. Alors, où est-il ?",.5),
("L'association l'avait écrit dès deux mille vingt. Le restaurateur gonfle ses prix pour compenser la commission. Et, je cite, c'est donc le consommateur qui paye.",.5),
("Cette commission, la voici, sur la page d'Uber Eats pour les restaurants. Uber livre ? Trente pour cent. Le client est abonné Uber One ? Trente-trois pour cent.",.4),
("Vous avez bien lu. Quand vous payez l'abonnement pour économiser, la part demandée au restaurant augmente.",.5),
("Et si vous passez chercher votre commande vous-même ? Quinze pour cent. Même sans livreur.",.9),
# preuve
("[dramatic] Voici la preuve.",.5),
("Rapport annuel d'Uber, déposé en février deux mille vingt-six. Une phrase, dans les règles comptables. Dans la majorité des commandes, la commission payée par les commerçants est un pourcentage fixe du prix du repas.",.6),
("Un pourcentage. Du prix du repas. Donc, si le restaurant augmente son burger pour s'en sortir, Uber touche plus.",.5),
("Regardez les comptes. En deux mille vingt-cinq, les clients ont commandé pour quatre-vingt-onze milliards de dollars de livraisons dans le monde. Uber en a gardé dix-sept, avant de payer ses coûts.",.4),
("Presque un dollar sur cinq. Ce n'est pas tout du bénéfice. Une grande part repart vers les livreurs et les promotions.",.4),
("Mais ce qui reste grossit vite. Trois milliards et demi de dollars, plus quarante-cinq pour cent en un an.",.5),
("[curious] Voilà la réponse. Votre burger coûte plus cher parce que la commission est cachée dedans. Et sur votre ticket, pas une ligne ne vous le dit.",.9),
# calcul
("Maintenant, votre portefeuille. Emma et Karim aiment le même burger. Quinze euros au comptoir. Une fois par semaine.",.4),
("Emma commande sur l'application. Dix-huit euros le burger, plus quatre euros de frais. Vingt-deux euros.",.4),
("Karim appelle le restaurant, et passe le prendre en rentrant. Quinze euros.",.4),
("Sept euros d'écart, chaque semaine. Sur un an, trois cent soixante-quatre euros.",.5),
("Soyons honnêtes. Se faire livrer chez soi, c'est un vrai service. Le soir où vous êtes malade, ça vaut sept euros. Mais autant le savoir.",.9),
# gestes
("Alors, trois gestes avant de commander.",.4),
("Un. Ouvrez la carte du restaurant sur son propre site. Comparez avec l'application. L'écart vient souvent de la commission.",.4),
("Deux. Vous passez le chercher ? Appelez directement. Le restaurant ne perd pas quinze pour cent, et vous évitez le prix gonflé.",.4),
("Trois. Vous aimez ce restaurant ? Demandez s'il livre lui-même. Certains le font, et gardent alors la totalité du prix.",.6),
("[whispers] La livraison n'est jamais offerte. Elle est juste écrite ailleurs.",.5),
("Et vous, quel est l'écart le plus fou que vous ayez vu ? Dites-le en commentaire.",.8),
("Vendredi, on ouvre une cartouche d'encre.",.6),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
