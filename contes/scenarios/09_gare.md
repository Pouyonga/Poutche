# Film 9 : L'enfant laissée à la gare

Sortie prévue : jeudi 21 janvier 2027 (avec la bande-annonce de la série, en Short : voir `09b_bande_annonce.md`). Dolisie, République du Congo. Fiction.

## 1. Titre et miniature

**Titre :** Ma mère m'a laissée sur un banc de gare. J'avais pourtant un billet

**Miniature :** un quai de gare ; une petite fille en robe jaune, seule sur un banc, regarde un train qui s'éloigne ; au premier plan, une main d'adulte tient un petit billet cartonné. Texte : « LE BILLET ».

## 2. Le secret

- Il y a vingt ans, le train Pointe-Noire–Brazzaville s'arrête à Dolisie. Une mère s'est endormie contre la vitre, un bébé dans le dos. Sa fille de quatre ans descend toute seule, attirée par la bassine d'une vendeuse.
- Le train siffle. La vendeuse, Mâ Pauline, a dix secondes pour crier. Elle vient de perdre sa propre fille, du même âge. Elle ouvre la bouche, et rien ne sort.
- Elle déclare au chef de gare que l'enfant a été abandonnée. Il l'écrit dans le registre sans prévenir la gendarmerie. Quand la mère revient une semaine plus tard, la petite est cachée chez une tante, et il répond : « Aucune enfant trouvée. »
- Depuis, chaque 12 août, la mère revient s'asseoir sur le banc. Pauline lui donne des arachides sans jamais la faire payer. Et c'est Grâce, devenue guichetière, qui lui vend son billet de retour.
- La preuve était dans la poche de la petite robe : un billet demi-tarif jusqu'à Brazzaville. On n'achète pas un billet pour le terminus à une enfant qu'on veut laisser en route.

## 3. Les personnages

- **Grâce**, 24 ans, guichetière à la gare, enceinte de cinq mois. Rapide, ironique, une colère ancienne bien rangée. Visage ouvert, pommettes rondes, un petit espace entre les dents de devant. Afro court tenu par un bandeau rouge. Chemise d'uniforme bleu clair, jupe bleu marine, gilet fluo posé sur le dossier de sa chaise. Voix : jeune femme, vive, un peu cassante, qui s'adoucit.
- **Mâ Pauline**, 58 ans, vendeuse sur le quai. Généreuse, bruyante, rit fort pour ne pas penser. Grande, forte, bras solides, une ride profonde entre les sourcils. Foulard en pagne vert et orange noué sur le côté, corsage blanc, pagne assorti, bassine en émail sur la tête. Voix : femme mûre, large, chantante, qui peut tomber très bas.
- **Angélique**, 50 ans, « la dame du 12 août », couturière à Pointe-Noire. Calme, tenace, économe de ses mots. Mince, très droite, cheveux gris tressés en arrière, le même espace entre les dents que Grâce. Tailleur en pagne violet cousu main, petit sac noir, un éventail. Voix : femme, douce, lente, ferme.
- **Monsieur Ngoma**, 61 ans, chef de gare, à quatre mois de la retraite. Blagueur, bon homme, porte une faute depuis vingt ans. Petit, rond, moustache blanche, lunettes qu'il essuie quand il est gêné. Uniforme kaki trop serré, casquette, sifflet, un gros registre noir. Voix : homme âgé, bonhomme, enroué.
- La petite fille (souvenirs, muette) : quatre ans, robe jaune à col rond, deux couettes.

## 4. Les lieux et les accessoires

Lieux :
1. Le quai numéro 1 de la gare de Dolisie : bâtiment ancien aux murs jaunes, horloge, banc en bois vert, collines rouges au loin.
2. Le guichet, vu de l'intérieur : vitre, fente, rouleaux de billets, tampon.
3. Le bureau du chef de gare : registres empilés, drapeau rouge, vieille lanterne, ventilateur.
4. La maison de Pauline : deux pièces, cour avec un safoutier, une malle sous le lit.
5. L'intérieur du wagon, en souvenir : banquettes en bois, bagages, une femme endormie contre la vitre.

Accessoires : la petite robe jaune ; le billet demi-tarif cartonné, troué par le contrôleur ; la bassine d'arachides, de bananes et de manioc ; le registre noir, page du 12 août ; le banc vert ; l'horloge du quai ; le sifflet ; l'éventail.

## 5. Le texte

```python
# « L'enfant laissée à la gare » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,G,P,A,C='CONTEUR','GRACE','PAULINE','ANGELIQUE','NGOMA'
TXT=[
('accroche',[(N,"[grave] Gare de Dolisie, au Congo. Une petite fille de quatre ans, assise sur un banc. Une robe jaune. Et un train qui s'en va sans elle.",.8),
 (N,"Vingt ans plus tard, cette petite fille vend les billets de cette même gare. Et chaque année, le même jour, une inconnue vient s'asseoir sur ce banc.",.6),
 (G,"[à voix basse] Elle ne prend jamais le train du matin. Qui est-ce qu'elle attend ?",2.6)]),
('legende',[(N,"[calme] Grâce a vingt-quatre ans. Elle a grandi sur ce quai, entre les rails et la bassine de Mâ Pauline, qui vend des arachides, des bananes et du manioc aux voyageurs.",.6),
 (N,"Son histoire, elle la connaît par cœur. Pauline la lui a racontée mille fois.",.5),
 (P,"[large] Ta mère t'a posée là, comme un colis. Elle est remontée dans le wagon. Elle ne s'est même pas retournée. Moi, je t'ai ramassée.",.8),
 (G,"[sèche] Je sais, Mâ. Un colis.",1.8)]),
('retard',[(N,"[amusé] La gare de Dolisie a un chef. Monsieur Ngoma. Il prend sa retraite dans quatre mois, et il connaît ses trains.",.5),
 (C,"[bonhomme] Le train de huit heures arrive à quatorze heures. S'il arrive à huit heures… c'est celui de la veille.",.8),
 (G,"[moqueuse] Chef, un voyageur demande si le train est à l'heure.",.4),
 (C,"Réponds-lui : à l'heure de qui ?",1.0),
 (N,"Grâce aime son guichet. Elle aime les départs. Il n'y a qu'une chose qu'elle ne supporte pas : une mère qui tient la main de son enfant sur le quai.",1.8)]),
('robe',[(N,"[calme] Mais cette année, quelque chose a changé. Grâce attend un bébé.",.6),
 (G,"[ferme] Mâ. Donne-moi la robe.",.5),
 (P,"[inquiète] Quelle robe ?",.4),
 (G,"La jaune. Celle que je n'ai jamais voulu toucher. Je veux savoir de qui je viens, avant de savoir qui vient.",.9),
 (N,"Pauline tire la malle de sous le lit. La robe est là, pliée. Toute petite. Et dans la poche, sous les doigts de Grâce… un carton.",2.2)]),
('billet',[(N,"[à voix basse] Un billet de train. Demi-tarif. Troué par le contrôleur. Pointe-Noire… Brazzaville.",1.0),
 (N,"Grâce vend des billets depuis cinq ans. Celui-là, elle le lit mieux que personne.",.6),
 (G,"[lentement] Brazzaville. Le terminus. Mâ… on n'achète pas un billet jusqu'au bout à une enfant qu'on veut laisser en route.",1.2),
 (P,"[trop vite] Elle a changé d'avis en chemin ! Ça arrive ! Les gens changent d'avis !",.7),
 (G,"[froide] Vingt ans que cette robe dort sous ton lit. Tu n'as jamais regardé dans la poche ?",.8),
 (N,"Pauline ne répond pas. Elle se met à trier ses arachides. Une par une.",2.2)]),
('registre',[(N,"Le lendemain, Grâce entre dans le bureau du chef de gare. Elle demande le vieux registre. La page du 12 août.",.6),
 (C,"[lisant, gêné] « Enfant de sexe féminin. Environ quatre ans. Abandonnée sur le quai numéro un. Déclarante : Pauline. »",1.0),
 (G,"Et la gendarmerie ? Il n'y a pas de procès-verbal.",.6),
 (N,"Monsieur Ngoma retire ses lunettes. Il les essuie. Longtemps.",.7),
 (C,"[fuyant] C'était une autre époque, ma fille. On écrivait… ce qu'on nous disait.",2.2)]),
('dame',[(N,"[grave] Puis arrive le 12 août. Et le train du matin dépose la dame, comme chaque année. Un tailleur violet. Un éventail. Elle s'assoit sur le banc vert. Elle n'en bougera plus.",.8),
 (C,"[amusé] C'est la seule voyageuse du Congo qui est contente quand le train a du retard.",.9),
 (G,"Elle vient depuis quand, cette dame ?",.4),
 (C,"[vague] Depuis… longtemps. Je ne compte pas les voyageurs assis.",.8),
 (N,"Cette fois, Grâce l'observe. À midi, la dame achète des arachides à Mâ Pauline. Pauline la sert sans lever les yeux. Elle en met trop. Et elle refuse l'argent.",.8),
 (N,"[à voix basse] Pauline, qui ferait payer un verre d'eau à un pompier. Retenez-le.",2.2)]),
('banc',[(N,"Grâce ferme son guichet. Elle va s'asseoir sur le banc.",.5),
 (G,"[prudente] Vous attendez quelqu'un, madame ?",.6),
 (A,"[douce] Une petite fille. … Elle doit avoir vingt-quatre ans, maintenant.",1.6),
 (A,"[lente] Je montais à Brazzaville, chez mon mari. Un bébé dans le dos, la grande à côté de moi. Trois jours que je ne dormais pas. J'ai fermé les yeux. Dix minutes.",1.0),
 (A,"Quand je les ai rouverts, le train roulait. Et la place était vide.",1.4),
 (G,"[la voix blanche] Vous êtes revenue ?",.5),
 (A,"Par le train suivant. Une semaine après. J'ai demandé partout. Au chef de gare, aux vendeuses. On m'a dit : aucune enfant trouvée.",1.2),
 (G,"[un souffle] Elle portait quoi ?",.6),
 (A,"[petit sourire] Une robe jaune. Je l'avais cousue dans un reste de rideau.",2.8)]),
('ngoma',[(N,"[grave] Grâce ne dit rien. Elle se lève. Elle marche jusqu'au bureau du chef de gare. Elle ne frappe pas.",.6),
 (G,"[en colère] « Aucune enfant trouvée. » C'est vous qui lui avez dit ça.",.9),
 (C,"[effondré] Le premier jour, j'ai cru Pauline. J'ai écrit « abandonnée », et je n'ai prévenu personne. C'était ma faute à moi. Une semaine après, ta mère est entrée ici… et j'ai compris.",1.0),
 (C,"Dire la vérité, c'était mon poste. Et la prison pour Pauline. Elle s'est mise à genoux, là, devant ce bureau.",1.0),
 (C,"[bas] Je pars à la retraite dans quatre mois. Ce registre, je le porte depuis vingt ans comme un sac de ciment.",2.2)]),
('loudima',[(N,"[à voix basse] Alors Grâce se souvient. Ses trois premières années, elle ne les a pas passées à Dolisie. Elle les a passées au village, à Loudima, chez une tante de Pauline. On lui disait : c'est pour le bon air.",1.0),
 (G,"[amère] Le bon air. On me cachait.",2.2)]),
('dix_secondes',[(N,"Elle trouve Pauline derrière la gare, assise sur sa bassine retournée. Pauline a vu la robe. Elle sait.",.7),
 (G,"[dure] Tu m'as volée.",.6),(P,"[bas] Non.",.6),
 (G,"Tu m'as cachée.",.5),(P,"Oui.",1.0),
 (P,"[lente] Tu es descendue toute seule. Tu regardais mes bananes. Le train a sifflé. Ta mère dormait contre la vitre, je la voyais d'ici. J'avais le temps de crier. Dix secondes. Je les ai comptées après. Toute ma vie.",1.4),
 (P,"[la voix brisée] Ma fille était morte en mars. Elle avait quatre ans. Et toi, tu étais là. La même taille. Tu m'as dit : « Maman a dit qu'on mange à Brazzaville. » J'ai ouvert la bouche. … Rien n'est sorti.",2.0),
 (G,"[tremblante] Et le colis ? La mère qui ne se retourne pas ?",.7),
 (P,"Il fallait bien que tu ne la cherches pas.",1.6),
 (P,"[un souffle] Je ne t'ai pas volée, Grâce. Je n'ai pas crié. Je ne sais pas si c'est pareil.",2.8)]),
('guichet',[(N,"[suspense] Dix-huit heures. Le train du retour est annoncé. La dame se lève. Elle vient au guichet, comme chaque année.",.7),
 (A,"[douce] Un aller pour Pointe-Noire, mademoiselle. … Vous avez pleuré ?",1.0),
 (N,"Grâce peut se taire. Vendre le billet. Protéger celle qui l'a élevée. Derrière la vitre, sa main hésite.",1.4),
 (N,"[à voix basse] Puis, par la fente du guichet, elle ne glisse pas un billet. Elle glisse une petite robe jaune.",3.0)]),
('trois',[(N,"[grave] La dame ne crie pas. Elle touche le tissu. Elle regarde la guichetière. Elle regarde ses dents. Le même petit espace, devant.",1.4),
 (N,"Et sur le quai, quelqu'un avance, sa bassine sur la tête.",.7),
 (P,"[droite] C'est moi. C'est moi qui n'ai pas crié.",1.4),
 (A,"[très lente] Vingt ans. Je vous ai acheté des arachides pendant vingt ans.",.8),
 (P,"Je ne vous ai jamais fait payer.",.6),
 (A,"Je croyais que c'était de la pitié.",.6),
 (P,"[bas] C'était de la honte.",1.8)]),
('questions',[(A,"[sèche] Elle a mangé à sa faim ?",.4),(P,"Toujours.",.5),
 (A,"Elle est allée à l'école ?",.4),(P,"Jusqu'au bac.",.5),
 (A,"Quelqu'un l'a frappée ?",.4),(P,"[ferme] Jamais. Personne.",1.2),
 (A,"[un long temps] Alors je ne sais pas si je dois vous maudire… ou vous remercier. Donnez-moi un an pour choisir.",3.0)]),
('depart',[(N,"[amusé] Ce soir-là, pour la première fois de sa carrière, Monsieur Ngoma a fait partir un train à l'heure. Et personne n'est monté dedans.",1.0),
 (N,"[ému] Sur le banc vert, il y avait trois femmes. Celle qui a dormi. Celle qui s'est tue. Et entre les deux, une petite robe jaune sur les genoux… celle qui n'avait rien fait.",1.4),
 (N,"Dans son bureau, le chef de gare a rouvert le registre. Il a barré un mot. Et il en a écrit deux : « Perdue. Retrouvée. »",3.4)]),
('fin',[(N,"[chaleureux] Dix secondes de silence. Vingt ans d'amour. Pauline : une voleuse… ou une mère ? Et vous… à qui auriez-vous pardonné ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : couleurs passées : les pieds d'une petite fille qui ne touchent pas le sol, sous un banc vert ; la robe jaune ; le dernier wagon qui rapetisse. Fondu sur le même banc aujourd'hui : une femme en violet y est assise ; derrière la vitre du guichet, Grâce l'observe en tamponnant un billet.
2. **legende** : Grâce enfant courant entre les voyageurs avec un cornet d'arachides ; Pauline, bassine sur la tête, qui mime le « colis » avec de grands gestes. Grâce adulte lève les yeux au ciel.
3. **retard** : l'horloge du quai (8 h), le quai vide, des poules sur les rails. Ngoma consulte sa montre, hausse les épaules, s'assoit. Plus loin, une mère tient son fils par la main : Grâce baisse son store d'un coup sec.
4. **robe** : la main de Grâce sur son ventre arrondi. La malle tirée de sous le lit ; le couvercle ; du papier journal ; la robe dépliée, minuscule entre deux mains d'adulte. Un doigt entre dans la poche.
5. **billet** : très gros plan sur le carton : le trou du poinçon, les deux noms de villes. Grâce le tient à la lumière comme elle le fait au guichet. Pauline s'assoit et trie ses arachides en deux tas, de plus en plus vite.
6. **registre** : le gros registre noir s'ouvre dans un nuage de poussière ; une ligne à l'encre violette. Ngoma retire ses lunettes, souffle dessus, les frotte sur sa chemise, recommence.
7. **dame** : le train entre en gare dans la vapeur ; un tailleur violet descend, seul, à contre-courant de la foule. L'ombre du banc tourne avec le soleil. Midi : la main de Pauline verse un cornet, puis un deuxième, repousse la pièce sans regarder.
8. **banc** : deux femmes assises de profil, le même espace entre les dents. Souvenir : le wagon, la mère endormie, le bébé dans le dos, la banquette vide à côté d'elle ; puis elle court dans le couloir du train, la bouche ouverte.
9. **ngoma** : la porte claque ; le drapeau rouge tombe. Ngoma, assis, de plus en plus petit derrière ses registres. Souvenir : Pauline à genoux devant ce même bureau ; par la fenêtre, une femme attend sur le quai avec un bébé.
10. **loudima** : souvenir : une case de village, une petite fille derrière une clôture de bambou, qui regarde passer un train au loin sans savoir pourquoi.
11. **dix_secondes** : Pauline assise sur sa bassine retournée, très petite pour une fois. Souvenir, au ralenti : la fillette devant la bassine de bananes ; le sifflet ; la vitre du wagon où dort une femme ; la bouche de Pauline, ouverte, muette ; un compte à rebours fait de dix traverses qui défilent.
12. **guichet** : vu de l'intérieur : la vitre, le visage de la dame, la fente. La main de Grâce au-dessus du rouleau de billets, puis sous le comptoir. Le tissu jaune passe lentement par la fente.
13. **trois** : les mains d'Angélique reconnaissent la couture. Ses yeux remontent vers la bouche de Grâce. Dans la vitre, le reflet de Pauline qui approche, pose sa bassine, ôte son foulard.
14. **questions** : champ-contrechamp sec, de plus en plus serré. À la dernière réponse, Angélique ferme son éventail. Elle ne le rouvre pas.
15. **depart** : Ngoma siffle ; le train démarre, toutes ses portes ouvertes, vide. Plan large : le quai au couchant, trois silhouettes sur le banc, la robe jaune au milieu. Puis le registre : une plume barre un mot, en écrit deux.
16. **fin** : la bassine d'arachides, posée au pied du banc. Trois mains y puisent, l'une après l'autre, sans un mot. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
À quatre ans, Grâce a été laissée sur un banc de la gare de Dolisie. C'est ce qu'on lui a toujours raconté. Vingt ans plus tard, elle vend les billets de cette gare, et elle retrouve dans la poche de sa robe d'enfant un billet pour le terminus. Alors pourquoi l'a-t-on laissée en route ? Et qui est cette dame qui revient s'asseoir sur le banc, chaque 12 août ?

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Samedi, début de notre première série : « Mon mari mort m'a envoyé de l'argent ». Abonnez-vous pour ne pas manquer l'épisode 1.

**Commentaire à épingler :**
Dix secondes de silence, vingt ans d'amour : Pauline, voleuse ou mère ? Et Angélique, dans un an, elle maudit ou elle remercie ?
