import json
P=[
# ouverture
("Lis cette ligne. Une commission officielle demande la circulation à gauche, pour tout un pays. L'Angleterre ? Non. La France, en mille neuf cent douze !",.35),
("Pourquoi vouloir faire rouler la France à gauche ?",.5),
("Pour copier les Anglais ? On pourrait le croire. Un ministre rêvait même de voir, sur les routes de France, leurs panneaux « Keep to the left ». Gardez la gauche.",.4),
("Sauf qu'à l'époque, en Allemagne, en Belgique, en Espagne et en Suisse, on roule surtout à droite. À la frontière, bon courage !",.45),
("La raison est ailleurs. Un journal l'avait imprimée deux ans plus tôt. Cette page, on va la retrouver.",.7),
# jeu
("Mais d'abord, monte. C'est toi qui conduis. On est en mille neuf cent douze, et ton volant est à droite, comme dans presque toutes les voitures françaises.",.4),
("Devant toi, une charrette de foin. Elle avance au pas. Pour la doubler, il faut passer par la gauche. Quand la voie est libre, dis « maintenant ».",3.4),
("Alors, qu'est-ce que tu as vu ? Du foin.",.6),
("Pour apercevoir la route, tu dois sortir presque toute ta voiture. Et si quelqu'un arrive en face… il est un peu tard pour réfléchir.",.7),
("Maintenant, assieds-toi à gauche. Même voiture, même charrette. Et là, tu vois la route !",.6),
("En mille neuf cent quatre, un lecteur de Roanne s'en plaint déjà à un journal automobile. Coincé derrière une voiture, assis à droite, il ne peut pas voir si le chemin est libre. Il demande donc une chose toute simple : installer le conducteur à gauche. Comme aujourd'hui, à Lille, à Dakar ou à Abidjan.",.45),
("Le journal lui répond. Sa réponse tient en un mot. Je te la garde pour plus tard.",.5),
("Parce que huit ans après, la commission propose tout autre chose : faire passer à gauche les voitures, les charrettes et les chevaux du pays entier. Quel rapport avec ce siège ?",.8),
# le cocher
("Commençons par lui. Qu'est-ce qu'il fait à droite ? Regarde plus haut, là où s'assoit le cocher. Son fouet, il le tient le plus souvent dans la main droite. Assis à droite, il l'agite au-dessus du vide, pas sur le chapeau de son voisin.",.45),
("Dans l'automobile, il n'y a plus de cheval, plus de fouet. Mais on garde le siège à droite. Surtout par habitude.",.6),
# la pagaille
("Et sur la route, c'était quoi, la règle ? Depuis mille huit cent cinquante et un, sur les grandes routes, on se croise à droite. Ça, c'est la loi.",.4),
("Mais qui roule, au juste ? À l'époque, sur cent kilomètres parcourus, soixante-cinq le sont avec des chevaux. Vingt-sept à vélo. Et seulement huit avec un moteur !",.5),
("Alors, dans la vraie vie… Près de la frontière belge, on se croise « indifféremment à droite ou à gauche ». Imagine ça sur ton trajet de ce matin. Un mot circule à l'époque : la « gabegie de la route ». En clair, le bazar.",.5),
("On raconte aussi que tout viendrait des chevaliers et de leur épée, ou de Napoléon. J'ai cherché. Je n'ai trouvé aucun document d'époque qui le prouve. Alors je te montre ceux que j'ai.",.5),
("Dans une thèse de mille neuf cent douze, il y a une petite note, tout en bas. Elle rappelle que les trains français, eux, roulent à gauche. « Chacun le sait » ! C'est encore vrai presque partout, sauf surtout en Alsace et en Moselle. La prochaine fois que tu attends sur un quai, regarde.",.6),
# les taxis
("Mais la place du volant, est-ce que ça change vraiment quelque chose ? À Paris, des taxis roulent avec le volant à gauche, d'autres à droite. En mille neuf cent dix, un rapport compare leurs taux d'accidents. Volant à gauche : un et demi pour cent. Volant à droite : six à sept pour cent !",.45),
("Attention quand même. L'auteur du rapport se bat pour le volant à gauche. Ses chiffres l'arrangent bien.",.45),
("En avril, un constructeur qui pense comme lui organise une démonstration. Trois voitures. Deux ont le volant à gauche, une à droite. Les deux premières se faufilent. La troisième…",1.2),
("La troisième, dit le rapport, « est restée en route ». Elle n'est pas en panne ! Son conducteur, assis à droite, doit sans arrêt déporter sa voiture, un coup à gauche, un coup à droite, pour voir devant.",.7),
# le vote
("Tout semble dire : bougez ce volant ! La commission, elle, vote sur la route. Et c'est la gauche qui gagne. Avec combien de voix d'avance, d'après toi ?",1.5),
("Une seule.",1.0),
("Et dans cette commission, il y a un cas curieux : un journaliste, Baudry de Saunier. Depuis longtemps, il fait campagne pour mettre le volant à gauche. Pourtant, le voilà qui défend la circulation à gauche ! Qu'est-ce qui a pu le faire changer d'avis ?",.7),
# ghana
("Est-ce qu'un pays peut seulement changer de côté ? Oui. Viens au Ghana. En mille neuf cent soixante-quatorze, on y roule encore à gauche, comme les Anglais. Chez ses voisins, en Côte d'Ivoire, au Togo et dans le futur Burkina Faso, on roule à droite.",.4),
("À la frontière d'Aflao, tu quittes le Togo en roulant à droite… et quelques mètres plus loin, il faut passer à gauche.",.45),
("Alors, le quatre août, tout le pays change de côté. Pendant des mois, on a prévenu tout le monde, même les écoliers. Il y avait un slogan. Je préfère te l'écrire que mal le prononcer !",.6),
("Et devine ce qui inquiétait les conducteurs, ce matin-là ? La plupart avaient encore le volant à droite. Pour doubler, les voilà comme toi, derrière ton foin !",.5),
("Mais le Ghana accepte de changer, pour rouler comme ses voisins. En France, la commission de mille neuf cent douze propose l'inverse : tourner le dos à presque tous les siens.",.8),
# la reponse
("Il est temps d'ouvrir la page. La Vie automobile, mille neuf cent dix. Le journal vient d'expliquer que le volant à droite, ce n'est pas logique. Puis il ajoute ceci.",.5),
("« Il n'y a qu'une autre solution pour résoudre la difficulté en conservant le conducteur à droite : il faut changer le sens de la circulation générale. »",.8),
("En conservant le conducteur à droite. Vas-y, essaie de le pousser, ce volant.",2.2),
("Il ne bouge pas : la majorité des constructeurs refuse. Alors on laisse la voiture où elle est… et on pousse la route.",3.6),
("Reprends ta charrette. Si on roule à gauche, tu doubles par la droite. Et ton siège est déjà à droite. Tu vois derrière le foin !",.8),
("Et ces constructeurs ont quelqu'un dans la salle : le comte de Dion. Il fabrique des voitures, et c'est lui qui défend le plus cette idée. Le journal écrit qu'il « ne recule jamais devant les difficultés ». Déplacer un pays, par exemple.",.6),
("Baudry n'avait pas changé d'avis. Il n'y croyait plus, c'est tout. Puisque le volant ne bougerait pas, il restait la route.",.7),
("Mais pourquoi s'accrocher autant à ce siège ? La réponse du journal au lecteur de Roanne, la voici : « La mode a prévalu, la mode tyrannique. » À droite, c'était la place du cocher, la place noble. Des clients y tenaient. Un volant à gauche, ça ne faisait pas chic.",.6),
("La commission disait aussi que les charretiers seraient mieux protégés. Les défenseurs du cheval répondaient le contraire. Et l'historien qui a étudié l'affaire pense que des fonctionnaires ont accepté en se disant que ça avait peu de chances de passer.",.6),
# les communes
("En août mille neuf cent douze, on demande leur avis aux communes. Dans le Loiret, trois cent sept votent. Une case, une commune.",.5),
("Deux cent quatre-vingt-sept disent non.",1.5),
("À Paris, la préfecture de police non plus n'en veut pas. On ne change pas, dit-elle, « les habitudes séculaires des hommes et des animaux ». Va expliquer à un cheval que, maintenant, c'est l'autre côté !",.6),
("Puis la guerre arrive, et le projet s'endort. Le Code de la route sort enfin le vingt-sept mai mille neuf cent vingt et un. À droite. Et le président de la République, ce jour-là, s'appelle Alexandre Millerand. Tu te souviens du ministre qui rêvait des panneaux « Keep to the left » ? C'est lui !",.7),
("Et le volant ? Il a fini par bouger, mais sans se presser. En mille neuf cent trente encore, une thèse de droit note que, sur les véhicules, le siège est « habituellement à droite ». Mais elle ajoute que, dans les automobiles, le siège à gauche gagne du terrain.",.6),
# fin
("Relis la toute première ligne, celle de la commission. Tu sais maintenant ce qu'il y a derrière : un siège.",.7),
("Et ce lecteur de Roanne, dont je ne connais même pas le nom, avait raison depuis le départ. Il lui a juste fallu vingt-cinq ans de patience, au bas mot.",.8),
("Et toi, tu as déjà roulé de l'autre côté de la route ? Dis-moi dans quel pays, en commentaire !",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    print(sum(len(p.split()) for p,_ in P),sum(len(p) for p,_ in P),len(P),sum(q for _,q in P))
    for i,(p,q) in enumerate(P):open('texte_relecture.md','a' if i else 'w').write(f'{i+1}. {p}  _(silence {q} s)_\n')
