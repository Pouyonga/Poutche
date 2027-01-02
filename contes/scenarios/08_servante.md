# Film 8 : La servante qui savait lire

Sortie prévue : mardi 19 janvier 2027. Niamey, Niger. Fiction.

## 1. Titre et miniature

**Titre :** On m'a engagée parce que je ne savais pas lire. J'avais menti

**Miniature :** la nuit, une jeune bonne à genoux lit une lettre à la lueur d'une lampe, une boîte en fer ouverte devant elle ; derrière elle, assis, un vieil homme en grand boubou tient un journal à l'envers. Texte : « ELLE SAIT LIRE ».

## 2. Le secret

- El Hadj Boubacar, grand commerçant, ne sait pas lire. Personne ne le sait : ni sa femme, ni son comptable, ni ses concurrents. Il « lit » le journal tous les matins, parfois à l'envers.
- Il y a vingt-cinq ans, il a chassé son fils Salif, qui voulait devenir instituteur et épouser une femme de son choix. Depuis, trente et une lettres sont arrivées. Il les a toutes gardées, fermées, sûr qu'elles contenaient des insultes, et trop fier pour se les faire lire.
- « Aïcha », la bonne engagée parce qu'elle disait ne pas savoir lire, s'appelle en réalité Rékia, comme la mère d'El Hadj. C'est la fille de Salif.
- Elle a appris à lire sur les brouillons de ces lettres, que son père gardait. Elle les connaît par cœur. Elle est venue voir de ses yeux « l'homme qui ne répond pas ».
- Elle portait sur elle la trente-deuxième lettre. Elle ne devait la donner que si le vieil homme la méritait.

## 3. Les personnages

- **Aïcha / Rékia**, 19 ans, bonne. Observatrice, patiente, une insolence très polie. Visage en amande, front haut et têtu, yeux baissés qui voient tout. Foulard jaune serré, cachant presque tous ses cheveux ; deux petites tresses qui dépassent. Robe en pagne marron trop grande, tablier bleu, pieds nus ou sandales de plastique. Voix : jeune femme, basse, posée, très nette quand elle lit.
- **El Hadj Boubacar**, 71 ans, commerçant de tissus et de céréales. Autoritaire, malin, drôle quand il triche, blessé depuis vingt-cinq ans. Très grand, maigre, barbe blanche en pointe, le même front que la bonne. Grand boubou en bazin bleu ciel, bonnet brodé blanc, lunettes dorées (qui ne lui servent à rien), chapelet. Voix : vieil homme, grave, lent, coupant.
- **Hadiza**, 45 ans, sa seconde épouse, sans enfant. Élégante, méfiante, la peur d'être un jour mise dehors ; c'est elle qui tient la maison. Visage rond, sourcils fins, bouche sévère, bracelets en or jusqu'au coude. Grand voile rose fuchsia, boubou assorti. Voix : femme, rapide, aiguë, théâtrale.
- **Salif**, 47 ans, le fils, instituteur à Parakou, au Bénin (on entend seulement sa voix, dans les lettres ; on le voit dans la dernière image). Chemise blanche, craie sur les doigts, lunettes, le front de la famille. Voix : homme, calme, fatigué, digne.
- Figurants muets : le neveu comptable (chemise à carreaux, calculette), le chauffeur, la cuisinière.

## 4. Les lieux et les accessoires

Lieux :
1. La terrasse de la grande maison, le matin : fauteuil en osier, table basse, vue sur le fleuve et les toits ocre.
2. Le bureau d'El Hadj, la nuit : coffre en fer vert, natte, lampe, rouleaux de tissu, un ventilateur.
3. La cuisine et l'arrière-cour : marmites, bassine, le réduit où dort la bonne.
4. La grande cour, avec le manguier et les chaises, pour le « jugement ».
5. La boutique du Grand Marché (deux images) : ballots de bazin, sacs de mil, clients.
6. La salle de classe de Salif à Parakou : tableau noir, bancs, fenêtre ouverte (dernière image).

Accessoires : la boîte à biscuits en fer rouillée ; trente et une enveloppes fermées, puis une trente-deuxième, neuve ; le journal (à l'envers) ; les lunettes dorées ; la notice de médicament ; le baluchon de la bonne ; le stylo à bille et le cahier d'écolier ; la lampe à pétrole de secours ; une feuille avec un seul mot.

## 5. Le texte

```python
# « La servante qui savait lire » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,R,E,H,S='CONTEUR','REKIA','ELHADJ','HADIZA','SALIF'
TXT=[
('accroche',[(N,"[grave] Niamey. Dans la cour d'une grande maison, un vieil homme riche tient une lettre. Devant tous ses employés, sa femme lui ordonne de la lire.",.6),
 (H,"[forte] Lis-la ! Qu'on sache ce que ta bonne te volait !",.9),
 (N,"Il ne peut pas. Il n'a jamais su lire. Personne ne le sait. Sauf la bonne, justement. Celle qu'on avait engagée… parce qu'elle jurait ne pas savoir lire.",2.8)]),
('embauche',[(N,"[calme] Sept mois plus tôt. La maison d'El Hadj Boubacar, le plus gros commerçant de tissus du Grand Marché. C'est sa femme, Hadiza, qui choisit les bonnes.",.6),
 (H,"[rapide] Ton nom ?",.3),(R,"Aïcha, madame.",.4),
 (H,"Tu viens d'où ?",.3),(R,"D'un village, vers Dosso, madame.",.4),
 (H,"Tu sais lire ?",.4),(R,"[les yeux baissés] Non, madame.",.5),
 (H,"[satisfaite] Parfait. Ici, il y a des papiers partout. Une bonne qui lit, c'est une bonne qui parle.",1.8)]),
('journal',[(N,"Chaque matin, sur la terrasse, El Hadj lit le journal. Lunettes dorées. Hochements de tête. Parfois, un soupir sur l'état du monde.",.7),
 (E,"[grave] Ah… Les affaires vont mal. C'est écrit.",.8),
 (N,"[amusé] Le troisième matin, en servant le thé, Aïcha remarque un détail. Le journal est à l'envers.",1.0),
 (N,"Elle ne dit rien. Elle essuie la table. Et du bout de son torchon, très poliment… elle retourne la page.",.8),
 (N,"[à voix basse] El Hadj la regarde. Longtemps. Puis il continue de lire.",2.0)]),
('notice',[(N,"[amusé] Le soir, il prend ses médicaments. Il déplie la notice, avec beaucoup de sérieux.",.5),
 (E,"[docte] Il est écrit : un comprimé… quand on veut.",.6),
 (R,"[bas] Il est écrit : un le matin, un le soir, après le repas, El Hadj.",.7),
 (E,"[sec] C'est ce que j'ai dit.",1.8)]),
('pacte',[(N,"[grave] Cette nuit-là, il la fait venir dans son bureau.",.5),
 (E,"[coupant] Tu sais lire. Tu as menti à ma femme.",.7),
 (R,"[calme] Et vous, vous ne savez pas. Vous avez menti à tout le monde.",1.6),
 (E,"[plus bas] Soixante et onze ans. Trois camions, deux boutiques. Et pas une seule lettre de l'alphabet. Si le marché l'apprend, demain on me fait signer ma ruine.",.9),
 (R,"Alors comment vous faites, pour signer ?",.5),
 (E,"[fier] Ma signature, je l'ai apprise comme un dessin. Elle est très belle.",1.0),
 (E,"[coupant] Désormais, tu liras pour moi. La nuit. Et tu te tairas.",2.0)]),
('boite',[(N,"Il ouvre le coffre. Il n'en sort pas de l'argent. Il en sort une vieille boîte à biscuits.",.7),
 (N,"[à voix basse] Trente et une lettres. Jamais ouvertes. La même écriture sur chaque enveloppe.",.8),
 (E,"[dur] Elles viennent de mon fils. Salif. Je l'ai chassé il y a vingt-cinq ans. Je sais ce qu'il y a dedans : des insultes. Je veux les entendre avant de mourir.",.9),
 (R,"Pourquoi ne pas les avoir fait lire par votre comptable ?",.5),
 (E,"On ne fait pas lire sa honte par son comptable.",2.0)]),
('premiere',[(N,"Aïcha ouvre la plus ancienne. Sa voix ne tremble presque pas.",.6),
 (S,"[calme, digne] Père. Tu as dit : si tu deviens instituteur, si tu épouses cette femme, tu n'as plus de père. Je suis instituteur. Je l'ai épousée. Nous vivons à Parakou, au Bénin. Je ne te demande rien.",1.2),
 (E,"[sec] Tu vois. Des insultes.",.5),
 (R,"Il dit qu'il ne vous demande rien.",.5),
 (E,"[bas] C'est la pire.",.9),
 (E,"[amer] Instituteur ! Passer sa vie à apprendre à lire aux enfants des autres… Dans ma famille !",2.0)]),
('nuits',[(N,"[calme] Nuit après nuit, les années défilent. Un poste dans un village. Une classe de soixante élèves. Une première paie, ridicule. El Hadj écoute, les yeux fermés.",.8),
 (S,"[ému] Père, j'ai une fille. Elle a ton front. Le front de ceux qui ne cèdent pas. Nous l'avons appelée Rékia… comme ta mère.",1.4),
 (E,"[très bas] Relis.",.6),
 (R,"[doucement] Nous l'avons appelée Rékia. Comme ta mère.",1.0),
 (E,"Encore.",1.4),
 (N,"[à voix basse] Ce soir-là, le courant saute, comme souvent à Niamey. Le bureau est noir. Et pendant deux phrases… Aïcha continue de lire. El Hadj, les yeux fermés, ne remarque rien. Vous, retenez-le.",2.2)]),
('soupcon',[(N,"[amusé] Quelqu'un d'autre a remarqué quelque chose. Hadiza. Une bonne qui sort du bureau de son mari à une heure du matin, cela mérite une enquête.",.6),
 (N,"Elle colle son oreille à la porte. Et elle entend une jeune voix murmurer : « Mon cher père, tu me manques. »",.7),
 (H,"[horrifiée] Elle l'appelle « père » ! À son âge ! Dans MA maison !",1.2),
 (N,"Hadiza n'a pas d'enfant. Si un jour on la remplace, elle repart avec ses bracelets, et rien d'autre. Alors elle prépare sa riposte.",2.0)]),
('derniere',[(N,"[grave] La trente et unième lettre a six ans. C'est la plus courte.",.6),
 (S,"[fatigué] Père. Trente et une lettres. Pas une réponse. J'ai compris. Je n'écrirai plus. Mais ma fille pose des questions. Un jour, elle viendra te les poser elle-même.",1.6),
 (E,"[brisé] Vingt-cinq ans… Je croyais qu'il m'insultait. Il me donnait des nouvelles.",1.2),
 (R,"[bas] Pourquoi ne pas avoir répondu ?",.6),
 (E,"[amer] Avec quoi ? Avec mon pouce ?",2.4)]),
('fouille',[(N,"[suspense] Le lendemain matin, des cris dans la cour. Hadiza a vidé le baluchon de la bonne devant toute la maison. Au milieu des pagnes… une enveloppe.",.8),
 (H,"[triomphante] Voleuse ! Elle vole tes papiers, El Hadj ! Et regarde : un cahier, un stylo ! Elle sait lire ! Elle nous a menti !",1.0),
 (N,"El Hadj prend l'enveloppe. La même écriture que les trente et une autres. Mais celle-ci est neuve.",1.8)]),
('piege',[(H,"[forte] Eh bien, lis-la ! Devant tout le monde ! Qu'on sache ce qu'elle te volait !",.8),
 (N,"[grave] Le comptable s'approche. Le chauffeur. La cuisinière. El Hadj déplie la feuille. Cette fois, dans le bon sens.",.8),
 (N,"[à voix basse] Et il ne se passe rien. Dix secondes. Vingt. Soixante et onze ans de secret tiennent sur une feuille de cahier.",2.6)]),
('par_coeur',[(R,"[nette] Il n'a pas besoin de la lire. Il la connaît. Moi aussi.",1.0),
 (N,"Et la bonne, sans regarder la feuille, les yeux dans les yeux du vieil homme, récite.",.6),
 (S,"[calme] Père. Voici la trente-deuxième lettre. Je ne l'envoie pas par la poste. Le porteur, c'est ma fille. Elle a voulu voir de ses yeux l'homme qui ne répond pas. Si tu tiens cette feuille… c'est qu'elle a jugé que tu la méritais.",2.0),
 (E,"[un souffle] Ton nom. Ton vrai nom.",.8),
 (R,"[émue] Rékia. Comme votre mère.",2.8)]),
('brouillons',[(E,"[bouleversé] Dans le noir… l'autre soir. Tu lisais dans le noir.",.7),
 (R,"Je les connais toutes. Papa gardait les brouillons. C'est dedans que j'ai appris à lire.",1.2),
 (E,"Et tu es venue frotter mes marmites. Sept mois. Pourquoi ?",.7),
 (R,"[doucement] Pour savoir quel homme ne répond pas à son fils pendant vingt-cinq ans. Je pensais trouver un cœur dur.",.8),
 (R,"J'ai trouvé un journal à l'envers.",2.4)]),
('hadiza',[(N,"[amusé] Dans la cour, quelqu'un a besoin de s'asseoir.",.5),
 (H,"[effarée] La petite-fille de la maison ! Sept mois qu'elle récure mes casseroles ! Tu aurais pu prévenir, j'aurais acheté une éponge neuve !",.8),
 (R,"[petit sourire] Elle était très bien, votre éponge, tantie.",.7),
 (H,"[plus bas, inquiète] Et moi ? L'héritière arrive… et moi, je deviens quoi ?",.8),
 (E,"[lent] Toi ? Tu es celle qui l'a engagée. Tu n'as jamais rien fait de mieux dans cette maison.",2.2)]),
('reponse',[(N,"[calme] Le soir, El Hadj dicte sa première réponse.",.5),
 (E,"[coupant] Écris. Salif. Ta fille lave mal les marmites.",.6),
 (R,"[choquée] El Hadj !",.4),
 (E,"Écris. Pourquoi n'es-tu pas venu toi-même ? Vingt-cinq ans… c'est long, pour un timbre.",1.0),
 (R,"[ferme] C'est vous qui l'avez chassé.",.6),
 (E,"[dur] Et c'est lui qui savait écrire.",1.2),
 (R,"[pose le stylo] Je n'écris pas ça.",.8),
 (E,"[un temps] Alors je l'écrirai moi-même. … Montre-moi.",2.6)]),
('un_mot',[(N,"[chaleureux] Il a fallu un mois. Chaque nuit, un grand-père de soixante et onze ans, penché sur un cahier d'écolier, la langue entre les dents. Et une bonne qui disait : « Recommencez, El Hadj. »",1.0),
 (N,"La trente-troisième lettre est partie pour Parakou. Elle ne contenait qu'un seul mot. Écrit gros. De travers.",1.0),
 (N,"[ému] Dans sa classe, un instituteur a ouvert l'enveloppe. Il n'a pas reconnu l'écriture. Évidemment. Il ne l'avait jamais vue. Le mot, c'était : « Viens. »",3.4)]),
('fin',[(N,"[chaleureux] Vingt-cinq ans de silence. La faute du père, qui ne savait pas lire… ou du fils, qui n'est jamais revenu ? Et vous : à qui auriez-vous pardonné ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : plein soleil, une cour ; un cercle d'employés. Au centre, un vieil homme en boubou bleu, une feuille dans les mains ; une femme en voile rose, le bras tendu vers lui. Très gros plan : ses yeux derrière les lunettes dorées, qui ne bougent pas sur les lignes. En bordure du cercle, une jeune bonne, pieds nus, le regarde.
2. **embauche** : Hadiza, assise comme une reine, bracelets qui tintent ; la jeune fille debout, baluchon aux pieds. Derrière elles, sur une étagère, des piles de factures. Hadiza coche une case imaginaire.
3. **journal** : la terrasse, le fleuve au loin. El Hadj en majesté derrière son journal ; on voit les titres, tête en bas. Le torchon d'Aïcha glisse sur la table et fait pivoter la page. Deux regards par-dessus les lunettes dorées.
4. **notice** : une notice dépliée, immense, qu'il tient à bout de bras. Aïcha pose deux comprimés dans sa paume, un par un. Il les avale, digne.
5. **pacte** : le bureau, la nuit ; lui debout, elle près de la porte. Il s'assoit lourdement, retire ses lunettes inutiles. Sur une feuille, il trace sa signature, lentement, comme un dessin d'oiseau.
6. **boite** : la clé du coffre pendue à son cou ; la porte verte s'ouvre sur des liasses, qu'il écarte ; derrière, la boîte à biscuits. Les enveloppes étalées en éventail sur la natte, rangées par année.
7. **premiere** : l'enveloppe la plus jaunie se déchire. Pendant la voix de Salif : une silhouette jeune, valise à la main, franchit le portail de la grande maison, de dos ; le père, plus jeune, lui tourne le dos aussi. Retour : le poing du vieil homme serré sur son chapelet.
8. **nuits** : la pile d'enveloppes ouvertes grandit. En surimpression : une école de village, un tableau noir, un bébé dans un pagne. Gros plan : les paupières fermées d'El Hadj qui tremblent. Puis noir complet : coupure de courant ; on n'entend que la voix ; une allumette, la lampe à pétrole ; la lettre était posée à l'envers sur ses genoux.
9. **soupcon** : un couloir ; Hadiza sur la pointe des pieds, son voile rose coincé dans la porte. Son oreille, énorme, contre le bois. Ses yeux s'agrandissent. Elle compte ses bracelets.
10. **derniere** : la dernière enveloppe, fine. Le vieil homme tend la main, touche l'écriture du bout du doigt sans pouvoir la lire. Il regarde son pouce, taché d'encre à tampon.
11. **fouille** : la cour, plein soleil ; le baluchon retourné, les pagnes par terre ; une enveloppe blanche, un cahier, un stylo. Toute la maisonnée en cercle. La bonne, droite, ne ramasse rien.
12. **piege** : la feuille dans les mains d'El Hadj, les lignes floues, illisibles pour nous aussi. Les visages se rapprochent. Une goutte de sueur sous le bonnet. L'horloge de la cour.
13. **par_coeur** : la bonne fait un pas. Champ-contrechamp serré : deux fronts identiques. Pendant la voix de Salif : une gare routière, un père qui donne une enveloppe à sa fille, un car qui part. Elle dénoue son foulard jaune : les tresses tombent.
14. **brouillons** : souvenir : une petite fille à une table, des feuilles raturées, un doigt qui suit les mots « Père, je… ». Retour : il touche le front de sa petite-fille, puis le sien.
15. **hadiza** : Hadiza s'effondre sur une chaise, s'évente avec le journal (à l'envers). La cuisinière lui tend un verre d'eau. El Hadj pose une main sur son épaule ; elle n'en revient pas.
16. **reponse** : le bureau ; le cahier ouvert ; le stylo qui court, s'arrête, se pose. La main du vieil homme, énorme, prend le stylo comme un outil inconnu.
17. **un_mot** : nuits en accéléré : des lignes de bâtons, de ronds, des lettres tordues, la langue entre les dents. Une enveloppe, un timbre léché avec fierté. Parakou : une classe vide après la sortie, Salif debout près de la fenêtre, la feuille dans les mains ; on voit le mot, énorme, tremblé. Il s'assoit sur un banc d'élève.
18. **fin** : la terrasse de Niamey, le matin. Le journal, à l'endroit. Un doigt suit un titre, syllabe par syllabe. Le fauteuil d'à côté est vide, tourné vers le portail. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
À Niamey, on engage Aïcha comme bonne pour une seule raison : elle dit qu'elle ne sait pas lire. Dans cette maison, il y a trop de papiers. Mais la nuit, le patron la fait venir dans son bureau, ouvre son coffre, et en sort une vieille boîte en fer. Trente et une lettres que personne n'a jamais ouvertes. Pourquoi ?

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Vingt-cinq ans de silence : la faute du père qui ne savait pas lire, ou du fils qui n'est jamais revenu ? Et Salif, à votre avis, il prend le car ?
