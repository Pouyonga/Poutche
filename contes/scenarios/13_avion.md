# Film 13 : Ma sœur a pris ma place dans l'avion

Sortie prévue : vendredi 29 janvier 2027. Conakry, Guinée. Fiction.

## 1. Titre et miniature

**Titre :** Ma sœur a pris ma place dans l'avion. Je n'ai jamais dit pourquoi

**Miniature :** une grande vitre d'aéroport ; d'un côté, une jeune fille en tenue de voyage, passeport à la main, se retourne ; de l'autre, la même jeune fille, même visage, en pagne, la main à plat sur la vitre. Texte : « MON NOM, SON AVION ».

## 2. Le secret

- Néné, fumeuse de poisson, ne pouvait payer l'école que d'une fille. Elle a gardé Fanta à l'école et retiré Bintou, l'aînée, en sixième. Or c'était Bintou la plus douée.
- Pendant des années, Bintou a fait les devoirs de Fanta, la nuit. Le matin du baccalauréat, Fanta était malade de peur : c'est Bintou qui est entrée dans la salle, avec la convocation de sa sœur. Même visage. Mention très bien, troisième du pays, bourse de médecine au Maroc.
- La place dans l'avion, c'est donc Bintou qui l'avait gagnée. Elle est partie à l'aube avec le passeport. Fanta n'a rien dit, et a laissé sa mère maudire « la voleuse » pendant quatorze ans.
- Bintou non plus n'a jamais rien dit : une fille qui a échoué, on la marie au premier venu ; une fille qu'on a volée, on la plaint et on la gâte. Et avouer, c'était apprendre à leur mère qu'elle avait sorti de l'école la mauvaise fille.
- Quatorze ans plus tard, la mère, presque aveugle, est opérée des yeux par une chirurgienne venue du Maroc : le docteur « Fanta Camara ».

## 3. Les personnages

- **Fanta**, 32 ans (18 dans les souvenirs), vendeuse de poisson fumé au marché. Douce, anxieuse, parle mal en public ; elle porte un mensonge qui l'a protégée. Visage ovale, yeux en amande, grain de beauté sous l'œil gauche (c'est le seul détail qui la distingue de sa sœur). Foulard vert noué en turban, robe en pagne jaune et vert, châle sur l'épaule. Voix : femme, douce, hésitante, qui s'affermit à la fin.
- **Bintou**, 33 ans (19 dans les souvenirs), chirurgienne des yeux, connue sous le nom de « docteur Fanta Camara ». Rapide, ironique, sûre de ses mains ; une dureté qui cache la peine. Même visage que sa sœur, sans le grain de beauté ; lunettes fines. Cheveux tirés en chignon serré. Blouse blanche, badge, pantalon gris, baskets ; jeune : un vieux tee-shirt gris, un pagne noué, de la cendre sur les avant-bras. Voix : femme, nette, un peu grave, rapide.
- **Néné**, 62 ans, leur mère, fumeuse de poisson. Forte tête, langue vive, fière ; elle a tout décidé seule et ne revient jamais sur une décision. Large, visage rond, yeux voilés, blanchâtres, plissés par quarante ans de fumée. Foulard bordeaux, grand boubou bleu délavé, éventail en paille. Voix : femme âgée, forte, râpeuse, drôle.
- **Monsieur Sylla**, 70 ans, ancien professeur de mathématiques des deux sœurs. Pince-sans-rire, mémoire d'éléphant. Sec, très droit, barbichette blanche, grosses lunettes. Costume gris démodé, cartable, canne blanche pliée (lui aussi vient pour ses yeux). Voix : vieil homme, précis, ironique.

## 4. Les lieux et les accessoires

Lieux :
1. Le hall de l'aéroport de Conakry, à l'aube : comptoir, vitre, haut-parleur, un avion derrière la baie.
2. La cour et le fumoir : claies de poisson, fumée, bassines, la chambre des deux sœurs avec un seul lit.
3. La salle de classe du lycée : tableau noir, bancs, Monsieur Sylla.
4. Le portail du centre d'examen : une file de candidats en uniforme.
5. L'hôpital : couloir bondé, liste des médecins affichée au mur, salle d'opération, salle de repos avec deux lits.

Accessoires : le passeport et le billet ; la convocation au baccalauréat avec sa photo ; les cahiers de Fanta, écrits de deux écritures ; le badge « Dr Fanta Camara » ; la liste affichée ; le pansement sur les yeux ; les enveloppes annuelles ; le poisson fumé (bonga) sur les claies ; un tabouret.

## 5. Le texte

```python
# « Ma sœur a pris ma place dans l'avion » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,F,B,NE,S='CONTEUR','FANTA','BINTOU','NENE','SYLLA'
TXT=[
('accroche',[(N,"[grave] Aéroport de Conakry, six heures du matin. Le haut-parleur appelle un nom : Fanta Camara, embarquement immédiat. Une jeune fille se lève. Elle tend le passeport. Elle passe.",.8),
 (N,"Ce n'est pas Fanta. Fanta dort encore, à douze kilomètres de là.",.7),
 (F,"[à voix basse] Ma sœur a pris mon nom, mon passeport et mon avion. Et pendant quatorze ans… j'ai laissé tout le monde la maudire.",2.8)]),
('fumoir',[(N,"[calme] Elles ont onze mois d'écart et le même visage. Dans le quartier, on les appelle les jumelles du fumoir. Leur mère, Néné, fume le poisson depuis quarante ans.",.7),
 (N,"Et Néné n'a de quoi payer l'école que pour une seule.",.5),
 (NE,"[forte] Une qui étudie, une qui m'aide. Fanta est la petite : elle étudie. Bintou a des bras : elle reste au fumoir.",.8),
 (B,"[jeune, bas] Néné… j'étais première de la classe.",.5),
 (NE,"[sans méchanceté] Le poisson ne regarde pas les bulletins.",2.0)]),
('cahiers',[(N,"La nuit, dans la chambre, Bintou sent la fumée. Et Fanta pleure sur ses exercices.",.6),
 (B,"[jeune, amusée] Donne. Ça me repose les bras.",.5),
 (N,"[amusé] Au lycée, le professeur de mathématiques, Monsieur Sylla, n'y comprend rien.",.5),
 (S,"[pince-sans-rire] Mademoiselle Camara. À l'écrit, vous êtes un génie. À l'oral… vous êtes en voyage.",1.0),
 (F,"[jeune, rougissante] C'est la timidité, monsieur.",.5),
 (S,"Une timidité qui connaît ses théorèmes le soir et les oublie le matin. Curieux.",.8),
 (N,"[à voix basse] Retenez bien cette phrase.",1.8)]),
('bac',[(N,"[calme] Arrive le baccalauréat. Le matin de l'épreuve, Fanta a si peur qu'elle vomit dans la cour. C'est Bintou qui l'accompagne jusqu'au portail du centre d'examen.",.8),
 (N,"Trois semaines plus tard, les résultats. Fanta Camara. Mention très bien. Troisième de tout le pays.",.7),
 (NE,"[criant de joie] Ma fille ! Médecin ! Au Maroc ! Avec une bourse !",.6),
 (N,"Tout le quartier danse. Au fond de la cour, Bintou applaudit. Avec des mains pleines de cendre.",2.2)]),
('veille',[(N,"Pour le passeport et la valise, Néné vend son or. La veille du départ, les deux sœurs ne dorment pas.",.6),
 (F,"[jeune, paniquée] Là-bas, ils vont me poser des questions. À l'oral. Devant tout le monde.",.6),
 (B,"[jeune] Tu répondras.",.4),
 (F,"[en larmes] Tu sais bien que non.",.8),
 (B,"[doucement, un temps] Dors, Fanta.",2.4)]),
('matin',[(N,"[grave] Fanta se réveille à neuf heures. Le lit d'à côté est vide. Le passeport a disparu. Le billet aussi. L'avion a décollé à six heures et demie.",.8),
 (NE,"[hurle] Voleuse ! Ma propre fille ! Elle a volé l'avion de sa sœur !",.8),
 (NE,"[froide, terrible] Que son nom ne soit plus jamais prononcé dans cette maison.",1.4),
 (N,"[à voix basse] Ce matin-là, Fanta aurait pu dire une phrase. Une seule. Elle ne l'a pas dite.",2.6)]),
('victime',[(N,"[calme] Quatorze ans passent. Et pour Fanta, la vie est douce. On plaint la fille qu'on a volée. On la console. On la gâte. Sa mère lui donne le fumoir, puis une place au grand marché. Un brave homme l'épouse.",.9),
 (N,"Bintou, elle, n'appelle jamais. Mais chaque année, avant la fête, une enveloppe arrive du Maroc. De l'argent. Pas un mot.",.7),
 (NE,"[sèche] Porte ça à la mosquée. Je ne mange pas l'argent d'une voleuse.",1.0),
 (N,"[à voix basse] Au dos de l'enveloppe, il y a le nom de l'expéditrice. Néné ne le lit jamais. Elle ne voit plus assez bien.",2.2)]),
('yeux',[(N,"Car quarante ans de fumée ont fini par lui prendre les yeux. La cataracte. Néné ne distingue plus que des ombres.",.6),
 (N,"Un jour, on annonce une caravane médicale : des chirurgiens venus du Maroc opèrent gratuitement, à l'hôpital. Fanta y conduit sa mère.",.6),
 (NE,"[fort, dans la file] Ce docteur, là, il m'a l'air bien jeune. Et pas poli. Il ne salue pas.",.5),
 (F,"[bas] Néné… c'est un porte-manteau.",.5),
 (NE,"[digne] Eh bien, il est mal élevé quand même.",1.8)]),
('liste',[(N,"[suspense] Au mur du couloir, la liste des médecins. Fanta la parcourt, pour passer le temps.",.6),
 (F,"[lit, la voix qui s'éteint] Chirurgie des yeux : docteur… Fanta Camara.",1.4),
 (N,"Fanta Camara n'a jamais opéré personne. Fanta Camara vend du poisson fumé. Elle lève la tête.",.7),
 (N,"[à voix basse] Au bout du couloir, une femme en blouse blanche la regarde. Son propre visage. Avec des lunettes.",2.6)]),
('couloir',[(B,"[calme] Bonjour, Fanta.",.7),
 (F,"[amère] Bonjour… Fanta.",.8),
 (B,"Ici, on dit « docteur ».",.6),
 (F,"[tremblante] Tu reviens avec mon nom sur ta poitrine.",.6),
 (B,"Je reviens pour ses yeux. Elle est sur ma liste, demain, huit heures. Elle ne me verra pas. Je ne parlerai pas. Elle ne saura rien.",1.0),
 (F,"Elle t'a maudite, Bintou.",.5),
 (B,"[sèche] On me l'a raconté. … Et toi ? Ce matin-là, tu n'as rien dit ?",1.2),
 (N,"Fanta baisse les yeux.",2.0)]),
('verite',[(N,"[grave] Voici la phrase que Fanta n'a jamais dite. Le matin du baccalauréat, celle qui vomissait dans la cour n'est jamais entrée dans la salle.",.8),
 (N,"C'est l'autre qui a pris la convocation. Le même visage. Le surveillant a regardé la photo, puis la fille. Il a bâillé.",1.0),
 (N,"[à voix basse] La mention très bien. La troisième place du pays. La bourse. Tout était à Bintou. Dans cet avion, elle n'a pas pris la place de sa sœur. Elle a pris la sienne.",2.8)]),
('pourquoi',[(F,"[brisée] Quatorze ans. Pourquoi tu n'as jamais écrit la vérité à Néné ?",.6),
 (B,"Et toi, pourquoi tu ne l'as jamais dite ?",.6),
 (F,"[bas] J'avais honte.",.6),
 (B,"[ironique] Et moi, j'avais un avion.",1.2),
 (B,"[plus douce] Réfléchis. Une fille qui échoue, on la marie au premier venu. Une fille qu'on a volée, on la plaint. On lui donne le fumoir. Je t'ai laissé la meilleure place, Fanta. Celle de la victime.",1.4),
 (F,"[un souffle] Et Néné ?",.5),
 (B,"Si elle apprend que le bac était à moi, elle apprend qu'elle a sorti de l'école la mauvaise fille. J'ai préféré qu'elle me déteste. Ça fait moins mal que de se détester soi-même.",2.6)]),
('operation',[(N,"Le lendemain, huit heures. Néné est allongée, un drap sur le visage. Elle parle. Elle parle toujours quand elle a peur.",.6),
 (NE,"[nerveuse] Docteur, vous ne dites rien ? Même mon poisson est plus bavard. Vous êtes marocaine ? Vous avez des enfants ? Vous savez ce que vous faites, au moins ?",1.0),
 (N,"Le docteur ne répond pas. Deux mains se posent sur les joues de Néné, pour caler sa tête.",.8),
 (N,"[à voix basse] Et Néné se tait. D'un seul coup. Une mère peut perdre la vue. Ses joues, elles, ont de la mémoire.",2.8)]),
('pansement',[(N,"[grave] Le jour suivant, on doit retirer le pansement. Fanta demande cinq minutes, seule avec sa mère.",.6),
 (F,"[d'un trait] Néné. Le bac, ce n'était pas moi. C'est Bintou qui a écrit. Moi, j'ai seulement prêté mon nom. Elle n'a pas volé l'avion. C'est moi qui lui ai volé quatorze ans.",1.6),
 (NE,"[très bas] Alors… j'ai sorti de l'école…",1.4),
 (NE,"[dure] Enlevez-moi ça. Tout de suite.",1.0),
 (N,"Le pansement tombe. D'abord, du blanc. Puis deux taches. Puis deux visages. Le même. Deux fois.",1.6),
 (NE,"[lente] Laquelle de vous deux est Fanta ?",1.0),
 (B,"[désigne sa sœur] C'est elle.",.5),
 (F,"[désigne le badge] C'est elle.",2.6)]),
('maudite',[(NE,"[un temps, puis] Quatorze ans que je maudis Bintou. Et le docteur Fanta, c'est Bintou. Et Fanta, c'est… [soupir] Même Dieu n'a pas dû s'y retrouver. Tant mieux. La malédiction s'est perdue en route.",1.2),
 (NE,"[à Bintou, émue] Approche. … Tes mains sentent le savon. Avant, elles sentaient la fumée. J'aimais mieux la fumée. Elle était à moi.",1.4),
 (NE,"[à Fanta, froide] Et toi. Quatorze ans, tu m'as laissée haïr ma fille.",.6),
 (F,"Oui, Néné.",.8),
 (NE,"Sors, Fanta. … Non, pas toi, docteur. L'autre.",2.6)]),
('sylla',[(N,"[amusé] Dans le couloir, un vieux monsieur attend son tour, une canne blanche sur les genoux. Il entend deux voix. Il se redresse.",.6),
 (S,"[ravi] Mademoiselle Camara ! Les deux ! Je le savais ! J'avais un seul nom sur ma liste, et deux élèves dans mes copies.",1.0),
 (S,"[à Fanta, plus doux] Vous, mademoiselle… quatorze ans de silence à l'oral. Et ce matin, d'après ce que j'entends à travers les portes, vous venez enfin de le passer.",2.2)]),
('soir',[(N,"[calme] Le soir, la fumée monte de nouveau dans la cour. Une femme en blouse blanche retourne les poissons sur la claie. Ses mains n'ont rien oublié.",.9),
 (N,"Néné regarde ses deux filles, à travers la fumée, avec des yeux neufs. Fanta reste debout, près du portail.",1.0),
 (N,"[ému] Alors, sans un mot, du bout du pied… Néné pousse un tabouret vers elle.",3.4)]),
('fin',[(N,"[chaleureux] L'une a pris l'avion. L'autre a pris le rôle de la victime. Qui a volé qui ? Et vous… à laquelle des deux auriez-vous pardonné ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : le hall presque vide, lumière bleue de l'aube. Une jeune fille de dos, petite valise, passeport tendu ; le tampon tombe. Elle se retourne une seconde vers la vitre, puis disparaît dans le couloir. Coupe : un lit, une dormeuse au même visage, un grain de beauté sous l'œil.
2. **fumoir** : la cour enfumée ; deux fillettes identiques, l'une en uniforme avec un cartable, l'autre portant une bassine de poisson. La mère partage l'air en deux d'un geste de la main.
3. **cahiers** : la nuit, une lampe ; les avant-bras de Bintou, gris de cendre, courent sur le cahier ; deux écritures sur la même page. En classe : Fanta debout au tableau, la craie immobile ; Monsieur Sylla compare une copie parfaite et la jeune fille muette.
4. **bac** : le portail du centre d'examen, la file des candidats ; deux sœurs de dos, l'une soutient l'autre ; on coupe avant de voir laquelle entre. Puis la fête : tam-tams, Néné qui danse, et au fond, des mains grises qui applaudissent en laissant une poussière dans l'air.
5. **veille** : un seul lit, deux têtes sur le même oreiller, la valise neuve ouverte par terre, le passeport posé dessus. Les yeux de Bintou restent ouverts dans le noir, fixés sur le passeport.
6. **matin** : le soleil déjà haut sur le lit ; la place vide, la valise vide. Néné, au milieu de la cour, jette une bassine contre le mur. Fanta, dans l'encadrement de la porte, ouvre la bouche, la referme.
7. **victime** : défilé de mains qui consolent Fanta : des voisines, une tante, un fiancé timide avec un bouquet. Son étal au marché, prospère. Puis une enveloppe bleue, chaque année un peu plus épaisse ; gros plan furtif sur le dos : « Dr F. Camara » ; Néné la repousse sans regarder.
8. **yeux** : ce que voit Néné : un monde flou, laiteux, des ombres. Le couloir de l'hôpital, bondé. Elle fait la leçon à une blouse accrochée à un porte-manteau ; Fanta cache son rire dans son châle.
9. **liste** : une feuille punaisée ; le doigt de Fanta descend les noms, s'arrête. Mise au point sur le fond du couloir : une silhouette en blouse blanche, immobile au milieu de la foule qui bouge.
10. **couloir** : deux profils identiques face à face, une blouse blanche, un pagne jaune. Gros plan sur le badge. Le grain de beauté d'un côté, les lunettes de l'autre.
11. **verite** : retour à la scène 4, cette fois de face : celle qui reste pliée en deux contre le mur a le grain de beauté ; celle qui entre, convocation à la main, a de la cendre sur les avant-bras. Le surveillant bâille. Une copie qui se remplit à toute vitesse.
12. **pourquoi** : une salle de repos vide, deux lits. Bintou ôte ses lunettes, se frotte les yeux. Fanta s'assoit lentement. Entre elles, par terre, l'ombre d'une croisée de fenêtre.
13. **operation** : vue d'en haut : la table, le champ vert, la lampe. La bouche de Néné qui n'arrête pas. Deux mains gantées sur ses joues ; la bouche se fige ; une larme sort de sous le drap.
14. **pansement** : Fanta à genoux près du lit. Les doigts de Néné arrachent presque la bande. Sa vision : blanc, deux taches, puis deux visages nets, côte à côte. Deux index qui se désignent l'un l'autre.
15. **maudite** : Néné prend les mains de Bintou, les porte à son nez. Puis son regard neuf, très dur, sur Fanta. Son doigt montre la porte. Fanta sort à reculons.
16. **sylla** : le banc du couloir ; le vieux professeur, canne blanche, tourne l'oreille vers la porte, sourit, lève un doigt de maître d'école. Fanta, adossée au mur, glisse jusqu'au sol et rit en pleurant.
17. **soir** : la cour au couchant, la fumée dorée. La blouse blanche devant les claies, manches retroussées. Néné sur son siège, les yeux grands ouverts. Fanta au portail. Un pied nu pousse un tabouret dans la poussière ; il s'arrête à mi-chemin.
18. **fin** : le tabouret vide, au centre de l'image, entre les trois femmes. La fumée passe. Noir avant qu'on sache si elle s'assoit.

## 7. Description YouTube et commentaire épinglé

**Description :**
À Conakry, Fanta a gagné une bourse pour étudier la médecine au Maroc. Le matin du départ, le lit d'à côté est vide, son passeport a disparu : sa sœur a pris l'avion à sa place, sous son nom. Quatorze ans plus tard, leur mère, presque aveugle, doit se faire opérer des yeux. Sur la liste des chirurgiens, un nom : docteur Fanta Camara.

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Qui a volé qui ? Bintou, qui a pris l'avion, ou Fanta, qui s'est tue quatorze ans ? Et Néné : a-t-elle raison de pardonner à l'une avant l'autre ?
