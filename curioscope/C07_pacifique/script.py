import json
P=[("Dix-sept mars deux mille trois. Un avion de ligne vole au-dessus de l'océan Pacifique, entre la Nouvelle-Zélande et Los Angeles. Soudain, un de ses deux moteurs perd toute son huile… et le commandant doit l'éteindre.",.35),
("En dessous ? De l'eau. Devant ? De l'eau. L'aéroport le plus proche est à plus de trois heures de vol. Trois heures… avec un seul moteur !",.5),
("Voilà pourquoi tout le monde te dira la même chose : les avions évitent le Pacifique, parce que c'est trop dangereux. Sauf que… c'est presque entièrement faux !",.45),
("Alors, pourquoi les avions ne survolent pas le Pacifique ? Moi, c'est Lou. Lui, c'est Globi. Et le vrai coupable, tu le connais très, très bien. Tu vas voir…",.6),

("D'abord, il faut comprendre à quel point cet océan est immense.",.35),
("Prends tous les continents. L'Afrique, l'Asie, l'Europe, les Amériques… Mets-les tous dans le Pacifique. Eh bien, ça rentre ! Il couvre presque un tiers de la planète.",.4),
("Et au milieu de tout ce bleu, il y a un endroit très spécial : le point Nemo. Comme le capitaine Nemo ! C'est l'endroit de l'océan le plus loin de toute terre. La première île est à deux mille six cent quatre-vingt-huit kilomètres.",.4),
("Imagine que tu es là, sur un petit bateau. Tu sais qui sont tes voisins les plus proches ? Les astronautes ! Quand la Station spatiale passe au-dessus de toi, elle n'est qu'à quatre cents kilomètres.",.45),
("C'est tellement désert que les agences spatiales s'en servent… de cimetière. Elles y font tomber leurs vieux vaisseaux, pour être sûres de ne toucher personne !",.6),

("Donc, aucun avion là-bas ? Attends. Regarde ce document officiel américain. Il parle d'une immense zone du Pacifique, surveillée depuis la Californie. Combien d'avions par jour ? En deux mille sept, déjà… six cent soixante. Chaque jour !",.45),
("Alors, qu'est-ce qui se passe ? En fait, il y a deux Pacifiques. Au nord, une vraie autoroute. Au sud, un trou presque vide. Et pour expliquer ça, on a trois suspects : la peur, la carte… et un troisième, que je garde pour la fin.",.6),

("Suspect numéro un : la peur de la panne.",.35),
("Pour la comprendre, remonte en mille neuf cent cinquante-six. Un avion de la Pan Am décolle d'Hawaï, en pleine nuit, avec trente et une personnes à bord. Direction : San Francisco.",.35),
("Au milieu de l'océan, un moteur lâche. Puis un deuxième ! Et le commandant fait ses calculs : il n'a plus assez de carburant, ni pour continuer… ni pour faire demi-tour.",.5),
("Mais à cette époque, un navire des garde-côtes attendait en permanence, au milieu du trajet. Au cas où ! Alors le pilote le rejoint… et il tourne autour. Toute la nuit. Il attend le lever du soleil, pour voir les vagues.",.4),
("À six heures et quart, il se pose sur l'eau. L'avion se casse. Vingt minutes plus tard, il coule. Et les passagers ? Tu veux savoir combien ont survécu ?",.55),
("Les trente et un. Tous !",.5),
("À cause des pannes de ce genre, il existait déjà une règle très stricte. Avec deux moteurs, tu dois toujours rester à moins de soixante minutes d'un aéroport.",.35),
("Soixante minutes ! Fais le test sur une carte : dessine un cercle autour de chaque aéroport. Au milieu du Pacifique, il reste un énorme trou. Interdit !",.35),
("Les pilotes ont même une blague pour cette règle, qui s'appelle aujourd'hui ETOPS. Ils disent que ça veut dire : « Engines Turn Or Passengers Swim ». En français : soit les moteurs tournent… soit les passagers nagent !",.5),

("Mais les moteurs ont beaucoup progressé. Alors, la limite a grandi. Deux heures en mille neuf cent quatre-vingt-cinq. Puis trois heures. Et aujourd'hui, un avion comme l'Airbus A trois cent cinquante peut être autorisé à s'éloigner jusqu'à trois cent soixante-dix minutes. Plus de six heures, sur un seul moteur !",.4),
("Et notre avion de deux mille trois, alors ? Il a volé cent quatre-vingt-dix minutes sur un seul moteur, jusqu'à Hawaï. À l'époque, c'était un record ! Et il s'est posé… normalement. La compagnie a même dit : un vol digne d'un manuel.",.4),
("Donc aujourd'hui, la peur n'explique plus grand-chose. Suspect numéro un : relâché !",.6),

("Suspect numéro deux : la carte. Oui, celle qui est accrochée dans ta classe !",.35),
("Pour aller de Los Angeles à Tokyo, tu prendrais une règle, et tu tracerais un trait, tout droit, au milieu du Pacifique. Mais l'avion, lui, monte vers le nord et passe tout près de l'Alaska. On dirait qu'il évite l'océan !",.4),
("Sauf que la Terre est ronde, et que ta carte est plate. Prends un globe et une ficelle. Tends-la entre les deux villes. Elle passe où ? Tout en haut, près de l'Alaska !",.4),
("Ce grand virage, c'est donc le chemin le plus court. Il fait gagner environ quatre cent quatre-vingts kilomètres. L'avion n'évite rien du tout : il est au-dessus du Pacifique presque tout le voyage !",.4),
("Attends, attends… Et dans l'autre sens, il prend la même route ?",.35),
("Bien vu, Globi ! Non. En altitude, il y a une sorte de rivière de vent, qui souffle vers l'est : le jet-stream. Dans un sens, l'avion surfe dessus. Dans l'autre, il fait tout pour l'éviter. Alors, chaque jour, on redessine les routes du Pacifique !",.45),
("Donc la carte nous a menti. Mais elle n'explique que le nord. Le trou du sud, lui, est toujours là. Suspect numéro deux : coupable… à moitié.",.6),

("Avant de démasquer le dernier suspect, une petite surprise. Au milieu du Pacifique, il y a une ligne invisible, qui change la date !",.35),
("Tu décolles d'Asie le premier janvier, juste après minuit. Bonne année ! Tu traverses la ligne… et tu atterris en Amérique, le trente et un décembre. De l'année d'avant !",.35),
("Ce n'est pas une blague. Le premier janvier deux mille vingt-six, quatorze vols ont fait ce voyage dans le temps. Tu peux donc fêter le nouvel an… deux fois.",.6),

("Bon. Reste notre dernier suspect. Regarde bien cette carte. En bas, à gauche : l'Australie et la Nouvelle-Zélande. En bas, à droite : le Chili et l'Argentine. Et entre les deux ?",.45),
("Rien. Des milliers de kilomètres de rien.",.4),
("Maintenant, un chiffre. Sur cent habitants de la planète, combien vivent dans la moitié nord ? Quatre-vingt-sept ! Et seulement treize dans tout l'hémisphère sud.",.45),
("Tu commences à comprendre ? Un avion ne va pas là où c'est joli. Il va là où des gens veulent aller. Et de l'autre côté du Pacifique Sud… il y a très peu de voyageurs.",.45),
("Le coupable, c'est donc… nous ! Les passagers. S'il y avait une ville géante au point Nemo, il y aurait des avions toute la journée.",.6),

("La preuve ? Quand il y a des passagers, les avions y vont. Entre Santiago du Chili et Sydney, il existe un vol direct. Onze mille kilomètres, presque uniquement au-dessus de l'eau !",.35),
("Et un jour, pour éviter un vent trop fort, cet avion est descendu tellement au sud… qu'il a survolé la côte de l'Antarctique ! Un avion de ligne, avec ses plateaux-repas, au-dessus de la banquise.",.35),
("Son permis ? Trois cent trente minutes. Il peut voler cinq heures et demie sur un seul moteur avant de trouver un aéroport.",.45),
("Et dire qu'en mille neuf cent vingt-huit, pour la toute première traversée, quatre hommes ont dû s'arrêter à Hawaï, puis aux Fidji. Une seule de ces étapes a duré plus de trente-quatre heures !",.6),

("Mais alors, est-ce qu'il existe un endroit que les avions évitent vraiment ? Oui ! Et il n'y a pas une goutte d'océan. C'est le Tibet.",.35),
("Si la cabine perd son air, le pilote doit vite descendre vers trois mille mètres, là où l'on peut respirer. Sauf qu'au Tibet, le sol est déjà, en moyenne, à plus de quatre mille cinq cents mètres. Tu vois le problème ?",.45),
("Eh oui : pour un avion, une montagne peut être bien plus gênante… que le plus grand océan du monde.",.6),

("Alors, pourquoi les avions ne survolent pas le Pacifique ? En vrai, ils le survolent. Tous les jours, et par centaines !",.35),
("Au nord, c'est ta carte qui te joue un tour. Au sud, il n'y a presque personne à transporter. Et la peur, elle, appartient surtout au passé.",.45),
("Et toi, tu monterais dans un avion qui vole six heures loin de tout aéroport : oui… ou jamais de la vie ? Réponds-moi en commentaire !",.4),
("Et samedi, on branche un sèche-cheveux au Japon : pourquoi les prises ne sont-elles pas les mêmes partout ?",.5)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(sum(len(p.split()) for p,_ in P))
