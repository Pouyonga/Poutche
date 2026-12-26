import json
P=[ # (texte, pause après)
("[dramatic] Un milliard de vues. Avant elle, aucune chanson en français n'y était jamais arrivée. Ni Céline Dion. Ni Stromae. Ni Aya Nakamura.",.4),
("La femme qui chante s'appelle Indila. Vous connaissez sa voix. Mais essayez de répondre à cette question : quand l'avez-vous vue pour la dernière fois ?",.5),
("Un seul album. En deux mille quatorze. Le deuxième, elle l'annonce depuis plus de dix ans. Il n'est toujours pas sorti.",.4),
("A-t-elle craqué ? N'avait-elle plus rien à chanter ? On a même écrit, noir sur blanc, qu'elle n'avait jamais donné un seul concert. Regardez bien cette photo.",.5),
("Quelque chose ne colle pas. Alors, pourquoi une chanteuse écoutée dans le monde entier a-t-elle choisi de se taire ? Et qu'est-ce qui s'est passé pendant son silence ?",.9),
# 1
("Janvier deux mille quatorze. Un journaliste du Parisien a rendez-vous dans un studio d'enregistrement, avec la nouvelle voix que toute la France entend à la radio. Il a un problème. Il ne sait presque rien d'elle.",.35),
("Selon les sites, elle a entre vingt-six et trente-trois ans. Alors il lui demande son âge. Elle répond : j'ai l'âge de ma musique.",.35),
("Il insiste. Elle finit par lâcher un seul détail. Avant tout ça, elle était guide touristique… au marché de Rungis.",.45),
("Et puis, une tasse de thé à la main, elle lui dit cette phrase : je nais avec cet album. Avant, je n'existais pas.",.5),
("Le journaliste écrit : elle est partout… et nulle part. Il ne pouvait pas savoir à quel point il avait raison.",.8),
# 2
("Avant d'être Indila, elle était la voix qu'on entendait derrière les rappeurs. Rohff. Soprano. Youssoupha. Elle chantait le refrain, et elle repartait. Elle dira : je me complaisais dans leur ombre. Cela me sécurisait.",.35),
("Puis elle s'enferme pour préparer son disque, avec son binôme, le producteur Skalpovich. Elle y passe trois ans. Retenez ce chiffre. Trois ans. Pour dix chansons.",.4),
("Et fin deux mille treize, sort Dernière danse.",.35),
("À ce moment-là, il y a un disque que personne n'arrive à déloger de la première place : Racine carrée, de Stromae. Le premier à y parvenir, c'est le sien.",.35),
("En dix mois, cinq cent cinquante mille albums vendus en France. En Pologne, c'est encore plus fou : elle fait la meilleure vente de l'année. Devant Pink Floyd. Devant Coldplay. Avec des chansons en français.",.5),
("Le treize février deux mille quinze, aux Victoires de la musique, elle reçoit le prix de l'album révélation. Bouleversée, elle dit : quel bonheur, j'ai le cœur qui bat, j'ai plus de souffle. Tout est prêt. Il ne reste plus qu'à continuer.",.4),
("Et là… plus rien.",1.0),
# 3
("Première explication : la scène. Dans la presse, on peut lire ceci. Elle n'a jamais donné un seul concert, que ce soit dans l'Hexagone ou à l'étranger. C'est clair. C'est net.",.4),
("Sauf que c'est faux.",.6),
("Voici Indila, le vingt-six septembre deux mille quatorze, sur la Grand-Place de Bruxelles. Et deux mois plus tard, elle est à Bucarest, en Roumanie. La demande est si forte qu'on ajoute une deuxième représentation. Le même jour.",.4),
("Seulement, ce jour-là, quelque chose se passe mal. Un critique roumain est dans la salle. Il décrit une scène immense et presque vide. Une chanteuse mal à l'aise. Un concert d'environ cinquante minutes. Et des applaudissements qui s'arrêtent très vite.",.4),
("Mais il écrit aussi autre chose. Que sa voix était aussi belle que sur le disque. Et que dans une salle plus petite, plus intime, ce concert aurait été un vrai plaisir.",.45),
("Ce n'est pas la voix qui posait problème. C'était peut-être la taille.",.9),
# 4
("Deuxième explication : elle a craqué. Quand elle revient, en deux mille dix-neuf, elle chante justement l'épuisement. Alors on lui pose la question. Sa réponse : je n'ai pas vécu de burn-out.",.4),
("Troisième explication : elle n'avait plus d'idées. Là encore, non. Cette année-là, elle promet un deuxième album très bien avancé, pour début deux mille vingt. Et plus tard, elle dira : j'ai énormément de chansons enregistrées. Plusieurs dizaines.",.35),
("Mais l'album ne sort pas. La presse parlera, au conditionnel, d'un désaccord artistique avec sa maison de disques.",.5),
("Et pendant qu'elle se tait, il se passe une chose incroyable.",.8),
# 5
("Ses chansons partent vivre sans elle.",.4),
("Sur TikTok, des adolescents qui étaient tout petits à sa sortie découvrent Dernière danse. On l'accélère, on la ralentit, on la remixe. Britney Spears danse sur ses chansons, chez elle, devant des millions d'abonnés.",.35),
("Et parfois, ça lui échappe complètement. Dans Tourner dans le vide, une femme pleure un homme disparu, un fils d'ouvrier. Cette chanson est devenue l'hymne d'Andrew Tate, un influenceur connu pour ses propos contre les femmes.",.5),
("En mai deux mille vingt-trois, le clip passe le milliard. Une première pour une chanson en français. Un journaliste note qu'elle n'a pas encore réagi.",.45),
("En deux mille vingt-cinq, on cherche la chanteuse française la plus écoutée aux États-Unis. Ce n'est pas Édith Piaf. Ce n'est pas Aya Nakamura. C'est celle qui n'a pas sorti d'album depuis onze ans.",.9),
# 6
("Alors, pourquoi ? La réponse, elle l'a donnée. Plusieurs fois. On ne l'a pas vraiment écoutée.",.5),
("En deux mille quinze, à la radio : j'ai décidé de mettre le frein. En deux mille dix-neuf : j'avais donné l'essentiel de ce que j'avais à donner. Et c'est dans la plus grande des discrétions que je me sens le mieux.",.4),
("Et puis cette phrase, qui explique tout : c'est essentiel pour moi de vivre dans l'anonymat. Je ne me suis jamais identifiée à mon succès.",.6),
("[whispers] Indila n'a pas disparu. Elle est simplement retournée là où elle se sentait bien.",.7),
("Et elle a eu la seule chose qu'une star ne peut presque jamais avoir : le succès, sans la célébrité. Des millions de gens connaissent sa voix. Combien la reconnaîtraient dans le métro ?",.9),
# 7
("L'histoire n'est peut-être pas finie. Le vingt-sept mars deux mille vingt-cinq, des passants la filment à Paris, sur le pont de Bir-Hakeim. Elle tourne un clip. Il y a un cheval blanc, au galop.",.35),
("Un proche confie au Parisien que l'album est terminé, et qu'une tournée se prépare. Mais on ne sait jamais, dit-on dans sa maison de disques, quand elle donnera le feu vert.",.35),
("Fin septembre deux mille vingt-six, toujours aucune date. Ni pour l'album. Ni pour la scène.",.4),
("Elle avait mis trois ans pour le premier. Pour le deuxième, elle en est à douze. Et pendant ce temps, à chaque heure, quelque part dans le monde, des milliers de gens appuient sur lecture.",.7),
("Et vous, vous préférez une artiste qu'on voit partout, ou une artiste qu'on attend ? Dites-le-moi en commentaire. Et écrivez le premier souvenir que vous avez de Dernière danse.",.6),
]
json.dump(dict(voice_id="998HqMPADqk0al83Y4Uy",model_id="eleven_v3",voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),tempo=1.06,paragraphs=[a for a,_ in P],pauses=[b for _,b in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(a) for a,_ in P),sum(len(a.split()) for a,_ in P))
