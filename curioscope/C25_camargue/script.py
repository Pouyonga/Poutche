# Texte de la vidéo. MOTS : écriture « comme ça se prononce » pour la voix -> vraie orthographe.
import json,re
MOTS={'Vacarèsse':'Vaccarès','Fosse':'Fos'}
def vrai(t):
    for a,b in MOTS.items(): t=re.sub(r'(?<!\w)'+a+r'(?!\w)',b,t)
    return t
P=[
# --- ouverture
("Cinquante-six habitants. C'est tout ce que l'Insee compte sur cette plage, en 1968. Aujourd'hui, c'est La Grande-Motte : plus de huit mille.",.45),
("Trente kilomètres plus loin, même mer, mêmes marais : les Saintes-Maries, en Camargue. En 1968, il y avait quarante fois plus de monde ici ! Et depuis ? Presque rien n'a bougé.",.45),
("Alors pourquoi la Camargue est restée presque vide, à trente kilomètres de La Grande-Motte ?",.5),
("Le parc naturel ? Il date de 1970. Et sur cette photo, prise avant, c'est déjà vide.",.4),
("On a pourtant essayé d'y vivre, d'y cultiver, d'y vendre du sel. À toi d'essayer. Tiens, une maison : trouve-lui une place.",.5),
("A, au bord du fleuve. B, au milieu, loin du fleuve et de la mer. C, face à la plage. Trois secondes.",3.1),
# --- essai 1
("Si tu as choisi le milieu, tu as fait comme moi. Et on a les pieds dans l'eau.",.45),
("J'ai tracé une ligne en travers du delta, avec les altitudes de l'IGN. Au bord du Rhône, un peu plus de deux mètres. Au milieu, souvent moins d'un mètre. Et ici, à l'étang de Vacarèsse : zéro.",.4),
("À chaque crue, le fleuve a posé sa boue sur ses bords. Il s'est fabriqué un trottoir, et il coule plus haut que la plaine. Quand il déborde, il la remplit, comme une assiette creuse.",.4),
("Et la plage ? Un mètre au-dessus de la mer, et la mer grignote. La moins mauvaise place, c'était la A. Au bord du fleuve, là où on a peur d'aller.",.6),
("Et même là, il reste l'eau qui dort. Avec elle, les moustiques, et le paludisme. Oui, la maladie des tropiques. En Camargue, la dernière épidémie date de 1943 : environ quatre cents malades. Premier essai, vivre là : difficile.",.7),
# --- essai 2
("Deuxième essai : on ferme les portes. En 1859, une digue contre la mer. En 1869, les digues du Rhône sont terminées. Le delta est enfermé, à l'abri. Cette fois, c'est gagné ?",.9),
("C'est là que la Camargue fait sa blague. Sous la terre, il y a de l'eau salée. Avant, les crues du Rhône rinçaient tout. Plus de crues, plus de rinçage.",.4),
("Et le soleil fait le reste. Ici, il peut s'évaporer deux fois plus d'eau qu'il n'en tombe. Alors l'eau salée remonte, le sel reste en surface, et plus rien ne pousse.",.45),
("En voulant se protéger de l'eau, on avait laissé le sel gagner une bonne partie des terres.",.7),
("La solution est un peu folle : remettre l'eau. Mais avec des pompes. On aspire le Rhône, on inonde les champs, on dessale.",.4),
("Cette eau a même sauvé du vin. À la fin du dix-neuvième siècle, un insecte, le phylloxéra, dévore les vignes françaises par les racines. En Camargue, on a une arme : l'hiver, on met la vigne sous l'eau, et on noie l'insecte.",.6),
("Et on pompe encore. Jusqu'à quatre cents millions de mètres cubes d'eau douce par an, surtout pour le riz. J'ai fait le calcul : à ce rythme, une piscine olympique toutes les trois minutes environ. D'ici la fin de cette vidéo, on en aura rempli presque trois.",.6),
("Forcément, ça coûte cher. Un petit paysan ne peut pas suivre. Alors la terre va à de très grands domaines. Certains s'appellent Louisiane, Tonkin, Cameroun. En pleine France ! Ça dit bien comment on voyait l'endroit : une colonie à mettre en valeur.",.5),
("De grands domaines, des machines, et peu de monde. Voilà une première raison du vide. Mais une plage, ça ne se laboure pas. Pourquoi personne n'y a bâti une ville ?",.7),
# --- essai 3
("Troisième essai, et il est malin : puisque la terre est salée, vendons le sel. Au sud du delta, une compagnie de chimie installe un marais salant immense. Trente mille hectares, d'après le sociologue Bernard Picon. Presque trois fois Paris.",.5),
("Tu vois venir le problème. Au nord, un voisin qui veut de l'eau douce. Au sud, un voisin qui veut de l'eau salée. Et entre les deux, un seul étang.",.5),
("L'agriculteur y vide son eau. Le salinier voit son sel se diluer. En 1906, procès. Et le procès ne règle rien.",.6),
("Alors, en 1927, ils trouvent une sortie que je n'aurais jamais imaginée. Puisqu'ils n'arrivent pas à se le partager, ils confient l'étang à des amoureux de la nature, pour en faire une réserve.",.5),
("Tu as bien entendu. D'après Picon, l'un des coins les plus sauvages de France est né d'une dispute de voisins.",.7),
("À la même époque, un marquis éleveur de taureaux, Baroncelli, réclame autour des Saintes-Maries une « ceinture à jamais inviolable ». C'est beau. Mais un beau texte n'a jamais arrêté une pelleteuse. Et elles arrivent.",.8),
# --- essai 4
("Le quatrième essai se passe juste à côté, et il change tout. 1963. Les touristes filent vers l'Espagne. L'État veut en retenir. Il crée une mission, pour bâtir des stations sur la côte, du Languedoc au Roussillon.",.5),
("Et regarde où il pose sa station pilote. Du sable qui bouge. Des marais. De l'eau salée. Et, je cite l'INA, le « royaume des moustiques ». Ça ne te rappelle rien ?",.5),
("On va vérifier. Deux photos aériennes, entre 1950 et 1965. L'une va devenir une ville de vacances. L'autre, c'est la Camargue. À gauche, ou à droite ?",3.0),
("La future ville, c'est à gauche. Là où tu vois des champs et un marais. Là où vivaient des pêcheurs d'anguilles et des éleveurs, dans des cabanes, au bord du canal.",.5),
("Les mêmes défauts qu'en Camargue, presque au même endroit. Sauf que là, on ne discute pas avec le marais. On remue six millions de mètres cubes de sable et de boue. On creuse un port. On monte des pyramides.",.4),
("Aujourd'hui, l'été, ils sont près de cent mille, à La Grande-Motte. Sur la plage aux cinquante-six habitants.",.5),
("Reste le moustique. Et personne ne loue un balcon pour s'y faire dévorer.",.4),
("Alors on traite les marais. Deux cent dix communes et, à terme, trois cent mille hectares. Avec des produits hautement toxiques, surtout pour les oiseaux. Ils sont interdits aujourd'hui.",.5),
("Donc, dans les années soixante, on sait bâtir une ville dans un marais, et chasser ses moustiques. L'eau, le sel, le sable : ça n'explique plus tout. Alors pourquoi les pelleteuses s'arrêtent là ?",.9),
# --- la ligne
("Première piste. La mission s'occupe de quatre départements, et elle s'arrête au Gard. Là, elle construit même Port-Camargue. Mais les Saintes-Maries sont juste après, dans les Bouches-du-Rhône. Une simple limite sur une carte ?",.5),
("Ça compte. Mais une limite n'explique pas pourquoi, de l'autre côté, personne n'a pris le relais. Pour comprendre, suis la côte avec moi, vers la droite.",1.2),
("Fosse-sur-Mer. Dans les mêmes années, l'État y lance un port géant, pour les pétroliers et l'acier. Plus de dix mille hectares.",.6),
("Voilà la côte en entier. À gauche, des immeubles pour les vacances. À droite, des usines. Et au milieu, la Camargue. Tu la vois, maintenant, la réponse ?",2.4),
# --- la réponse
("Le Parc l'écrit noir sur blanc, pour ses quarante ans. Il fallait une « coupure verte » entre les complexes touristiques et industriels qui, je cite, « sortaient de terre à cette époque ».",.6),
("Le parc, tu y pensais dès le début. Mais il n'a pas vidé la Camargue. Il devait l'empêcher de se remplir, pendant qu'on remplissait les deux côtés.",.9),
("Derrière cette idée, il y a un homme : Olivier Guichard, patron de l'aménagement du territoire. La mission des plages est rattachée à son administration. Et le groupe chargé de Fosse, c'est lui qui l'a mis en place. Le même homme, des deux côtés.",.6),
("Et au milieu, d'après Bernard Picon, il « se battit pendant six ans » pour obtenir un parc. Pour lui, il était « hors de question » que les plages se mélangent aux usines.",.5),
("Six ans contre qui ? Contre les grands propriétaires, qui se sont lancés dans le riz, et qui n'en veulent pas. L'ambiance ne s'arrange pas ensuite : en 1979, les bureaux du Parc brûlent. Vraisemblablement des gens fâchés par les limites mises à la chasse, dit l'INA.",.6),
("Et pourtant, le vide a tenu. Il a même grandi. Tu te souviens du marais salant ? Depuis, une partie a été vendue à un organisme public qui protège les côtes. Environ six mille hectares. Le sel s'en va, les oiseaux restent.",.7),
("Le détail que je préfère, c'est encore le moustique. Écoute le Parc. « Voulue comme une coupure verte, la Camargue n'a pas été concernée, jusqu'en 2006, par la démoustication. » À l'ouest, on le tue. Ici, on le laisse.",.6),
("Le moustique, lui, n'a pas lu le plan. Avec le vent, certains font jusqu'à trente kilomètres. Et devine quelle ville était régulièrement envahie ? La Grande-Motte.",.8),
# --- limites
("Est-ce qu'on a annulé une Grande-Motte aux Saintes-Maries ? J'ai cherché. Je n'ai trouvé aucun plan. Donc je ne te le dirai pas.",.45),
("Et ma comparaison a un défaut : la commune des Saintes-Maries est une trentaine de fois plus étendue. Je compare des habitants, pas des terrains.",.6),
("Autre chose : cette nature qu'on croit intacte, elle tient grâce à des digues et des pompes. Picon le résume bien : ici, c'est l'homme qui met l'eau, et la nature qui assèche.",.5),
("On avait fini par l'oublier. En 1993, des digues cèdent. En 1994, encore. En 2003, encore. Et qui est le plus touché ? Des lotissements, construits dans les zones basses.",.4),
("Le creux de l'assiette. Là où on voulait poser ta maison, toi et moi.",.9),
# --- fin
("Alors, pourquoi si peu de monde ? Une terre basse, salée, chère à cultiver. Et le jour où on a su construire quand même, l'État voulait garder un vide entre les plages et les usines. Il a choisi celui-là.",.8),
("Reprends les deux photos. Deux plages, deux marais, trente kilomètres. À La Grande-Motte, on a choisi les vacanciers.",.5),
("En Camargue, on a gardé les moustiques.",1.4),
]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    n=sum(len(p) for p,_ in P);T=sum(len(p)/17.34 for p,_ in P)+sum(q for _,q in P);print(sum(len(p.split()) for p,_ in P),'mots',n,'signes',len(P),'par.',int(T//60),int(T%60),'| ouverture',sum(len(p.split()) for p,_ in P[:6]),'mots');t=0
    with open('texte_relecture.md','w') as f:
        for i,(p,q) in enumerate(P):f.write(f'{i+1}. [{int(t//60)}:{int(t%60):02d}, {t/T*100:.0f} %] {vrai(p)}  _(silence {q} s)_\n');t+=len(p)/17.34+q
