import json
P=[
# ouverture
("Ce village des Alpes a quatre-vingt-onze habitants. Voici sa commune. Et maintenant, je pose Paris dessus.",.45),
("Elle rentre en entier. Et il reste la surface d'un deuxième Paris !",.3),
("Alors, pourquoi Paris est si petite ?",.5),
("On accuse souvent le périphérique, qui l'empêcherait de déborder. Sauf qu'il est terminé en mille neuf cent soixante-treize. Et la limite de Paris, elle, l'attendait depuis longtemps.",.45),
("Quelqu'un l'a dessinée. Qui ? C'est sur ce vieux plan. Je te le déplie dans un instant.",.65),
# le pari
("D'abord, un pari. Paris ou Toulouse : laquelle est la plus grande ? Je parle de la surface, sans la banlieue, ni pour l'une, ni pour l'autre. Choisis.",3.2),
("Je découpe les deux villes en carrés d'un kilomètre. Paris : cent cinq. Toulouse… cent dix-huit !",.7),
("Si tu es de Toulouse, tu as le droit d'envoyer ça à un Parisien.",.5),
("Et Toulouse a de la compagnie. J'ai compté dans le fichier officiel : en métropole, plus de cent quatre-vingts communes sont plus étendues que Paris. La championne, c'est Arles, avec un grand morceau de Camargue. Sept fois la surface de Paris !",.55),
("Je vois venir les Lyonnais. Oui, Lyon est encore plus petite. Lille et Bordeaux aussi. Mais compte les gens. Allez, on partage le terrain.",.5),
("Dans notre village, chaque habitant aurait plus de deux kilomètres carrés pour lui. À Paris ? Cinquante mètres carrés. Et là-dedans, il faut compter ta rue, ton école, un bout de Seine et un petit morceau de tour Eiffel.",.8),
# la ligne invisible
("Du coup, ça déborde. Dans l'agglomération, huit habitants sur dix vivent de l'autre côté de la limite. La ville a grandi. La ligne, presque pas.",.45),
("Et sur place, cette ligne, bon courage pour la voir. Viens rue Nungesser-et-Coli. D'un côté, Paris. De l'autre, Boulogne. Au numéro vingt-quatre, il y a un immeuble tout en verre. L'architecte s'était gardé les deux derniers étages : c'était Le Corbusier.",.45),
("Pour le construire, il a fallu un permis de Paris, et un permis de Boulogne. Aujourd'hui, si tu veux visiter l'appartement, l'adresse est à Paris. Mais pour le ministère de la Culture, il est à Boulogne. Le même appartement !",.6),
("Une frontière devant une porte d'entrée… Moi, je veux savoir qui a tracé ça.",.8),
# le vieux plan
("Voici donc ce vieux plan. Je prends la limite de ta carte, celle d'aujourd'hui, et je la pose dessus. Regarde bien les bords.",4.0),
("Tu vois ces dents de scie, juste à côté ? C'est un mur, long de plus de trente kilomètres. On l'appelle l'enceinte de Thiers. Elle est construite dans les années mille huit cent quarante, pour protéger la capitale d'une armée étrangère.",.45),
("Mais à l'époque, Paris s'arrête bien avant, à un autre mur, plus près du centre. Celui-là n'arrête pas les armées : il fait payer. Tu entres avec du vin ? Tu paies une taxe.",.45),
("Un mur pour l'argent, un mur pour la guerre. Entre les deux, il y a des communes à part : Montmartre, Belleville, Passy, Vaugirard. Le loyer y est plus bas, les taxes aussi. Forcément, ça se remplit. En cinquante ans, on passe de treize mille habitants à trois cent cinquante mille.",.5),
("En mille huit cent cinquante-neuf, Napoléon trois décide de tout avaler. L'essentiel de la loi tient en une ligne. « Les limites de Paris sont portées jusqu'au pied du glacis de l'enceinte fortifiée. »",.5),
("Le glacis, c'est la pente, juste devant le mur. Personne n'a eu besoin de sortir une règle : l'armée avait déjà tracé la ligne.",.8),
# les voix de 1859
("On demande quand même leur avis aux communes. À Vaugirard, un certain François Radi vit des bals qu'il organise. Il prie le gouvernement d'attendre : on va supprimer les communes où il fait danser. Le conseil de Vaugirard vote non, vingt-sept voix contre neuf. Mais la plupart des autres communes disent oui.",.6),
("Le premier janvier mille huit cent soixante, onze communes disparaissent. Treize autres perdent un morceau. Et Paris double de surface, d'un seul coup.",.5),
("Il faut même refaire les numéros. Dans le premier projet, les beaux quartiers d'Auteuil et de Passy tombent dans le treizième. Un monsieur s'en étonne par écrit, et l'ordre change. Le seizième a failli être le treizième !",.6),
("Donc, agrandir Paris, on savait. Pourquoi ne pas recommencer ?",.9),
# apres 1860
("À cause du mur ? Devant lui, sur environ deux cent cinquante mètres, c'est interdit de construire. On appelle ça la Zone. Des gens s'y installent quand même, dans des baraques.",.45),
("Mais après la Première Guerre mondiale, on décide de raser le mur. Il n'y a plus rien pour arrêter Paris !",.5),
("Et Paris avance… un peu. Elle prend la Zone, le bois de Boulogne et le bois de Vincennes. Ça fait un quart du Paris d'aujourd'hui. Mais surtout des arbres. Et pas une seule ville voisine tout entière.",.5),
("Le périphérique, lui, arrive après, en grande partie sur l'ancienne Zone. Il n'a pas fabriqué la limite. Il s'est assis dessus.",.6),
("Et pendant ce temps, à Berlin ? Une loi, et la ville devient treize fois plus grande. D'un jour à l'autre. Alors, qui retient Paris ? Ses voisins, ou l'État ? Choisis.",2.2),
# la reponse
("À mon avis, les deux. Je n'ai trouvé aucun document qui prouve une cause unique. Mais ces deux freins-là, on les voit bien.",.5),
("Les voisins, d'abord. En mille huit cent soixante, c'est le pouvoir qui nomme les maires. Pratique, quand on veut supprimer leur commune ! Soixante ans plus tard, ils sont élus, et autour de Paris, il y a de vraies villes, avec leurs usines.",.4),
("Va demander à un maire élu de rayer sa ville de la carte… Même Henri Sellier, le maire de Suresnes, qui veut tout organiser avec Paris, prévient : pas question d'annexion.",.5),
("Pourtant, entre elles, ces communes partagent déjà beaucoup : le gaz, et même les pompes funèbres ! Mais chacune garde sa mairie.",.6),
("Et puis il y a l'État. Lis cette ligne, dans un rapport du Sénat : « la volonté du pouvoir central de limiter l'autonomie de la capitale ». En clair, Paris s'est trop souvent révoltée, alors on la surveille. Ses voisines élisent leur maire. Elle, non, jusqu'en mille neuf cent soixante-dix-sept !",.6),
("En mille neuf cent soixante-quatre, l'État décide même le contraire d'un agrandissement. Il découpe la région, et laisse Paris toute seule dans son département.",.5),
("Ça se voit encore dans les numéros. Soixante-quinze, c'est Paris. Et tout autour : quatre-vingt-douze, quatre-vingt-treize, quatre-vingt-quatorze.",.45),
("Depuis deux mille seize, Paris et ses voisines forment bien une métropole. Mais sur ta carte, la ligne n'a pas bougé.",.8),
# fin
("Voilà, je crois, pourquoi Paris est si petite. Un mur de guerre a dessiné sa limite. Et quand le mur est tombé, il y avait en face des villes qui ne voulaient pas disparaître, et un État qui n'avait pas envie d'une capitale plus forte.",.7),
("Revenons dans notre village. Quatre-vingt-onze habitants. À Paris, plus de deux millions, sur moins de la moitié du terrain.",.7),
("Et ta ville à toi, en France ou ailleurs, elle est plus grande que Paris ? Cherche, et écris-moi son nom. Toulouse, on sait !",.9)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    print(sum(len(p.split()) for p,_ in P),sum(len(p) for p,_ in P),len(P),sum(q for _,q in P))
    c=0;tot=sum(len(p) for p,_ in P)
    for i,(p,q) in enumerate(P):open('texte_relecture.md','a' if i else 'w').write(f'{i+1}. [{c*100//tot} %] {p}  _(silence {q} s)_\n');c+=len(p)
