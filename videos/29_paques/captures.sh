# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout ${T:-55} node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
Q=https://www.quechoisir.org/actualite-chocolats-de-paques-la-baisse-du-cours-du-cacao-ne-profite-pas-aux-consommateurs-n175338/
Q25=https://www.quechoisir.org/actualite-chocolats-de-paques-tres-chers-lapins-n165528/
QT=https://www.quechoisir.org/actualite-cadmium-sucres-additifs-quels-sont-les-meilleurs-chocolats-de-paques-cette-annee-n175342/
I=https://www.insee.fr/fr/statistiques/serie/011815140
S=https://www.publicsenat.fr/actualites/economie/prix-du-chocolat-intermarche-et-carrefour-critiquent-les-hausses-abusives-demandees-par-des-grandes-marques-en-pleine-chute-des-cours-du-cacao
B=https://bofip.impots.gouv.fr/bofip/2033-PGP.html
TR=https://www.letribunaldunet.fr/food/chocolat-paques-classement-ufc-que-choisir-cadmium.html
BL=https://www.blick.ch/fr/suisse/suisse-les-stocks-de-lapins-en-chocolat-ne-sepuisent-pas-id21937818.html
H=https://www.24heures.ch/lindt-juge-trop-cher-le-lapin-de-paques-est-retire-des-rayons-901666183126
H2=https://www.24heures.ch/lindt-le-chocolatier-suisse-contraint-de-baisser-ses-prix-868230598718
JF=https://www.just-food.com/news/lindt-sprungli-cuts-sales-forecast/
cat <<L | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps_pq.txt; xargs -d '\n' -P 2 -I{} bash -c '{}' < /tmp/caps_pq.txt
c w_36 "$Q" "En 4 ans, les prix ont bondi de 36 %"
c w_marques "$Q" "Ferrero Rocher enregistre la plus forte augmentation"
c w_delai "$Q" "Le cacao destiné à Pâques 2026 a été acheté il y a de nombreux mois"
c w_mdd "$Q" "les chocolats de marque distributeur présentent des prix stables"
c w_kinder "$Q" "dépassent les 60 €/kg"
c w_438 "$Q25" "il coûte 4,38 € en moyenne"
c w_24 "$Q25" "avec un budget moyen de 24 € par foyer"
c w_insee "$I" "106,26" 1500
c w_senat "$S" "8 % à plus de 10 %"
c w_senat2 "$S" "Lindt et Ferrero"
c w_tva "$B" "les moulages de sujets ou d’objets"
c w_tva2 "$B" "relèvent du taux normal de la TVA les produits relevant des catégories"
c w_100 "$TR" "À 100 euros le kilo"
c w_canard "$TR" "À 19,90 euros le kilo"
c w_blick "$BL" "n'a pas permis de vider les rayons"
c w_hamb "$H" "retirer le célèbre lapin de Pâques Lindt de ses rayons"
c w_baisse "$H2" "Certains produits ont vu leur prix baisser de près de 20%"
c w_jf "$JF" "particularly Germany, Switzerland and Austria"
L
