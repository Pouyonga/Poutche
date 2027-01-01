# Contre-expert : ce qui tient, ce qui tombe (1er janvier 2027)
Cible : `BROUILLON.md`. « Vérifié » = calcul relancé, photo regardée ou source ouverte. « Avis » = mon jugement. Aucune page YouTube ouverte.

## A. À corriger absolument
**1. Le score « France » est faux : 63, pas 67 (vérifié).** Le filtre de `scores.py` contient `franc(e|ais)` : il rate « français », avec ç. Une fois corrigé : 16 chaînes, **7** au-dessus de 1 000 vues (pas 8 sur 15), 203 vidéos, médiane 1 300, 22 % à 10 000, note **63,2**. La formule passe derrière Sport (68), Peur (66) et, d'un demi-point, Mots (64).
- Autre erreur : `ment\b` attrape « vrai**ment** » ; 29 vidéos sur 60 du groupe « Enquête » sont des quiz. Corrigé : 4 chaînes, 2 réussites, note 59 au lieu de 49. Quatre chaînes : ce n'est pas une preuve.
- Le groupe « France » mélange trois produits : cartes et lieux, listes de « pires quartiers », documentaires de 39 minutes.

**2. Les simulations sont trop optimistes.** Elles supposent 33 % puis 41 % de vues engagées : notre seule mesure est 24 %. Elles supposent 3,4 minutes vues : notre mesure est 1,67 (vidéo plus courte). Tirage dans des chaînes déjà trouvées, avec des vidéos ayant jusqu'à 180 jours.

| France, 15 vidéos, filtre corrigé | Mauvais | Médian | Bon |
|---|---|---|---|
| Vues affichées | 3 300 | 28 000 | 390 000 |
| Heures, 24 % engagées, 3,4 min | 45 | 380 | 5 250 |
| Heures, 24 % engagées, 1,67 min | 22 | 190 | 2 600 |

Repère : 15 vidéos comme TikTok 2026 = environ 1 900 vues engagées et 54 heures.
**Mots : retirer la ligne.** Deux chaînes, donc pile ou face : en changeant seulement l'ordre de lecture, le cas médian passe de 586 à 332 700 vues.

**3. Ouverture Camargue : trois phrases fausses.**
- « Jamais là-bas » : les photos IGN montrent un village aux Saintes-Maries dès 1950-1965, nettement agrandi depuis, avec un port.
- « Il n'y a rien. Un marais » : la même couche IGN montre, à La Grande-Motte, de grandes parcelles cultivées et des bâtiments. [INA](https://fresques.ina.fr/rivages-heraultais/fiche-media/HERAUL00068/la-grande-motte-avant-les-amenagements-touristiques.html) : domaine agricole, pêcheurs, éleveurs, et bien des moustiques.
- « Dix fois moins » : 6,6 contre environ [120 en métropole](https://www.data.gouv.fr/datasets/densite-de-population-1), soit environ 18 fois moins.
- Biais à montrer à l'écran : les Saintes-Maries font 370 km², La Grande-Motte 13,7. En habitants : 2 433 contre 8 440, seulement 3,5 fois plus ([données](https://geo.api.gouv.fr/communes)).
- Protection : parc créé le 25 septembre 1970, mais **réserve dès 1927** ([dossier du Parc](https://www.parc-camargue.fr/parc-camargue/201100482/0001/DP_40_ans_Parc_camargue.pdf)). Dire les deux dans la vidéo. Le même dossier dit pourquoi le parc existe : « une coupure verte » entre les complexes touristiques et industriels qui sortaient de terre. La protection est donc une partie de la réponse, pas une fausse piste.

**4. Ouverture chocolatine.** « Un mot parisien devient le drapeau du Sud-Ouest » est contredit par notre propre source : lien entre bonbon et viennoiserie jugé peu probable, mot peut-être créé deux fois ([Thibault](https://francaisdenosregions.com/2017/01/13/chocolatine-a-conquis-le-quebec/)). « Presque tout le monde » est faux : 63 % en Nouvelle-Aquitaine, 47 % en Occitanie, selon la [presse](https://toulousesecret.com/en/inhabitants-occitanie-use-word-pain-au-chocolat-vs-chocolatine/) qui cite l'Ifop. « Le mot disparaît » aussi : 16 % en France ([Ifop](https://www.ifop.com/wp-content/uploads/2019/03/116250-Rapport.pdf)).

**5. Idées fausses.** « Villages français entourés par un autre pays » : je n'en connais aucun ; Llívia est l'inverse. « Pas de grande ville au cœur des Alpes » : et Grenoble ?

**6. Le rejet de « Peur » est mal argumenté.** Tibo Myst fait 54 000 de médiane avec Dyatlov, Amityville et le Loch Ness : pas de la fiction annoncée. Les trois échecs cités font 4, 7 et 10 minutes ; les réussites, 22 minutes et plus. On compare aussi des durées.

## Ouvertures corrigées
**Camargue.** « Regarde cette côte. Ici, La Grande-Motte : plus de 600 habitants au kilomètre carré. Et là, à une trentaine de kilomètres, sur la même mer : la commune des Saintes-Maries. Moins de 7. Bien plus de dix fois moins que la moyenne française. Alors tu vas me dire : c'est le parc, c'est protégé. Oui, mais le parc date de 1970. Et regarde cette photo, prise avant. Aux Saintes-Maries, un village, et de l'eau presque partout autour. À La Grande-Motte, pas une seule tour : une plage, des marais, des champs. Et des moustiques. Deux côtes presque vides. Alors pourquoi on a construit une ville ici, et laissé tout ce vide là-bas ? »

**Français.** « Juin 1794. La Révolution a bientôt cinq ans. À la tribune, un homme, l'abbé Grégoire, lit un rapport. D'après lui, au moins six millions de Français, surtout à la campagne, ignorent la langue nationale. Six millions d'autres sont à peu près incapables de tenir une vraie conversation. Et ceux qui la parlent bien ? Pas plus de trois millions. C'est son estimation, personne n'a compté. Mais regarde la carte : breton ici, occitan là, alsacien, basque, corse, flamand. Comment ce pays a fini par parler surtout une seule langue ? Pour le savoir, il faut repartir près de mille ans plus tôt, avec un serment. »
Titre : « En 1794, des millions de Français ne parlaient pas français : que s'est-il passé ? »

**Chocolatine.** « Dis-moi comment tu appelles ça, et je devinerai peut-être d'où tu viens. Pain au chocolat ? Chocolatine ? Regarde la carte : dans le Sud-Ouest, chocolatine domine. Presque partout ailleurs, c'est pain au chocolat. En 2018, des députés ont même porté l'affaire à l'Assemblée. Mais le plus étrange, c'est qu'en 1853, à Paris, on vend déjà des chocolatines. Et ce ne sont pas des viennoiseries. Ce sont des bonbons. Alors, la chocolatine du Sud-Ouest vient-elle de ce bonbon ? Ou est-ce que le mot est né deux fois ? »

## B. À nuancer
**7. Le classement ne choisit pas la France.** En faisant varier poids et jugements (20 000 essais, avant correction du ç), Sport est premier 65 % du temps, Peur 22 %, France 4 %. Une fois Sport, Peur et Géopolitique retirés à la main : Mots 44 %, France 33 %, Documentaire 19 %. Sans sa meilleure chaîne, la France reste troisième. La France est un **choix éditorial raisonnable**, pas le gagnant du calcul.
**8. Sport et Géopolitique** : la faisabilité les pénalise déjà dans la note ; les exclure ensuite pour la même raison compte double. Géopolitique n'est pas que l'actualité de guerre (Garde-à-vous !, navires du 7ème Berger).
**9. Mastodonte et Le Grand Jeu** : groupes faits après avoir vu les vues (`histoire.md`). Indice, pas preuve. Contre-exemple : La Carte Répond, 189 000 sur l'Australie, 750 à 4 300 sur la France.
**10. « Il manque à CurioScope »** : hypothèses, pas causes. 2,9 % de clics est le chiffre d'une vidéo ; la chaîne est à 5,2 %.
**11. Mots** : PARI, pas PROBABLE.
**12. Rapport Grégoire** : chiffres [exacts](https://fr.wikisource.org/wiki/Rapport_Gr%C3%A9goire), mais c'est son estimation, pas un comptage. « Embarrasse tout le monde » est inventé. De 842 à 1794 : 952 ans, donc « près de mille ans » (date de 842 : de mémoire, à sourcer).
**13. Doublons** : voir les remplacements.

| Idée | Problème | Remplacement |
|---|---|---|
| A2 | 34 969 inclut l'outre-mer hors départements ; change au 1er janvier | « près de 35 000 communes » |
| A3 | Grenoble | Pourquoi Grenoble a grandi au milieu des montagnes ? |
| A4 | même sujet : 15 vues en 2 semaines (Latitude Cachée) | garder, en réserve |
| A5 | cinq aéroports déjà chez Mastodonte, série en baisse | le viaduc seul |
| A7 | trop vague | [Miquelon, le village qui déménage](https://www.banquedesterritoires.fr/realisations/miquelon-un-projet-de-resilience-territoriale-pour-faire-face-aux-defis-climatiques) |
| A9 | pas une question | La plus longue frontière de la France est [avec le Brésil](https://www.senat.fr/rap/r22-846/r22-8463.html) (une petite chaîne : 73 vues) |
| A10 | faux | [L'île des Faisans](https://www.euronews.com/2024/07/30/spanish-or-french-pheasant-island-is-about-to-swap-nationalities-again), qui change de pays tous les six mois |
| B6 | double « gares » (24) | Comment on a dessiné la première grande carte de France (à sourcer) |
| B9 | proche de « Bretagne » (17) | L'Alsace-Moselle, entre deux pays (à sourcer) |
| C4 | noms de famille, pas des mots sur la carte | « serpillière, wassingue, panosse » (à sourcer) |

Camargue : recherche web sans vidéo récente identique, mais elle indexe mal YouTube. Dans la base : Beauduc, 518 vues. **Risque : Cartora**, « Pourquoi presque personne ne vit sur cette côte française ? », 147 000 en 3 jours : côte inconnue, peut-être la Camargue. Le créateur doit regarder avant la voix.

## C. Plan
- **Voix : tient.** Camargue 10 000 sur 17 980 signes. Ensuite 5 anomalies, chocolatine, documentaire : environ 92 000 sur 121 000. Reste 29 000 : trop peu si L'Envers du Business l'utilise aussi.
- **Fabrication : serré mais possible.** Le documentaire sort le 24 : il doit être fini le 23.
- **Contradictions.** « 6 vidéos par formule » est impossible pour le documentaire (1 prévu) et pour les mots (1 nouvelle). La sixième anomalie sort le 22 janvier : verdict vers le **22 février**, un mois après la fin de la production intensive. Il faut garder du temps et de la voix en février.
- **Promesse contre calendrier.** « La France et ses mots » est suivie de Japon, rats, Madagascar, Ghana. Sortir d'abord les vidéos françaises et de langue.
- **Dates à garder** : Ndiaye avant le 8 février ; Ghana le 6 mars ; gares le 10 mars.
- `histoire.md` demande 12 essais pour un premier avis, 24 en tout. Après 6 vidéos, 29 % seulement des chaînes proches ont eu une vidéo à 10 000.

## D. Tient bon
64 % d'échec (317 sur 496) ; arrêt du « pourquoi » général et court (1 sur 13) ; 7 habitants au km² contre 616 ; 30 km de bourg à bourg ; Parlement (amendement [rejeté en mai 2018](https://www.publicsenat.fr/actualites/politique/agriculture-et-alimentation-l-amendement-chocolatine-de-deputes-lr-rejete-86267)) ; bonbon de 1853 ; `scores.py` redonne bien les fichiers publiés.

## Non vérifié
Causes du vide camarguais ; année exacte des photos IGN ; chiffres régionaux dans le rapport Ifop lui-même ; originalité des chaînes citées.
