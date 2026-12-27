# vraies captures de sites : bash captures.sh (nom|url|phrase|largeur)
cat <<L | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_insee|https://www.insee.fr/fr/statistiques/8257369|Dans les 18e, 19e et 20e arrondissements de Paris, le taux de pauvreté en 2021 est entre 20 % et 30 %.
d_mars|https://www.insee.fr/fr/statistiques/1285915|Marseille juxtapose ainsi une population pauvre au nord de la ville à une population plus aisée au sud.
d_petty|https://www.gutenberg.org/cache/epub/61588/pg61588-images.html|of the year from the West|
d_puant|https://www.gutenberg.org/cache/epub/61588/pg61588-images.html|fumes, steams, and stinks of the whole Easterly Pyle
d_chelsea|https://www.gutenberg.org/cache/epub/61588/pg61588-images.html|The Kings Pallace will be near
d_smog|https://weather.metoffice.gov.uk/learn-about/weather/case-studies/great-smog|About 4,000 people were known to have died|
d_lois|https://weather.metoffice.gov.uk/learn-about/weather/case-studies/great-smog|This included the Clean Air Acts of 1956 and 1968|
d_phal|https://butterfly-conservation.org/moths/peppered-moth|were once dominant in industrial areas with high levels of pollution|900
d_vent|https://www.paris.fr/pages/etat-des-lieux-de-la-qualite-de-l-air-a-paris-7101|70% des cas|900
L
