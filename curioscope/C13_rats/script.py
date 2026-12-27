import json
P=[("Ce rat est un hors-la-loi. Ici, en garder un chez toi, c'est interdit. Même blanc, même en cage. C'est écrit sur le site du gouvernement !",.4),
("Voici l'Alberta, une province du Canada. Un territoire plus grand que la France, et sans rats : pourquoi ?",.6),
("Le froid ? C'est ce qu'on se dit tout de suite. Sauf que juste à côté, en Saskatchewan, il y a la même plaine, le même genre d'hiver… et des rats.",.4),
("Un rat n'entre pas ici par où il veut. Il y a une porte. Tu vas la voir dans une minute.",.6),

("D'abord, je t'embauche dans la patrouille des rats. Elle existe pour de vrai. Voici une vieille grange. Il y a un rat dedans. Trouve-le, tu as cinq secondes.",5.4),
("Il est là, à gauche, sous le tréteau. Si tu l'as raté, ce n'est pas grave. Enfin… en Alberta, si, c'est grave.",.6),
("Parce que « sans rats », ça ne veut pas dire zéro rat. Le gouvernement l'explique lui-même : il n'y a pas de population installée. On en trouve encore quelques dizaines par an, pour presque cinq millions d'habitants. La règle, c'est qu'aucun n'ait le temps de fonder une famille.",.5),
("Je parle du rat brun, celui de nos caves et de nos égouts. Pas des petits rongeurs sauvages du coin, qui, eux, sont chez eux.",.7),

("Alors, cette porte. À l'ouest, il y a les montagnes Rocheuses. Au nord, la grande forêt. Au sud, une prairie presque vide. Il reste l'est : une frontière toute droite, et des fermes des deux côtés.",.4),
("Tu vas me dire qu'un rat, ça sait marcher dans une forêt. Oui, mais il n'y tient pas longtemps. Le rat brun a besoin de nous : nos granges, notre grain, nos poubelles. D'après l'Alberta, il ne survit pas en pleine nature ici, et il ne passe pas l'hiver dans un champ.",.4),
("Donc le froid ne tue pas tous les rats. Il les pousse dans les bâtiments. Et un bâtiment, ça se visite.",.8),

("On est en mille neuf cent cinquante, en été. Une équipe de santé travaille près d'un village nommé Alsask. Al, comme Alberta. Sask, comme Saskatchewan. La frontière est juste à côté.",.4),
("L'équipe cherche la peste chez un petit écureuil des prairies. Dans une ferme d'Alberta, elle tombe sur autre chose. Des rats bruns. Les premiers signalés dans la province.",.5),
("Le rat brun avait débarqué sur la côte est de l'Amérique vers mille sept cent soixante-quinze. Il a mis cent soixante-quinze ans à arriver jusqu'ici, de ferme en ferme.",.7),

("Un seul couple de rats dans une grange, tu trouves ça grave ? Regarde bien le compteur.",4.8),
("Quinze mille. En un an ! C'est l'estimation officielle, quand tout va bien pour eux : à manger, un abri, et personne pour les déranger.",.5),
("Ça, c'était du papier. Voici les vrais chiffres. Chaque point rouge est un endroit infesté. Mille neuf cent cinquante : un. L'année suivante : trente. Et en mille neuf cent cinquante-cinq… cinq cent soixante-treize.",1.0),
("À ce moment-là, on dirait bien que l'Alberta est en train de perdre.",.7),

("Pourtant, elle avait déjà frappé fort. En un peu plus d'un an, on avait soufflé plus de soixante-trois tonnes de poudre à l'arsenic sous huit mille bâtiments. Des habitants n'avaient même pas été prévenus. Du bétail et des animaux de compagnie ont été empoisonnés. C'est la province qui le raconte, sur son propre site.",.4),
("Trop dangereux, trop cher : elle arrête. Et les rats, eux, sont toujours là. Il va falloir s'y prendre autrement.",.7),

("D'abord, il y a un problème plus bête. Ici, presque personne n'a jamais vu un rat ! Alors la province envoie de vrais rats, morts et bien conservés, dans ses bureaux. Pour montrer la tête du suspect.",.4),
("Un maire n'y croit pas. Il promet de manger tous les rats qu'on trouvera dans sa ville. On va voir à l'abattoir du coin, et on lui en rapporte… un plein panier.",.6),
("Il a changé d'avis. Le document officiel ne dit pas s'il a goûté.",.6),
("En mille neuf cent cinquante-trois arrive un nouveau poison, moins risqué pour nous. Mais dans des communautés autochtones et métisses, on ne connaît que la strychnine, un poison terrible. On a peur pour les enfants et les bêtes, et c'est logique. Alors un agent vient en parler. Et pendant qu'il parle, il mâche l'appât. Ne fais jamais ça, c'est du poison ! Lui, il voulait qu'on le croie.",.7),

("Ensuite, on surveille. Des inspecteurs visitent les fermes, une par une, sur vingt-neuf kilomètres de large, tout le long de la frontière.",.4),
("Et ils ne viennent pas seulement regarder. Parfois, on démolit un bâtiment entier. Et s'il le faut, on prend une pelle, et on creuse jusqu'aux rats.",.5),
("Il y a même une ville coupée en deux : Lloydminster. Une moitié dans chaque province. Un rat n'avait qu'à traverser la rue ! Alors la loi de l'Alberta s'applique aussi en face.",.5),
("Et la patrouille n'oublie pas les rats de compagnie. Un magazine raconte l'histoire d'un rat clandestin, trahi par des photos sur internet. Derrière lui, on voyait une voiture. Les agents ont retrouvé le propriétaire grâce à la plaque !",.6),
("Regarde la courbe. Mille neuf cent cinquante-neuf : environ six cents endroits infestés. Mille neuf cent quatre-vingts : cent cinquante. Et en deux mille trois… zéro. Il a fallu un demi-siècle.",.7),

("Depuis, il en revient chaque année. Et la porte a bougé. Beaucoup arrivent maintenant cachés dans des voitures et des camions. Celui-ci, on l'a photographié près de Vancouver, dans la province d'à côté. Il a l'air prêt à partir.",.5),
("Un autre, un rat noir, avait voyagé dans une vieille camionnette Chevrolet. On l'a découvert à Red Deer, en plein milieu de l'Alberta, en train de ronger un garage. L'habitant a essayé de l'attraper… avec une caisse à lait.",.6),
("En deux mille vingt-trois, on en trouve dans deux centres de recyclage de Calgary, très loin de la frontière. Donc ce n'est jamais gagné.",.8),

("Bon. Mais qu'est-ce qui a marché, au juste ? La province a publié sa liste : huit raisons. Les huit ont compté. Moi, je cherche celle qui fait la différence avec le voisin. Alors, si la Saskatchewan l'avait aussi, je la mets de côté.",.6),
("Le climat ? Il aide, mais la Saskatchewan a le même genre d'hiver. De côté. Le nouveau poison ? Il a beaucoup aidé, mais il venait des États-Unis, pour tout le monde. De côté.",.5),
("Les gens ? Des milliers d'habitants, des centaines d'inspecteurs. Ça, je garde. Et tu sais qui a aidé à former les premiers ? Des spécialistes… de la Saskatchewan !",.6),
("Je garde aussi la géographie, la petite zone à surveiller, la loi, déjà prête avant les rats, et le travail des communes. Mais il reste une carte, et c'est ma préférée.",.9),
("Deux mots : « Problème nouveau ». Le programme a commencé dès l'arrivée des rats. Et la suite, je la trouve formidable : les gens ne se sont jamais habitués à vivre avec eux.",1.0),
("En Saskatchewan, les rats étaient là depuis les années vingt. Son programme de lutte, d'après l'Alberta, date de mille neuf cent soixante-trois. Ça fait des dizaines d'années avec des rats dans la grange. À force, on finit par s'y faire. Enfin, c'est ce que je crois.",.6),
("L'Alberta, elle, s'est fâchée la première année. La liste officielle ne classe pas ses raisons, et ce tri, c'est le mien. Mais si je devais n'en garder qu'une, ce serait celle-là.",.9),

("Dernière mission. Un habitant t'envoie cette photo. Rat, ou pas rat ?",3.0),
("Pas rat ! Il s'appelle rat musqué, mais ce n'est pas lui qu'on cherche. Il vit au bord de l'eau, et il a le droit d'être ici.",.5),
("Le truc, c'est la queue. Celle du rat brun est ronde. Celle du rat musqué est aplatie, un peu comme une rame. Et si tu vois une bestiole traverser la route en plein jour, le site de l'Alberta te prévient : c'est sûrement un rat musqué.",.7),
("En deux mille vingt-cinq, la patrouille a reçu huit cent soixante-quinze alertes. Des rats musqués, des souris, des écureuils… et quarante-quatre vrais rats.",.6),
("Les habitants se trompent presque à chaque fois. Et moi, je trouve ça plutôt bon signe. La plupart n'ont jamais appris à quoi ressemble un rat. Mais ils appellent quand même.",1.0),

("À Paris, à Marseille ou à Dakar, quand on croise un rat, on n'appelle pas le gouvernement. On râle, et on continue sa route. En Alberta, on le prend en photo, et on l'envoie.",.7),
("Et notre hors-la-loi du début ? Il attend toujours que quelqu'un s'habitue à lui.",.8),
("Et toi, le dernier rat que tu as croisé, c'était où ? Écris-moi le nom de ta ville.",.8)]
if __name__=='__main__':
    json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
    c=0;T=sum(len(p) for p,_ in P)
    for i,(p,q) in enumerate(P): print(i,f'{c/T*100:.0f}%',p[:60]);c+=len(p)
    print(sum(len(p.split()) for p,_ in P),T,len(P),sum(q for _,q in P))
    open('texte_relecture.md','w').write('\n\n'.join(f'{i}. {p}' for i,(p,_) in enumerate(P)))
