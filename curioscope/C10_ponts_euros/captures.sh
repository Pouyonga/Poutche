# vraies captures de sites : bash captures.sh [filtre]
N=https://99percentinvisible.org/episode/458-real-fake-bridges/transcript/; A=https://99percentinvisible.org/article/fact-follows-fiction-real-bridges-based-euro-banknote-artwork/; W=https://en.wikipedia.org/wiki; E=https://www.ecb.europa.eu
B=https://www.binnenlandsbestuur.nl/ruimte-en-milieu/spijkenisse-bouwt-eurobruggen; P="$E/press/pr/date/2026/html/ecb.pr261214~b573aaf2f2.fr.html"; D=https://www.domusweb.it/en/news/2026/12/15/new-euro-banknotes-buildings.html
cat <<L | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_swan50|$N|the 50 is the Rialto in Venice
d_mag|$N|He was the editor of a magazine called Bridge Design and Engineering
d_monpont|$N|This is my bridge, I recognize it.
d_neuilly|$N|The 100 Euro note was the Pont De Neuilly
d_inde|$N|it was an engraving of an ancient structure in India
d_bce|$E/euro/banknotes/current/design/html/index.fr.html|ils ne présentent aucun monument ou pont existant réellement
d_sens|https://fr.euronews.com/2026/07/27/visitez-tous-les-ponts-des-billets-en-euros-dans-une-seule-ville|symbolisent la communication entre les peuples d'Europe
d_blague|$B|Wat begon als een grap van een vormgever
d_sept|$B|waren zeven bruggen gepland en begroot
d_accord|$B|En zij hadden geen bezwaar
d_budget|$B|niet duurder hoefden te worden dan de begroting toeliet
d_dates|$W/Eurobridges_Spijkenisse|opened on 26 September 2013
d_cote|$W/Eurobridges_Spijkenisse|with only one side representing the banknotes
d_kitsch|$A|expressed amusement at the endeavor
d_neerl|https://the-low-countries.com/article/a-bridge-too-far-the-seven-euro-bridges|they are all Dutch bridges, which was never the plan
d_oiseaux|$P|« Fleuves et oiseaux : force et diversité »
d_millions|$P|près de 10 millions de participants
d_2030|$P|au début des années 2030
d_touraco|https://www.bceao.int/fr/content/billet-de-10000-fcfa|un couple d'oiseaux
d_batiments|https://www.whitemad.pl/en/new-euro-banknotes-they-feature-birds-and-real-life-buildings/|the designers have drawn on real-life buildings
L
