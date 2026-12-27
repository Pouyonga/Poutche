# vraies captures de sites : bash captures.sh (nom|url|phrase|largeur)
cat <<X | grep -E "${1:-.}" | xargs -P4 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
w_voisins|https://www.graphic.com.gh/features/reality-zone/ghana-news-throwback-august-4-1974-historic-feat-as-ghana-changed-over-to-driving-on-the-left.html|our neighbours were driving on the right|
w_slogan|https://www.graphic.com.gh/features/reality-zone/ghana-news-throwback-august-4-1974-historic-feat-as-ghana-changed-over-to-driving-on-the-left.html|The catchy communication slogan used at the time|
w_ecole|https://www.graphic.com.gh/features/reality-zone/ghana-news-throwback-august-4-1974-historic-feat-as-ghana-changed-over-to-driving-on-the-left.html|School children were not left out of the education|
w_volant|https://www.graphic.com.gh/features/reality-zone/ghana-news-throwback-august-4-1974-historic-feat-as-ghana-changed-over-to-driving-on-the-left.html|majority of vehicles on our roads had their steering wheels on the right|
X
