# Données : le signal et le bruit (27 décembre 2026)
Sources : `donnees_2712/` (28 jours = 29/11 au 26/12). [x ; y] = intervalle à 95 % (Wilson pour les clics, rééchantillonnage des vidéos pour les durées). Les clics sont recalculés : affichages x taux.

## 1. Verdict
Le chiffre à suivre n'est ni « 922 vues » ni « 7,11 % ». C'est la **vue engagée** (428) et les **heures pour 1 000 affichages**. TikTok clique vraiment mal, mais l'IA de Studio le prouve avec une mauvaise comparaison. Avec le stock prévu, 3 000 h restent improbables et 8 000 h presque exclues.

## 2. Une vue n'est plus un clic : corriger le premier tour
**PROUVÉ.** Depuis le 24 août 2026, une vue compte dès la première image, lecture automatique sur l'accueil comprise. La vue engagée garde l'ancienne définition ([YouTube](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/)).

| 28 jours | Clics (calculés) | Vues | Engagées | Part engagée | Temps par vue | Temps par vue engagée |
|---|---|---|---|---|---|---|
| Recherche | 194 | 422 | 210 | 50 % | 51 s | 102 s |
| Accueil (navigation) | 102 | 399 | 129 | 32 % | 25 s | 79 s |
| Suggestions | 14 | 25 | 25 | 100 % | 81 s | 81 s |
| **Total** | 311 | 922 | 428 | 46 % | **44 s** | **94 s** |
| TikTok | 18 | 115 | 33 | 29 % [21 ; 38] | 28 s | 99 s |

- Le 1:26 de Studio suit les vues engagées : 922 x 1:26 ferait 22 h, pas 11,2.
- **Erreur à corriger dans `strategie.md` et `attaque.md`** : leurs « vues nécessaires » sont des vues **engagées**. Au taux actuel (46 %), il faut les multiplier par 2,15 pour les vues affichées.
- Les 287 vues de TikTok : environ 80 engagées au taux du premier jour (PROBABLE).

## 3. Les clics par source
| Source | Clics / affichages | Taux |
|---|---|---|
| Recherche | 194 / 2 065 | 9,39 % [8,2 ; 10,7] |
| Accueil | 102 / 1 713 | 5,95 % [4,9 ; 7,2] |
| Suggestions | 14 / 582 | 2,41 % [1,4 ; 4,0] |
| TikTok | 18 / 799 | 2,25 % [1,4 ; 3,5] |
| Avions (sortie 18/11, 365 jours) | 20 / 786 | 2,54 % [1,7 ; 3,9] |
| Chaîne sans TikTok | 293 / 3 578 | 8,19 % [7,3 ; 9,1] |

Les trois sources diffèrent vraiment (p < 0,001). **PROUVÉ.**

**« 2,25 % contre 7,11 % » : mauvaise comparaison, bonne direction.**
1. 47 % des affichages viennent de la recherche, où l'on clique mieux.
2. La moyenne contient TikTok, et des vidéos installées depuis un an.
3. Son jumeau de lancement, Avions, fait pareil (p = 0,74). Le problème est donc peut-être **nos lancements**, pas cette seule miniature (2 vidéos seulement).

Piège : 15 des 25 vues engagées des suggestions datent du 26/12. TikTok a sans doute fait lui-même ce 2,41 %.

**Accueil sans TikTok (estimation, le croisement manque)**

Si tous les affichages de TikTok viennent de l'accueil : 9,2 %. Avec 500 : 7,5 %. Avec 217, le minimum possible : 6,1 à 6,6 %. Retenir **environ 7 %, entre 6 et 9 %**. PROBABLE. Un lancement à 2-3 % reste faible.

**Nouvelle miniature** : 845 affichages à 2,5 %, puis 990 à 3,0 %. Donc environ 8 clics sur 145 nouveaux affichages : 5,5 % [2,8 ; 10,5], p = 0,06 (0,03 à 0,18 selon l'arrondi). Encourageant, **pas prouvé**. Pour distinguer 2,5 % de 5 %, il faut environ 900 affichages par version.

## 4. La hausse de 33,6 %
| | Avant (déduit) | Maintenant | Hausse | Part de TikTok |
|---|---|---|---|---|
| Vues | 690 | 922 | +232 | 115, soit **50 %** |
| Vues engagées | 333 | 428 | +95 | 33, soit 35 % |
| Heures | 7,3 | 11,2 | +3,9 | 0,9, soit 23 % |

- Sans TikTok : vues +17 %, engagées +19 %, heures +42 %.
- 395 engagées sans TikTok, contre 328 en moyenne sur 12 périodes (291 à 369). Mais jour par jour, l'écart avec le mois précédent n'est pas net (p = 0,21). Hausse PROBABLE, petite.
- Elle tient à deux vieilles vidéos : Café ou thé et Villes vertes font **54 % des heures**.
- Les 11,2 h valent 0,37 % de 3 000 h et 0,14 % de 8 000 h. À ce rythme : 146 h par an.

## 5. Durée de la vidéo et temps regardé (365 jours)
| Durée | Vidéos | Secondes par vue engagée | Part regardée | Heures / 1 000 affichages |
|---|---|---|---|---|
| < 2 min | 17 | 53 [42 ; 68] | 61 % | 1,6 [1,3 ; 2,1] |
| 2 à 4 min | 29 | 86 [74 ; 92] | 46 % | 2,1 [1,8 ; 2,6] |
| > 4 min | 19 | 118 [110 ; 138] | 43 % | **4,2 [2,2 ; 5,4]** |

- Doubler la durée donne environ **1,7 fois** plus de temps regardé, pas 2 (28 vidéos, pente 0,74 [0,62 ; 0,82]). Lien PROUVÉ ; cause PROBABLE, car les sujets diffèrent.
- Estimation à 8 minutes : **2:58 [2:34 ; 3:17]**. PARI : une seule vidéo de cette durée existe (3:16, 27 vues engagées). 3:30 serait au-dessus de ce que la chaîne a montré.
- Heures pour 1 000 affichages : « -stan » 7,1 ; Villes vertes 5,6 ; Passeport 4,0 ; Avions 2,1 ; nouveau TikTok 1,1. Les trois premiers : pays ou villes, plus de 4 minutes.

## 6. Projections (PARI)
À 2:58 par vue engagée, en partant de 100 h :

| Objectif | Vues engagées | Vues affichées (x 2,15) | Par vidéo, 19 vidéos | Par vidéo, 104 vidéos |
|---|---|---|---|---|
| 3 000 h | 58 700 | 126 000 | 3 090 engagées | 565 |
| 8 000 h | 160 000 | 344 000 | 8 410 engagées | 1 540 |

Simulation (niveau de départ = médiane 93, moyenne 341 du premier tour, comptées comme engagées : plutôt généreux) :

| 19 vidéos (28/12 au 27/2) | Heures, médiane [80 % des cas] | 3 000 h | 8 000 h |
|---|---|---|---|
| Niveau de 2025 | 330 [210 ; 670] | < 1 % | < 0,1 % |
| 3 fois mieux | 780 [425 ; 1 800] | 3 % | 0,3 % |
| 10 fois mieux | 2 370 [1 180 ; 5 800] | 35 % | 5 % |

Avec 104 vidéos sur un an, au niveau de 2025 : 1 700 h ; 3 fois mieux : 4 900 h, 88 % pour 3 000 h, 16 % pour 8 000 h.

## 7. À faire
1. Suivre par vidéo : vues engagées, clics **par source**, secondes par vue engagée. Oublier la moyenne de la chaîne.
2. Ne plus toucher la miniature TikTok avant 1 000 nouveaux affichages.
3. Comparer chaque lancement à Avions et TikTok, au même âge.
4. Une capture : TikTok, onglet Portée, sources avec affichages et clics.
