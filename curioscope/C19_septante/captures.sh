# vraies captures de sites : bash captures.sh (nom|url|phrase|largeur)
cat <<X | grep -E "${1:-.}" | xargs -P4 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
w_tlfi|https://www.cnrtl.fr/definition/octante/adjectif|instantanément|620
w_tlfi2|https://www.cnrtl.fr/definition/octante/adjectif|l'école libre|620
w_pagnol|https://fr.wiktionary.org/wiki/septante|plus de septante|760
w_julien|https://francaisdenosregions.com/2024/11/16/septante-et-nonante/|Saint-Julien|760
w_age|https://francaisdenosregions.com/2024/11/16/septante-et-nonante/|âgé|760
w_huit|https://francaisdenosregions.com/2024/11/16/septante-et-nonante/|huitante|760
X
