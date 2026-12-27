import json
P=[
# ouverture
("Au Japon, tu traverses ce pont… et l'électricité n'est plus la même.",.3),
("Pourtant, c'est la même ville : Fuji, comme le volcan. Une télé locale en a fait son titre : une seule ville, « deux sortes d'électricité ».",.35),
("Pourquoi le Japon a deux électricités ?",.55),
("La réponse habituelle tient en une phrase : Tokyo a acheté ses machines en Allemagne, Osaka en Amérique. C'est vrai. Mais ça, c'est le début de l'histoire, il y a cent trente ans ! Ça ne dit pas pourquoi ça dure encore.",.4),
("Parce qu'entre-temps, sur une île entière, les Japonais ont réglé le problème. Alors, pourquoi pas sur le reste du pays ?",.7),
# jeu
("Regarde l'étiquette d'un chargeur. Le tien est trop loin ? Prends celui-là. C'est écrit tout petit. Cherche deux lettres, un H et un Z. Et lis les chiffres juste devant.",2.4),
("Cinquante et soixante ? Alors ton chargeur accepte les deux Japon. H, Z, ça se lit hertz. C'est le nombre d'allers-retours que fait le courant en une seconde.",.35),
("À Paris, à Dakar, à Abidjan, il en fait cinquante. À Tokyo aussi. Mais à Osaka, soixante. À Tahiti aussi, tiens. Sauf qu'entre Paris et Tahiti, il y a deux océans. Pas un pont.",.4),
("Et ça s'entend. Tends l'oreille. Voici, reconstitué, le bruit d'un transformateur branché sur du cinquante.",2.0),
("Et sur du soixante.",2.2),
("D'habitude, ces deux chiffres servent quand on change de pays. Au Japon, ils peuvent servir en changeant de trottoir. Enfin, de rive.",.7),
# horloges
("Dix de plus, est-ce que ça compte vraiment ? Prends deux vieilles horloges, le même modèle. Branchées au mur, pas à pile ! Celles-là avancent en comptant les allers-retours du courant, comme on compte ses pas. Toutes les deux sont faites pour cinquante.",.4),
("Imagine : une sur chaque rive. Il est midi. Partez !",5.6),
("Une heure plus tard, à l'est du pont, il est treize heures. À l'ouest… treize heures douze.",1.3),
("Douze minutes de trop, à chaque heure. Au bout de cinq jours, elle a un jour entier d'avance. Et ses aiguilles retombent pile sur la bonne heure !",.5),
("Ça, c'est un calcul, pas une expérience filmée. Mais une compagnie d'électricité japonaise prévient vraiment ses clients qui déménagent. Horloge électrique, machine à laver, micro-ondes : de l'autre côté, il faut parfois changer une pièce. D'où ce petit levier, sous un vieux réveil japonais. Soixante, cinquante. Tu passes le pont, tu bascules le levier.",.5),
("Ça t'est peut-être arrivé aussi. En mars deux mille dix-huit, dans vingt-cinq pays d'Europe, dont la France, des fours et des radios-réveils avaient presque six minutes de retard. Pendant des semaines, le courant avait battu à peine trop lentement. Et le four comptait.",.7),
# le debut
("Une horloge, ça se règle. Mais toutes les machines d'un pays ? Et au début, au Japon, il n'y avait pas deux rythmes, il y en avait plus. Osaka démarre à cent vingt-cinq. À Tokyo, on verra du vingt-cinq, pour les tramways. Chacun choisit son rythme dans son coin.",.4),
("Puis les machines allemandes arrivent à Tokyo, les américaines à Osaka. Et chaque réseau s'étend autour de sa ville, avec son rythme.",.4),
("Tokyo et Osaka sont à cinq cents kilomètres. À l'époque, qui aurait imaginé que les deux réseaux se toucheraient un jour ?",.5),
("C'est arrivé. Et ma carte est trop propre : la vraie limite zigzague. À Sakae, un village de montagne, un poteau porte la marque cinquante hertz. Deux ou trois poteaux plus loin, c'est écrit soixante.",.4),
("Tant que chaque côté a assez de courant, on fait avec. Jusqu'au jour où un côté en manque.",.9),
# 2011
("Le onze mars deux mille onze, un séisme, puis un tsunami. Dans l'est du pays, des centrales s'arrêtent.",.6),
("Pour la région de Tokyo, l'État fait ses comptes. À l'heure où tout le monde allume, il va manquer dix gigawatts. En gros, dix réacteurs nucléaires. À l'ouest, il reste du courant à partager. Mais il bat à soixante. Pour passer, il doit être converti, dans des stations spéciales.",.4),
("Un verre, c'est un gigawatt. Il en manque dix. Et voilà ce que le passage entre les deux moitiés peut verser.",1.0),
("Un seul verre.",1.3),
("Alors, autour de Tokyo, on coupe le courant secteur par secteur. À Dakar ou à Abidjan, ça s'appelle un délestage. Dix jours en tout, sur deux semaines, et trois heures au maximum à chaque fois. Le centre de la capitale, lui, est presque entièrement épargné.",.8),
# trois boutons
("Comment faire pour que ça n'arrive plus ? Il y a trois boutons. Un : tu branches les deux moitiés ensemble. Deux : tu convertis le courant au passage. Trois : le même rythme pour tout le monde. Tu appuies sur lequel ?",1.9),
("Le premier ? Imagine deux rameurs dans la même barque, un à cinquante coups, l'autre à soixante. Chacun tire l'autre, et les sécurités coupent tout. Mauvais bouton.",.4),
("Le deuxième, le Japon s'en sert depuis mille neuf cent soixante-cinq, dans la station de Sakuma. Même le train rapide entre Tokyo et Osaka en a besoin. Ses moteurs reçoivent du soixante hertz d'un bout à l'autre de la ligne. Alors, à l'est, la compagnie de train convertit le courant avant de s'en servir.",.4),
("Ça marche. Mais tu as vu le débit : un verre. Aujourd'hui, deux. Bientôt trois. Enfin, bientôt… C'était prévu pour deux mille vingt-huit. Aux dernières nouvelles, ce sera novembre deux mille trente et un.",.5),
("Reste le troisième bouton. Tu te souviens de l'île du début ? C'est celui-là qu'elle a choisi.",.6),
# kyushu
("Kyushu, la grande île du sud. Elle aussi avait deux rythmes. En décembre mille neuf cent quarante-neuf, le gouvernement décide : tout à soixante.",.35),
("Il faut passer partout, changer des machines, en régler d'autres. La facture est partagée entre la compagnie d'électricité, les usines, les mines et l'État.",.35),
("Le chantier finit en juin mille neuf cent soixante. Plus de dix ans, pour une île. Mais son réseau n'a plus qu'un seul rythme.",.9),
# la reponse
("Alors, pourquoi pas le reste ? En fait… il y avait un plan.",.7),
("On revient presque quatre ans plus tôt : mars mille neuf cent quarante-six. Le Japon sort de la guerre, ses villes sont à reconstruire. Quitte à tout refaire, autant tout refaire au même rythme ! Une commission propose un seul rythme, pour le pays entier.",.4),
("Il n'a jamais été appliqué. Une recherche de l'université de Tokyo explique pourquoi. Le pays réclame du courant tout de suite. Et il manque trois choses : l'argent, le matériel et les bras. Pour une île, on y arrivera, en plus de dix ans. Pour tout le pays, ce plan restera le dernier.",.6),
("Après, le Japon devient riche. Il construit des usines, il s'équipe. Et tout ce qu'il branche, il faudrait le changer un jour.",.4),
("En deux mille douze, un an après les coupures, le ministère ressort la calculatrice. Combien pour mettre l'est à soixante ? À ton avis ?",1.6),
("Dix mille milliards de yens. Près de cinquante-huit milliards d'euros. Plus de quatre cent cinquante euros par habitant, bébés compris. Et ça, c'est seulement le matériel des compagnies d'électricité. Les usines et les maisons ne sont pas dans le prix.",.4),
("Pour les centrales seules, on parle de plus de quarante ans de travaux.",.8),
("Voilà, comme je le comprends, pourquoi le Japon a encore deux électricités. Le bon moment, c'était juste après la guerre, quand il y avait moins de choses à changer. Sauf que le pays n'avait pas les moyens. Et quand il les a eus, il avait déjà tout branché.",1.0),
# fin
("Reviens sur le pont. Quatre cents mètres. De chaque côté, c'est la même mairie, et la même prise dans le mur. Ton téléphone ne verra rien. La vieille horloge, si.",.7),
("Et ton chargeur, il dit quoi ? Cinquante, soixante, ou les deux ? Écris-le en commentaire, avec ton pays.",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    n=sum(len(p) for p,_ in P);print(sum(len(p.split()) for p,_ in P),n,len(P),sum(q for _,q in P));c=0
    for i,(p,q) in enumerate(P):open('texte_relecture.md','a' if i else 'w').write(f'{i+1}. [{c/n*100:.0f} %] {p}  _(silence {q} s)_\n');c+=len(p)
