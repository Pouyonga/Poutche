# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
MV=https://www.moneyvox.fr/assurance/actualites/96771/assurances-voyage-et-telephonie-on-ne-voit-pas-du-tout-interet-du-client
BO=https://www.boursorama.com/actualite-economique/actualites/assurances-telephonie-et-voyages-pas-utiles-pour-les-clients-et-generent-de-nombreux-litiges-etrille-le-gendarme-des-assureurs-138b01f5a89666094460bb56bb48ff2a
SF=https://www.sfr.fr/offre-mobile/assurance-mobile
Q1=https://www.quechoisir.org/enquete-sfam-la-machine-s-emballe-n90118
Q2=https://www.quechoisir.org/actualite-assurance-pour-mobile-les-trop-belles-promesses-de-la-sfam-n46584
KG=https://kulturegeek.fr/news-170666/pratiques-commerciales-trompeuses-10-millions-euros-damende-lassureur-sfam-specialise-telephones
F3=https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/drome/indexia-le-pdg-sadri-fegaier-annonce-faire-appel-de-sa-condamnation-3082708.html
AC=https://www.actuarialpost.co.uk/article/eiopa-advise-improvements-to-sales-of-mobile-phone-insurance-8847.htm
cat <<L | grep -E "${1:-.}" > /tmp/caps_as.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps_as.txt
c w_deux "$MV" "Il nous semble totalement anormal que sur 10 euros de cotisations, seuls 2 servent effectivement"
c w_huit "$MV" "environ 8,50 euros reviennent au client"
c w_60 "$BO" "\"environ 60%\" d'entre elles sont liées à un défaut de consentement"
c w_comm "$BO" "les commissions de ceux qui les distribuent sont \"très élevées\""
c w_sfr "$SF" "14€99/mois"
c w_30 "$Q1" "en proposant 30 € de remise"
c w_10m "$KG" "a reçu une amende de 10 millions d’euros"
c w_appel "$F3" "à deux ans de prison, dont 16 mois ferme"
c w_susp "$F3" "L’appel étant suspensif"
c w_eiopa "$AC" "an average of 40% of the premium"
c w_5e "$Q2" "le vendeur touche une commission de 5 € bruts"
L
