# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
cat <<'L' | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps_ec.txt; xargs -d '\n' -P 2 -I{} bash -c '{}' < /tmp/caps_ec.txt
c w_igas "https://lessentieldeleco.fr/7829-enseignement-prive-lucratif-la-rentabilite-passe-avant-les-cours/" "bon emploi des fonds publics"
c w_75 "https://www.75secondes.fr/etudes/galileo-40-du-chiffre-daffaires-depend-du-public-un-rapport-pointe-des-risques-structurels" "Digital College"
c w_178 "https://www.service-public.gouv.fr/particuliers/actualites/A18927" "178 €"
c w_letu "https://www.letudiant.fr/etudes/ecole-de-commerce/ecoles-de-commerce-les-frais-de-scolarite-ne-cessent-d-augmenter.html" "13.400"
L
