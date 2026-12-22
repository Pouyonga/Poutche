# V16 Marques distributeurs (29 janvier 2027) : recherche

État au 22 décembre 2026 : angle et preuves trouvés, liste d'images donnée au créateur, script pas commencé.
Le script peut attendre les photos : les produits montrés dépendent de ce qui est photographié.

## Preuve d'ouverture : Rappel Conso (data.economie.gouv.fr, jeu `rappelconso-v2-gtin-espaces`)
Même code usine (`marque_salubrite`), même défaut, mêmes jours. Fiches : https://rappel.conso.gouv.fr/fiche-rappel/<id>/interne (ouvrables avec Playwright).

- **FR 59.165.030, 23 février 2023, pots en verre fragiles** : La Laitière (9457), Auchan (9439), Casino (9423), U (9434), Pâturages/Intermarché (9432), Monoprix (9463).
- **FR 38.544.004, 12 et 13 novembre 2026, goût piquant, levures** : Panier de Yoplait (24071), Auchan (24083), Milsani/Aldi (24078). Sans risque sanitaire selon les fiches.
- **FR 79.299.001, septembre 2022, bûches de chèvre** : Président (8105, 8108, 8109), U (8094), Casino (8099), Franprix (8102), Monoprix (8100), Leader Price (8113), Carrefour Classic (8111), Chêne d'argent (8098).
- **FR 39.558.001, avril 2024, comté** : Entremont (14391), Carrefour Extra (14395).

Limites à dire dans la vidéo : même usine ne veut pas dire même recette (cahier des charges du distributeur) ; un rappel ancien ne prouve pas que l'usine est la même aujourd'hui ; ne pas laisser croire que ces produits sont dangereux.

## Sénat, commission d'enquête sur les marges, rapport 632 (mai 2026), p. 208 à 212
https://www.senat.fr/rap/r25-632-1/r25-632-11.pdf
- MDD : 36 % du marché en France ; 25 % (ILEC) à 35 % (Ania) moins chères que la marque concurrente.
- « essentiellement fabriquées par le bloc d'entreprises TPE/PME/ETI (80 %) et plus particulièrement par des entreprises françaises (68 %) » (Ania).
- Un industriel, à huis clos : « si nous voulons que les GMS distribuent nos marques nationales, nous n'avons pas d'autre choix que de fabriquer leurs produits vendus sous MDD ».
- Un distributeur : les MDD « nous permet[tent] de maîtriser des processus de fabrication qui nous servent ensuite à négocier ».
- Marge brute distributeur attendue sur une MDD : environ 35 % ; taux plus élevé que sur les marques, mais marge unitaire plus faible.
- p. 41 et 42 : les prix des MDD et premiers prix ont généralement augmenté plus vite que ceux des marques nationales (Circana).

## Énigme
Même usine, même jour, et pourtant deux prix. Où passe la différence ?
Suspects : (1) une qualité inférieure, (2) une petite usine inconnue (vrai dans 80 % des cas, donc à nuancer), (3) le magasin qui rogne sa marge (faux en taux).
Réponse : on paie la marque, sa publicité et son innovation ; et la MDD sert d'arme de négociation au supermarché.
Calcul personnel : un foyer qui achète tout en marque et un foyer tout en MDD, avec les prix relevés sur les photos du créateur.
Conseil final : lire l'ovale « FR … CE » au dos des produits d'origine animale (il indique l'usine), et chercher le code.
Fin : annoncer V17 (forfait de ski, 2 février).

## Retenu pour le montage (22 décembre 2026)
- Fiches Rappel Conso : numéros et codes dans `YOUTUBE.md` (commentaire épinglé) ; captures refaites par `node fiches.js <ids>` puis `python3 groupes.py`.
- Rapport Sénat n° 632 : tome I p. 27 (36 %), 42 (Circana : MDD 141,9, marques 120,2), 56, 209-211, 250, 303 ; tome II p. 572 (Sodiaal, sous serment), 641 et 642 (Fnil, la preuve). PDF à remettre dans `sec/` (tome1.pdf, tome2.pdf).
- À nuancer : le témoignage p. 642 est un cas vécu dans une PME ; en général la MDD sort moins chère de l'usine (p. 209).
- Clips : 6 fournis par le créateur (Pexels), le reste Mixkit (licence gratuite) : petitdej 4857, yaourt2 10436, etable 4721, mousse 3576, stock 4705, pub 4443, cuisine 43033, granola 43925, bureau 42617, bureau2 42620, reunion2 4802, pieces 18263, nuit 1673, famille 42151, couple 4764, tapis 4741.
