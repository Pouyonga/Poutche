import json
P=[
# ouverture
("Cette liste, c'est YouTube qui la publie. Le Groenland ? Il est dedans. Et Monaco ? Regarde : Moldavie, Monténégro. Entre les deux, rien.",.35),
("Alors, où peut-on monétiser sa chaîne YouTube ?",.5),
("Dans les pays riches, tu vas me dire. Sauf que Monaco, en richesse par habitant, est tout en haut du classement mondial. Et le Zimbabwe, lui, est dans la liste.",.4),
("Je préfère te prévenir : YouTube n'explique pas ses choix. Un média belge lui a posé la question. Réponse : pas de commentaire.",.45),
("Pourtant, sur une carte, les oui ne tombent pas au hasard. Je vais te montrer le motif. Et le Groenland, qui ne le respecte pas.",.7),
# jeu
("D'abord, un jeu. Deux noms, un seul est dans la liste. Pointe-le du doigt avant la réponse. Ghana, ou Côte d'Ivoire ?",2.2),
("Le Ghana. À Accra, tu peux t'inscrire. À Abidjan, dans le pays d'à côté, non.",.5),
("Deux îles, maintenant. La Réunion, ou Maurice ?",2.2),
("La Réunion.",.6),
("Deux tout petits pays d'Europe. Liechtenstein, ou Saint-Marin ?",2.2),
("Le Liechtenstein. Si tu l'as trouvé autrement qu'au hasard, explique-moi.",.5),
("Dernière manche. Cette île, c'est Diego Garcia, au milieu de l'océan Indien. Une base militaire. Environ deux mille personnes, surtout des soldats et ceux qui font tourner la base. Oui, ou non ?",2.4),
("Oui ! C'est écrit en toutes lettres : Territoire britannique de l'océan Indien. En théorie, un soldat qui lance là-bas sa chaîne de cuisine peut déposer un dossier. À Monaco, non.",.7),
# de quoi on parle
("Ce qui se joue là, c'est l'entrée au Programme Partenaire : YouTube te reverse une partie de l'argent des pubs. Il faut des abonnés et du temps de visionnage. Pour les nouveaux, la barre a même doublé : huit mille heures, depuis le premier février.",.4),
("Ça, à force de travail, tu peux y arriver. Mais tu dois aussi habiter dans un pays de la liste. Et là, tu peux filmer jour et nuit, ça n'y change rien.",.7),
# extinction
("On va la voir en grand. Cent quatre-vingt-treize pays sont membres de l'ONU. J'allume tout. Et j'éteins ceux que YouTube n'a pas mis dans sa liste.",.9),
("Des îles du Pacifique. Des îles des Caraïbes, et Haïti.",1.2),
("L'Asie centrale : quatre pays sur cinq.",1.0),
("L'Afrique. Le Togo. Le Bénin. Le Cameroun. Le Gabon. Les deux Congo. Madagascar. Quarante et un pays sur cinquante-quatre.",1.0),
("Et l'Europe. L'Albanie, Andorre, Saint-Marin… et Monaco.",1.4),
("Quatre-vingt-sept pays éteints. Presque la moitié. Et tout en haut, le Groenland, toujours allumé.",.8),
("Certains ont une autre histoire. En Russie, les nouvelles inscriptions sont suspendues depuis mars deux mille vingt-deux. C'est écrit en haut de la page. En Chine et en Iran, YouTube est bloqué. On les met de côté.",.7),
# fausses pistes
("Pour les autres, qu'est-ce qui décide ? La richesse, on l'a vue tomber tout de suite. La taille, alors ? L'île Norfolk, entre l'Australie et la Nouvelle-Zélande : un peu plus de deux mille habitants. Allumée. L'Éthiopie : cent trente-cinq millions. Éteinte.",.6),
("Il reste la banque. Et si l'argent n'arrivait pas jusque-là ? Google publie un tableau des moyens de paiement, pays par pays. On descend. Monaco. Colonne YouTube : chèque, oui. Transfert électronique, oui.",.6),
("La Côte d'Ivoire, le Cameroun, le Togo et le Bénin ont leur ligne aussi. Attention, ça ne prouve pas que quelqu'un y est payé. Mais un chemin est prévu. Donc la banque, à elle seule, n'explique pas la liste.",.7),
# des gens
("À Abidjan, en attendant, on filme quand même. Le rappeur Himra a plus de deux millions d'abonnés. En septembre dernier, il l'a dit à sa façon : « Je suis numéro un sur YouTube, je veux mon djai. » Le djai, en nouchi, l'argot d'Abidjan, c'est l'argent.",.5),
("Au Rwanda, Solange Nishimwe fait des vidéos de voyage. Elle dit : « Ça fait si longtemps qu'on se demande pourquoi notre pays n'est pas éligible. »",.9),
("Être absent de la liste, ça ne veut pas dire zéro centime pour tout le monde. Des artistes passent par un label. Prends Coup du marteau, un tube ivoirien : cent soixante-dix-sept millions de vues. Plus de la moitié viennent d'Afrique. Et toutes ces vues africaines, dit le responsable d'un label, ont rapporté moins de mille euros.",.5),
("Ce n'est pas ce public qui vaut moins. C'est la pub qui ne paie pas pareil d'un pays à l'autre. Donc l'endroit où l'on te regarde compte aussi, pas seulement celui où tu filmes.",.8),
# ca peut s'allumer
("Un pays éteint, ça peut s'allumer ? Oui. En août deux mille treize, Google ouvre le programme au Ghana, au Nigeria, au Sénégal et à l'Ouganda. Relis le début du message : avant ça, YouTube avait lancé dans ces pays une version locale de son site.",.5),
("Deux ans plus tard, la Tanzanie et le Zimbabwe reçoivent les deux dans la même annonce : une adresse YouTube à eux, et la monétisation.",.5),
("Le prochain sera peut-être la Côte d'Ivoire. La ministre de la Culture promet d'aller chercher la monétisation sur YouTube. Le jour où j'ai compté, c'était encore éteint.",.6),
("Un site local et la monétisation, annoncés ensemble : ça m'a intrigué. Alors j'ai cherché qui d'autre, chez YouTube, travaille avec une liste de pays. Et j'en ai trouvé une deuxième.",.8),
# deuxième liste
("Celle-là ne s'adresse pas aux créateurs. Elle s'adresse à ceux qui achètent de la pub, et leur dit quels pays ils peuvent choisir.",.5),
("Cent neuf noms. Je les perce dans une deuxième carte, et je la pose sur la première.",3.0),
("Sur les cent quatre-vingt-treize pays de l'ONU, cent quatre-vingt-onze donnent la même réponse sur les deux cartes. Oui et oui. Ou non et non.",.6),
("Deux seulement ne collent pas : la Biélorussie et la Papouasie-Nouvelle-Guinée.",.7),
("Voilà le motif. La page des annonceurs parle « des pays où YouTube a lancé un site monétisé ». Un oui pour eux, c'est presque toujours un oui pour toi. Ça colle bien mieux que la richesse ou la taille.",.5),
("Je ne peux pas te prouver que l'un entraîne l'autre. Mais cent quatre-vingt-onze sur cent quatre-vingt-treize, ça me rend soupçonneux.",1.1),
# le groenland
("Et puis il y a le Groenland, qui vient tout gâcher. Cherche-le dans la liste des annonceurs. Allemagne, Ghana, Grèce, Guatemala… Il n'y est pas !",.7),
("Pas de ligne pour lui dans cette page. Et pourtant, allumé. L'île Norfolk, pareil. La Réunion, pareil. J'en compte vingt-huit comme ça. À ton avis, qu'est-ce qu'ils ont en commun ?",2.4),
("Aucun n'est un État indépendant. Le Groenland fait partie du royaume du Danemark. Norfolk dépend de l'Australie. La Réunion et Mayotte sont des départements français. Et le Danemark, l'Australie et la France sont dans les deux listes.",.5),
("On dirait qu'ils sont entrés avec quelqu'un, comme à une fête où tu ne connais que ton cousin. Monaco, lui, est un État à part entière. Pas de cousin. Il faudrait que son propre nom soit sur la liste.",.7),
("Ça, c'est ma lecture. Ce n'est pas une règle de YouTube, et elle a des trous. Le plus proche de nous, c'est Jersey. Une île anglophone, en face de la Normandie, qui dépend de la Couronne britannique. Le Royaume-Uni est dans la liste. Jersey, non.",.4),
("Un créateur de l'île raconte à un journal local que YouTube, sans qu'il sache pourquoi, ne veut pas payer les gens de Jersey. Les pubs, elles, passent quand même sur leurs vidéos.",.8),
# fin
("Alors, où peut-on monétiser sa chaîne ? Dans les pays que YouTube propose aussi aux annonceurs, à deux exceptions près. Et dans vingt-huit territoires liés à l'un d'eux. Pourquoi ceux-là ? YouTube n'a pas voulu le dire.",.7),
("Reviens à la première page. Moldavie, Monténégro. Monaco tiendrait sur une ligne.",.8),
("Et ton pays, allumé ou éteint ? Regarde aussi chez le voisin.",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    tot=sum(len(p) for p,_ in P);print(sum(len(p.split()) for p,_ in P),tot,len(P),sum(q for _,q in P));c=0
    with open('texte_relecture.md','w') as f:
        for i,(p,q) in enumerate(P):f.write(f'{i+1}. ({round(100*c/tot)} %) {p}  _(silence {q} s)_\n');c+=len(p)
