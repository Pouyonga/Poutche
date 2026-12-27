import json
P=[
# ouverture
("Septante. Tu penses à la Belgique ? Regarde plutôt cette page.",.3),
("École française, mille neuf cent quarante-cinq. Pour apprendre à compter, on suggère septante, octante, nonante.",.35),
("Alors pourquoi tu dis soixante-dix, et pas septante ?",.5),
("On raconte souvent que septante, c'est le vieux mot du peuple. La France l'aurait perdu, et les Belges l'auraient gardé.",.35),
("Sauf qu'en mille cinq cent trente, un Anglais qui connaît très bien le français écrit l'inverse. Le peuple, dit-il, ne dit jamais septante.",.5),
("Pour comprendre, il faudra déplier une vieille carte, faite village par village. Mais d'abord, j'ai besoin de ta main.",.6),
# la dictée
("Prends un stylo, ou écris du bout du doigt sur la table. Je dicte un nombre, et tu l'écris pendant que je parle. Pas après. Prêt ?",.9),
("Soixante…",1.7),
("dix-huit.",1.6),
("Tu avais déjà fait un six, non ? Et il a fallu le changer en sept. Un Belge, lui, entend « septante-huit ». Il écrit sept, il écrit huit, et il pose son stylo.",.5),
("Des chercheurs ont vu de petits Français écrire ça. Six mille dix-huit ! Ils entendent soixante, ils écrivent soixante. Ils entendent dix-huit, ils écrivent dix-huit. Franchement, soixante-dix-huit, c'est un piège.",.4),
("Et sur ces nombres-là, les petits Belges se trompent moins.",.6),
# la page de 1945
("Revenons à la page. Elle veut aider les débutants, et elle ne s'arrête pas à septante. Lis juste au-dessus. « Dix-un, au lieu de onze. Dix-deux, au lieu de douze. »",.4),
("Essaie : dix-un, dix-deux, dix-trois, dix-quatre… On comprend tout de suite, et on a l'air d'un robot.",.5),
("Mais lis aussi la fin. La page parle de « noms théoriques ». Ensuite, l'enfant devait apprendre ceux « de notre français courant ». Septante, ici, c'est comme les petites roues d'un vélo. Et combien de maîtres ont suivi le conseil ? Je n'ai trouvé aucun chiffre.",.7),
# le pari
("Maintenant, un pari. En Belgique, après septante-neuf, il y a quoi ? Octante ? Huitante ? Ou quatre-vingts ? Choisis.",3.0),
("Quatre-vingts. Pas octante, pas huitante.",.5),
("Dans une enquête sur Internet, aucun des cent soixante-cinq Belges n'a répondu octante. Huitante existe bien, mais en Suisse, dans trois cantons : Vaud, Fribourg et le Valais. À Genève, c'est plutôt quatre-vingts, comme à Lille.",.4),
("Donc un Belge dit septante, quatre-vingts, nonante. Pour les dizaines, les plus réguliers, ce sont ces Suisses-là.",.6),
# compter par vingt
("Quatre-vingts, c'est quatre fois vingt. Avant, on allait bien plus loin. Regarde cette liste de mille cinq cent trente. Six-vingts : cent vingt. Sept-vingts : cent quarante. Et ça monte jusqu'à dix-neuf-vingts !",.4),
("Il en reste une trace à Paris, un hôpital très connu : les Quinze-Vingts. Au départ, c'était une maison pour quinze fois vingt aveugles. Ça fait combien ?",1.9),
("Trois cents.",.9),
("On accuse souvent les Gaulois. Deux linguistes répondent que c'est à tort. En fait, personne ne sait d'où vient cette habitude, et je ne vais pas te l'inventer.",.7),
# les savants
("Avant de déplier la carte, retournons voir notre Anglais. John Palsgrave décrit le français pour ses compatriotes. Il a noté deux choses. Le peuple ne dit jamais septante. Mais les savants, eux, s'en servent.",.5),
("Parce que septante, c'est presque du latin : « septuaginta ». Regarde ce que donnent les livres. Au Moyen Âge, on y trouve surtout soixante-dix. Au seizième siècle, septante bondit : presque un cas sur deux ! Puis il retombe, et il ne se relève pas.",.5),
("En mille six cent quarante-sept, Vaugelas, qui dit aux Français comment bien parler, appuie encore : hors d'un cas très spécial, « il faut toujours dire soixante-dix ».",.5),
("D'autres savants ont voulu tout remettre droit. Condorcet, par exemple, invente un mot pour remplacer vingt. Et il propose de compter comme ça. Répète après moi : duante.",1.5),
("Duante-un. Duante-deux. Duante-trois.",1.0),
("Bon. Tu n'as jamais payé duante euros à la boulangerie, donc tu connais la fin.",.6),
("Septante serait donc un mot de savants, et rien d'autre. C'est ce que je croyais, jusqu'à ce que je tombe sur Marcel Pagnol, dans les collines de Provence. On y parle d'un vieil homme qui ne s'est jamais lavé de sa vie, et qui a « plus de septante ». Pour un mot de savants, c'est gênant.",.8),
# la carte
("Cette fois, on déplie la carte. À partir de mille huit cent quatre-vingt-dix-sept, un enquêteur, Edmond Edmont, parcourt la France et ses voisins. Plus de six cents communes. Partout, il demande : dans le parler d'ici, comment dites-vous soixante-dix ?",.5),
("Voilà les réponses, notées son par son. C'est illisible, alors on va l'allumer, village par village.",.5),
("En blanc, soixante-dix. La Normandie, Paris, Bordeaux, Limoges.",1.6),
("Et maintenant, en jaune, septante.",7.5),
("Il y en a en Belgique. Puis un trou. Ça reprend vers les Vosges, avec la Franche-Comté. Puis la Suisse, la Savoie, Lyon. Ça descend à Marseille, et ça va jusqu'aux Pyrénées !",.8),
("Alors, qui a raison, les livres ou la carte ? Les deux. Dans les livres, septante est devenu rare. Mais dans les parlers de ces villages, c'était le mot de tous les jours. En Provence, on ne l'avait même pas pris aux savants : le parler local l'avait hérité du latin.",.6),
("Et maintenant, regarde la frontière suisse. Le même mot, des deux côtés. Ici, elle n'arrête rien.",.7),
("Alors, qui a fait reculer septante du côté français ?",1.6),
# la réponse
("Prends deux enfants, vers mille neuf cent. L'un près de Saint-Julien, en Haute-Savoie. L'autre tout près de là, dans un village genevois. Je les invente, mais la carte, elle, est vraie. Autour d'eux, dans le parler du village, on dit septante. Et le matin, ils partent à l'école.",.8),
("Le petit Français y apprend sans doute soixante-dix. Le petit Suisse, septante.",1.3),
("Pour le linguiste Mathieu Avanzi, si le mot a tenu en Belgique et en Suisse, c'est grâce à « l'existence de systèmes d'éducation autonomes ». En clair, ces pays avaient leurs propres écoles.",.5),
("Et dans un grand dictionnaire, le Trésor de la langue française, j'ai trouvé une petite phrase du journal La Croix. On est en mille neuf cent soixante-dix-neuf. Ou septante-neuf. Rien qu'à entendre compter les paroissiens, donc les gens de l'église, on savait « instantanément » qui était allé à quelle école !",.5),
("L'école publique comptait : soixante-dix, quatre-vingts, quatre-vingt-dix. L'école chrétienne : septante, octante, nonante. Il suffisait d'écouter les gens compter.",.6),
("C'est une phrase de journal, pas une étude. Mais deux indices, plus au sud, vont dans le même sens. Au Sénégal, ancienne colonie française, la Constitution écrit « soixante-quinze ans ». Au Rwanda, longtemps administré par la Belgique, on a relevé septante.",.6),
("Voilà donc pourquoi tu dis soixante-dix. En français, c'était déjà le mot le plus courant, et l'école l'a répandu, jusque dans des villages qui disaient autre chose.",.9),
# la limite et le retour
("Reprends la page de mille neuf cent quarante-cinq. Elle devient presque drôle. L'école a répandu soixante-dix, et c'est elle qui va rechercher septante, juste pour débuter, parce qu'il est plus facile à comprendre.",.5),
("Il n'a pas tout à fait disparu, d'ailleurs. Dans l'enquête sur Internet, autour de Saint-Julien, plus d'un participant sur deux déclare l'employer. Et plus on est âgé, plus on le dit.",.7),
("Allez, lis ce nombre à voix haute.",3.4),
("Quatre-vingt-dix-sept ? Nonante-sept ? Quelque part, c'est peut-être encore ton premier maître d'école qui parle.",1.2),
("Ce soir, demande à tes grands-parents comment ils disent ce nombre. Et écris-moi où ils sont allés à l'école !",5.0),
]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings=dict(stability=.45),tempo=1.02,paragraphs=[p for p,_ in P],pauses=[s for _,s in P]),open('script.json','w'),ensure_ascii=False,indent=1)
open('texte_relecture.md','w').write('\n'.join(f'{i+1}. {p}  _(silence {s} s)_' for i,(p,s) in enumerate(P)))
n=sum(len(p) for p,_ in P);k=0;t=0
print(n,'signes, environ',round(n/15.6/60+sum(s for _,s in P)/60,1),'min')
for i,(p,s) in enumerate(P):
    if p.startswith(('Alors','Le petit Fr','Prends un','Pour le ling','Voilà donc','Maintenant','Quatre-vingts, c','D’autres','Avant de','Cette')):print(i+1,round(k/n*100),'%',round(t),'s',p[:30])
    k+=len(p);t+=len(p)/15.6+s
