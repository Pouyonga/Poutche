# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
cat <<L | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; case $2 in *larousse.fr*) export COOKIES=oui;; esac; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_lar|https://www.larousse.fr/dictionnaires/francais/enjailler|mot nouchi
d_lar2|https://www.larousse.fr/dictionnaires/francais/enjailler|altération de l'anglais to enjoy
d_cad|https://www.larousse.fr/dictionnaires/francais/cadeauter|offrir un cadeau
d_sie|https://www.larousse.fr/dictionnaires/francais/siester|aire la sieste
d_zou|https://www.larousse.fr/dictionnaires/francais/zouglou|mot nouchi
d_gaou|https://www.larousse.fr/dictionnaires/francais/gaou|Suggestions
d_fohi|https://www.larousse.fr/dictionnaires/francais/fohi|Suggestions
d_maq|https://www.larousse.fr/dictionnaires/francais/maquis|En Afrique, bar, dancing
d_rob|https://dictionnaire.lerobert.com/definition/enjailler|S'amuser, faire la fête
d_zone|https://www.dictionnairedelazone.fr/dictionary/definition/enjailler|on s'enjaillait
d_csm|https://www.csmonitor.com/World/Africa/2026/0714/african-french-francophonie-nouchi-darija|he saw a young Frenchman
d_cidj|https://www.cidj.com/bien-vivre/ses-loisirs/ma-go-iel-les-bails-genance-les-nouveaux-mots-du-petit-robert-2023|3 critères
d_mw|https://www.merriam-webster.com/dictionary/enjoy|from Anglo-French enjoir
d_an|https://anglo-norman.net/entry/enjoir|Merveille sey le roy e forment s'enjoi
d_temps|https://www.letemps.ch/culture/langue-moliere-senjaille-afrique|peut-être
L
