# Vraies captures de sites, phrase surlignée. usage : bash captures.sh
c(){ LARGEUR=${4:-1120} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
M=https://www.mon-sejour-en-montagne.com; D=https://www.domaines-skiables.fr/news; A=https://www.alti-mag.com
{ cat <<X
c w_alpine "https://alpinemag.fr/skier-prix-forfaits-ski-2026-hausse-superieure-a-l-inflation/" "les forfaits augmentaient déjà plus vite que le coût de la vie avant la crise énergétique"
c w_mse "$M/tutos/salaire-taxes-remontees-mecaniques-comment-sont-fixes-les-prix-des-forfaits-de-ski/" "s’il y a moins de monde, cela pèse plus sur les skieurs" 700
c w_mse2 "$M/tutos/salaire-taxes-remontees-mecaniques-comment-sont-fixes-les-prix-des-forfaits-de-ski/" "on pourrait imaginer que le tarif ne bouge pas, voire qu’il baisse"
c w_cham "$M/actualites/les-prix-des-forfaits-de-ski-en-hausse-pour-l-hiver-2026-2027-dans-une-grande-station-des-alpes/" "sans réponse de cette dernière dans un délai de deux mois, les tarifs s’appliquent de fait" 700
c w_cham2 "$M/actualites/les-prix-des-forfaits-de-ski-en-hausse-pour-l-hiver-2026-2027-dans-une-grande-station-des-alpes/" "le forfait journalier MBU acheté en caisse grimpera à 104 €, contre 100 € aujourd’hui, 90 € deux ans plus tôt et 83 € durant la saison 2023-2024" 700
c w_bilan "$D/bilan-de-la-saison-dhiver-202526-la-france-redevient-premieres-destination-mondia/" "Il s’agit de la troisième meilleure saison jamais réalisée dans les stations françaises"
c w_tignes "$D/stations-de-ski-rentables/" "comme à Tignes depuis 2026, les capitaux sont entièrement publics"
c w_taxe "$D/stations-de-ski-rentables/" "La commune peut l'instituer jusqu'à 3 % des recettes de billetterie, le département jusqu'à 2 %"
c w_diff "$D/prix-forfait-ski-difference-stations/" "84,20 euros aux 3 Vallées, en Tarentaise"
c w_commune "$D/prix-forfait-ski-difference-stations/" "la collectivité (généralement la commune) reste l'autorité organisatrice qui approuve le prix des forfaits"
c w_alti "$A/tarifs-forfaits-de-ski/tarifs-forfaits-ski-alpes/tarifs-forfaits-ski-alpes-du-nord/savoie" "Tignes – Val d’Isère (alpin)" 700
c w_samedi "$A/alti-guide/forfaits-de-ski-qui-baissent-le-samedi" "le forfait du samedi coûte 27,40 €" 800
c w_moy "$A/alti-guide/que-paye-t-on-quand-on-paye-un-forfait-de-ski" "le forfait journée coûte en moyenne 40,99 € en 2026-2027, contre 39,70 € en 2025-2026, soit une hausse moyenne de 3,3 %" 800
c w_cda "https://news.compagniedesalpes.com/resultats-annuels-2025-2026/?lang=fr" "Le taux de marge d'EBO est ainsi passé de 36,9% à 39,7%" 800
c w_insee "https://www.insee.fr/fr/statistiques/9189458" "les prix à la consommation augmentent de 2,8 % sur un an" 800
c w_49 "$M/actualites/les-prix-des-forfaits-de-ski-en-hausse-pour-l-hiver-2026-2027-dans-une-grande-station-des-alpes/" "une journée de ski dans les domaines de Chamonix pourra descendre jusqu’à 49 €" 700
c w_elus "$M/actualites/les-prix-des-forfaits-de-ski-en-hausse-pour-l-hiver-2026-2027-dans-une-grande-station-des-alpes/" "la nouvelle majorité trouve globalement que cette hausse moyenne des tarifs est trop importante" 700
c w_3v "https://www.les3vallees.com/fr/guide/tous-les-forfaits-de-ski/forfaits-journees" "c’est toute la famille qui skie au tarif enfant" 800
X
grep -o 'https[^ ]*' /tmp/none 2>/dev/null; } | grep -E "${1:-.}" > /tmp/caps.txt; xargs -d '\n' -P 5 -I{} bash -c '{}' < /tmp/caps.txt
