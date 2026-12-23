import json
P=[
("[dramatic] Dix-huit millions six cent mille euros. C'est ce qu'un groupe français a payé, en mars deux mille vingt-six, pour reprendre Brandt, Vedette, Sauter et De Dietrich. Dans le lot : aucune usine. Et aucun salarié.",.5),
("Camaïeu ? Même histoire. Son repreneur l'a dit lui-même : on n'a racheté que le nom. Pas les magasins. Sans les équipes.",.5),
("Et Thomson ? Vous avez peut-être une télé à ce nom, dans votre salon. La marque appartient aujourd'hui à une société américaine, qui la loue à d'autres.",.5),
("[curious] Alors, qui se cache vraiment derrière ces noms ? Et pourquoi payer des millions pour la marque d'une entreprise qui a coulé ?",.5),
("Pour ses usines ? Pour ses stocks ? Pour ses magasins ? On a ouvert les documents. Et la réponse parle de vous, beaucoup plus que d'elles.",1.0),
# contexte
("Repensez à la cuisine de vos parents. La machine à laver Vedette. Le four Sauter. La télé Thomson, dans le salon. Ces noms, vous ne les avez pas choisis. Vous avez grandi avec.",.5),
("Thomson est né à Paris, en mille huit cent quatre-vingt-treize. Vedette a présenté sa première machine à laver en mille neuf cent quarante-sept. Et pendant vingt-six ans, Thomson et Brandt ont même fait partie du même groupe : Thomson-Brandt.",.5),
("Et puis, le onze décembre deux mille vingt-cinq, un tribunal prononce la liquidation du groupe Brandt. Environ sept cents emplois supprimés. Un sénateur parle d'un gâchis insupportable.",.5),
("Trois mois plus tard, les quatre marques ont déjà un nouveau propriétaire. Il s'appelle Cafom. Et ce n'est pas un fabricant. C'est un distributeur : il gère des magasins de meubles et d'électroménager en outre-mer.",1.0),
# suspect 1
("Premier suspect : les usines.",.4),
("Ce serait logique. Quand on rachète un fabricant, on rachète de quoi fabriquer. Mais voici le communiqué officiel. Dans l'offre, il y a les marques, et leurs brevets. Il y a les stocks de produits finis, et les pièces de rechange. Les usines n'y sont pas.",.5),
("Celle d'Orléans, trois cent dix salariés. Celle de Vendôme, quatre-vingt-seize. Fermées toutes les deux. Trente-six offres avaient été déposées. Aucune offre industrielle n'a été retenue.",.5),
("Soyons justes. Cafom veut faire fabriquer des plaques de cuisson De Dietrich en France, par une entreprise alsacienne. Mais ce ne sont plus les usines de Brandt. C'est un partenaire extérieur.",.9),
# suspect 2
("Deuxième suspect : les stocks.",.4),
("Là, il y a du vrai. Des appareils déjà fabriqués, ça se vend. La plupart sont d'ailleurs partis dans les magasins d'outre-mer du groupe. Mais un stock, on ne le vend qu'une fois.",.4),
("Et surtout, regardez Camaïeu. En septembre deux mille vingt-deux, l'enseigne est liquidée. Plus de cinq cents magasins ferment. Deux mois plus tard, on vend ce qu'il en reste aux enchères. Les vêtements partent d'un côté. Et le nom, de l'autre.",.4),
("Mise à prix du nom : cinq cent mille euros. Prix final : un million huit cent mille. Sans un seul pull.",.9),
# suspect 3
("Troisième suspect : les magasins. Et les clients qui vont avec.",.4),
("Celio, qui a racheté Camaïeu, n'en a repris aucun. Chausséa a racheté San Marina : le nom, l'adresse internet, les modèles. Pas les cent soixante boutiques.",.4),
("Et Naf Naf ? Douze magasins repris, sur cent deux. Et pour son retour, le repreneur a annoncé une autre adresse : les rayons de La Halle.",.5),
("Trois suspects. Aucun ne suffit. Alors, qu'est-ce qu'il reste d'une marque, quand on enlève les usines, les stocks, et les magasins ?",1.0),
# réponse
("[dramatic] Il reste votre mémoire.",.7),
("Avant sa liquidation, Camaïeu avait quatre-vingt-seize pour cent de notoriété. C'est la dirigeante chargée de la relance qui donne le chiffre. Pour en arriver là, il a fallu près de quarante ans. Aux enchères, ça coûte un million huit.",.5),
("Et Cafom écrit exactement la même chose. Quatre marques, je cite, disposant d'une forte notoriété auprès du grand public.",.5),
("Voilà ce qu'on achète. Pas une entreprise. Un souvenir. Le vôtre.",.6),
("Et combien ça vaut, un souvenir ? Regardez Habitat. L'entreprise qui exploitait l'enseigne a été liquidée. Environ neuf mille clients se sont retrouvés concernés. Mais le nom, lui, est reparti sur internet. En mars, un expert indépendant l'a évalué : onze millions d'euros. Et à qui appartenait ce nom ? À Cafom. Déjà lui.",.5),
("Mieux encore. Un souvenir, ça peut se louer.",.5),
("Prenez Sauter. Le vingt-neuf juin, la marque a été confiée à Amica, un groupe polonais. Fours, frigos, lave-linge : en France métropolitaine, il peut tout vendre sous ce nom, jusqu'en deux mille quarante et un.",.4),
("Le loyer dépend des ventes. Mais il y a un minimum, écrit noir sur blanc. Quelques dizaines de milliers d'euros par an, les deux premières années. Ensuite, cent mille euros.",.5),
("Cent mille euros par an, au minimum. Pour porter un nom que les Français connaissent depuis plus d'un siècle.",.8),
# la preuve
("Mais le cas le plus parlant, c'est Thomson. Voici la preuve.",.8),
("Elle est sur le site officiel de la marque, tout en bas, derrière un lien que presque personne n'ouvre. Les titulaires de licence Thomson sont seuls responsables des produits de marque Thomson, fabriqués, distribués et vendus sous licence.",.6),
("Traduction : le nom est écrit sur la boîte. Mais celui qui répond du produit, c'est quelqu'un d'autre. Et il peut changer d'un appareil à l'autre.",.5),
("Le site cherche même des candidats. Devenez partenaire licencié de Thomson. Fabricants, importateurs, enseignes de magasins : les propositions sont ouvertes.",.5),
("Parfois, ça tourne mal. La société autrichienne qui vendait les télés Thomson en Europe annonce un contrat prolongé jusqu'en deux mille quarante. Quelques semaines plus tard, elle dépose le bilan. Trente-six millions d'euros de dettes.",.4),
("La licence passe alors à une toute nouvelle société. Et qui la dirige ? [pause] L'ancien patron de la précédente.",.5),
("Sur la télé, rien n'a changé. C'est toujours écrit Thomson.",.8),
# nuance
("Est-ce que ces produits sont mauvais ? Rien ne le prouve. C'est légal, c'est courant, et les nouvelles télés Thomson sont annoncées avec trois ans de garantie. Le problème est ailleurs. Vous croyez savoir à qui vous achetez. Et ce n'est plus lui.",.8),
# calcul
("Et le jour où ça casse, la différence se paie.",.4),
("Prenons Julie et Marc. Ils ont acheté le même lave-linge Brandt, cinq cents euros, avant la faillite.",.4),
("Julie l'a pris en magasin. Il tombe en panne au bout de quatorze mois. Or, la garantie légale dure deux ans. Et c'est le vendeur qui la doit, pas la marque. Pour elle : zéro euro.",.4),
("Marc, lui, comptait sur une garantie de cinq ans, offerte par le fabricant. La panne arrive au bout de trois ans. Mais quand le fabricant est en faillite, cette garantie-là disparaît. C'est Que Choisir qui l'explique. Pour lui : jusqu'à cinq cents euros, s'il doit racheter une machine.",.5),
("Même machine. Même nom. Et cinq cents euros d'écart.",.9),
# réflexes
("Alors, avant d'acheter, prenez trois réflexes.",.4),
("Un. Retournez le produit, et cherchez l'adresse. Un règlement européen impose les coordonnées du fabricant, et celles de l'importateur s'il y en a un. Sur l'appareil, l'emballage ou la notice. C'est là que se cache le vrai responsable.",.4),
("Deux. Choisissez votre vendeur autant que votre marque. Pendant deux ans, c'est lui qui vous doit la garantie légale.",.4),
("Trois. Avant de payer une extension de garantie, posez une seule question : qui va la payer ? Le magasin, un assureur, ou la marque ? Si c'est la marque, et qu'elle coule, vous connaissez la suite.",.9),
# chute
("[dramatic] Vous pensiez retrouver la marque de vos parents. En réalité, on vous a revendu leur confiance.",.7),
("Et chez vous, il y a quoi ? Du Brandt, du Thomson, du Vedette ? Allez voir l'étiquette, et dites-le en commentaire.",.4),
("Et si vous voulez voir les documents que personne ne lit, abonnez-vous.",.6),
("La prochaine fois : qui fabrique vraiment les marques de votre supermarché ?",.8),
]
json.dump(dict(voice_id='998HqMPADqk0al83Y4Uy',model_id='eleven_v3',voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(p.split()) for p,_ in P),'mots',sum(len(p) for p,_ in P),'caractères')
