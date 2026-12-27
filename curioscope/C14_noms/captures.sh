# vraies captures de sites : bash captures.sh (nom|url|phrase|largeur)
cat <<L | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 60 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_keita|https://africasacountry.com/2024/06/stories-untold|a person who was a Traoré would become a Diop in Senegal, a person who was Diarra (Jara) would become Ndiaye, and vice versa.
d_carte|https://africasacountry.com/2024/06/stories-untold|With the ID cards delivered by the colonial authorities, one’s identity became fixed.
d_sissoko|https://africasacountry.com/2024/06/stories-untold|he became a Sissoko
d_sant|https://sites.bu.edu/ria/wolof/wolof-unit-2/|When used as a verb it means to thank, appreciate, or to be grateful.
d_salut|https://www.langmedia.fivecolleges.edu/resources/senegal/basic-communications/greetings-and-partings|the more respect is shown
d_360|https://afrique.le360.ma/societe/senegal-le-cousinage-a-plaisanterie-un-serieux-facteur-de-paix-et-de-stabilite-sociale_UK3EDRJ46VHJFOWXXOQAZ2WO6I/|un Ndiaye peut traiter un Diop de fou
d_unesco|https://burkina24.com/2026/12/02/parente-et-alliance-a-plaisanterie-lunesco-inscrit-la-pratique-commune-a-laes-sur-la-liste-du-patrimoine-culturel-immateriel-de-lhumanite/|L’inscription a été prononcée dans la matinée de ce mercredi 2 décembre 2026|760
d_insee|https://www.insee.fr/fr/statistiques/3536630|218 982
L
