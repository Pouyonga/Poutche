# Film 14 : Elle avait honte de sa mère, vendeuse de beignets

Sortie prévue : dimanche 31 janvier 2027. Kinshasa, République démocratique du Congo. Fiction.

## 1. Titre et miniature

**Titre :** J'achetais des beignets à ma mère sans lui dire bonjour

**Miniature :** devant la façade vitrée d'une banque, une jeune femme en tailleur gris, la tête détournée, tend un billet du bout des doigts à une vendeuse de beignets au grand sourire, qui lui tend un cornet de papier. Texte : « MADEMOISELLE ».

## 2. Le secret

- Ruth, caissière dans une banque de la Gombe, a fait promettre à sa mère de ne jamais dire qu'elles se connaissent. Aux collègues, elle raconte que sa mère vit à Bruxelles. Maman Mado a accepté, puis elle a installé son étal de beignets juste en face de la banque.
- Mado emballe ses beignets dans les vieux papiers que le gardien de la banque lui vend au kilo. Elle lit tout ce qu'elle emballe. Et depuis trois ans, elle met de côté chaque feuille qui porte l'écriture de sa fille : c'est tout ce qu'elle a d'elle.
- Six mille dollars disparaissent du guichet de Ruth. Le voleur est le chef d'agence, Monsieur Kabongo, l'homme aimable qui l'avait toujours défendue. Il l'a choisie parce qu'elle n'avait « personne » à Kinshasa.
- Les vrais bordereaux, contresignés par lui, ont fini dans la corbeille, donc dans les cornets de Mado. La preuve est grasse, mais elle est là.
- Devant l'inspecteur, Mado tient sa promesse : elle ne dit pas qu'elle est la mère. C'est Ruth qui doit le dire, devant toute la banque.

## 3. Les personnages

- **Ruth**, 27 ans, caissière au guichet numéro 1. Travailleuse, raide, terrifiée à l'idée de « sentir l'huile ». Visage fin, menton pointu, regard qui fuit vers le bas. Perruque lisse au carré, rouge à lèvres discret. Tailleur gris clair, chemisier blanc, escarpins noirs, badge ; le samedi : jean, tee-shirt, un pagne noué par-dessus. Voix : jeune femme, sèche, rapide, qui se défait peu à peu.
- **Maman Mado**, 55 ans, vendeuse de mikate (beignets). Gaie, fine, patiente comme un trottoir ; elle a de la fierté et n'en parle jamais. Ronde, joues luisantes, rides de rire, une brûlure ancienne sur l'avant-bras. Foulard en pagne rose et bleu noué haut, blouse à fleurs, pagne assorti, sandales. Voix : femme mûre, chaleureuse, malicieuse, qui peut devenir très calme.
- **Monsieur Kabongo**, 50 ans, chef d'agence. Courtois, paternel, élégant jusqu'au vertige ; il se ruine pour le mariage de sa fille. Grand, fine moustache, tempes grises, sourire de publicité. Costume bleu roi cintré, pochette jaune, chaussures bicolores toujours neuves, montre large. Voix : homme, grave, onctueuse, lente.
- **Trésor**, 30 ans, caissier au guichet 2. Ambitieux, bavard, gourmand, pas méchant. Petit, rond, lunettes carrées, cravate trop courte. Chemise rose, pantalon noir, toujours un beignet à la main. Voix : homme jeune, aiguë, rapide.
- **Papa Nestor**, le gardien (muet) : uniforme beige, béret, sac de vieux papiers sur l'épaule. **L'inspecteur** du siège (muet) : costume noir, mallette, visage fermé.

## 4. Les lieux et les accessoires

Lieux :
1. Le trottoir devant la banque, à l'aube : l'étal de Mado (bassine d'huile sur un brasero, cuvette de pâte, tabouret, parasol), la façade vitrée en face, les taxis jaunes.
2. La salle des guichets : comptoir en bois, vitres, guichets numérotés, horloge, plante verte.
3. Le bureau du chef d'agence : fauteuil en cuir, diplômes au mur, une photo de sa fille en robe de fiançailles.
4. La chambre de Mado, dans une parcelle : lit, rideau, un grand sac de papiers sous le lit.
5. La salle de réunion, le jour de l'inspection.

Accessoires : les cornets de papier gras ; le sac de vieux papiers de Papa Nestor ; trois bordereaux tachés d'huile, avec deux signatures ; les billets neufs de Kabongo ; ses chaussures bicolores ; la louche à beignets ; le badge de Ruth ; une pièce de deux cents francs ; la cuvette de pâte.

## 5. Le texte

```python
# « Elle avait honte de sa mère, vendeuse de beignets » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,R,M,K,T='CONTEUR','RUTH','MADO','KABONGO','TRESOR'
TXT=[
('accroche',[(N,"[grave] Kinshasa, sept heures du matin. Devant une banque, une jeune femme en tailleur achète deux beignets.",.6),
 (M,"[aimable] Deux cents francs, mademoiselle.",.5),
 (R,"[froide] Gardez la monnaie, madame.",.8),
 (N,"Elles ne se regardent pas. Cette vendeuse est sa mère. Et c'est la fille qui a exigé d'être appelée mademoiselle.",2.8)]),
('huile',[(N,"[calme] Ruth a grandi dans l'odeur de l'huile chaude. À l'école, on l'appelait Mikate. Le nom des beignets. Elle s'est juré qu'un jour, plus personne ne sentirait la friture sur ses vêtements.",.8),
 (N,"Aujourd'hui, elle est caissière au guichet numéro un, dans une banque de la Gombe. Et quand on lui demande des nouvelles de sa famille, elle a une réponse toute prête.",.6),
 (R,"[légère] Ma mère ? Elle vit à Bruxelles.",.5),
 (T,"[gourmand] À Bruxelles ! Tu nous rapporteras des chocolats ?",.5),
 (R,"Bien sûr, Trésor.",1.8)]),
('pacte',[(N,"Il y a trois ans, le jour de son embauche, Ruth a posé une condition à sa mère.",.5),
 (R,"[tendue] Maman. Là-bas, personne ne doit savoir. Jamais. Promets.",.8),
 (M,"[après un long temps] Je promets. Mais personne ne m'empêchera de vendre où je veux.",1.0),
 (N,"[amusé] Une semaine plus tard, Maman Mado installait son brasero, son tabouret et son parasol… juste en face de la banque.",.7),
 (R,"[furieuse, bas] Tu le fais exprès !",.4),
 (M,"[innocente] C'est le meilleur trottoir de Kinshasa. Un banquier, à sept heures, ça a faim.",2.0)]),
('clients',[(N,"Depuis, toute la banque mange chez Maman Mado. À commencer par le chef d'agence, Monsieur Kabongo. Quatre beignets chaque matin, et des chaussures qui brillent plus que le soleil.",.7),
 (K,"[onctueux] Maman Mado, vous êtes la meilleure actionnaire de cette maison.",.7),
 (T,"[la bouche pleine] Ruth, pourquoi tu ne la salues jamais, cette maman ? Elle est tellement gentille.",.6),
 (R,"[sèche] Je ne bavarde pas avec les vendeuses.",.8),
 (N,"[à voix basse] De l'autre côté de la rue, Maman Mado a très bien entendu. Elle retourne ses beignets. Un par un.",2.2)]),
('papier',[(N,"[amusé] Il faut parler du papier. Maman Mado emballe ses beignets dans de vieilles feuilles. C'est Papa Nestor, le gardien de la banque, qui lui vend la corbeille au kilo.",.7),
 (M,"[gaie] Je lis tout ce que j'emballe. C'est mon journal. Le monsieur du troisième a encore un découvert : je lui mets un beignet de plus.",1.0),
 (N,"Retenez bien ce papier gras. Ruth le déteste. Elle le jette toujours avant d'entrer.",2.0)]),
('trou',[(N,"[grave] Un lundi, tout s'arrête. Contrôle de caisse. Au guichet numéro un, il manque six mille dollars.",.8),
 (N,"Trois clients ont bien déposé leur argent. Ils ont leur reçu. Mais dans les comptes, il n'y a aucune trace. Et sur les reçus… le code de Ruth.",.8),
 (K,"[peiné] Mademoiselle Ruth. Je vous ai toujours défendue. Mais les chiffres sont têtus. Vous êtes suspendue. L'inspecteur du siège vient vendredi.",1.0),
 (R,"[affolée] Monsieur, je n'ai rien pris ! Je le jure !",.6),
 (K,"[doux] Je veux vous croire, mon enfant.",2.0)]),
('tresor',[(N,"Le jour même, Trésor s'installe au guichet numéro un. Il essuie la vitre. Il sourit.",.6),
 (R,"[bas, en colère] C'est toi. Tu veux ma place depuis trois ans.",.6),
 (T,"[vexé] Moi ? Je veux ta place, Ruth. Pas ta prison.",.8),
 (T,"[plus bas] Et puis, entre nous… si j'avais six mille dollars, je ne serais pas revenu travailler ce matin.",2.0)]),
('personne',[(N,"Avant qu'elle parte, Monsieur Kabongo la raccompagne jusqu'à la porte. Très doux. Très paternel.",.6),
 (K,"Vous avez de la famille à prévenir, ici, à Kinshasa ?",.6),
 (R,"[la gorge serrée] Ma mère est à Bruxelles.",.6),
 (K,"[lent] Donc… personne. C'est bien triste.",1.0),
 (N,"[à voix basse] Il dit : c'est triste. Et il lisse sa pochette jaune. Retenez aussi ce geste.",2.4)]),
('traversee',[(N,"[calme] Le soir tombe sur la Gombe. Ruth reste longtemps debout, sur son trottoir. Puis, pour la première fois en trois ans… elle traverse la rue.",1.0),
 (M,"[neutre] Deux cents francs, mademoiselle.",.8),
 (R,"[craque] Maman…",.8),
 (M,"Ici, c'est madame.",1.2),
 (M,"[plus douce] Assieds-toi. Mange. On ne pleure pas le ventre vide : ça donne des gaz.",2.2)]),
('ecriture',[(R,"[entre deux sanglots] Ils disent que j'ai volé…",.5),
 (M,"[calme] Six mille dollars. Guichet un. Les bordereaux de mardi, mercredi et jeudi.",1.2),
 (R,"[stupéfaite] Comment tu sais ça ?",.5),
 (M,"Je les ai emballés.",1.4),
 (N,"Sous son lit, Maman Mado garde un grand sac. Trois ans de papiers. Tous du guichet numéro un.",.8),
 (R,"[perdue] Pourquoi tu gardes ça ?",.6),
 (M,"[simplement] Tu ne viens plus à la maison. Tu ne m'écris pas. C'est la seule chose que j'ai de toi. Ton écriture… et ton tampon.",2.8)]),
('signature',[(N,"[suspense] Sur le lit, elle étale trois feuilles tachées d'huile. Les vrais bordereaux. Ceux qu'on a jetés.",.7),
 (M,"Regarde en bas. Ta signature. Et à côté, une autre : « Reçu en caisse centrale. » Cet argent, ma fille, tu l'as bien remis. Quelqu'un l'a bien pris.",1.2),
 (R,"[un souffle] Monsieur Kabongo…",1.0),
 (M,"Depuis deux mois, il me paie avec des billets tout neufs. Il ne mange plus que deux beignets. Et il change de chaussures chaque semaine.",.8),
 (M,"[malicieuse] Un homme qui a des billets neufs et plus d'appétit… il a un souci, ou il a un secret. Lui, il a les deux : il marie sa fille en décembre.",2.4)]),
('depot',[(N,"[grave] Vendredi. L'inspecteur du siège est là. Dans la salle de réunion, on s'apprête à signer le renvoi de Ruth.",.6),
 (N,"Et pour la première fois de sa vie, Maman Mado entre dans la banque. Avec son tablier. Avec son odeur.",.8),
 (M,"[tranquille] Bonjour. Je viens faire un dépôt.",.8),
 (N,"Elle pose trois feuilles grasses sur la table.",.8),
 (K,"[rire forcé] Enfin, voyons ! Cette dame vend des beignets ! Elle ne sait pas de quoi elle parle !",.7),
 (M,"[très calme] Je sais lire, Monsieur Kabongo. Surtout votre signature. Je l'ai sous les doigts tous les matins.",2.4)]),
('question',[(N,"[suspense] L'inspecteur examine les feuilles. Puis il pose la seule question qui compte. Pourquoi une vendeuse garderait-elle, pendant trois ans, les papiers de ce guichet-là ?",1.0),
 (N,"Maman Mado regarde sa fille. Elle a promis.",1.2),
 (M,"[lente] Parce que… j'aime bien cette écriture.",1.4),
 (K,"[triomphant] Vous voyez ! Elles se connaissent ! C'est une complice !",1.6)]),
('aveu',[(N,"[à voix basse] Ruth peut se taire. Garder Bruxelles. Et tout perdre. Elle se lève.",1.2),
 (R,"[la voix qui tremble] Elle garde mes papiers… parce que c'est ma mère.",1.8),
 (R,"[plus fort] Ma mère ne vit pas à Bruxelles. Elle vit en face. Depuis trois ans. Et depuis trois ans, je lui achète deux beignets sans lui dire bonjour.",2.0),
 (T,"[abasourdi] Mais alors… les chocolats ?",1.4),
 (M,"[à Kabongo, calme] Vous avez choisi celle qui n'avait personne. Vous avez mal regardé le trottoir.",2.6)]),
('kabongo',[(N,"Monsieur Kabongo ne nie pas longtemps. Il s'assoit. Il regarde ses belles chaussures.",.8),
 (K,"[brisé, digne] Ma fille se marie en décembre. Quatre cents invités. À Kinshasa, monsieur l'inspecteur… on ne marie pas sa fille à moitié.",2.6)]),
('lendemain',[(N,"[calme] Lundi matin, Ruth a retrouvé son guichet. À sept heures, devant tous ses collègues, elle traverse la rue.",.7),
 (R,"[claire] Bonjour, maman.",.8),
 (M,"[aimable] Bonjour, mademoiselle. Deux cents francs.",1.2),
 (R,"[blessée] Maman… j'ai dit la vérité. Devant tout le monde.",.7),
 (M,"[douce, sans sourire] Oui. Le jour où tu en as eu besoin.",1.6),
 (M,"Ici, tout le monde paie. Surtout ma fille.",2.4)]),
('samedi',[(N,"[chaleureux] Ruth a payé. Elle n'a rien répondu. Mais le samedi, à cinq heures du matin, quelqu'un est arrivé au brasero, en jean, un pagne noué sur les hanches. Elle a plongé les mains dans la pâte.",1.0),
 (M,"[bourrue] Tu les fais trop gros.",.5),
 (R,"[petit sourire] Comme ça, ils en auront pour leur argent.",1.2),
 (N,"[ému] Maman Mado a goûté le premier beignet de sa fille. Elle a froncé les sourcils. Elle a mâché longtemps. Et puis, sans un mot… elle lui a tendu la louche.",3.4)]),
('fin',[(N,"[chaleureux] Trois ans à dire « mademoiselle » à sa propre fille. Une mère doit-elle tout accepter ? Et vous… à la place de Maman Mado, auriez-vous traversé la rue ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : l'aube sur la Gombe ; l'huile qui frémit, des beignets dorés. Une main aux ongles vernis tend un billet du bout des doigts ; une main brûlée tend un cornet. Deux visages de profil qui s'évitent ; le même menton pointu.
2. **huile** : souvenir : une petite fille en uniforme, des enfants qui se bouchent le nez en riant. Aujourd'hui : Ruth vaporise du parfum sur sa veste avant d'entrer ; le guichet 1 ; Trésor, penché par-dessus la vitre, un beignet à la main.
3. **pacte** : une chambre ; Ruth, son contrat à la main, debout ; Mado, assise, regarde ses mains. Puis le trottoir : Mado plante son parasol exactement dans l'axe de la porte de la banque, recule pour vérifier, le déplace de dix centimètres.
4. **clients** : la file devant l'étal : cravates, badges, tailleurs. Kabongo arrive comme un prince, salue, repart avec quatre beignets ; gros plan sur ses chaussures bicolores. Ruth passe tête baissée. Mado retourne ses beignets, un peu trop fort.
5. **papier** : Papa Nestor vide un sac de vieux papiers près de l'étal, empoche un billet. Mado roule un cornet en lisant la feuille, hoche la tête, ajoute un beignet. Ruth, devant la porte vitrée, jette son cornet gras dans la poubelle sans le regarder.
6. **trou** : la salle des guichets, figée. Un tiroir-caisse ouvert, des liasses recomptées. Trois clients brandissent leurs reçus. Kabongo, une main sur l'épaule de Ruth, l'autre sur le dossier.
7. **tresor** : Trésor pose son gobelet au guichet 1, souffle sur la vitre, l'essuie avec sa cravate. Ruth, un carton dans les bras ; il retourne les poches de son pantalon pour montrer qu'elles sont vides.
8. **personne** : la porte vitrée ; Kabongo la tient ouverte, galant. Gros plan : ses doigts lissent la pochette jaune. Dans la vitre, derrière eux, le reflet du parasol de Mado.
9. **traversee** : la rue au crépuscule, les phares des taxis. Les escarpins de Ruth quittent le trottoir, hésitent sur la chaussée, arrivent devant le brasero. Elle s'assoit sur le petit tabouret, les genoux plus hauts que le comptoir. Un beignet dans un cornet.
10. **ecriture** : la chambre de Mado ; elle tire de sous le lit un sac énorme ; des centaines de feuilles lissées à la main, rangées par mois. Ruth en prend une : son propre tampon, sa propre écriture, une tache d'huile en forme de cœur.
11. **signature** : trois feuilles sur le couvre-lit ; le doigt de Mado sous deux signatures. En petites images : un billet neuf qui craque, deux beignets au lieu de quatre, des chaussures différentes chaque lundi, la photo de la fille en robe de fiançailles.
12. **depot** : la porte vitrée s'ouvre sur un tablier fleuri ; toutes les têtes se tournent ; Papa Nestor ôte son béret. Les feuilles grasses glissent sur la table vernie. Le sourire de Kabongo se fige.
13. **question** : l'inspecteur lève une feuille à la lumière. Plan serré sur Mado, puis sur Ruth, puis sur Mado : elle serre les lèvres. Kabongo se lève, doigt tendu.
14. **aveu** : Ruth se lève ; sa chaise tombe. Elle décroche son badge et le pose sur la table. Par la fenêtre derrière elle, le parasol. Trésor, la bouche ouverte. Mado, droite, les mains croisées sur son tablier.
15. **kabongo** : Kabongo s'assoit lentement, défait sa pochette, s'éponge le front avec. Ses chaussures, sous la table, l'une sur l'autre. Au mur de son bureau, la photo de sa fille.
16. **lendemain** : le trottoir, le matin ; toute la banque regarde par la vitre. Ruth traverse, tête haute. La main de Mado reste tendue, paume ouverte ; une pièce y tombe. Ruth repart avec son cornet ; cette fois, elle ne le jette pas.
17. **samedi** : nuit finissante ; le brasero qu'on allume ; une silhouette en jean noue un pagne, enfonce ses mains dans la cuvette de pâte. Des beignets énormes, de travers. Mado croque, mâche, les sourcils froncés. La louche passe d'une main brûlée à une main vernie.
18. **fin** : plan large : le parasol, deux femmes de dos côte à côte, la banque en face, encore fermée ; le premier client arrive. Noir.

## 7. Description YouTube et commentaire épinglé

**Description :**
À Kinshasa, Ruth est caissière dans une banque. Chaque matin, elle achète deux beignets à la vendeuse d'en face, sans la regarder. Cette vendeuse est sa mère, et personne ne doit le savoir. Le jour où six mille dollars disparaissent de son guichet, une seule personne détient la preuve. Elle est écrite sur du papier gras.

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Maman Mado a-t-elle raison de faire encore payer sa fille ? Et vous, à sa place, vous auriez traversé la rue pour la sauver ?
