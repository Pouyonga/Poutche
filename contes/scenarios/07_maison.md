# Film 7 : L'argent que j'envoyais pour la maison

Sortie prévue : dimanche 17 janvier 2027. Dakar et sa banlieue, Sénégal. Fiction.

## 1. Titre et miniature

**Titre :** J'ai envoyé de l'argent 9 ans pour ma maison. Un inconnu m'a ouvert

**Miniature :** la nuit, un homme avec deux grosses valises, une clé à la main, devant une porte de maison ; dans l'encadrement éclairé, un monsieur en pyjama rayé, une cuillère à la main. Texte : « MA MAISON ? ».

## 2. Le secret

- La maison a bien été construite : Moustapha, le frère maçon, l'a montée brique par brique pendant sept ans avec l'argent d'Ibou.
- Il y a deux ans, Ibou a appelé en pleine nuit : il lui fallait six millions avant vendredi pour ses papiers en Italie. « Emprunte, je rembourserai. » Moustapha n'avait personne à qui emprunter. Il a vendu la maison en deux jours.
- Pour qu'Ibou garde quelque chose à montrer là-bas, le frère a continué à lui envoyer des vidéos, filmées en cachette chez les nouveaux propriétaires. La mère, relogée dans une chambre louée, jouait le jeu au téléphone.
- Ibou, lui aussi, a menti : il n'y a jamais eu de problème de papiers. Les six millions ont payé une épicerie en Italie, avec un associé. Il savait que pour une boutique, son frère aurait dit « attends ». La boutique marche : il rentrait, les valises pleines, meubler la maison qu'elle a coûté.
- Depuis deux ans, avec les cent mille francs mensuels, Moustapha a racheté un petit terrain et recommencé : quatre rangées de briques.

## 3. Les personnages

- **Ibou** (Ibrahima), 36 ans, émigré en Italie depuis neuf ans. Fier, bavard, généreux, incapable d'avouer un échec. Visage carré, barbe courte bien taillée, cernes. Crâne rasé, casquette blanche. Doudoune sans manches rouge sur un survêtement noir, grosses baskets blanches, deux valises grises entourées de film plastique. Voix : homme, forte, chaude, qui se fissure.
- **Moustapha** (Tapha), 32 ans, son petit frère, maçon. Taiseux, têtu, des mains énormes ; il porte la famille sans le dire. Mince, très grand, pommettes creuses, poussière de ciment dans les cheveux courts. Tee-shirt vert délavé, pantalon de travail taché, sandales en plastique, truelle à la ceinture. Voix : homme jeune, grave, lent, sec.
- **Yaye Fatou**, 64 ans, leur mère. Digne, rusée, ment très bien au téléphone. Ronde, visage lisse, yeux plissés de malice. Grand foulard bleu ciel, boubou blanc brodé, et une clé pendue à son cou par une ficelle. Voix : vieille femme, chantante, ferme.
- **Monsieur Cissé**, 45 ans, professeur de collège, propriétaire de la maison. Courtois jusqu'à l'absurde, hospitalier, un peu bavard. Petit, rond, moustache, lunettes sur le front. Pyjama rayé bleu et blanc, babouches, puis le dimanche un caftan beige. Voix : homme, posée, aimable, pédagogue.
- **Pa Demba**, le vieux gardien de la rue (muet) : bonnet de laine, théière, tabouret.

## 4. Les lieux et les accessoires

Lieux :
1. La rue et la façade de la maison, la nuit : deux étages, balcon, portail noir, lampadaire.
2. Le salon des Cissé : canapé orange, télévision, carrelage bleu vif à motifs.
3. La chambre louée de la mère : lit, malle, téléphone sur un napperon, cour commune.
4. L'agence de transfert d'argent (en souvenir, côté Italie et côté Sénégal) : guichet, file d'attente.
5. Le chantier où travaille Moustapha : échafaudage en bois, bétonnière.
6. Le petit terrain au bout d'une piste : sable, quatre rangées de briques, un tas de parpaings, un baobab au loin.

Accessoires : la clé d'Ibou et celle de la mère (la même) ; les deux valises ; le téléphone avec les vidéos du chantier ; l'acte de vente ; le grand plat de riz au poisson ; le carrelage bleu (et trois cartons restants) ; la truelle ; les sacs de ciment ; un clou planté dans un mur sans porte.

## 5. Le texte

```python
# « L'argent que j'envoyais pour la maison » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,I,T,Y,C='CONTEUR','IBOU','TAPHA','YAYE','CISSE'
TXT=[
('accroche',[(N,"[grave] Banlieue de Dakar, minuit. Un taxi dépose un homme devant la maison qu'il paie depuis neuf ans. Il sort sa clé. La clé ne tourne pas.",.7),
 (N,"La lumière s'allume. Un monsieur en pyjama ouvre la porte.",.5),
 (I,"[sûr de lui] Bonsoir. C'est ma maison.",.6),
 (C,"[très poli] Non, monsieur. C'est la mienne. Depuis deux ans.",2.8)]),
('neuf_ans',[(N,"[calme] Ibou est parti en Italie il y a neuf ans. L'été, il vend des sacs sur les plages. L'hiver, il décharge des camions. Et chaque mois, au guichet des transferts, il envoie cent mille francs à son petit frère, Moustapha, qui est maçon.",.8),
 (N,"En échange, il reçoit des vidéos. Les fondations. Les murs. La dalle. Et enfin le carrelage bleu, qu'il a choisi lui-même, sur son téléphone.",.7),
 (I,"[fier] Regardez, les gars. Ça, c'est chez moi.",.7),
 (N,"[à voix basse] Il y a deux ans, il y a bien eu une mauvaise passe. Une histoire de papiers. Moustapha a tout réglé, avec le prêt d'un ami. Depuis, Ibou ne parle plus de camions. Il dit seulement : « Ça va mieux. » Retenez-le.",2.0)]),
('appels',[(N,"[amusé] Et chaque dimanche, il appelle sa mère, qui habite la maison.",.5),
 (Y,"[chantante] Tout va bien, mon fils ! Je suis sur ta terrasse. Il y a un petit vent.",.5),
 (I,"Et la douche, maman ? Elle fuit toujours ?",.4),
 (Y,"[un temps] La douche… elle fait ce qu'elle veut. Comme toi.",.8),
 (N,"[à voix basse] Derrière elle, on entend des enfants, des bassines, beaucoup de voisins. Ibou se dit : ma mère reçoit du monde.",1.8)]),
('teranga',[(N,"[amusé] Revenons à minuit. Monsieur Cissé est professeur. Et chez lui, on ne laisse pas un homme sur le trottoir, même quand il réclame la maison.",.6),
 (C,"[aimable] Entrez, entrez. Vous avez voyagé. Il reste du riz au poisson.",.6),
 (N,"Et voilà Ibou assis dans son propre salon, sur le canapé d'un autre, une assiette sur les genoux.",.6),
 (C,"Vous prendrez bien un peu de piment ?",.4),
 (I,"[hagard] Je prendrai bien une explication.",.6),
 (I,"[perdu] Ce carrelage… c'est moi qui l'ai choisi.",.5),
 (C,"[poli] Ah. C'est donc vous. Ma femme le trouve… courageux.",1.8)]),
('acte',[(C,"[pédagogue] Voici l'acte de vente. Signé chez le notaire. Le vendeur : monsieur Moustapha. Un garçon très honnête. Il a baissé le prix parce que la douche fuyait.",.8),
 (I,"[étranglé] Mon frère.",.6),
 (C,"Vous avez l'air surpris.",.4),
 (I,"[la voix qui monte] Il m'a envoyé une vidéo le mois dernier ! Regardez ! Le salon ! La cuisine !",.6),
 (C,"[se penche] Tiens… C'est mon canapé.",1.2),
 (N,"[amusé] Le lendemain, le vieux gardien de la rue avouera tout. Quand les Cissé partaient travailler, un grand maigre lui donnait deux mille francs. Pour filmer. Dix minutes. Jamais plus.",2.2)]),
('frere',[(N,"[grave] À l'aube, Ibou cherche son frère. Il s'attend à trouver une moto neuve, une belle chambre, un voleur bien nourri.",.7),
 (N,"Il trouve un matelas par terre, deux tee-shirts sur un fil… et Moustapha, déjà sur un échafaudage, à monter le mur d'un autre.",.8),
 (I,"[en colère] Tu as vendu ma maison.",.6),
 (T,"[sans se retourner] Oui.",.8),
 (I,"[dur] Regarde-moi quand je te parle !",.4),
 (T,"Je monte un mur. Moi, les murs, je les finis.",.7),
 (I,"Où est l'argent ?",.5),
 (T,"[sec] Demande à maman.",2.2)]),
('mere',[(N,"Leur mère, Yaye Fatou, n'habite pas une maison à étage. Elle loue une chambre, dans une cour commune. Autour de son cou, au bout d'une ficelle… une clé.",.8),
 (Y,"[joyeuse] Ibou ! Mon fils ! Tu es passé à la maison ? Elle est belle, hein ? Le carrelage est bien frais sous les pieds !",.7),
 (I,"[bas] Maman. Arrête.",1.0),
 (Y,"[un temps, à Tapha] Tu avais juré de ne rien dire.",.5),
 (T,"Je n'ai rien dit. Il a sonné chez les gens.",1.2),
 (I,"[explose] Vous l'avez mangée à deux, ma maison ! Neuf ans que je porte des caisses !",.7),
 (Y,"[très calme] Assieds-toi. Et rappelle-toi un mercredi soir. Il y a deux ans.",2.6)]),
('mercredi',[(N,"[grave] Ce mercredi-là, le téléphone de Moustapha sonne à deux heures du matin.",.6),
 (I,"[paniqué, au téléphone] Tapha ! Il me faut six millions avant vendredi. C'est pour mes papiers. Sinon ils me renvoient. Emprunte à tes amis ! Je rembourserai tout !",1.0),
 (N,"Moustapha n'a pas d'amis à six millions. Il a des amis à deux mille francs. Mais il a une maison, finie depuis trois semaines.",1.0),
 (T,"[bas] Je l'ai vendue en deux jours. À moitié prix. Le vendredi, tu avais tes six millions.",1.4),
 (Y,"[doucement] Ta maison, mon fils… c'est toi qui l'as mangée. En une nuit. Par téléphone.",3.0)]),
('pourquoi',[(I,"[sonné] Pourquoi vous ne m'avez rien dit ?",.7),
 (T,"Tu aurais refusé l'argent. Et ils t'auraient mis dans l'avion.",.8),
 (Y,"Et moi, je voulais que tu gardes quelque chose à montrer, là-bas. Un homme qui n'a plus rien à montrer… il ne se lève plus le matin.",1.2),
 (N,"[amusé] Alors Moustapha a continué de filmer. Deux ans. Dans la maison des autres.",.6),
 (T,"[sérieux] Une fois, madame Cissé est rentrée plus tôt. J'ai dit que je venais pour le compteur d'eau. J'ai relevé le compteur pendant vingt minutes.",2.0)]),
('boutique',[(N,"[à voix basse] Ibou devrait dire merci. Il ne dit rien. Il regarde ses baskets blanches. Et sa mère, qui lit dans les pieds des gens, comprend qu'il reste une chose.",.9),
 (Y,"[lente] Ibou. Ces papiers à six millions. Ils sont beaux, au moins ?",1.4),
 (I,"[très bas] Il n'y a jamais eu de problème de papiers.",1.6),
 (I,"[d'un trait] Mes papiers, je les avais depuis un an. Les six millions, c'était pour une boutique. Une épicerie, là-bas, avec un associé. Il fallait payer avant vendredi, sinon un autre la prenait.",1.0),
 (T,"[blanc] Une boutique.",.8),
 (I,"Si j'avais dit « boutique », tu aurais dit : attends un an. Pour des papiers… personne ne dit non.",1.2),
 (I,"[plus bas] Et elle marche, Tapha. Elle marche bien. Dans ces deux valises, il y a de quoi meubler toute la maison. Et dans ma poche, de quoi rembourser ton ami. J'étais venu vous faire la surprise.",1.6),
 (N,"[grave] Dans la chambre, plus personne ne bouge. Puis Moustapha se lève. Et il sort.",2.6)]),
('colere',[(N,"Ibou le rattrape sur le chantier.",.5),
 (T,"[en colère, enfin] Sept ans ! Chaque brique, je la connaissais par son prénom ! Je l'ai vendue en deux jours, à moitié prix, parce que je croyais qu'on allait te jeter dans un avion ! Et c'était pour vendre des boîtes de tomate !",1.0),
 (I,"[crie] Et toi ! Tu m'as laissé payer cent mille par mois pour une maison vendue ! Vingt-quatre mois ! Il est où, cet argent-là ?",1.0),
 (T,"[un long temps, plus bas] Monte dans la charrette.",2.4)]),
('terrain',[(N,"[calme] Au bout d'une piste de sable, loin après les dernières maisons, il y a un terrain. Tout petit. Et au milieu, quatre rangées de briques.",1.0),
 (T,"[bourru] Vingt-quatre mois. Deux millions quatre. J'ai recommencé. Plus petit. Plus loin.",.9),
 (I,"[bas] Tu as recommencé… sans rien me dire.",.5),
 (T,"Tu aurais voulu choisir le carrelage.",1.4),
 (N,"[ému] Ibou touche le mur. Il lui arrive à la hanche. Pendant deux ans, il a cru payer une maison finie. Il payait, sans le savoir, la suivante.",2.4)]),
('cle',[(N,"Yaye Fatou les a suivis. Elle détache la ficelle de son cou.",.6),
 (Y,"[douce] Tiens. Elle n'ouvre plus rien. Mais c'est la seule chose de cette maison qu'on n'a pas vendue.",1.0),
 (I,"[bas] Maman… tous ces appels. « Le carrelage est frais. » Tu étais dans cette chambre ?",.7),
 (Y,"[malicieuse] J'avais les pieds dans une bassine d'eau. Ce n'était pas tout à fait un mensonge.",1.2),
 (Y,"[soupir] Deux fils, deux menteurs. Je me demande bien de qui vous tenez ça.",2.2)]),
('truelle',[(N,"[amusé] Ibou enlève sa doudoune. Il prend une truelle. Il pose une brique. Elle est de travers.",.7),
 (T,"Pas comme ça. En Italie, tu fais quoi, de tes mains ?",.5),
 (I,"[honteux] Je rends la monnaie.",.6),
 (T,"Alors porte les sacs. De ciment.",.8),
 (I,"[essoufflé] C'est lourd !",.3),(T,"C'est une maison.",1.2),
 (N,"Et pour la première fois depuis neuf ans, les deux frères ont ri en même temps, du même côté de la mer.",2.4)]),
('dimanche',[(N,"[chaleureux] Le dimanche, une voiture s'arrête au bout de la piste. Monsieur Cissé en descend, avec un grand plat de riz au poisson.",.7),
 (I,"[gêné] Monsieur Cissé… pour l'autre nuit, pardon.",.4),
 (C,"Pardon de quoi ? Vous avez fini mon riz. C'est le plus beau des compliments.",.8),
 (I,"Et si… je vous rachetais la maison ?",.5),
 (C,"[désolé] Ma femme déteste le carrelage. Mais elle adore les voisins. Je suis navré.",1.0),
 (C,"[aimable] En revanche, il restait trois cartons de votre carrelage bleu. Ma femme insiste pour vous les rendre. Elle insiste beaucoup.",1.6),
 (N,"[ému] Le soir, Ibou a planté un clou dans le mur. Un mur qui n'a pas encore de porte. Et il y a accroché la clé.",3.4)]),
('fin',[(N,"[chaleureux] Un frère qui vend la maison en silence. Un autre qui ment pour avoir l'argent. Lequel des deux a menti le plus ? Et vous… auquel auriez-vous pardonné en premier ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : phares de taxi ; deux valises sur le sable ; la main d'Ibou, la clé qui bute dans la serrure, deux fois. La fenêtre s'éclaire. La porte s'ouvre sur un pyjama rayé et une cuillère.
2. **neuf_ans** : une plage italienne, Ibou chargé de sacs à main ; un quai, des caisses ; le guichet, des billets qui glissent. Sur son téléphone, la maison pousse de vidéo en vidéo. Il montre l'écran à trois colocataires entassés dans une cuisine.
3. **appels** : l'appel du dimanche : écran coupé en deux, Ibou sur un banc sous la pluie, la mère en gros plan, très souriante ; le cadre est si serré qu'on ne voit rien autour d'elle, seulement la ficelle à son cou.
4. **teranga** : le salon ; Cissé apporte un plateau ; madame Cissé, en foulard de nuit, réchauffe le plat sans poser de question. Ibou assis tout au bord du canapé orange, ses baskets sur le carrelage bleu criard.
5. **acte** : l'acte de vente déplié sur la table basse, un doigt sur la signature. Deux têtes penchées sur le téléphone : dans la vidéo, le même canapé orange. Puis le vieux gardien, sur son tabouret, glisse deux billets dans son bonnet.
6. **frere** : une chambre nue : matelas, fil à linge. Puis le chantier dans la lumière rose ; Moustapha, tout en haut, pose une brique sans se retourner ; Ibou en bas, minuscule, en doudoune rouge.
7. **mere** : la cour commune, des bassines, des enfants. La clé qui se balance au cou de la mère quand elle ouvre les bras. Son sourire tombe d'un coup quand elle regarde Tapha.
8. **mercredi** : souvenir, bleu nuit : Moustapha réveillé sur son matelas, le téléphone contre l'oreille ; à l'autre bout, Ibou dans une cabine, la main sur le front. Puis Moustapha, seul devant la maison finie, pose sa paume à plat sur le mur. Un panneau « À VENDRE » écrit à la main.
9. **pourquoi** : Moustapha filme en marchant à reculons dans le salon des Cissé, sur la pointe des pieds ; la porte s'ouvre ; il se jette à genoux devant le compteur d'eau, un carnet à la main.
10. **boutique** : gros plan sur les baskets blanches, puis sur les yeux de la mère qui remontent lentement des pieds au visage. Ibou sort son téléphone : la photo d'une petite épicerie, des sacs de riz, lui derrière la caisse. Il ouvre une valise : des rideaux, des draps, une lampe, encore emballés. Moustapha se lève ; la porte reste ouverte sur la cour.
11. **colere** : le chantier ; Moustapha jette sa truelle dans le sable ; les ouvriers s'arrêtent. Les deux frères face à face, de profil. Puis une charrette tirée par un cheval, qui attend.
12. **terrain** : la charrette sur la piste ; le baobab ; le terrain borné par quatre piquets. Quatre rangées de briques, nettes, au cordeau. La main d'Ibou suit le haut du mur.
13. **cle** : la mère arrive à pied, son boubou blanc dans le vent. La clé passe d'un cou à une paume. Retour très court : la mère au téléphone, assise sur son lit, les pieds dans une bassine.
14. **truelle** : la doudoune rouge accrochée à un piquet. La brique de travers ; le doigt de Tapha la redresse. Ibou, un sac de ciment sur l'épaule, qui chancelle. Ils rient, pliés en deux.
15. **dimanche** : la petite voiture des Cissé sur la piste ; le plat posé sur un parpaing ; trois cartons de carrelage bleu déchargés avec soulagement par madame Cissé. Tout le monde mange, assis sur des briques. Puis, au couchant : un clou, un coup de marteau, la clé qui se balance contre le mur.
16. **fin** : plan large : le petit mur, la clé qui brille, le baobab, deux silhouettes qui continuent à monter des briques dans la nuit qui tombe. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
Pendant neuf ans, Ibou a envoyé de l'argent d'Italie pour faire construire sa maison près de Dakar. Chaque mois, son frère lui envoyait une vidéo du chantier. Un soir, il rentre sans prévenir, met sa clé dans la serrure… et un inconnu en pyjama lui ouvre. Qui a mangé la maison ? La réponse n'est pas celle qu'on croit.

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Lequel des deux frères a menti le plus ? Et Moustapha : aurait-il dû dire la vérité dès le premier jour ?
