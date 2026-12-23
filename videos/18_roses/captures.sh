# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1120} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
Q=https://www.quechoisir.org
cat <<L | grep -E "${1:-.}" > /tmp/caps18.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps18.txt
c w_flou "$Q/enquete-origine-des-fleurs-le-grand-flou-pour-les-consommateurs-n164940" "plus de 8 fleurs coupées sur 10 sont importées" 800
c w_ufc "$Q/action-ufc-que-choisir-saint-valentin-empoisonnee-100-des-fleurs-testees-sont-contaminees-n149160/" "montrent que 100 % des fleurs testées sont contaminées" 800
c w_46 "$Q/action-ufc-que-choisir-saint-valentin-empoisonnee-100-des-fleurs-testees-sont-contaminees-n149160/" "Nous avons retrouvé jusqu’à 46 résidus de pesticides différents sur un même bouquet" 800
c w_match "$Q/enquete-le-match-carbone-de-la-saint-valentin-rose-du-kenya-ou-fleur-locale-n148884/" "Kenya, Éthiopie, Équateur, Colombie essentiellement" 800
c w_nos "https://nos.nl/artikel/2599133-rivm-en-nvwa-geimporteerde-rozen-mogelijk-schadelijk-voor-gezondheid-en-milieu" "Daarvoor waarschuwen de Nederlandse Voedsel- en Warenautoriteit" 900
c w_ccrf "https://www.economie.gouv.fr/dgccrf/controle-qualite-des-fruits-et-legumes-frais-0" "origine" 900
c w_101 "https://www.interflora.fr/p/brassee-101-roses-rouge/0/FR" "Ce bouquet de 101 roses rouges petits boutons (40 cm) est idéal pour célébrer un évènement important" 900
L
