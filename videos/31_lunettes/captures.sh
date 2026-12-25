# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 200 /tmp/cap_$1)"; }
export -f c
A=https://www.autoritedelaconcurrence.fr/fr/communiques-de-presse
AD=$A/plusieurs-marques-et-fabricants-de-lunettes-sanctionnes-pour-prix-de-vente
ES=$A/secteur-des-verres-optiques-lautorite-de-la-concurrence-sanctionne-hauteur-de
JS=https://www.je-simule.fr/guides/verres-progressifs-senior-2026-classe-a-reste-a-charge
OL=https://opticien-lunetier.media/2021/07/22/prix-imposes-aux-opticiens-luxottica-lourdement-sanctionne-par-lautorite-de-la-concurrence/
FN=https://fr.fashionnetwork.com/news/Prix-des-lunettes-imposes-aux-opticiens-125-millions-d-amende-pour-luxottica,1322318.html
AC=https://www.acuite.fr/actualites/marche/france/depenses-de-sante-2025-loptique-ralentit-les-a336574
SC=https://signal.conso.gouv.fr/fr/actualites/sante-100-pourcent
SP="https://www.service-public.gouv.fr/particuliers/vosdroits/F33950?quest0=1&quest1=0"
SE=https://selectra.info/assurance/mutuelle-sante/100-sante/optique
export AD ES JS OL FN AC SC SP SE
cat <<'L' | grep -E "${1:-.}" > /tmp/caps_lu.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps_lu.txt
c w_conseil "$AD" "elle avait diffusé à ses distributeurs des prix dits « conseillés »"
c w_retor "$AD" "retard ou suspension des livraisons de leurs magasins"
c w_police "$AD" "s’assimilait à une véritable « police des prix »"
c w_remise "$AD" "interdisant notamment les remises et les promotions"
c w_essilor "$ES" "81 067 400 euros"
c w_609 "$JS" "la DREES chiffre à 609 € le prix moyen"
c w_340 "$JS" "340 €"
c w_95 "$JS" "95 € pour un équipement simple"
c w_ol "$OL" "125,147 millions d’euros pour Luxottica"
c w_fn "$FN" "a infligé plus de 125 millions d'euros d'amende"
c w_acuite "$AC" "soit 69,4 % du total"
c w_79 "$SC" "79 % des opticiens"
c w_cible "$SC" "les établissements visés avaient été ciblés à la suite de signalements via SignalConso"
c w_devis "$SC" "Mentionnant au moins deux produits"
c w_ordo "$SP" "La durée de validité de l'ordonnance médicale est fixée à 3 ans"
c w_5ans "$SP" "5 ans pour l'ordonnance médicale"
c w_mix "$SE" "Vous pouvez associer une monture de classe A à des verres de classe B, ou l'inverse"
L
