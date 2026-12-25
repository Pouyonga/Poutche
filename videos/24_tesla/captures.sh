# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
AR=https://www.largus.fr/actualite-automobile/tesla-model-3-2023-prix-et-equipements-de-la-berline-electrique-30024299.html
AU=https://lautomobiliste.fr/24/03/2025/tesla-occasion-baisse-des-prix/
TM=https://www.tesla-mag.com
cat <<L | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps_ts.txt; xargs -d '\n' -P 3 -I{} bash -c '{}' < /tmp/caps_ts.txt
c w_bourso "https://www.boursorama.com/bourse/actualites/tesla-baisse-ses-tarifs-a-travers-le-monde-vers-une-guerre-des-prix-d0024a5ac924748b8f305fcbf70f4e90" "8.500 euros"
c w_argus1 "$AR" "de 53 490 à 44 990 €"
c w_argus2 "$AR" "un nouveau rabais de 3 000 €"
c w_argus3 "$AR" "juste revenu au tarif en vigueur en janvier 2022"
c w_as1 "$AU" "35 564 € à 27 600 €"
c w_as2 "$AU" "18,3 %"
c w_as3 "$AU" "7,3 %"
c w_as4 "$AU" "une vague de communication négative"
c w_nov "$TM/tesla-occasion-prix-baisse-novembre-2026/" "59 affichent un prix plus bas"
c w_immat "$TM/immatriculations-tesla-france-bilan-novembre-2026/" "contre 1 591 un an plus tôt"
c w_occ "$TM/combien-coute-une-tesla-doccasion-prix-et-analyse-pour-la-model-3-et-la-model-y/" "la Model 3 démarre à 36 990 €"
c w_occ2 "$TM/combien-coute-une-tesla-doccasion-prix-et-analyse-pour-la-model-3-et-la-model-y/" "prix médian 31 300 €"
c w_argus4 "$AR" "à partir de 36 990€, bonus écologique de 5 000 € déduit"
c w_med "$TM/tesla-occasion-certifiee-prix-releve-novembre-2026/" "celle de 2023 à 30 150 €"
c w_geo "https://www.geotab.com/fr/espace-presse/etude-sante-batterie-ve-recharge-rapide/" "2,3 %"
c w_geo2 "https://www.geotab.com/fr/blog/degradation-batterie-vehicule-electrique/" "81,6 %"
L
