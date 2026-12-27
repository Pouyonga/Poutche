import json
# (texte, silence). Un texte « CLIP nom|sous-titre » est un son réel, pas la voix.
P=[
# ouverture
("Deux côtes, un même nom. Un moine du huitième siècle l'écrit : ceux qui ont nommé l'île venaient d'en face, de la côte française.",.3),
("Alors, Bretagne, Grande-Bretagne : laquelle a donné son nom à l'autre ?",.6),
("Tu as peut-être déjà une idée. Entre York et New York, celle qui porte un mot en plus, c'est la copie. Donc la Grande-Bretagne aurait copié la nôtre.",.4),
("Sauf qu'un autre livre, écrit vers l'an cent cinquante, parle déjà d'une « petite Bretagne ». Et ce n'est pas la nôtre !",.5),
("Et le moine ? Moins d'un siècle après lui, un autre texte raconte un voyage en sens inverse. Alors, lequel des deux a emporté le nom ? D'abord, cette petite Bretagne : à toi de la trouver.",.6),
# jeu
("Voici la carte, sans un seul mot. On est au temps des Romains, et il y a trois étiquettes à poser : Britannia, Armorique, Petite Bretagne. Occupe-toi surtout de la dernière. Où est-ce que tu la mets ?",3.0),
("Armorique, d'abord. C'est un nom gaulois, qui veut dire à peu près « devant la mer ». Chez Jules César, il couvre une longue côte. Notre Bretagne n'en est qu'un bout.",.4),
("Britannia se pose sur l'île. Ça ne règle rien : d'après le moine, ce sont des gens d'Armorique qui avaient apporté ce nom là-bas, encore plus tôt.",.5),
("Et Petite Bretagne ? Si tu l'as mise ici, regarde : elle ne tient pas.",.7),
("Le livre est de Ptolémée, un savant qui travaillait en Égypte. Il ne dessine rien ici, il donne des positions en chiffres. Elles sont un peu fausses, mais sa petite Bretagne est bien trop au nord pour être la nôtre. Et dans son autre livre, à la même hauteur, il place l'Irlande.",.4),
("Les spécialistes pensent donc que c'est elle. Une carte imprimée en mille sept cent cinquante l'écrit encore, en latin : Ivernia, l'Irlande, « ou petite Bretagne ». Évite quand même de ressortir ça dans un pub de Dublin.",.6),
# grande
("Il y avait donc déjà une petite et une grande. Mais la nôtre, là-dedans ?",.35),
("Au douzième siècle, un poète, Gautier d'Arras, l'explique en français : « Sachez qu'il y a deux Bretagnes. » Dans la plus grande, dit-il, vivent les Anglais. Dans la plus petite, les Bretons. Cette fois, la petite, c'est bien la nôtre.",.45),
("« Grande », ici, c'est juste une histoire de taille. Et l'île gagne largement : elle est près de huit fois plus grande que la région Bretagne.",.4),
("On fait pareil avec les deux Congo. Le même nom de chaque côté du fleuve, alors on ajoute Brazzaville ou Kinshasa. Ça évite de prendre le mauvais bateau.",.6),
("« Grande-Bretagne », un roi en a même fait son titre. En mille six cent quatre, Jacques règne sur l'Écosse et sur l'Angleterre. Il lui faut un seul nom pour son île, alors il se proclame roi de Grande-Bretagne. Et de France aussi, tant qu'à faire ! Regarde, c'est écrit juste après. Mais le nom, lui, traînait dans les livres depuis des siècles.",.6),
# hymne
("La taille ne nous dira donc pas qui a commencé. Essayons l'oreille. Cet enregistrement a plus de cent vingt-cinq ans. C'est l'hymne de quel pays ?",.3),
("CLIP hymne|♪ Chant, enregistrement de 1899 ♪",.9),
("C'est l'hymne du pays de Galles, chanté en gallois. Mais fais écouter cet air à un ami breton : il va te dire que c'est le sien. Et il aura raison aussi !",.35),
("C'est la même mélodie. Elle est née au pays de Galles en mille huit cent cinquante-six. Une quarantaine d'années plus tard, un Breton a écrit d'autres paroles dessus.",.35),
("Pour la chanson, on sait donc qui a prêté à qui. Pour le nom, on a toujours deux textes, et deux voyages en sens contraire. Cherchons un indice que personne n'a écrit exprès.",.6),
# lieux
("Prends ces trois communes du Finistère, près de Quimper. Lis-les à voix haute.",3.0),
("Maintenant, passe la mer : deux lieux et une rivière du pays de Galles. Cherche les jumeaux.",2.8),
("Compare-les deux par deux : à quelques lettres près, ce sont les mêmes. Il y a plus d'un siècle, le linguiste Joseph Loth trouvait déjà ça « remarquable ». Le breton et le gallois sont des langues sœurs.",.4),
("Des gens ont donc bien traversé cette mer, et leur langue avec eux. Seulement, un panneau d'entrée de village n'a pas de flèche. Il ne te dit pas qui est parti de chez qui.",.7),
# les deux textes
("Il est temps de relire nos deux textes. Le moine s'appelle Bède, et il écrit en latin. Au milieu de sa phrase, il glisse deux petits mots : « ut fertur ». Ça veut dire « à ce qu'on rapporte ».",.5),
("Bède répète ce qu'on lui a dit. Et il a convaincu du monde : au seizième siècle, un savant français, Étienne Pasquier, soutient encore que ce sont nos Bretons qui ont baptisé l'île.",.4),
("L'autre texte, ce sont les Annales des rois francs. L'île est envahie, disent-elles, et une grande partie de ses habitants traverse la mer. Celui qui écrit ça n'a rien vu non plus : il arrive plus de trois siècles après.",.5),
("Il nous faut quelqu'un qui écrivait avant eux, et qui connaissait les deux côtés.",.6),
("Jules César a fait la guerre aux peuples de cette côte, et il en donne la liste. Il y a les Vénètes, qui ont laissé leur nom à Vannes. Les Redones, qui ont laissé le leur à Rennes. Et les Bretons ? Cherche bien.",1.8),
("Ils n'y sont pas. Pourtant, César les connaît : il est allé les combattre chez eux, sur l'île.",.5),
("Vers quatre cent soixante-dix, en voilà enfin de ce côté-ci. Un roi des Bretons débarque avec douze mille hommes, du moins d'après un historien qui écrit bien plus tard. Et où va-t-il ? Pas en Bretagne. À Bourges ! Il perd sa bataille, il s'enfuit, et on perd sa trace.",.5),
("Un siècle passe. À Tours, en cinq cent soixante-sept, des évêques interdisent d'en nommer un nouveau sans permission, qu'il soit « breton ou romain, en Armorique ».",.4),
("Relis bien. Les Bretons sont là. Mais l'endroit, lui, s'appelle toujours Armorique.",.7),
("Quelques années plus tard, dans la même ville, l'évêque Grégoire raconte la fuite d'un fils de roi. Et il écrit où ce prince va se cacher : en Bretagne.",.8),
# moment fort
("Tu viens de voir le nom traverser. D'abord, des gens de l'île arrivent, et on les appelle Bretons. Puis, là où ils vivent, la carte change toute seule.",1.6),
("C'est donc l'île qui a donné son nom à notre Bretagne. Le moine avait pris le voyage à l'envers. Et York nous avait bien eus : ici, la copie, c'est celle qui porte le nom le plus court.",.8),
# pourquoi
("Reste un problème. On lit partout, même dans le Larousse, que ces Bretons fuyaient les Saxons. Sauf que les Saxons arrivent par ici, à l'est.",.4),
("La Cornouailles anglaise et le Devon, juste en face de nous, ne passent sous leur domination qu'au moins deux siècles plus tard. Alors une historienne de Brest, Magali Coumert, n'y croit pas beaucoup.",.45),
("Pour elle, « un petit groupe puissant et prestigieux » a pu suffire. Des chefs s'installent, et peu à peu, les voisins prennent leur nom.",.4),
("D'autres historiens défendent toujours les grandes migrations. Une foule, ou une poignée ? Personne n'a compté les bateaux. Moi, j'en ai mis autant que la carte pouvait en porter.",.7),
("Et ce nom, au départ, il voulait dire quoi ? César raconte que tous les Bretons de l'île se teignent en bleu. Et pour beaucoup de spécialistes, leur nom voudrait dire quelque chose comme « les gens peints ». Ce n'est pas certain. Mais Rennes, Brest et Londres réunies par une histoire de peinture bleue, moi, j'aime bien.",.7),
# fin
("D'ailleurs, sur l'île, les Gallois n'appellent pas notre Bretagne « Bretagne ». Ils ont un tout autre mot. Regarde l'étiquette, et essaie de le dire.",1.8),
("La nôtre, d'étiquette, est bien à sa place, ici, sur notre côte. Mais le nom qu'elle porte, lui, vient d'en face.",.7),
("Et près de chez toi, quel nom de lieu est venu d'ailleurs ? Raconte-moi, en commentaire.",.8)]
# graphie pour la voix seulement (même nombre de mots que le texte)
VOIX=[("Gautier d'Arras","Gautier d'Arrasse"),("Étienne Pasquier","Étienne Pâquier"),("Redones","Rédones"),("Joseph Loth","Joseph Lotte"),("Coumert","Coumère"),("ut fertur","oute fertour"),("Quimper","Quimpère")]
def dire(p):
    for a,b in VOIX:p=p.replace(a,b)
    return p
if __name__=='__main__':
    json.dump(dict(voix=[dire(p) for p,_ in P],clip=[p.split('|')[0][5:] if p.startswith('CLIP ') else None for p,_ in P],voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.0,paragraphs=[p.split('|')[1] if p.startswith('CLIP ') else p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
    c=0;T=sum(len(p) for p,_ in P)
    with open('texte_relecture.md','w') as f:
        for i,(p,q) in enumerate(P):f.write(f'{i+1}. [{100*c//T} %] {p}  _(silence {q} s)_\n\n');c+=len(p)
    print(T,len(P),sum(q for _,q in P),round(T/16.6+sum(q for _,q in P)+12),'s')
