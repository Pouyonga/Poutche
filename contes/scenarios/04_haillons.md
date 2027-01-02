# Film 4 : Elle est rentrée de Paris en haillons

Sortie prévue : lundi 11 janvier 2027. Bamako, Mali. Fiction.

## 1. Titre et miniature

**Titre :** Rentrée de Paris en haillons, j'ai dit à ma sœur que c'était un test

**Miniature :** devant un car décoré de ballons, une famille en grands boubous brillants, bouche bée ; au milieu, une femme en jogging gris et tongs, un sac plastique à la main. Texte : « ONZE ANS À PARIS ».

## 2. Le secret

- Oumou n'a jamais eu de salon de coiffure à Paris. Elle tressait dans le salon d'une autre, payée à la tête, sans papiers. Le manteau et la voiture des photos n'étaient pas à elle.
- Un matin, un contrôle. Trois semaines plus tard, on l'a mise dans un avion avec ce qu'elle avait sur le dos.
- Pour ne plus voir la honte dans les yeux de sa famille, elle invente une histoire : « C'est un test, ma vraie valise arrive jeudi. » Il n'y a ni test ni valise.
- Mais la légende de « la Parisienne » n'était pas son seul mensonge : sa mère ajoutait un zéro à chaque transfert, son frère vivait à crédit sur son nom. Ils ont menti ensemble, chacun de son côté de la mer.
- C'est le frère, celui qui l'a cachée à l'aéroport, qui fait arriver une fausse valise, remplie avec les affaires de la famille.

## 3. Les personnages

- **Oumou**, 34 ans, tresseuse. Fière, drôle quand elle a peur, des mains qui bougent tout le temps. Visage ovale, grands yeux fatigués, petite cicatrice au sourcil. Cheveux courts, naturels (elle qui coiffe les autres). Jogging gris trop large, tongs bleues, sac plastique rayé ; à la fin, un boubou indigo simple. Voix : femme, un peu rauque, vive.
- **Seydou**, 38 ans, son frère, agent au service des impôts. Orgueilleux, inquiet du regard des autres, généreux quand personne ne regarde. Grand, joues pleines, fine moustache, front qui brille. Grand boubou en bazin blanc amidonné qui craque quand il marche, montre dorée, babouches jaunes. Voix : homme, grave, pressé.
- **Maman Kadidia**, 62 ans, leur mère, vendeuse de condiments au marché. Parle peu, regarde les pieds des gens avant leur visage. Petite, très droite, rides en éventail, une dent en or. Foulard blanc, boubou vert bouteille, chapelet au poignet. Voix : vieille femme, lente, basse.
- **Djénéba**, 19 ans, la petite sœur, lycéenne. Tendre, curieuse, incapable de garder un secret. Visage fin, appareil dentaire, longues tresses avec des perles jaunes. Tee-shirt rose, jupe en pagne, téléphone collé à la main. Voix : jeune fille, rapide, aiguë.
- **Tanti Sira**, 55 ans, griotte du quartier (muette dans le texte : on l'entend seulement chanter, sans paroles). Énorme collier d'ambre, boubou doré, éventail.

## 4. Les lieux et les accessoires

Lieux :
1. Le parvis de l'aéroport de Bamako : porte des arrivées, parking, un car loué décoré.
2. La cour familiale : murs ocre, manguier, natte, fourneau à thé, robinet.
3. Le débarras où dort Oumou : sacs de riz, natte, ampoule nue.
4. La chambre de la mère : lit en fer, malle en bois.
5. La rue devant le portail : voisins, taxi jaune.
6. Le souvenir de Paris : une rue de salons de coiffure sous la pluie (deux ou trois images fixes).

Accessoires : le sac plastique rayé ; le jogging gris ; les photos de Paris (manteau de fourrure, voiture rouge, vitrine) ; le téléphone de Djénéba ; les listes de cadeaux ; la grande valise rouge à roulettes ; le bazin de mariage de la mère ; la montre dorée de Seydou ; un flacon de parfum à moitié vide ; un foulard violet ; trois petits verres à thé.

## 5. Le texte

```python
# « Elle est rentrée de Paris en haillons » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,O,S,K,D='CONTEUR','OUMOU','SEYDOU','KADIDIA','DJENEBA'
TXT=[
('accroche',[(N,"[grave] Aéroport de Bamako. Un car loué. Douze personnes en habits de fête. Une griotte payée d'avance.",.5),
 (N,"La porte s'ouvre. Oumou sort. Un jogging gris, des tongs… et un sac plastique.",.7),
 (N,"La griotte s'arrête au milieu d'une note.",.6),
 (S,"[entre ses dents] Monte dans le car. Vite. Avant que quelqu'un te voie.",2.6)]),
('legende',[(N,"[calme] Oumou est partie il y a onze ans. Depuis, tout le quartier connaît sa vie par cœur. Son salon de coiffure à Paris. Son manteau de fourrure. Sa voiture rouge.",.7),
 (N,"Chaque mois, un transfert. Chaque mois, une photo. Et chaque mois, sa mère traverse le marché un peu plus lentement, pour que tout le monde ait le temps de demander des nouvelles.",1.5)]),
('car',[(N,"Dans le car, personne ne parle. Les ballons se dégonflent tout seuls.",.6),
 (S,"[tendu] Et tes valises ?",.4),(O,"[bas] Elles arrivent.",.4),(S,"Quand ?",.4),(O,"[après un temps] Jeudi.",.7),
 (S,"[sec] Et ton manteau ? Ta voiture ?",.4),(O,"[bas] On ne met pas une voiture dans un avion, Seydou.",.9),
 (N,"[amusé] Au fond, la griotte calcule. Elle a chanté la moitié de la chanson. Elle réclame la moitié du prix.",1.6)]),
('cour',[(N,"Devant la maison, les voisins attendent la Parisienne. Seydou fait entrer sa sœur par la porte de derrière, et l'installe dans le débarras, entre deux sacs de riz.",.7),
 (N,"Sa mère, Maman Kadidia, ne lui regarde que les pieds.",.6),
 (K,"[lente] Tu as maigri.",.6),(O,"[la gorge serrée] Maman…",.5),
 (K,"Mange. On parle mieux le ventre plein. Et ce soir, on ne parle pas.",.8),
 (D,"[chuchote] Grande sœur… c'est vrai, la voiture rouge ?",.4),(O,"[fatiguée] Demain, Djénéba.",1.8)]),
('test',[(N,"[à voix basse] La nuit, Djénéba, la petite sœur, lui apporte un pagne. Elle a dix-neuf ans, et des yeux qui posent toutes les questions.",.6),
 (O,"[bas] Tu sais garder un secret ?",.4),
 (D,"[vexée] Moi ? Je suis une tombe.",.6),
 (O,"[vite] C'est un test. Je veux savoir qui m'aime sans mon argent. Ma vraie valise arrive jeudi.",.7),
 (D,"[émerveillée] Je le savais ! Je le savais !",.8),
 (N,"[amusé] Djénéba était une tombe. Une tombe… avec un téléphone.",1.8)]),
('rumeur',[(N,"Au matin, tout Bamako le sait. Et la maison change de visage.",.5),
 (D,"[gênée] Je l'ai dit seulement à Awa. Et Awa… seulement à sa mère.",.4),(O,"[soupir] Et sa mère ?",.3),(D,"Elle vend au grand marché.",.9),
 (N,"Une tante apporte un poulet. Un voisin veuf apporte ses compliments. Et Seydou donne sa propre chambre.",.6),
 (S,"[chaleureux, faux] Quelle leçon ! Revenir en tongs, quand on est riche ! Moi, j'ai toujours su que c'était un test.",.5),
 (O,"[sèche] À l'aéroport, tu m'as cachée sous une bâche.",.5),
 (S,"[digne] C'était pour le soleil.",1.8)]),
('mere',[(N,"[calme] Une seule personne ne change pas. Maman Kadidia. La même assiette que la veille. Le même silence.",.6),
 (N,"Elle lave le jogging gris à la main. Elle le plie comme on plie un habit de fête.",.7),
 (K,"[doucement] À Paris… tu avais froid ?",.7),
 (O,"[surprise] Parfois.",.6),
 (K,"[bas] Sur les photos, tu souriais toujours. Personne ne sourit toujours.",2.0)]),
('listes',[(N,"[amusé] Mercredi, chacun prépare sa liste. Une tante veut du tissu. Djénéba, un téléphone. Seydou, une montre… qu'il a déjà choisie.",.7),
 (D,"[vite] Moi, je veux seulement un téléphone. Avec trois caméras. Mais seulement si tu veux.",.7),
 (S,"[bas, pressé] Jeudi, ma future belle-famille vient voir arriver la valise. Mon mariage se joue là-dessus, Oumou. Tu comprends ?",.6),
 (O,"[très bas] Oui. Je comprends.",.6),
 (N,"[grave] Elle comprend très bien. C'est pour ça qu'elle ne dort plus.",1.8)]),
('jeudi',[(N,"Jeudi. On sort les chaises. On prépare le thé. On guette chaque taxi.",.6),
 (N,"À midi, rien. À seize heures, rien.",.6),
 (S,"[nerveux, bas] Ma belle-mère a déjà bu trois thés. Elle regarde la porte.",.6),
 (D,"[inquiète] Elle vient par quel avion, ta valise ?",.5),
 (O,"[faible] Par… le suivant.",.8),
 (N,"[grave] À dix-huit heures, la cour était pleine. À vingt heures, il ne restait que les chaises.",2.4)]),
('aveu',[(N,"[à voix basse] Cette nuit-là, Oumou frappe à la chambre de sa mère. Seydou est déjà là.",.6),
 (O,"[d'un trait] Il n'y a pas de valise. Il n'y a pas de test.",1.2),
 (O,"[bas] Je n'ai jamais eu de salon. Je tressais dans celui d'une autre, payée à la tête. Le manteau était à une cliente. La voiture, à un inconnu. Je n'avais pas de papiers.",.8),
 (O,"Un matin, un contrôle. Trois semaines après, un avion. Avec ce que j'avais sur le dos.",.8),
 (D,"[petite voix, derrière la porte] Alors… le test ?",.5),
 (O,"[brisée] Je l'ai inventé pour toi. Je ne voulais pas que tu me regardes comme Seydou, à l'aéroport.",2.4)]),
('zero',[(S,"[en colère] Onze ans ! Tu nous as menti onze ans ! Et l'argent, chaque mois ? Trois cent mille francs, ça venait d'où ?",.6),
 (O,"[perdue] Trois cent mille ? J'envoyais trente mille. Parfois vingt.",1.0),
 (N,"[grave] Le silence change de côté. Tous les regards vont vers la mère.",1.4),
 (K,"[calme] J'ai ajouté un zéro.",1.6),
 (S,"[abasourdi] Maman ! Tu as menti à tout le marché ?",.4),(K,"[digne] Je n'ai pas menti. J'ai arrondi.",1.4),
 (K,"[lente] Au marché, les autres avaient un fils au Canada, une fille en Italie. Toi, tu m'envoyais trente mille et une photo. Alors… j'ai fait parler la photo.",.8),
 (O,"[stupéfaite] Le manteau…",.4),
 (K,"[fière] J'ai dit que c'était du vison.",.5),
 (O,"Maman. C'était du polyester.",1.6)]),
('credit',[(K,"[sèche] Et toi, Seydou. Ta moto. Ta fiancée. Ton crédit chez le boutiquier. Tu les as eus sur quel nom ?",.7),
 (S,"[bas, honteux] Sur le sien. Je suis le frère de la Parisienne.",1.2),
 (N,"[ému] Oumou les regarde, l'un après l'autre. Pendant onze ans, elle a cru porter ce mensonge toute seule.",.7),
 (K,"Tu as menti de là-bas. Nous, on a menti d'ici. Cette Parisienne, ma fille… on l'a fabriquée à trois.",2.6)]),
('choix',[(O,"[fatiguée] Demain, je dis la vérité au quartier. Je n'en peux plus.",.6),
 (S,"[vif] La vérité ? À ceux qui nous font crédit depuis onze ans sur ton nom ?",.6),
 (O,"[en colère] Tu veux que je mente jusqu'à ma mort ?",.5),
 (S,"[bas] Je veux que maman puisse encore traverser le marché.",1.0),
 (S,"[plus bas] À l'aéroport, j'ai eu honte. Pas de toi. De moi. J'avais tout promis à tout le monde.",1.4),
 (N,"Maman Kadidia ne dit rien. Elle rentre dans sa chambre. On entend le couvercle d'une malle.",2.2)]),
('valise',[(N,"[suspense] Samedi matin. Un klaxon. Un taxi jaune remonte la rue, au pas. Sur le toit, une valise rouge, énorme. Et debout à la portière, en grand boubou blanc… Seydou.",.8),
 (S,"[fort, pour toute la rue] La valise de Paris ! L'aéroport l'avait perdue ! Venez voir !",1.2),
 (N,"Toute la rue accourt. Oumou ne bouge plus.",.5),
 (S,"[tout bas, en passant] Ouvre. Et distribue. Ne regarde pas trop.",2.0)]),
('distribution',[(N,"[à voix basse] Elle ouvre. Et elle reconnaît tout.",.8),
 (N,"Le bazin de mariage de sa mère. Le parfum de Djénéba, à moitié vide. Du thé, du savon. Et tout au fond… la montre de Seydou.",1.0),
 (N,"[ému] Alors Oumou distribue. Le thé aux voisins. Le bazin à la future belle-mère. La montre au futur beau-père.",.7),
 (N,"[amusé] Une tante reçoit un foulard violet. Le sien. Prêté à Kadidia l'an dernier. Elle le reconnaît. Elle le respire. Et elle dit seulement :",.5),
 (D,"[imitant la tante, émue] Merci. Ça vient de loin.",1.4),
 (N,"Et la griotte, enfin, chante l'autre moitié de la chanson.",2.4)]),
('soir',[(N,"[calme] Le soir, la valise est vide. Seydou regarde son poignet nu.",.6),
 (O,"[bas] Ta montre…",.4),(S,"[bourru] Elle retardait.",1.2),
 (D,"[fière] Le parfum, c'était mon idée.",.4),(O,"Il était à moitié vide.",.4),(D,"C'est Paris. Là-bas, tout est cher.",1.2),
 (O,"Maman… et maintenant ? Je n'ai plus rien.",.6),
 (K,"[lente] Tu as dix doigts. Ils ont tressé la moitié de Paris. Lundi, ils tressent Bamako.",2.0),
 (N,"[chaleureux] Lundi, devant le portail, il y avait un tabouret, un peigne, et la valise rouge, retournée, en guise de comptoir. Dessus, Djénéba avait peint trois mots : Oumou. Coiffure. Paris.",1.2),
 (N,"La première cliente s'est assise. Oumou a regardé l'enseigne. Elle a hésité… et elle n'a rien effacé.",3.2)]),
('fin',[(N,"[chaleureux] Une fille qui ment de loin. Une famille qui ment de près. Et tout un quartier qui remercie. Fallait-il dire la vérité ? Vous… qu'auriez-vous fait ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : les portes vitrées s'ouvrent ; plan au ras du sol sur des tongs bleues, puis le sac plastique, puis le visage d'Oumou. En face : douze bouches ouvertes, la griotte figée, éventail en l'air. Seydou jette une bâche du car sur les épaules de sa sœur.
2. **legende** : trois photos glissent sur l'écran : vitrine de salon, manteau de fourrure, voiture rouge. La mère traverse le marché au ralenti, les vendeuses se retournent.
3. **car** : intérieur du car ; un ballon se dégonfle en sifflant. Au fond, la griotte compte sur ses doigts et tend la paume.
4. **cour** : par la grande porte, des voisins sur la pointe des pieds ; par la petite, Oumou, courbée. Le débarras ; une assiette fumante posée sur un sac de riz. Le regard de la mère reste sur les tongs.
5. **test** : lumière de lampe ; deux sœurs sur la natte. Le téléphone de Djénéba s'allume dans sa main ; son pouce part tout seul.
6. **rumeur** : les messages volent de toit en toit comme des oiseaux. Défilé : un poulet, un bouquet, Seydou portant son propre matelas hors de sa chambre.
7. **mere** : les mains de la mère frottent le jogging dans une bassine, l'étendent, le plient en quatre, bien à plat. Derrière elle, au mur, la photo d'Oumou souriante.
8. **listes** : des listes écrites sur des bouts de carton, de plus en plus longues. Seydou montre une montre sur son téléphone. Oumou, les yeux ouverts dans le noir.
9. **jeudi** : les chaises en cercle ; le thé qui coule de haut ; chaque taxi fait tourner toutes les têtes. Le soleil traverse la cour ; les chaises se vident une à une.
10. **aveu** : la chambre ; la mère assise sur le lit. Images fixes de Paris sous la pluie : Oumou tresse debout, de dos ; un manteau rendu à une cliente ; un quai de métro, deux uniformes vus de loin. L'œil de Djénéba dans la fente de la porte.
11. **zero** : un reçu de transfert : 30 000. La main de la mère ajoute un zéro dans l'air. Au marché, elle montre la photo du manteau à dix vendeuses.
12. **credit** : le cahier de crédit du boutiquier, la page « Seydou, frère de la Parisienne ». Les trois visages, très près, éclairés par la même lampe.
13. **choix** : Oumou debout, Seydou assis, tête basse. La mère sort sans un mot ; dans l'ombre de sa chambre, le couvercle d'une malle se soulève.
14. **valise** : la rue ; le taxi jaune avance comme un char de fête, la valise rouge attachée sur le toit. Seydou, debout à la portière, salue comme un ministre. Les enfants courent.
15. **distribution** : le couvercle s'ouvre : vu d'au-dessus, les objets de la maison, rangés comme des cadeaux. Les mains d'Oumou donnent, une à une. La tante porte le foulard à son nez, ferme les yeux. La griotte lève les bras.
16. **soir** : la valise vide, ouverte ; le poignet nu de Seydou, la marque claire de la montre. Puis lundi : la valise retournée devant le portail, les trois mots peints, un tabouret. Les doigts d'Oumou commencent une tresse.
17. **fin** : plan large sur la rue : la file de clientes s'allonge. Le pinceau est resté posé sur la valise. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
À l'aéroport de Bamako, toute une famille attend « la Parisienne » avec un car loué et une griotte. Elle sort en jogging et en tongs, un sac plastique à la main. À sa petite sœur, elle jure que c'est un test et que sa vraie valise arrive jeudi. Jeudi, la cour est pleine. Et la valise n'arrive pas.

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Fallait-il dire la vérité au quartier, ou faire arriver la valise ? Et vous, à la place d'Oumou, vous effacez « Paris » sur l'enseigne ?
