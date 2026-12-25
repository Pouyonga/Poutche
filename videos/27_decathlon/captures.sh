# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout ${T:-55} node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
DB=https://disclose.ngo/fr/article/decathlon-la-fabrique-des-forcats-du-textile-au-bangladesh
DR=https://disclose.ngo/fr/article/decathlon-revelations-sur-un-champion-de-lexploitation
DO=https://www.douane.gouv.fr/fiche/le-marquage-de-lorigine-france
LL="https://www.lalibre.be/economie/entreprises-startup/2025/02/05/il-nous-semble-important-de-vous-partager-les-details-de-nos-engagements-avant-meme-la-sortie-du-cash-investigation-decathlon-tente-de-rassurer-XWJRHRWBSFGZRK2YZUGNHBAQMY/"
cat <<L | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps_dk.txt; xargs -d '\n' -P 2 -I{} bash -c '{}' < /tmp/caps_dk.txt
c w_prix "$DB" "6,41 euros pour la version homme"
c w_vend "$DB" "Vendue 13 euros la paire"
c w_noms "$DB" "se refuse à communiquer le nom de ses partenaires de fabrication"
c w_paie "$DB" "87 euros par mois"
c w_heures "$DB" "10 heures de travail quotidien, 6 jours par semaine"
c w_rep "$DB" "qui ont été corrigées"
c w_docs "$DR" "des documents confidentiels obtenus par Disclose"
#c w_libre "$LL" "dont le tiers chinois"
#c w_roum "https://www.romania-insider.com/decathlon-products-manufactured-romania-june-2026" "50 million"
c w_douane "$DO" "Le marquage d’origine n’est pas obligatoire"
c w_douane2 "$DO" "n’impose l’apposition d’un marquage d’origine"
L
