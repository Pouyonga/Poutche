# Film 6 : Sept ans sans enfant

Sortie prévue : vendredi 15 janvier 2027. Libreville, Gabon. Fiction.

## 1. Titre et miniature

**Titre :** Ma belle-mère a amené une autre femme à mon mari. J'ai fait le lit

**Miniature :** au premier plan, un berceau en bois sculpté, vide ; derrière, une femme en blouse blanche tend des draps pliés à une jeune fille intimidée, sous l'œil d'une vieille dame bras croisés. Texte : « J'AI FAIT LE LIT ».

## 2. Le secret

- C'est Hervé qui ne peut pas avoir d'enfant. Il a fait une analyse en cachette il y a cinq ans, à l'hôpital où travaille sa femme, un jour où elle était de repos.
- Clarisse, technicienne de laboratoire, a vu passer le résultat le lendemain. Elle n'a rien dit, et pendant cinq ans elle a bu à sa place les tisanes de sa belle-mère.
- Quand la belle-mère exige une seconde femme, Clarisse accepte à une condition : la choisir. Elle prend Prudence, une étudiante déjà enceinte de six semaines, rencontrée en larmes au guichet du laboratoire.
- Hervé n'a jamais touché Prudence : il comprend donc aussitôt que l'enfant n'est pas de lui, et que sa femme sait tout.
- Maman Joséphine sait compter jusqu'à neuf. Mais elle se tait, parce qu'elle a fait la même chose il y a quarante ans : Hervé n'est pas le fils de l'homme qui a sculpté le berceau.

## 3. Les personnages

- **Clarisse**, 34 ans, technicienne de laboratoire à l'hôpital. Calme, précise, encaisse sans un mot, puis décide seule. Visage fin, grands yeux tranquilles, lèvres serrées quand elle réfléchit. Cheveux défrisés tirés en chignon bas, petites boucles d'oreilles en or. Blouse blanche sur une robe bordeaux ; à la maison, un boubou court vert d'eau. Voix : femme, douce et basse, jamais pressée.
- **Maman Joséphine**, 66 ans, sa belle-mère, veuve, ancienne vendeuse de poisson. Autoritaire, drôle sans le vouloir, terrifiée à l'idée que le nom s'arrête. Forte, visage carré, sourcils dessinés au crayon, un regard qui pèse. Grand foulard rouge noué en éventail, robe en pagne jaune et marron, canne à pommeau qu'elle n'utilise que pour montrer les gens. Voix : vieille femme, forte, rocailleuse.
- **Hervé**, 38 ans, comptable dans une société de bois. Gentil, fuyant, incapable de contredire sa mère. Grand, un peu voûté, lunettes rectangulaires, début de calvitie, barbe de trois jours. Chemise bleu ciel à manches courtes, pantalon gris, cartable en cuir usé. Voix : homme, douce, hésitante.
- **Prudence**, 20 ans, étudiante en première année. Timide mais droite ; elle dit peu, et juste. Petite, visage de poupée, grands cils, fossettes. Tresses collées en couronne. Robe ample à fleurs bleues, sac à dos d'étudiante, sandales plates. Voix : jeune fille, claire, un peu tremblante.
- **Papa Antoine**, le beau-père, menuisier, mort depuis longtemps (en photo et dans un souvenir, sans réplique) : casquette, tablier, crayon sur l'oreille.

## 4. Les lieux et les accessoires

Lieux :
1. Le salon de la maison : canapé en velours marron, télévision, photo de Papa Antoine au mur, le berceau dans un coin.
2. La chambre d'amis : lit, draps bleus, natte roulée contre le mur.
3. La cuisine : marmite de tisane, écorces dans un panier, bouteilles sans étiquette.
4. Le laboratoire de l'hôpital : paillasse, tubes, microscope, un tiroir fermé à clé, le guichet vitré.
5. La chambre de la maternité : lit blanc, fenêtre sur les manguiers, un petit lit transparent.
6. L'atelier de menuiserie, en souvenir : copeaux, établi, lumière du soir.

Accessoires : le berceau en okoumé, avec des lettres gravées dessous ; les draps bleus ; la lampe torche de Joséphine ; les bouteilles de tisane ; l'enveloppe jaunie dans le tiroir ; la canne ; un calendrier mural ; un canif.

## 5. Le texte

```python
# « Sept ans sans enfant » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,C,J,H,P='CONTEUR','CLARISSE','JOSEPHINE','HERVE','PRUDENCE'
TXT=[
('accroche',[(N,"[grave] Libreville. Un soir, une belle-mère amène une jeune fille à la maison. Pour son fils. Qui est déjà marié.",.6),
 (N,"Et c'est l'épouse qui prépare la chambre.",.6),
 (C,"[très calme] Les draps bleus, maman… ou les blancs ?",2.6)]),
('berceau',[(N,"[calme] Clarisse et Hervé sont mariés depuis sept ans. Sept ans sans enfant. Et dans le salon, il y a un berceau.",.6),
 (N,"Un berceau en okoumé, sculpté par le père d'Hervé, Papa Antoine, menuisier. De ses mains, pour son fils unique. Depuis sept ans, on y range le linge.",.8),
 (J,"[forte] Ce berceau a porté mon fils. Il portera mon petit-fils. Sinon, je le brûle. Et je me mets dedans.",.7),
 (H,"[gêné] Maman… on y range seulement les serviettes.",.4),
 (J,"[outrée] Des serviettes ! Dans l'œuvre de ton père !",1.8)]),
('remedes',[(N,"[amusé] Maman Joséphine a tout essayé. Les écorces. Les racines. Une tisane noire qui sent le pneu. Un pasteur qui a prié sur le ventre de Clarisse pendant une heure quarante.",.7),
 (J,"Bois. C'est amer, donc ça marche.",.5),
 (H,"[faible] Maman, elle en a déjà bu hier…",.4),
 (J,"Toi aussi, tu bois. C'est pour la force.",.4),
 (H,"J'ai une réunion à huit heures.",.4),
 (J,"Tu iras à ta réunion avec la force.",1.0),
 (N,"Clarisse boit tout. Sans une grimace. Sans jamais protester. Retenez bien ça.",1.8)]),
('labo',[(N,"[calme] Clarisse est technicienne de laboratoire, à l'hôpital. Toute la journée, elle lit des résultats. Dans un hôpital, la vérité arrive dans une enveloppe. Elle en ferme cent par jour.",.8),
 (N,"[à voix basse] Dans son tiroir, sous clé, il y en a une qu'elle n'a jamais jetée. Elle est là depuis cinq ans.",2.0)]),
('ultimatum',[(J,"[solennelle] Sept ans. J'ai assez attendu. Au village, il y a des filles sérieuses. Mon fils prendra une deuxième femme, à la coutume.",.6),
 (H,"[choqué] Maman, non !",.5),
 (J,"Ton père n'a eu que toi. Si tu n'as personne, son nom s'éteint avec toi.",.8),
 (H,"[révolté] Clarisse, dis quelque chose !",.5),
 (N,"Tout le monde attend que Clarisse pleure. Ou qu'elle crie.",.6),
 (C,"[calme] D'accord.",1.2),
 (C,"Mais c'est moi qui la choisis.",2.2)]),
('prudence',[(N,"Trois jours plus tard, Clarisse revient avec une étudiante de vingt ans. Prudence. Un sac à dos, des yeux qui regardent le carrelage.",.7),
 (P,"[timide] Bonsoir, maman.",.5),
 (J,"[soupçonneuse] Elle est maigre. Elle mange, au moins ?",.5),
 (C,"Elle mangera.",.4),
 (J,"[à Prudence] Tu sais préparer les feuilles de manioc ?",.4),
 (P,"Non, maman. Mais je sais les manger.",.6),
 (N,"[amusé] Pour la première fois en sept ans, Maman Joséphine a failli sourire.",1.8)]),
('lit',[(N,"[grave] Ce soir-là, Clarisse fait le lit de la chambre d'amis. Les draps bleus. Elle tire bien les coins.",.6),
 (H,"[bas, bouleversé] Clarisse. Je ne veux pas de ça. Je ne veux que toi.",.6),
 (C,"[douce] Je sais. Entre dans cette chambre quand même. Fais-le pour ta mère.",.7),
 (H,"Et toi ?",.4),
 (C,"[un temps] Moi, je sais ce que je fais.",2.2)]),
('canape',[(N,"[amusé] Maman Joséphine s'installe à la maison. Pour surveiller. La nuit, elle patrouille, avec une lampe torche.",.6),
 (J,"[scandalisée] Hervé ! Qu'est-ce que tu fais sur ce canapé ?",.4),
 (H,"[endormi] Je… je regarde le match.",.4),
 (J,"La télé est éteinte. Ce n'est pas sur un canapé qu'on fabrique mes petits-enfants. Dans la chambre !",1.0),
 (N,"Hervé entre dans la chambre. Il déroule une natte. Il dort par terre. Prudence dort dans le lit, droite comme une règle.",.7),
 (P,"[chuchote] Monsieur Hervé… vous ronflez.",.4),(H,"[chuchote] Pardon.",.4),
 (P,"Ce n'est pas grave. Ça fait une présence.",1.0),
 (N,"[à voix basse] Pas une seule nuit, Hervé n'a touché cette jeune fille. Ça aussi… retenez-le.",2.0)]),
('annonce',[(N,"Trois mois plus tard, le ventre de Prudence s'arrondit.",.6),
 (J,"[criant de joie] Elle est enceinte ! Mon fils va être père ! Sortez le berceau ! Videz-moi ce linge !",.8),
 (N,"Tout le quartier défile. Et au milieu de la fête, Maman Joséphine se penche vers Clarisse.",.6),
 (J,"[bas, dure] Tu vois. Ce n'était pas mon fils.",1.4),
 (N,"Clarisse baisse les yeux. Elle sert les boissons. Et Hervé, lui, est devenu gris.",2.0)]),
('silence',[(N,"[grave] Car un homme sait très bien ce qu'il n'a pas fait.",.8),
 (N,"Pendant deux jours, Hervé ne dit rien. Le troisième, il pousse la porte du laboratoire.",1.6)]),
('tiroir',[(H,"[bas] Cet enfant n'est pas de moi.",.6),
 (C,"Non.",.6),
 (H,"Et tu le sais.",.5),
 (C,"[calme] C'est moi qui l'ai choisie. Elle était à ce guichet, enceinte de six semaines. Elle pleurait sur son résultat. Le garçon était parti. Son père allait la mettre dehors.",.9),
 (H,"[perdu] Mais pourquoi ?",.6),
 (N,"Clarisse ouvre le tiroir. Elle pose une enveloppe jaunie sur la paillasse.",1.0),
 (C,"[doucement] Il y a cinq ans, un flacon est arrivé ici. Avec ton nom. Tu avais choisi mon jour de repos. Mais les analyses, Hervé… on les lit le lendemain.",1.4),
 (H,"[anéanti] Tu sais. Depuis cinq ans.",.6),
 (C,"Et toi, depuis cinq ans et un jour.",2.4)]),
('tisane',[(H,"[la voix brisée] Tu as bu ses tisanes. Cinq ans. À ma place.",.6),
 (C,"[petit sourire] La dernière avait un goût de pétrole.",.9),
 (H,"Je ne pouvais pas lui dire. Pas à elle. Le nom de mon père, le berceau…",.6),
 (C,"[ferme] Je sais. Alors j'ai trouvé un enfant pour le berceau. Et un toit pour une fille qui n'en avait plus.",.8),
 (H,"[honteux] Et moi, je t'ai laissée porter ça.",.5),
 (C,"[bas] Oui. Ça, tu me le dois encore.",2.4)]),
('prudence_parle',[(N,"Le soir, ils parlent à Prudence. Elle les écoute, les mains sur son ventre.",.6),
 (P,"[doucement] Vous m'avez donné un toit. Je vous dis merci. Mais quand mon fils aura dix ans… on lui dira quoi ?",.8),
 (P,"[plus ferme] Je ne suis pas un remède, grande sœur. Je ne suis pas une tisane de plus.",.6),
 (C,"[touchée] Non. Ici, tu es la seule qui n'a menti à personne.",.8),
 (P,"Alors, mon fils… on lui dira quoi ?",.5),
 (C,"Qu'il a deux mères.",.5),
 (P,"[tremblante mais droite] Et un père ?",.8),
 (H,"[très bas] S'il veut bien de moi.",2.0)]),
('calcul',[(N,"[amusé] Reste Maman Joséphine. Elle a accroché un calendrier dans la cuisine. Elle compte sur ses doigts. Prudence est arrivée en mars. Le bébé s'annonce pour septembre.",.7),
 (J,"[marmonne] Mars, avril, mai, juin, juillet, août… Six.",.8),
 (J,"[plus lent] Mars… avril…",.8),
 (J,"[bas] À moins qu'il soit très pressé, cet enfant.",1.0),
 (N,"[grave] Maman Joséphine a vendu du poisson pendant quarante ans. Elle sait compter.",2.2)]),
('naissance',[(N,"Septembre. La maternité. Un garçon. Maman Joséphine arrive avec le berceau, porté par deux neveux. Elle se penche sur l'enfant. Longtemps.",.8),
 (N,"[suspense] Clarisse ne respire plus. Hervé regarde ses chaussures. Prudence serre le drap.",1.2),
 (H,"[chuchote] Elle compte. Regarde ses doigts… elle compte.",.4),
 (C,"[chuchote] Tais-toi. Et souris.",.8),
 (J,"[lente] Il a le front de son grand-père.",1.4),
 (J,"[sèche] Sortez tous. Clarisse… toi, tu restes.",2.4)]),
('aveu',[(J,"[bas] Six mois. Tu me prends pour qui ?",1.0),
 (C,"[blême] Maman, je vais vous expliquer…",.4),
 (J,"Tais-toi. Assieds-toi.",.8),
 (J,"[lente, la main sur le berceau] Antoine l'a sculpté en pleurant. Moi, ce n'était pas sept ans. C'était neuf. Sa famille voulait me renvoyer au village. Antoine était le meilleur des hommes. Mais un enfant… il ne pouvait pas.",1.2),
 (J,"[très bas] Un jour, Hervé est né. Antoine a regardé le bébé. Il m'a regardée. Puis il est allé chercher du bois.",1.6),
 (J,"[un souffle] Dans cette famille, ma fille… les hommes ne font pas les enfants. Ils font les berceaux.",2.6),
 (C,"[bouleversée] Alors pourquoi sept ans d'écorces ? Pourquoi m'avoir fait honte ?",.7),
 (J,"Parce que je ne savais pas si c'était toi ou lui. Et qu'on ne pose pas cette question à son fils.",1.0),
 (C,"Hervé sait, pour son père ?",.6),
 (J,"[dure] Non. Et tu ne lui diras rien. Chacune son enveloppe.",2.6)]),
('gravure',[(N,"[calme] Le soir, Hervé couche l'enfant dans le berceau. Il le retourne doucement, pour le caler. Dessous, dans le bois, deux lettres gravées : A, pour H.",.9),
 (H,"[ému] Mon père l'a fait de ses mains. Pour son fils.",.8),
 (N,"Clarisse et Maman Joséphine se regardent. Une seconde.",.8),
 (J,"[douce, pour la première fois] Oui. Pour son fils.",1.4),
 (N,"[ému] Alors Hervé sort un canif. Et sous les lettres de son père, lentement, maladroitement… il grave les siennes.",3.4)]),
('fin',[(N,"[chaleureux] Un enfant est-il à celui qui le fait… ou à celui qui fait le berceau ? Et Hervé : à la place de Clarisse, vous lui diriez la vérité sur son père ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : le portail s'ouvre sur Joséphine, la canne en avant, une jeune fille derrière elle. Dans le couloir, Clarisse sort deux piles de draps d'une armoire, une bleue, une blanche, et les présente comme on présente un menu.
2. **berceau** : le berceau dans le coin du salon, plein de linge plié ; au mur, la photo de Papa Antoine, crayon sur l'oreille. Joséphine fait semblant de grimper dedans.
3. **remedes** : la cuisine : une marmite noire qui fume, des bouteilles alignées. Défilé rapide : écorces, racines, le pasteur les mains levées, une horloge qui tourne. Clarisse vide son verre d'un trait, le repose, s'essuie la bouche.
4. **labo** : des mains gantées alignent des tubes ; un tampon ; des enveloppes qui tombent dans un bac, une à une. La clé d'un tiroir tourne ; on devine un coin d'enveloppe jaunie.
5. **ultimatum** : Joséphine debout, canne pointée vers la photo d'Antoine. Hervé se lève à moitié. Clarisse, assise, plie une serviette en quatre, très lentement, puis lève les yeux.
6. **prudence** : Prudence sur le seuil, son sac à dos serré contre elle. Joséphine tourne autour d'elle comme autour d'un poisson au marché. Le coin de sa bouche tressaille.
7. **lit** : les mains de Clarisse tendent le drap bleu, lissent l'oreiller. Hervé dans l'encadrement de la porte, bras ballants. Elle sort en lui effleurant l'épaule.
8. **canape** : nuit ; un rond de lampe torche balaie le salon et s'arrête sur Hervé enroulé dans un pagne. Puis la chambre : lui sur la natte, elle dans le lit, tous deux les yeux grands ouverts, fixant le plafond.
9. **annonce** : Joséphine danse avec sa canne ; on vide le berceau, le linge vole. Les voisines entrent avec des casseroles. Gros plan : la bouche de Joséphine près de l'oreille de Clarisse. Au fond, Hervé, un verre qui tremble.
10. **silence** : Hervé assis au bord du lit, de dos, deux nuits de suite (la lumière change). Puis ses chaussures dans le couloir de l'hôpital.
11. **tiroir** : le laboratoire, lumière blanche. Entre eux, la paillasse. La clé, le tiroir, l'enveloppe qui glisse sur le carrelage blanc. Retour très court au guichet : Prudence en larmes, une feuille à la main, et Clarisse qui la regarde à travers la vitre.
12. **tisane** : Hervé retire ses lunettes, s'essuie les yeux avec le poignet. Clarisse ôte ses gants, lui prend les deux mains. L'enveloppe reste fermée entre eux.
13. **prudence_parle** : le salon, le soir ; trois personnes autour du berceau vide. Les mains de Prudence sur son ventre. Hervé s'accroupit à sa hauteur.
14. **calcul** : le calendrier mural ; le doigt de Joséphine saute de mois en mois, s'arrête, revient au début. Son visage se fige. Elle décroche le calendrier et le range dans son sac.
15. **naissance** : deux neveux portent le berceau dans le couloir de la maternité comme un cercueil à l'envers. Le visage de Joséphine au-dessus du bébé, immense. Elle lève sa canne vers la porte : tout le monde sort.
16. **aveu** : la chambre, rideaux tirés. La main ridée caresse le bois. Souvenir, lumière dorée : un menuisier de dos, penché sur l'établi, les épaules qui tremblent, des copeaux qui tombent. Retour : deux femmes assises de chaque côté du berceau.
17. **gravure** : Hervé retourne le berceau : A → H, lettres anciennes. Les regards des deux femmes se croisent au-dessus de sa tête. La pointe du canif creuse une nouvelle lettre, de travers.
18. **fin** : le berceau se balance tout seul, l'enfant dedans. La photo de Papa Antoine, au mur, semble regarder. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
À Libreville, Clarisse et Hervé sont mariés depuis sept ans, sans enfant. Un soir, la belle-mère amène une jeune fille à la maison, pour son fils. Clarisse ne crie pas. Elle ne pleure pas. Elle fait le lit. Pourquoi ? La réponse est dans un tiroir fermé à clé, et sous un vieux berceau en bois.

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Un enfant est-il à celui qui le fait, ou à celui qui fait le berceau ? Et Hervé : faut-il lui dire la vérité sur son père, oui ou non ?
