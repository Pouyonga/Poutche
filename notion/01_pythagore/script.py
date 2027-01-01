import json
P=[
# A
("Tu as faim. Deux offres, au même prix. À gauche : deux pizzas, une de trente centimètres, et une de quarante. À droite : une seule pizza, de cinquante.",.4),
("[curious] Tu prends laquelle ?",1.3),
("Trente plus quarante, ça fait soixante-dix. Donc les deux petites, évidemment... Non ?",.7),
("Regarde. Je prends les deux petites, et je remplis la grande.",2.6),
("[impressed] Pile. Pas une miette de trop. C'est exactement la même quantité.",.7),
("[curious] Un hasard ? Non. Dans quelques minutes, tu sauras pourquoi. Et tu sauras faire un exercice comme au brevet.",.6),
("Coupe chaque pizza en deux, et pose les moitiés bord à bord. Au milieu, un triangle apparaît. Et il a un angle droit.",.5),
# B 7
("Dès qu'il y a un angle droit, ça marche. Toujours. Et je vais te le prouver sans un seul calcul.",.6),
("Remplaçons les pizzas par des carrés. J'ai le droit ? Garde la question, on y reviendra. Le bleu est-il aussi grand que les deux autres réunis ?",.8),
("Prends une boîte carrée. Mets-y quatre fois le même triangle rectangle. Au milieu, il reste un trou : c'est le carré bleu.",.8),
("Maintenant, je fais glisser les triangles. Je n'ajoute rien. Je n'enlève rien.",1.6),
("[impressed] Et le trou est devenu... le carré orange, et le carré rouge.",.8),
("Même boîte. Mêmes triangles. Donc, même vide. Orange plus rouge, égale bleu.",.8),
("En maths, on l'écrit comme ça. Dans un triangle rectangle, et seulement là : a au carré, plus b au carré, égale c au carré. C'est le théorème de Pythagore.",.9),
# C 14
("Avant de t'en servir, il faut savoir qui est le bleu. Facile : c'est le côté en face de l'angle droit. Le plus long des trois. Son nom, c'est l'hypoténuse.",.5),
("À toi. Trois triangles, et ils sont tournés exprès. Montre l'hypoténuse du doigt.",3.6),
("Trois sur trois ? Alors voici la phrase à retenir. Si un triangle est rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés.",.9),
# D 17
("Tu veux traverser un parc. Par les allées, qui se croisent à angle droit : soixante mètres, puis quatre-vingts. Cent quarante mètres. Ou alors, tu coupes par la pelouse. Combien tu gagnes ?",.7),
("Le raccourci est en face de l'angle droit : c'est le bleu. Donc j'additionne. Soixante au carré, c'est soixante fois soixante : trois mille six cents. Quatre-vingts au carré : six mille quatre cents. En tout, dix mille.",.6),
("Attention, dix mille, ce n'est pas la longueur du raccourci. C'est la surface du carré bleu. Il nous faut son côté.",.5),
("Quel nombre positif, multiplié par lui-même, donne dix mille ? Cent. Chercher le côté d'un carré quand on connaît sa surface, c'est ça, la racine carrée.",.6),
("Le raccourci fait cent mètres. Tu en économises quarante. [mischievously] Et la pelouse te déteste.",.9),
# E 22
("Ton ballon est coincé dans une gouttière, à six mètres de haut. Ton échelle mesure six mètres cinquante, et son pied est à deux mètres cinquante du mur. Est-ce qu'elle arrive au ballon ?",.8),
("Cette fois, le bleu, on l'a déjà : c'est l'échelle, en face de l'angle droit. Il manque un petit côté. Alors, on enlève.",.5),
("Le carré bleu : six virgule cinq fois six virgule cinq, quarante-deux virgule vingt-cinq. Le carré orange : deux virgule cinq fois deux virgule cinq, six virgule vingt-cinq. J'enlève : il reste trente-six.",.6),
("Et le côté d'un carré de trente-six, c'est six. Six mètres, pile. Ballon récupéré.",.7),
("Donc une seule question à te poser : est-ce que je cherche le bleu ? Oui, j'ajoute. Non, j'enlève.",.9),
# F 27
("Maintenant, tu es le prof. Trois copies, trois erreurs. Copie numéro un : le raccourci du parc mesure dix mille mètres.",1.8),
("[laughs] Dix kilomètres pour traverser une pelouse ! Il a oublié la racine carrée.",.8),
("Copie numéro deux : l'échelle mesure six mètres cinquante, et elle touche le mur à presque sept mètres de haut.",1.8),
("Impossible : c'est plus haut que l'échelle elle-même. Il a ajouté au lieu d'enlever. Aucun côté ne peut dépasser l'hypoténuse.",.8),
("Copie numéro trois. Le calcul est parfait. Et pourtant, c'est faux. Regarde le triangle... Il n'a pas d'angle droit. Sans angle droit, pas de Pythagore.",.9),
# G 32
("Mais alors, comment savoir si un angle est vraiment droit ? On fait tourner le théorème à l'envers.",.5),
("Tu fixes une étagère au mur. En partant du coin, tu marques trente centimètres vers le haut, et quarante sur l'étagère. Entre les deux marques, tu mesures cinquante.",.5),
("Cinquante au carré : deux mille cinq cents. Neuf cents plus mille six cents : deux mille cinq cents aussi. C'est égal, donc l'angle est droit. C'est la réciproque de Pythagore.",.7),
("Et si tu trouves cinquante-deux ? Cinquante-deux au carré, deux mille sept cent quatre. Trop grand. Donc, pas d'angle droit. Ça, c'est la contraposée. Ton étagère penche, et tes livres vont finir par terre.",.9),
# H 36
("Un exercice comme au brevet, et après, on retourne aux pizzas. A, B, C est un triangle rectangle en B. A B mesure sept centimètres. B C, quatre centimètres. Calcule A C. Arrondis au millimètre. Mets pause, et essaie.",3.0),
("On corrige, comme sur ta copie. D'abord, j'écris que le triangle est rectangle en B. Sans cette phrase, tu peux perdre des points.",.5),
("L'angle droit est en B, donc l'hypoténuse est en face : A C. D'après le théorème de Pythagore, A C au carré égale A B au carré, plus B C au carré.",.5),
("Quarante-neuf plus seize : soixante-cinq. A C, c'est la racine carrée de soixante-cinq. Ça ne tombe pas juste, et c'est normal. Calculatrice : huit virgule zéro six. Au millimètre près, huit virgule un centimètres.",.6),
("Dernier réflexe : huit virgule un, c'est plus long que sept, et plus long que quatre. Logique, c'est l'hypoténuse.",.9),
# I 41
("Et nos pizzas ? Je les avais remplacées par des carrés. J'avais le droit ?",.6),
("Pose une pizza dans un carré. Elle en occupe toujours la même part : environ soixante-dix-neuf pour cent. La petite, la moyenne, la grande. Donc si les carrés s'équilibrent, les pizzas aussi.",2.2),
("Trente au carré, plus quarante au carré, égale cinquante au carré. Voilà pourquoi il ne restait pas une miette.",.9),
("[curious] Alors, la prochaine fois : deux pizzas de vingt-six centimètres, ou une seule de quarante ? Même prix, même épaisseur. Fais le calcul, et écris ta réponse en commentaire.",3.0)]
json.dump(dict(tempo=1.06,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=0)
print(len(P),sum(len(p) for p,_ in P))
