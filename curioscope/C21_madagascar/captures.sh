# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
KU=https://pmc.ncbi.nlm.nih.gov/articles/PMC4870696/; PI=https://pmc.ncbi.nlm.nih.gov/articles/PMC5559028/
cat <<X | grep -E "${1:-.}" | xargs -P1 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; SURLIGNE="#ffd9a0" LARGEUR=${4:-760} timeout 100 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_ku_soeur|$KU|closest sister language|
d_ku_terres|$KU|remote inland areas|
d_ku_golfe|$KU|200 kilometres|
d_raphia|https://www.cnrtl.fr/etymologie/raphia|Empr. au malg.|
d_academie|https://www.dictionnaire-academie.fr/article/A9R0337|Mot|
d_barat|https://press-files.anu.edu.au/downloads/press/p69411/html/ch04s02.html|‘North’ < Malay barat ‘West’|
d_pi_adn|$PI|the African component is 59.4|
d_pi_sept|$PI|700 individuals|
d_pi_ling|$PI|the Austronesian linguistic background|
d_cox|https://pmc.ncbi.nlm.nih.gov/articles/PMC3367776/|approximately 30 women|
d_crow|https://pmc.ncbi.nlm.nih.gov/articles/PMC4914162/|18 sites|
d_insee|https://www.insee.fr/fr/statistiques/6467148|maîtriser le shimaoré et 18 % le kibushi|
d_insee2|https://www.insee.fr/fr/statistiques/6467148|le kibushi|
d_ranom|https://malagasyword.org/bins/teny2/ranomafana|eau chaude|
d_maso|https://malagasyword.org/bins/teny2/masoandro|soleil|
d_dawn|https://www.dawn.com/news/348349|Madagascar|
d_ship|https://fr.wikipedia.org/wiki/Borobudur|bateau|
d_ship2|https://en.wikipedia.org/wiki/Borobudur_ship|Madagascar|
d_pollex|https://pollex.eva.mpg.de/entry/tolu/|Tahitian|
d_guerre|https://www.cnrtl.fr/etymologie/guerre|frq.|
d_matahari|https://en.wiktionary.org/wiki/matahari|matahari|
d_wold|https://wold.clld.org/vocabulary/28|Alexander Adelaar|
d_abvd|https://abvd.clld.org/languages/215|Adelaar|
d_ambato|https://malagasyword.org/bins/teny2/Ambatolampy|vato|
d_barito|$KU|Southeast Barito languages|
d_mer|$KU|do not exhibit any particular mastery of seafaring|
d_sambo|https://press-files.anu.edu.au/downloads/press/p69411/html/ch04s02.html|‘boat, vessel’|
d_marins|https://press-files.anu.edu.au/downloads/press/p69411/html/ch04s02.html|Malays were seafarers|
d_tatu|https://en.wiktionary.org/wiki/tatu#Swahili|three|
d_nosy|https://malagasyword.org/bins/teny2/nosy|île|
X
