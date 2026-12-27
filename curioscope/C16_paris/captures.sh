# vraies captures de sites : bash captures.sh (nom|url|phrase|largeur)
cat <<X | grep -E "${1:-.}" | xargs -P4 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
w_const|https://www.conseil-constitutionnel.fr/les-constitutions-dans-l-histoire/constitution-de-1852-second-empire|Les maires seront nommés par le pouvoir exécutif|
w_palissy|https://pop.culture.gouv.fr/notice/palissy/PM92000501|Corbusier à Boulogne-Billancourt|
w_lc2|https://www.fondationlecorbusier.fr/visite/appartement-le-corbusier-paris/|à la frontière entre Paris et Boulogne|
w_fourcaut|https://www.pierremansat.com/article-1860-agrandir-paris-la-transcription-de-vivre-sa-ville-56590194.html|on ne comprend pas pourquoi on s'est arrêté là|430
w_berlin|https://www.berlin.de/en/history/8481401-8619314-greater-berlin-act.en.html|The area increased from 65.72 square kilometres (Old Berlin) to 878.1 square kilometres|
w_insee|https://www.insee.fr/fr/statistiques/9167359?geo=COM-38375|91|700
w_geo|https://geo.api.gouv.fr/decoupage-administratif/communes|surface|620
X
