import json
P=[("Voici les députés élus au Sénégal, fin deux mille vingt-quatre. Un Ndiaye. Deux. Trois… Et au bout de la liste : dix !",.35),
("Au Mali, un conseil nommé en décembre deux mille vingt. Onze Diarra, l'un sous l'autre.",.45),
("Ndiaye, Diarra, Traoré : pourquoi ces noms sont partout ?",.6),
("On pense tout de suite à une famille immense. Tous cousins, tous du même grand-père. Sauf qu'un historien, en suivant des noms comme Traoré, a trouvé autre chose : des gens qui prenaient le nom… de leurs invités.",.5),
("Et entre ces deux listes, il y a un lien qu'on ne voit pas en les lisant. Pour te le montrer, j'ai besoin d'un nom. Le tien, peut-être.",.6),

("Cherche dans cette colonne. Ndiaye, Diop, Kane, Ba, Sô, Barry. Tu n'y es pas ? Prends le nom d'un ami, d'une voisine, d'un footballeur. Choisis une ligne, et garde-la.",2.2),
("À droite, chaque étiquette est retournée. Derrière, il y a un autre nom. Je t'en ouvre une. Sow… et derrière : Sidibé.",.7),
("Qu'est-ce qu'ils font ensemble, ces deux-là ? Pour le voir, il faudra suivre un voyageur. En attendant, retiens ceci : un nom ne dit pas ton pays. Parmi les élus du Sénégal, il y a un Sidibé. Et sur la liste du Mali, deux Diallo.",.6),

("D'abord, est-ce que je triche avec mes listes ? Dix Ndiaye sur cent soixante-cinq élus, c'est un sur seize. À l'Assemblée française, le nom qui revient le plus, c'est Martin. Quatre fois, sur cinq cent soixante-quatorze ! Une liste d'élus n'est pas un sondage. Mais l'écart saute aux yeux.",.5),
("Et Traoré ? Regarde les naissances en France. Dans les années cinquante : trente-cinq. Dans les années quatre-vingt-dix : deux mille sept cent cinquante-deux.",.7),

("Alors, tous parents ? Suivons un voyageur. Je l'invente, mais l'usage, lui, est décrit par un historien. Appelons-le Traoré, comme cet historien.",.4),
("Il arrive dans une ville où il ne connaît personne. On lui demande son nom. Traoré. Et on le conduit… chez des Traoré.",.45),
("Il n'y en a pas ? Alors chez des Dembélé, parce qu'on les considère comme issus des Traoré. Ou chez des Koné, ou des Diarra. Il ne les a jamais vus, et il a un toit pour la nuit.",.45),
("« Ces noms sont plus que des passeports », écrit l'historien. Essaie ce soir, à Lille, avec Dupont. On t'indiquera l'hôtel.",.6),
("Un nom, là-bas, ça ouvre une porte. Et ça oblige celui qui est derrière.",.7),

("Et notre voyageur ne se promène pas : il vend. Ces marchands, les Dioula, vont très loin. Jusqu'en pays haoussa, bien plus à l'est, on retrouve des familles Touré, Cissé, Fofana.",.45),
("Tous de la même famille ? Lis cette phrase. Ceux qui logeaient les marchands « adoptaient le djamou des Dioula qu'ils hébergeaient ». Le djamou, c'est le nom de famille. Ou alors, ils gardaient le leur, et on décidait que les deux noms se valaient.",.5),
("Le marchand repart. Et ses hôtes, eux, peuvent garder son nom.",.8),
("Regarde les étiquettes. Le même nom sur quatre portes, et pas une seule naissance. Ça ne s'est pas passé partout, et je n'ai trouvé qu'une étude qui le raconte aussi clairement. Elle ne parle pas des Ndiaye. Alors, ces dix-là, d'où viennent-ils ?",.7),
("Il y a aussi une histoire plus dure. Dans certaines régions, des personnes réduites en esclavage ont porté le nom de leur maître. Un nom de famille, à lui seul, ne prouve rien là-dessus. Et ce n'est pas une question à poser pour rire.",1.3),

("Revenons à la façon dont on se salue. En wolof, la langue la plus parlée au Sénégal, le nom de famille, c'est le mot « sant' ». Le même mot, comme verbe, veut dire remercier.",.45),
("Et on peut se saluer en répétant le nom de l'autre. Ndiaye ! Diop ! Plus on prend son temps, plus c'est respectueux.",.8),
("Enfin… sauf entre ces deux-là. Un Ndiaye a le droit de traiter un Diop de fou, et le Diop peut lui répondre. C'est pour rire. On appelle ça la parenté à plaisanterie.",.45),
("Ce n'est pas un détail. L'UNESCO l'avait inscrite à son patrimoine pour le Niger. En décembre deux mille vingt-six, elle y a ajouté le Mali et le Burkina Faso. Le Sénégal n'est pas dans ce dossier, mais on y plaisante aussi.",.5),
("Au Mali, ceux qui se taquinent, ce sont par exemple les Diarra et les Traoré. Souviens-toi : quand il n'y avait pas de Traoré en ville, notre voyageur pouvait dormir chez des Diarra. Ceux qui se moquent de toi sont aussi ceux qui t'ouvrent la porte.",.7),

("Maintenant, imagine : il arrive là où personne ne porte son nom. Alors on lui trouve un équivalent. Chez les Mossi, au Burkina Faso, Traoré correspond à Ouédraogo. Chez les Peuls, à Diallo.",.45),
("Pourquoi Ouédraogo ? L'historien donne la raison. Les Traoré étaient vus comme une vieille aristocratie guerrière du Mali. Alors, chez les voisins, on a cherché un nom du même rang. Voilà ce qui se cachait derrière ton étiquette : un équivalent.",.5),
("Et chez les Wolof ? L'historien hésite. « Ce seraient les Diouf, ou les Diop. » Garde Diop dans un coin.",.9),

("Remets les deux listes côte à côte. À Dakar, Ndiaye et Diop. À Bamako, Diarra et Traoré.",.8),
("Regarde bien les étiquettes.",1.6),
("Ndiaye… Diarra.",1.1),
("Diop… Traoré.",1.5),
("Un professeur né à Bamako, Chérif Keïta, l'a écrit. Au Sénégal, un Traoré devenait Diop, un Diarra devenait Ndiaye. Et l'inverse. Le nom le plus fréquent de ma première liste a donc un équivalent dans la seconde : le plus fréquent, là aussi. Dix d'un côté, onze de l'autre.",.6),
("Et c'est arrivé chez lui. Son grand-oncle, un Bagayoko, est tirailleur. Au début du vingtième siècle, il s'installe au Sénégal, et il devient Sissoko : pour le professeur, les deux noms sont du même clan. Son fils naît Sissoko. Puis il repart travailler au chemin de fer, dans le Mali d'aujourd'hui. Et là, suppose le professeur, on se remet à l'appeler… Bagayoko. Une étiquette, retournée deux fois.",.6),
("Attention : ce n'est pas la frontière qui change un nom. Ce sont des gens, qui arrivent quelque part, et qui veulent y avoir une place.",.8),

("Et ta ligne, alors ? Kane : Diallo. Ba : Diakité. Sow : Sidibé. Barry : Sangaré. Fais une capture d'écran, et montre-la à ta famille.",3.2),
("S'ils ne connaissent pas, c'est normal. Dans une enquête au Sénégal, ces équivalences étaient bien moins connues que les cousins à plaisanterie. Une « affaire de vieux », disait-on. Alors appelle plutôt ta grand-mère. Et si elle met Diallo en face d'un autre nom, elle ne se trompe pas : d'une région à l'autre, le tableau change.",.7),

("Mais aujourd'hui, un nom ne change plus comme ça, en route. À cause des papiers. Pour le professeur, c'est avec les cartes d'identité de l'époque coloniale que le nom se fige. Et en mille neuf cent soixante-quatorze, une loi sénégalaise règle même l'orthographe : N'Diaye perd son apostrophe.",.45),
("Le projet de loi, envoyé par le président Senghor, est savoureux. Il parle du « peu d'aptitude qu'ont les bouches françaises à prononcer » certains sons. C'est un texte officiel !",.5),
("Et la France, justement ? Dans les années quatre-vingt-dix, l'Insee y compte encore plus de naissances de N'Diaye avec l'apostrophe que sans.",.7),

("Alors, pourquoi ces noms sont partout ? Parce qu'un nom comme Traoré, c'est plus qu'une famille : c'est un clan. Ton père te le donne. Un invité a pu le laisser derrière lui. Et ailleurs, on pouvait le traduire.",.6),
("Pour des noms comme Traoré, on a des traces écrites de ces voyages. Mais pour les dix Ndiaye du début ?",.7),
("Là, je n'ai pas la réponse. Au Sénégal, beaucoup connaissent le récit de Ndiadiane Ndiaye, premier souverain du Djolof selon la tradition. Est-ce que ça explique le nombre de Ndiaye ? J'ai cherché, et je n'ai trouvé aucune étude qui le prouve. Le récit compte quand même. Il ne répond simplement pas à ma question.",.8),

("Regarde encore cette liste. Dix fois Ndiaye. Sont-ils parents ? La liste ne le dit pas, et ce n'est pas à moi de le dire. C'est à leurs familles.",.9),
("Et toi, avec quel nom as-tu le droit de plaisanter ? Si tu n'en as pas, demande à un ami s'il a le sien. Écris-le-moi. Et reste gentil avec les Diop.",.8)]
if __name__=='__main__':
    json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
    c=0;T=sum(len(p) for p,_ in P)
    for i,(p,q) in enumerate(P): print(i,f'{c/T*100:.0f}%',p[:50]);c+=len(p)
    print(sum(len(p.split()) for p,_ in P),T,len(P),sum(q for _,q in P))
    open('texte_relecture.md','w').write('\n\n'.join(f'{i}. {p}' for i,(p,_) in enumerate(P)))
