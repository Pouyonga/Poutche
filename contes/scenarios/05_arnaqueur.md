# Film 5 : L'arnaqueur et la dame seule

Sortie prévue : mercredi 13 janvier 2027. Abidjan, Côte d'Ivoire. Fiction.

## 1. Titre et miniature

**Titre :** J'arnaquais une dame seule sur Internet. Elle corrigeait mes fautes

**Miniature :** un jeune homme devant un écran de cybercafé, les mains sur la tête ; sur l'écran, son message d'amour couvert de ronds rouges, avec une note énorme dans la marge. Texte : « 4 SUR 20 ».

## 2. Le secret

- « Hélène B., retraitée » n'habite pas la France. Elle vit à Abidjan, à dix kilomètres du cybercafé : c'est Madame Brou, institutrice à la retraite. Elle n'a jamais dit où elle était ; Dési a supposé.
- Au premier transfert, le reçu lui a donné le vrai nom de celui qui encaissait : Kouadio Ange-Désiré, son meilleur élève en dictée, parti de l'école en plein CM2.
- Ce jour-là, neuf ans plus tôt, c'est elle qui avait lu à voix haute la liste des cantines impayées. Quatre mille francs. Il a pris son sac, elle n'a pas couru derrière lui.
- Alors elle a payé l'arnaqueur, par petites sommes, à une condition : des lettres, de plus en plus longues, sans fautes. Elle lui a refait l'école par transfert d'argent.
- Elle est allée à la police, mais pour demander ce qu'il risquait, pas pour le dénoncer. Dans l'enveloppe du « gros coup », il n'y a pas deux millions : il y a ses 212 messages corrigés et une inscription aux cours du soir.

## 3. Les personnages

- **Dési** (Ange-Désiré Kouadio), 22 ans, « brouteur » débutant. Vif, moqueur, plus doué qu'il ne veut le montrer ; il a honte de ce qu'il ne sait pas. Visage mince, yeux rieurs, une dent de devant ébréchée. Cheveux rasés sur les côtés, petite crête teinte en blond. Maillot de foot orange trop grand, jean déchiré, claquettes blanches, écouteurs autour du cou. Voix : jeune homme, rapide, un peu gouailleur.
- **Madame Brou**, 63 ans, institutrice à la retraite, veuve. Précise, malicieuse, sévère par tendresse. Visage rond, lunettes en écaille au bout d'une chaînette, grain de beauté sur la joue. Cheveux gris coupés court. Robe en pagne bleu et blanc bien repassée, gilet jaune, un stylo rouge toujours accroché au col. Voix : femme mûre, nette, lente, chaque syllabe posée.
- **Billy**, 35 ans, gérant du cybercafé, ancien brouteur. Beau parleur, fatigué, trois enfants à nourrir ; il croit sincèrement donner un métier aux petits. Large, barbe taillée, lunettes de soleil sur le front même la nuit. Chemise à fleurs ouverte sur une chaîne, bermuda, sacoche en bandoulière. Voix : homme, chaude, traînante, commerçant.
- **L'agent** de police, la quarantaine (une seule réplique, dite par le conteur).

## 4. Les lieux et les accessoires

Lieux :
1. Le cybercafé de Billy à Yopougon, la nuit : huit postes, néon bleu, ventilateur, rideau de fer à moitié baissé.
2. La cour commune où vit Dési : chambre en tôle, matelas, une pile de livres cachée sous un pagne.
3. Le trottoir des « librairies par terre » : livres d'occasion étalés sur une bâche.
4. Le hall d'un bureau de police : guichet, banc, affiche sur les arnaques.
5. Le portail vert et la véranda de Madame Brou à Cocody : hibiscus rouges, deux chaises, un mur couvert de photos de classe.
6. La salle de classe, en souvenir : tableau noir, une phrase peinte au-dessus.

Accessoires : le stylo rouge ; l'écran avec le faux profil « Jean-Marc » ; le téléphone et le reçu de transfert où apparaît un nom ; le dictionnaire d'occasion, sans couverture ; les messages imprimés, notés dans la marge ; l'enveloppe kraft ; le taxi collectif orange ; le cahier de dictée ; les photos de classe alignées par année.

## 5. Le texte

```python
# « L'arnaqueur et la dame seule » : histoire originale, fiction. (qui, texte avec indications de jeu, silence après en s)
N,D,M,B='CONTEUR','DESI','MADAME','BILLY'
TXT=[
('accroche',[(N,"[grave] Abidjan, deux heures du matin. Dans un cybercafé, un garçon écrit à une dame qu'il veut voler.",.5),
 (D,"[mielleux] Mon amour. J'ai besoin de toi.",.6),
 (N,"La réponse arrive. C'est son propre message. Avec sept ronds rouges.",.6),
 (M,"[nette] Quatre sur vingt. Peut mieux faire.",2.6)]),
('metier',[(N,"[calme] Il s'appelle Dési. Il a vingt-deux ans. Sur Internet, il s'appelle Jean-Marc, ingénieur, veuf, à Lyon. Ici, à Yopougon, on appelle ça un brouteur.",.7),
 (N,"Son patron, c'est Billy, le gérant du cyber. Billy prend quarante pour cent. Et il a trois règles.",.5),
 (B,"[traînant] Un : la dame doit être seule. Deux : elle doit avoir une retraite. Trois : jamais ton vrai nom. Jamais.",.7),
 (D,"[bas] Et si la dame n'a rien ?",.4),
 (B,"Une dame seule a toujours quelque chose. Elle a du temps. Et le temps, petit, ça se vend.",.8),
 (N,"[amusé] À sa mère, qui vend de l'attiéké, Dési dit qu'il travaille dans l'informatique. Ce n'est pas tout à fait faux.",1.6)]),
('helene',[(N,"La dame s'appelle Hélène. Retraitée. Sur sa photo, il n'y a pas de visage. Seulement des fleurs rouges. Elle répond tous les soirs, à dix-huit heures pile.",.7),
 (M,"[aimable] Cher Jean-Marc, quel temps fait-il à Lyon ?",.5),
 (D,"[sûr de lui] Ma chérie, ici il fait très neige.",.6),
 (M,"[amusée] De la neige à Lyon, au mois d'août ? Quelle année extraordinaire.",.8),
 (M,"Et que faites-vous dans la vie ?",.4),
 (D,"[fier] Je suis ingénieur de pétrole. Je fore les océans.",.5),
 (M,"[amusée] Tous les océans ? Vous devez être bien fatigué.",1.8)]),
('condition',[(N,"[amusé] Elle corrige tout. Les accords. Les virgules. Même les mots doux.",.5),
 (D,"[furieux] Elle m'a écrit : « enjaillé » n'est pas dans le dictionnaire !",.4),
 (B,"[ravi] Elle corrige ? Alors elle est accrochée. Demande l'argent.",.7),
 (N,"Dési demande dix mille francs, pour des frais de connexion. La réponse le laisse sans voix.",.5),
 (M,"[nette] Entendu. Mais d'abord, racontez-moi votre journée. Vingt lignes. Sans fautes. Je paie à la remise du devoir.",1.2),
 (N,"Il écrit. Elle paie. [à voix basse] Et sur le reçu d'un transfert, il y a toujours le nom de celui qui encaisse. Dési n'y pense pas. Vous, retenez-le.",1.8)]),
('devoirs',[(N,"[calme] Les mois passent. Chaque transfert a son devoir. Décrire la pluie. Raconter sa mère. Résumer un livre.",.6),
 (N,"Alors Dési achète un dictionnaire, sur le trottoir, chez les vendeurs de livres par terre. Cinq cents francs. Sans couverture. Il le cache sous son matelas, comme d'autres cachent de l'argent.",.8),
 (M,"[nette] Sept sur vingt.",.5),(M,"Neuf.",.5),(M,"[surprise] Douze. Vous avez lu le livre jusqu'au bout ?",.6),
 (D,"[vexé] J'étais obligé. Vous posez des questions sur la fin.",.8),
 (D,"[lisant, hésitant] Ma mère se lève à quatre heures pour râper le manioc. Elle dit que l'attiéké n'attend pas.",.7),
 (M,"[touchée] Quatorze. Cette phrase-là… Jean-Marc ne l'a pas inventée.",1.2),
 (B,"[moqueur] Petit, tu brouilles ou tu fais l'école à distance ?",1.8)]),
('phrase',[(N,"Un soir, elle termine par une phrase.",.5),
 (M,"[lente] Qui écrit bien, pense droit.",1.2),
 (D,"[très bas] Où est-ce que j'ai lu ça…",.6),
 (N,"[à voix basse] Dési reste immobile. Cette phrase, il l'a déjà vue. En lettres blanches. Au-dessus d'un tableau noir. Il secoue la tête. Il éteint l'écran.",2.0)]),
('police',[(N,"[grave] Le même jour, de l'autre côté de la ville, une femme aux cheveux gris entre dans un bureau de police. Celui des arnaques sur Internet.",.7),
 (M,"[nette] Un jeune qui fait ça… il risque combien ?",.6),
 (N,"L'agent répond sans lever les yeux : un à cinq ans, madame. Elle remercie. Et elle range son stylo rouge.",2.2)]),
('coup',[(B,"[pressé] Huit mois pour des billets de dix mille ! Maintenant, le vrai coup. L'hôpital. Deux millions. Mon loyer tombe lundi, petit.",.8),
 (N,"Dési écrit le message. L'accident. La clinique. L'urgence. Pas une faute.",.6),
 (M,"[nette] Seize sur vingt. L'orthographe est parfaite. L'histoire, elle, est mauvaise. Jean-Marc n'existe pas.",1.4),
 (M,"[calme] Je ne ferai plus de transfert. Si tu veux l'enveloppe, viens la chercher. Cocody. Le portail vert, derrière la pharmacie. J'habite Abidjan. Depuis toujours.",2.6)]),
('piege',[(D,"[paniqué] Elle est ici ! À Abidjan ! Billy, c'est la police !",.5),
 (B,"[réfléchit] Ou alors… c'est deux millions.",.6),
 (D,"Tu viens avec moi ?",.4),
 (B,"[digne] Je reste dans le taxi. Si tu cries, je démarre.",.5),
 (D,"[indigné] Pour venir me sauver ?",.4),
 (B,"Pour sauver le taxi.",1.8)]),
('portail',[(N,"[suspense] Cocody. Un portail vert. Et devant, des fleurs rouges. Les mêmes que sur la photo.",.7),
 (N,"Dési sonne. Personne ne vient. Le portail n'est pas fermé. Sur le mur de la véranda, des photos. Des dizaines. Des enfants en uniforme kaki, rangés par année.",1.0),
 (M,"[calme, de loin] Entre, Ange-Désiré. Tu as neuf ans de retard.",2.8)]),
('maitresse',[(D,"[souffle coupé] Madame… Madame Brou ?",.8),
 (N,"Son institutrice de CM2. Plus petite que dans son souvenir. Le même stylo rouge.",.7),
 (D,"Comment… comment vous avez su ?",.5),
 (M,"[nette] Le reçu, mon garçon. On peut s'inventer un prénom pour séduire. Pas pour encaisser. Kouadio Ange-Désiré. Mon meilleur en dictée.",.8),
 (M,"[amusée] Et tu écris toujours « parmi » avec un s.",1.0),
 (D,"[honteux] Alors… « ma chérie », « mon amour »… vous lisiez tout ça en sachant que c'était moi ?",.5),
 (M,"J'ai surtout lu « mon namour », en un seul mot. J'ai beaucoup souffert.",2.0)]),
('liste',[(D,"[dur] Votre meilleur en dictée. Vous l'avez laissé partir.",.8),
 (M,"[bas] Je sais.",.8),
 (N,"[grave] Un lundi de mars, neuf ans plus tôt, Madame Brou lit une liste devant toute la classe. Les cantines impayées. Un seul nom. Quatre mille francs. Trente enfants se retournent. Dési prend son sac.",1.0),
 (M,"[la voix qui tremble] Je n'ai même pas marché jusqu'au portail. J'avais une leçon à finir. Je la finis depuis neuf ans.",2.4)]),
('enveloppe',[(N,"Elle pose l'enveloppe sur la table. Épaisse. Dési l'ouvre.",.8),
 (N,"[à voix basse] Pas un billet. Du papier. Ses messages. Deux cent douze. Imprimés, corrigés, notés. Du premier… au dernier.",1.0),
 (M,"[calme] Et ça, c'est une inscription aux cours du soir. L'examen est en juin.",.7),
 (D,"[incrédule] J'ai vingt-deux ans, madame. Je vais m'asseoir avec des enfants ?",.5),
 (M,"Tu t'es bien assis huit mois avec une vieille.",1.0),
 (D,"Et la police ? On vous a vue entrer.",.5),
 (M,"Je voulais savoir ce que tu risquais. Un à cinq ans. Je n'ai pas donné ton nom.",2.0)]),
('colere',[(D,"[en colère] Huit mois ! Vous m'avez fait travailler huit mois comme un gamin ! Vous vous êtes bien amusée ?",.6),
 (M,"[ferme] Je t'ai payé. Cent quatre-vingt mille francs, pour quatre mille que je te devais. C'est la leçon la plus chère de ma carrière.",1.0),
 (D,"[plus bas] Avant vous, il y en a eu trois autres. Elles ne corrigeaient pas, elles. Elles pleuraient.",1.4),
 (N,"Madame Brou retire ses lunettes. Longtemps.",1.0),
 (M,"[lente] Alors tu leur dois trois lettres. Sans fautes. Et leur argent. Ce devoir-là… je ne peux pas le noter.",2.4)]),
('billy',[(N,"Dehors, dans le taxi, Billy tend la main.",.5),
 (B,"Les deux millions ?",.4),(D,"[bas] C'est du papier.",.6),
 (B,"[abasourdi] Du papier. Huit mois… pour du papier avec du rouge dessus.",.8),
 (D,"Elle avait mon nom depuis le premier reçu.",.5),
 (B,"[soupir] Règle numéro trois. Je parle, je parle… personne n'écoute.",1.0),
 (B,"[fatigué, sincère] Moi aussi, petit, j'ai eu une maîtresse. Elle n'est jamais venue me chercher. Alors écoute. Ce soir, il y a une veuve, en Belgique. Elle est prête. Dix-huit heures. Tu viens… ou tu n'es plus du cyber.",2.6)]),
('lundi',[(N,"[calme] Lundi, dix-huit heures. Sur une véranda de Cocody, deux chaises, un cahier de dictée, un stylo rouge. Madame Brou attend.",.8),
 (N,"Au même moment, à Yopougon, un écran s'allume sur une chaise vide. Billy attend.",.8),
 (N,"Dix-huit heures cinq. Dix-huit heures dix.",1.4),
 (N,"[à voix basse] À dix-huit heures douze, un portail a grincé. Je ne vous dirai pas lequel.",3.4)]),
('fin',[(N,"[chaleureux] Une maîtresse qui paie un voleur pour lui apprendre à écrire. Une bonne action… ou une complice ? Et vous : ce garçon, vous lui auriez ouvert le portail ?",5.0)])]
```

## 6. Ce qu'on voit, scène par scène

1. **accroche** : le néon bleu du cyber ; les doigts de Dési tapent ; l'écran : « Mon amour, j'ai besoin de toi ». Un son de message. Le même texte revient, sept ronds rouges, « 4/20 » dans la marge. Sa tête tombe sur le clavier.
2. **metier** : le faux profil : photo d'un homme aux cheveux gris devant un pont. Billy compte des billets, en garde presque la moitié, lève trois doigts l'un après l'autre.
3. **helene** : le profil d'Hélène : des hibiscus rouges. L'horloge du cyber marque 18 h 00, la bulle arrive. Dési cherche « Lyon » sur une carte et pointe le mauvais pays.
4. **condition** : les corrections rouges s'accumulent sur l'écran comme une pluie. Billy se frotte les mains. Puis le téléphone vibre : reçu de transfert ; on zoome un instant sur une ligne, « bénéficiaire », sans pouvoir lire le nom.
5. **devoirs** : le trottoir des livres par terre ; une pièce de 500 francs change de main ; le dictionnaire glissé sous le matelas. La nuit, Dési lit à la lampe du téléphone. Les notes défilent : 7, 9, 12.
6. **phrase** : la phrase à l'écran. Fondu : la même, en lettres blanches au-dessus d'un tableau noir, floue. Le visage de Dési, éclairé en bleu, puis l'écran noir où il se reflète.
7. **police** : de dos, une femme aux cheveux gris monte trois marches ; l'affiche « Arnaques en ligne » ; un guichet ; une main range un stylo rouge dans un sac.
8. **coup** : Billy agite une quittance de loyer. Dési écrit vite, sans regarder le dictionnaire. La réponse s'affiche, ligne après ligne ; « Abidjan » grossit jusqu'à remplir l'écran.
9. **piege** : Dési debout, la chaise renversée. Billy, calme, fait tourner des clés sur son doigt. Puis le taxi orange : Billy s'enfonce dans le siège, lunettes de soleil baissées.
10. **portail** : le portail vert, les hibiscus (même cadrage que la photo de profil). La main de Dési sur la sonnette. Travelling le long du mur : trente et une photos de classe. Une silhouette assise au bout de la véranda.
11. **maitresse** : Madame Brou se lève, plus petite que lui. Elle lui montre le reçu sur son téléphone : le nom, enfin lisible. Du bout du stylo, elle barre un s dans l'air.
12. **liste** : souvenir, couleurs passées : une feuille dans la main de l'institutrice, trente têtes qui se tournent, un petit sac qu'on ramasse, la porte de la classe. Par la fenêtre, un enfant traverse la cour, seul ; elle reste au tableau, la craie levée.
13. **enveloppe** : l'enveloppe s'ouvre : les feuilles s'étalent sur la table, rouges de corrections ; la première (4/20) à côté de la dernière (16/20). Par-dessus, un formulaire avec une case vide pour la photo.
14. **colere** : Dési froisse une feuille, puis la défroisse. Elle retire ses lunettes, les laisse pendre à la chaînette. Trois feuilles blanches qu'elle pousse vers lui.
15. **billy** : la main ouverte de Billy ; les feuilles à la place des billets. Il relève ses lunettes ; pour la première fois, on voit ses yeux. Sur son téléphone, la photo de ses trois enfants.
16. **lundi** : écran coupé en deux : à gauche la véranda, deux chaises, le cahier ; à droite le cyber, l'écran allumé, la chaise vide. Les deux horloges avancent ensemble. Les deux visages tournent la tête vers un bruit.
17. **fin** : gros plan sur le stylo rouge, posé sur le cahier ouvert. Une ombre arrive sur la page, ou pas : coupe au noir juste avant.

## 7. Description YouTube et commentaire épinglé

**Description :**
À Abidjan, Dési se fait passer sur Internet pour un ingénieur français, veuf, à Lyon. Sa cible : une retraitée seule. Mais la dame renvoie chaque message d'amour corrigé au stylo rouge, avec une note. Et elle ne paie qu'à une condition : vingt lignes, sans fautes. Qui piège qui ?

Une histoire originale de La Cour aux Secrets.
Ceci est une fiction : les personnages, les noms et les faits sont inventés. Toute ressemblance avec des personnes réelles serait un hasard.
Les voix sont des voix de synthèse. Dessins et animation : La Cour aux Secrets.

Une nouvelle histoire tous les deux jours. Abonnez-vous pour ne pas manquer la prochaine.

**Commentaire à épingler :**
Madame Brou : une bonne maîtresse, ou la complice d'un voleur ? Et d'après vous, quel portail a grincé à 18 h 12 ?
