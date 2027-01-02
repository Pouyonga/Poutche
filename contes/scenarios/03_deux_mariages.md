# Film 3 : Deux mariages, le même samedi

Sortie prévue : samedi 9 janvier 2027. Yaoundé et un village près d'Obala, Cameroun. Fiction.

## 1. Titre et miniature

**Titre :** Je me suis mariée le matin. L'après-midi, ma famille me donnait à un autre

**Miniature :** une mariée en robe blanche froissée, debout sur une cantine en fer bleue cadenassée, au milieu d'une cour de village ; derrière elle, un monsieur en costume trop grand tient une chèvre en laisse. Texte : « DÉJÀ DOTÉE ».

## 2. Le secret

- Il y a neuf ans, Blaise, quincaillier veuf, est venu « demander une femme de cette maison ». Il parlait d'Odile, la mère, veuve elle aussi.
- L'oncle Gaston, chef de famille, a répondu avant la fin de la phrase : il n'y avait qu'une fille à marier, Sandrine, 18 ans. Blaise, trop timide, n'a jamais osé corriger.
- Odile a accepté la dot pour une seule raison : une fille déjà dotée, plus personne ne la demande. Elle a tout enfermé dans une cantine, sans rien toucher, et payé l'école en vendant du bâton de manioc.
- Sandrine a cru pendant neuf ans que sa mère l'avait vendue. Elle a économisé pour tout rembourser, et s'est mariée à la mairie le matin même de la dot.
- Le jour venu, trois vérités sortent l'une après l'autre : la fille est déjà mariée, la dot est intacte, et le prétendant ne venait pas pour elle.

## 3. Les personnages

- **Sandrine**, 27 ans, infirmière à Yaoundé. Droite, têtue, compte tout. Visage rond, pommettes hautes, regard direct. Tresses fines relevées en chignon haut. Le matin : robe blanche simple aux genoux, baskets blanches ; l'après-midi : la même robe, froissée, avec un pagne vert noué par-dessus. Voix : jeune femme, claire, ferme.
- **Odile**, 48 ans, sa mère, veuve, vendeuse de bâtons de manioc. Peu de mots, des yeux qui disent tout. Visage long, fossette d'un seul côté. Foulard orange noué haut, kaba (grande robe) violet à fleurs jaunes, un trousseau de clés à la ceinture. Voix : femme mûre, grave, sèche puis chaude.
- **Blaise**, 53 ans, quincaillier à Obala, veuf. Timide à en être comique, généreux, lent à parler. Grand, maigre, moustache grise, lunettes rondes qui glissent. Costume marron trop grand, cravate jaune, chapeau de feutre qu'il tord dans ses mains. Voix : homme doux, hésitant, un peu voilé.
- **Tonton Gaston**, 60 ans, chef de famille. Bavard, sûr de lui, coupe la parole à tout le monde ; il veut « bien marier » sa nièce et il rêve d'une moto. Petit, ventre rond, crâne rasé, barbiche blanche. Chemise en pagne rouge et noir, un cahier d'écolier sous le bras, un stylo derrière l'oreille. Voix : homme fort, théâtral, rapide.
- **Thierry**, 30 ans, mécanicien, mari de Sandrine (muet : aucune réplique). Calme, large d'épaules, mains tachées d'huile même en costume gris. Il répare tout ce qu'il voit.

## 4. Les lieux et les accessoires

Lieux :
1. La cour de la famille au village : maison en briques de terre, véranda, un safoutier, une moto sous une bâche.
2. La chambre d'Odile : lit, lampe, la cantine bleue au pied du lit.
3. Le garage de Thierry à Yaoundé : carcasses de taxis jaunes, pneus empilés.
4. La salle des mariages de la mairie : bancs en bois, ventilateur, drapeau.
5. Le car de brousse sur la route d'Obala : collines vertes, terre rouge.
6. La cour le jour de la dot : bâches, chaises en plastique, deux familles face à face.

Accessoires : la cantine en fer bleue et son cadenas ; le cahier de Tonton Gaston ; la calebasse et le verre de vin de palme ; l'enveloppe kraft épaisse ; les pagnes pliés, les machettes dans leur papier, les liasses ; la moto sous sa bâche ; deux chèvres et leurs petits ; le chapeau de Blaise.

## 5. Le texte

```python
# « Deux mariages, le même samedi » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,S,O,B,G='CONTEUR','SANDRINE','ODILE','BLAISE','GASTON'
TXT=[
('accroche',[(N,"[grave] Samedi, neuf heures. À la mairie de Yaoundé, Sandrine dit oui à un homme.",.5),
 (N,"Samedi, seize heures. Au village, sa famille la donne à un autre.",.6),
 (S,"[à voix basse] J'ai sept heures pour rembourser un mari.",2.6)]),
('demande',[(N,"[calme] Tout commence neuf ans plus tôt, près d'Obala, au Cameroun. Sandrine a dix-huit ans. Un samedi, un monsieur entre dans la cour, avec du vin de palme et des noix de kola.",.7),
 (N,"Il s'appelle Blaise. Il est quincaillier, veuf, et si timide qu'il salue même les chèvres.",.8),
 (B,"[hésitant] Je viens… je viens demander une femme de cette maison.",.6),
 (G,"[fort, ravi] Une femme ? Il n'y en a qu'une à marier ici. Sandrine !",.7),
 (N,"Blaise ouvre la bouche. Tonton Gaston a déjà sorti son cahier.",1.5)]),
('liste',[(G,"[théâtral] Écris. Deux chèvres. Dix pagnes. Quatre machettes. Un casier de vin rouge. Un porc. Et une moto.",.6),
 (B,"[timide] Une moto… c'est dans la coutume ?",.5),
 (G,"C'est dans MA coutume. Je fais douze kilomètres à pied jusqu'au cacao.",.6),
 (B,"[timide] Gaston… je crois qu'il y a un petit malentendu…",.4),
 (G,"Aucun malentendu ! Une dot, ça se discute. Mais pas aujourd'hui.",1.2),
 (N,"[amusé] Ce jour-là, personne ne demande l'avis de Sandrine. Ni celui de Blaise, d'ailleurs.",1.5)]),
('cantine',[(N,"Chaque année, Blaise apporte un morceau de la dot. Et chaque année, Odile, la mère, range tout dans une cantine en fer. Elle ferme le cadenas. La clé ne quitte jamais sa ceinture.",.8),
 (S,"[blessée] Maman… tu m'as vendue.",.7),
 (O,"[sèche] Je t'ai gardée.",.6),
 (S,"[en colère] Dans une cantine ?",.5),
 (O,"[calme] Va à ton école. Le reste, c'est mon affaire.",.7),
 (S,"[inquiète] Et s'il vient me chercher ?",.5),
 (O,"Lui ? Il ne sait même pas frapper fort à un portail.",1.8)]),
('visites',[(N,"[à voix basse] Sandrine part étudier à Yaoundé. Et au village, il se passe des choses étranges.",.6),
 (N,"Blaise vient souvent. Il ne demande jamais de nouvelles de sa fiancée. Il répare le toit. Il apporte du poisson fumé, un pagne bien trop sombre pour une jeune fille. Et il reste des heures sous le safoutier, à écouter Odile éplucher le manioc.",.9),
 (B,"[timide] J'ai apporté un pagne. Bleu nuit.",.4),
 (O,"[sèche] Trop sombre pour une fille de vingt ans.",.4),
 (B,"[très bas] Oui… je sais.",.8),
 (O,"[sèche] Ma fille est à l'école. Il faut attendre.",.5),
 (B,"[doux] J'attends. Je ne suis pas pressé.",.7),
 (N,"Retenez bien cette phrase.",1.6)]),
('thierry',[(N,"[calme] Neuf ans passent. Sandrine est infirmière. Et elle aime Thierry, un mécanicien qui répare tout… sauf les silences. [amusé] Il parle si peu qu'elle a su qu'il l'aimait le jour où il a changé ses freins sans rien facturer.",.9),
 (N,"Chaque mois, elle met de l'argent de côté. Elle a tout noté : chaque pagne, chaque chèvre. Un million huit cent cinquante mille francs.",.6),
 (S,"[ferme] Samedi matin, je t'épouse. Samedi après-midi, je rachète ma liberté.",1.8)]),
('mairie',[(N,"Neuf heures. La salle des mariages. Deux témoins, un voile emprunté, un ventilateur qui grince.",.6),
 (N,"[amusé] Le maire trouve les mariés bien nerveux. Sandrine regarde l'horloge à chaque phrase.",.5),
 (S,"[vite] Oui. Oui, je le veux. On peut signer ? On a un autre mariage à seize heures.",2.0)]),
('route',[(N,"Midi. Le car de brousse. Sandrine serre une enveloppe sur ses genoux. À côté d'elle, Thierry, en costume, les ongles encore noirs.",.7),
 (S,"[à voix basse, inquiète] Il a payé neuf ans, Thierry. Neuf ans. Un homme comme ça ne reprend pas son argent. Il réclame sa femme.",.6),
 (S,"[plus bas] Et ma mère… elle ne me regardera plus jamais.",.6),
 (N,"Thierry ne répond pas. Il lui prend la main. C'est sa façon de faire des discours.",1.8)]),
('ceremonie',[(N,"[grave] Seize heures. Deux familles face à face, sous les bâches. Blaise transpire dans un costume trop grand. Et Tonton Gaston, lui, vit le plus beau jour de sa vie.",.7),
 (G,"[théâtral] Neuf ans que cet homme paie sans se plaindre ! Un gendre comme ça, on n'en fabrique plus !",.5),
 (B,"[gêné] Gaston… avant de commencer, je voudrais dire une chose…",.4),
 (G,"Tu la diras après ! D'abord le vin de palme !",.7),
 (N,"Dans cette famille, c'est la fille qui a le dernier mot. On lui tend un verre. Elle le porte à l'homme qu'elle accepte. S'il boit, c'est fait.",.7),
 (N,"[suspense] Sandrine prend le verre. Toute la cour se tait.",2.2)]),
('enveloppe',[(N,"Elle le pose par terre. Et elle sort l'enveloppe.",.6),
 (S,"[ferme, la voix qui tremble] Monsieur Blaise, voici vos neuf ans. Tout y est. Je me suis mariée ce matin.",1.2),
 (G,"[étranglé] Mariée ? Sans mon cahier ?",.8),
 (N,"[grave] Sandrine attend la colère de Blaise. Mais c'est sa mère qui se lève.",1.8)]),
('ouverture',[(N,"Odile traîne la cantine au milieu de la cour. Elle détache la clé de sa ceinture. Le cadenas tombe.",1.0),
 (N,"[à voix basse] Dedans, tout est là. Les dix pagnes, encore pliés. Les machettes, dans leur papier. L'argent, en liasses. Neuf ans de dot. Intacts.",1.2),
 (G,"[scandalisé] Neuf ans de dot sous ton lit ? Et moi qui empruntais pour le sel !",.7),
 (S,"[perdue] Mais… mon école ?",.6),
 (O,"[fière] Le bâton de manioc. Vingt ans que je me lève à quatre heures.",.8),
 (S,"Alors pourquoi avoir pris sa dot ?",.6),
 (O,"[grave] Ton oncle t'aurait donnée au premier qui arrivait avec une moto. Une fille déjà dotée, plus personne ne la demande. Cette cantine, ma fille… c'était ta porte fermée à clé.",1.6),
 (S,"[en larmes] Neuf ans que je te déteste, maman.",.8),
 (O,"[douce] Je sais. Je dormais à côté de cette cantine. Elle prenait moins de place que ta colère.",2.4)]),
('chevres',[(G,"[vexé] Et mes chèvres ? On les a mangées, peut-être ?",.5),
 (O,"[sèche] Elles ont fait des petits. Tu en dois six à monsieur Blaise.",1.0),
 (N,"[amusé] Quant à la moto, elle dort sous une bâche depuis cinq ans. Tonton Gaston la regarde chaque matin, comme on regarde un gâteau derrière une vitre.",1.8)]),
('blaise',[(N,"[grave] Alors tous les regards se tournent vers Blaise. L'homme qu'on a fait attendre neuf ans. L'homme qu'on a trompé.",.8),
 (N,"Il ne prend pas l'enveloppe. Il tord son chapeau.",.7),
 (B,"[très bas] Je ne suis pas venu pour Sandrine.",1.6),
 (B,"[hésitant] Il y a neuf ans, j'ai demandé une femme de cette maison. Gaston a répondu avant la fin de ma phrase.",.8),
 (G,"[indigné] Tu ne pouvais pas parler ?",.4),
 (B,"Avec toi ? Il faut prendre un ticket.",1.0),
 (B,"[ému] Chaque année, je me disais : cette fois, je corrige. Et chaque année, Odile me servait à manger… et je n'osais plus.",2.4)]),
('colere',[(N,"Odile ne rougit pas. Odile explose.",.5),
 (O,"[en colère] Neuf ans ! Neuf ans que je te déteste, Blaise ! Neuf ans que je cache ma fille… à un homme qui venait pour mon poisson fumé ?",.7),
 (O,"[la voix qui casse] Et moi qui m'en voulais… de te trouver gentil.",1.4),
 (S,"[blessée] Et toi, maman… neuf ans, tu m'as laissée croire que tu m'avais vendue.",.6),
 (O,"[bas] Si tu avais su, tu serais restée ici pour me défendre. Je te voulais à l'école. En colère… mais à l'école.",1.4),
 (S,"[froide] Vous m'avez volé neuf ans de sommeil, monsieur Blaise.",.6),
 (B,"[honteux] Je sais. Je n'ai pas d'excuse. J'ai seulement… un grand retard.",2.2)]),
('verre',[(G,"[perdu] Bon. Mais alors… le vin, il est pour qui ?",.8),
 (N,"Sandrine ramasse le verre. Elle traverse la cour. Et elle le met dans les mains de sa mère.",.7),
 (S,"[douce] Chez nous, c'est la femme qui a le dernier mot.",1.4),
 (N,"[suspense] Odile regarde le verre. Elle regarde Blaise. Cent personnes retiennent leur souffle.",1.2),
 (N,"Et elle boit. Toute seule. Jusqu'à la dernière goutte.",1.0),
 (O,"[calme, fière] Reprends ta cantine, Blaise. Si tu veux une femme de cette maison, reviens. Seul. Et demande-la avec ta bouche.",.8),
 (O,"Cette fois… c'est moi qui ferai la liste.",2.6)]),
('soir',[(N,"[amusé] Ce soir-là, Blaise est reparti avec une cantine, six chèvres et un chapeau tout tordu. Thierry, lui, n'avait pas dit un mot de la journée. Il a réparé la moto. Et Tonton Gaston a pleuré. On ne saura jamais pour quoi.",1.6),
 (N,"[ému] Le dimanche, à l'aube, quelqu'un a frappé au portail. Un homme seul. Sans cahier. Avec une seule bouteille de vin de palme.",1.2),
 (N,"Sous la véranda, Odile avait déjà sorti une feuille… et un stylo.",3.2)]),
('fin',[(N,"[chaleureux] Neuf ans sans oser finir une phrase. Un grand timide… ou un menteur ? Et vous, à la place d'Odile… est-ce que vous lui auriez ouvert ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : écran coupé en deux. À gauche, une main signe un registre de mairie ; à droite, une calebasse de vin de palme posée devant une cour pleine. Puis Sandrine en robe blanche court dans un couloir, une enveloppe à la main.
2. **demande** : Blaise entre à reculons dans la cour, salue une chèvre en ôtant son chapeau. Odile, au fond, épluche du manioc ; il la regarde, elle ne le voit pas. Gaston surgit entre eux deux, cahier ouvert.
3. **liste** : la liste s'allonge dans le cahier, ligne après ligne ; à chaque objet, le chapeau de Blaise se tord un peu plus. Gaston dessine une moto dans la marge.
4. **cantine** : des mains plient des pagnes dans la cantine ; le cadenas claque ; la clé retourne à la ceinture. Sandrine, 18 ans, sac au dos, regarde la cantine comme une cage.
5. **visites** : les saisons passent sur la même cour : Blaise sur le toit, Blaise portant un poisson, Blaise assis sous le safoutier. Odile ne lève jamais les yeux ; lui, ne regarde qu'elle. La chaise de Sandrine reste vide.
6. **thierry** : le garage ; sous un taxi jaune, deux jambes ; Sandrine en blouse lui tend une clé. Gros plan : un carnet où elle additionne, une boîte à biscuits pleine de billets.
7. **mairie** : le ventilateur, l'horloge (9 h 12), le stylo qui signe trop vite. Le maire, la bouche ouverte. Les mariés sortent en courant, le voile s'envole.
8. **route** : le car sur la terre rouge ; l'enveloppe serrée sur les genoux ; la grosse main tachée de Thierry qui couvre la sienne.
9. **ceremonie** : vue d'en haut : deux rangées de chaises, la calebasse au centre. Gros plan sur le verre qui se remplit, puis sur les mains de Sandrine.
10. **enveloppe** : le verre posé dans la poussière ; l'enveloppe tendue à bout de bras. Le stylo de Gaston tombe de son oreille. Odile se lève lentement.
11. **ouverture** : la cantine traînée laisse deux sillons ; le cadenas tombe ; le couvercle s'ouvre sur des pagnes aux couleurs vives, des liasses, des machettes emballées. Sandrine s'agenouille et touche les pagnes.
12. **chevres** : derrière la maison, un troupeau de chevreaux regarde la caméra. Gaston soulève un coin de bâche : une moto neuve, couverte de poussière ; il la caresse.
13. **blaise** : plan serré sur le chapeau qui se tord. Retour très court à la scène 2 : cette fois, on voit son regard passer par-dessus l'épaule de Sandrine, vers Odile.
14. **colere** : Odile jette son torchon par terre, marche sur Blaise, doigt levé ; il recule jusqu'à la chèvre. Puis sa main retombe. Sandrine, bras croisés.
15. **verre** : Sandrine traverse la cour, le verre à deux mains. Odile le tient, immobile ; les visages se penchent. Elle boit d'un trait, retourne le verre : plus une goutte.
16. **soir** : au couchant, Blaise s'éloigne en tirant une charrette : la cantine, six chèvres. Thierry, à genoux près de la moto ; le phare s'allume ; Gaston s'essuie les yeux. À l'aube : une silhouette au portail, une bouteille ; sous la véranda, une feuille blanche et un stylo.
17. **fin** : la feuille, toujours blanche. La main d'Odile écrit un seul mot, qu'on ne lit pas. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
Samedi, 9 heures : Sandrine se marie à la mairie de Yaoundé. Samedi, 16 heures : au village, sa famille termine sa dot avec un autre homme, qui paie depuis neuf ans. Dans la chambre de sa mère, une cantine en fer fermée à clé. Ce qu'elle contient va tout changer, trois fois.

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Neuf ans sans oser corriger une phrase : Blaise, grand timide ou menteur ? Et à la place d'Odile, vous lui ouvrez le portail, oui ou non ?
