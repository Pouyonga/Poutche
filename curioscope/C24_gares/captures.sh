# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
cat <<Y | grep -E "${1:-.}" | xargs -P3 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; SURLIGNE="#ffd08a" LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_histo|https://www.historail.fr/grands-evenements/horloges-de-gare-et-horaires-des-trains-au-xixe-siecle/|9 minutes et 21 secondes|
d_matin|https://www.webastro.net/forums/topic/80966-il-y-a-cent-ans-le-9-mars-1911-la-france-se-raccorde-enfin-au-temps-universel/|les horloges extérieures des gares furent arrêtées|
d_sncf|https://www.sncf-connect.com/aide/portes-embarquement|2 minutes avant le départ|
d_cook|https://chestofbooks.com/crafts/scientific-american/Scientific-American-Reference-Book/Standard-Time.html|5 minutes slower|
d_vox|https://voxbaguette.com/trois-horloges-pour-rater-son-train/|1887|
Y
