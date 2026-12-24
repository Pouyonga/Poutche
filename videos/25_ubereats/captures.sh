# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
cat <<'L' | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps_ue.txt; xargs -d '\n' -P 2 -I{} bash -c '{}' < /tmp/caps_ue.txt
c w_grille "https://merchants.ubereats.com/fr/fr/pricing/" "30%"
c w_grille33 "https://merchants.ubereats.com/fr/fr/pricing/" "33%"
c w_grille15 "https://merchants.ubereats.com/fr/fr/pricing/" "15 %"
c w_clcv "https://www.clcv.org/articles/plateformes-numeriques-de-livraison-de-repas-cest-le-consommateur-qui-paye" "30 % plus cher que sur place"
c w_clcv2 "https://www.clcv.org/articles/plateformes-numeriques-de-livraison-de-repas-cest-le-consommateur-qui-paye" "c'est donc le consommateur qui paye"
c w_accc "https://www.startupdaily.net/topic/global-tech/the-competition-watchdog-chowed-down-on-uber-eats-and-doordash-their-takeaway-is-you-pay-more-and-restaurants-get-less/" "average mark-ups ranged from 18% to 23%"
c w_perdu "https://www.startupdaily.net/topic/global-tech/the-competition-watchdog-chowed-down-on-uber-eats-and-doordash-their-takeaway-is-you-pay-more-and-restaurants-get-less/" "23% lost money"
c w_arpe "https://www.arpe.gouv.fr/actualites/plateformes-de-livraison-larpe-publie-son-analyse-2026-des-indicateurs-dactivite/" "entre –15,0 % et –22,4 %"
c w_ordra "https://www.ordrafood.fr/commission-uber-eats-restaurant" "30 %"
L
