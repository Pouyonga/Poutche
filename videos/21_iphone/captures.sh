# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
cat <<'L' | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps21.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps21.txt
c w_icloud "https://www.apple.com/fr/icloud/" "2,99 €"
c w_2011 "https://www.apple.com/newsroom/2011/06/06Apple-Introduces-iCloud/" "iCloud includes 5GB of free cloud storage"
c w_music "https://www.apple.com/fr/apple-music/" "11,99 €"
c w_certi "https://certideal.com/iphone-15-reparations/reparation-ecran-iphone-14-pro-max-ecran-neuf-13991" "179"
c w_piece "https://support.apple.com/fr-fr/102658" "Une pièce inconnue peut réduire la valeur de reprise de votre appareil."
c w_ralenti "https://www.quechoisir.org/actualite-iphone-ralentis-25-millions-d-euros-d-amende-pour-apple-n75643/" "pratique commerciale trompeuse par omission"
c w_bat "https://support.apple.com/fr-fr/101575" "arrêt inattendu"
c w_chargeur "https://www.apple.com/fr/shop/product/MD3J4ZM/A/" "19,00"
c w_coque "https://www.apple.com/fr/shop/iphone/accessories/cases-protection" "Coque en silicone"
c w_26 "https://www.apple.com/uk/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/" "the commission will be 26 percent"
c w_which "https://www.catribunal.org.uk/cases/16897724-consumers-association-which" "iCloud"
c w_dma "https://ec.europa.eu/commission/presscorner/detail/fr/ip_25_1085" "des amendes de 500 millions d'euros et de 200 millions d'euros respectivement"
c w_ordi "https://support.apple.com/fr-fr/108771" "Vous pouvez sauvegarder votre appareil à l'aide d'iCloud, de votre ordinateur, ou des deux."
c w_isoft "https://iphonesoft.fr/2025/07/17/youtube-premium-lite-7-99euro-alternative-moins-chere-france" "12,99"
c w_sans "https://www.apple.com/fr/shop/buy-iphone/iphone-17" "livré sans adaptateur secteur" 640
c w_256 "https://www.apple.com/fr/iphone-17/specs/" "256 Go"
c w_airpods "https://www.apple.com/fr/shop/accessories/all/headphones-speakers" "149,00 €"
c w_steer "https://ec.europa.eu/commission/presscorner/detail/fr/ip_25_1085" "Apple avait manqué à son obligation anti-steering"
L
