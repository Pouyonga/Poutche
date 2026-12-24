# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
cat <<'L' | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps26.txt; xargs -d '\n' -P 2 -I{} bash -c '{}' < /tmp/caps26.txt
c w_xp "https://www.epson.fr/fr_FR/produits/imprimantes/inkjet/grand-public/imprimante-multifonction-jet-d%E2%80%99encre-a4-expression-xp-2200-et-6%C2%A0mois-d%E2%80%99encre-offerts-avec-l%E2%80%99abonnement-readyprint-flex/p/34101" "69,99 €"
c w_604 "https://www.epson.fr/fr_FR/produits/ink-and-paper/consommables-encre/multipack-4-colours-604xl-ink/p/35514" "101,99 €" 1400
c w_350 "https://www.epson.fr/fr_FR/produits/ink-and-paper/consommables-encre/multipack-4-colours-604xl-ink/p/35514" "350 pages en couleur"
c w_b104 "https://www.epson.fr/fr_FR/produits/ink-and-paper/consommables-encre/gamme-d%E2%80%99encres-ecotank%C2%A0104/p/22809" "11,99 €"
c w_7500 "https://www.epson.fr/fr_FR/produits/ink-and-paper/consommables-encre/gamme-d%E2%80%99encres-ecotank%C2%A0104/p/22809" "7 500 pages en couleur"
c w_72 "https://www.epson.fr/fr_FR/produits/ink-and-paper/consommables-encre/gamme-d%E2%80%99encres-ecotank%C2%A0104/p/22809" "Jusqu'à 72 cartouches d'encre dans un seul jeu de bouteilles"
c w_et "https://www.epson.fr/fr_FR/produits/imprimantes/inkjet/grand-public/solution-d%E2%80%99impression-multifonction-a4-wi-fi-et-airprint-ecotank%C2%A0et-2910-%C3%A9quip%C3%A9e-de-r%C3%A9servoirs-d%E2%80%99encre%2C-avec-jusqu%E2%80%99%C3%A0-3%C2%A0ans-d%E2%80%99encre-inclus/p/53656" "259,99 €"
c w_etb "https://www.epson.fr/fr_FR/produits/imprimantes/inkjet/grand-public/solution-d%E2%80%99impression-multifonction-a4-wi-fi-et-airprint-ecotank%C2%A0et-2910-%C3%A9quip%C3%A9e-de-r%C3%A9servoirs-d%E2%80%99encre%2C-avec-jusqu%E2%80%99%C3%A0-3%C2%A0ans-d%E2%80%99encre-inclus/p/53656" "Quatre bouteilles d'encre individuelles de 65 ml"
c w_ts "https://www.ldlc.com/fiche/PB00591506.html" "Canon PIXMA TS3750i Noir"
c w_pg "https://www.ldlc.com/fiche/PB00591506.html" "61€95" 1400
c w_parfum "https://www.quechoisir.org/actualite-encre-d-imprimante-un-produit-de-luxe-n95760/" "Avec une eau de parfum, on atteint 1,20 £ (1,39 €)."
c w_mlencre "https://www.quechoisir.org/actualite-encre-d-imprimante-un-produit-de-luxe-n95760/" "on crève le plafond à… 2,42 £, soit 2,82 €"
c w_cout "https://www.quechoisir.org/guide-d-achat-cartouches-d-encre-n4015/" "vendues quasiment à prix coûtant"
c w_3060 "https://www.quechoisir.org/guide-d-achat-cartouches-d-encre-n4015/" "entre 30 et 60 % d'économie"
c w_italie "https://en.agcm.it/en/media/press-releases/2020/12/PS11144" "it denies printing when it recognizes non-original cartridges"
c w_10m "https://en.agcm.it/en/media/press-releases/2020/12/PS11144" "HP fined 10 million euros"
c w_abo "https://instantink.hpconnected.com/fr/fr/l/v2" "1,79 €"
c w_ink "https://instantink.hpconnected.com/fr/fr/terms" "HP désactivera à distance les Cartouches d'abonnement"
c w_hop "https://www.halteobsolescence.org/suite-proces-epson-imprimante/" "25 février 2027"
c w_parquet "https://www.halteobsolescence.org/suite-proces-epson-imprimante/" "bloquant les impressions alors que l'encre contenue dans la cartouche n'est pas épuisée"
c w_aveu "https://www.theregister.com/2025/03/19/hp_printer_lawsuit_settled/" "We lose money on the hardware, we make money on the supplies"
c w_mauvais "https://www.theregister.com/2024/01/19/hps_ceo_spells_it_out/" "it's a bad investment"
L
