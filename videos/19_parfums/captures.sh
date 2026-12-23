# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1120} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
Q=https://www.quechoisir.org/actualite-parfums-les-prix-s-envolent-n166596/
A=https://www.autoritedelaconcurrence.fr/fr/communiques-de-presse/14-mars-2006-ententes-verticales-dans-le-secteur-de-la-parfumerie-de-luxe
U=https://ec.europa.eu/commission/presscorner/detail/fr/ip_26_2574
cat <<L | grep -E "${1:-.}" > /tmp/caps19.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps19.txt
c w_hausse "$Q" "+ 29 % pour Miss Dior et surtout + 32 % pour No 5 de Chanel" 800
c w_alcool "$Q" "surtout que l’alcool éthylique, qui constitue près de 80 % d’une eau de parfum" 800
c w_energie "$Q" "La seule hausse du coût des matières premières et de l’énergie n’explique pas toutes ces augmentations" 800
c w_58 "$Q" "sont en moyenne 58 % plus élevés que ceux de la moins onéreuse" 800
c w_enseignes "$Q" "+ 35 % pour Sephora.fr et + 40 % pour Marionnaud.fr" 800
c w_agree "$Q" "elle ne semble pas être agréée par les marques" 800
c w_cour "https://www.quechoisir.org/actualite-parfums-une-entente-qui-coute-cher-n10057/" "Ils ont été condamnés à 40 millions d’euros d’amende" 800
c w_ec "$U" "La Commission a infligé des amendes d'un montant de total de 471,9 millions d'euros" 900
c w_ecfine "$U" "parfois, leurs activités dans le domaine des fragrances de parfumerie fine en général" 900
c w_echausse "$U" "des informations sur des objectifs d'augmentation des prix" 900
c w_gucci "https://www.loreal.com/fr/press-release/group/l-oreal-conclut-avec-kering-un-accord-de-licence-exclusive-mondiale--de-50-ans-pour-la-beaute-gucci/" "accord de licence exclusive de cinquante ans pour la création, le développement et la distribution des produits parfum" 900
c w_adlc "$A" "sanctionne 13 sociétés exploitant des marques de parfums et cosmétiques de luxe" 900
c w_police "$A" "Chaque entente organisée par le fournisseur s’est accompagnée de la mise en place d’une" 900
c w_ppi "$A" "ainsi que le taux de remise maximum qu’ils étaient autorisés à pratiquer" 900
c w_surplus "$A" "permet à tous d’augmenter puis de se partager le surplus obtenu au détriment du consommateur" 900
c w_mb "https://www.montblanc.com/fr-fr/collection/fragrances/montblanc-legend" "Montblanc Legend Elixir Eau de Parfum, 100ml" 1100
c w_reg "https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:02009R1223-20240424" "le nom ou la raison sociale et l'adresse de la personne responsable" 900
L
