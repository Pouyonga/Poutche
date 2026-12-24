# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
cat <<'L' | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps_co.txt; xargs -d '\n' -P 2 -I{} bash -c '{}' < /tmp/caps_co.txt
c w_signes "https://www.coca-cola.com/fr/fr/social/produit-en-france" "Signes"
c w_bofip "https://bofip.impots.gouv.fr/bofip/11575-PGP.html/identifiant=BOI-BAREME-000038-20251224" "35,63"
c w_bofip21 "https://bofip.impots.gouv.fr/bofip/11575-PGP.html/identifiant=BOI-BAREME-000038-20251224" "21,38"
c w_qc "https://www.quechoisir.org/actualite-inflation-alimentaire-coup-de-chaud-au-rayon-des-boissons-rafraichissantes-n167680/" "3,12 €"
c w_taxe "https://www.quechoisir.org/actualite-inflation-alimentaire-coup-de-chaud-au-rayon-des-boissons-rafraichissantes-n167680/" "35 centimes"
c w_nz "https://www.consumer.org.nz/about-us/media-releases/pepsi-beats-coke-in-consumer-nz-s-blind-taste-test" "Nine out of 11 participants said they preferred Coca-Cola"
c w_ingcrf "https://fr.openfoodfacts.org/produit/3560070824700" "acide phosphorique"
c w_ingcoca "https://fr.openfoodfacts.org/produit/5449000267412" "acide phosphorique"
L
