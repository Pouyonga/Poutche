# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>sec/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 200 sec/cap_$1)"; }
export -f c
AM=https://ec.europa.eu/commission/presscorner/detail/fr/ip_26_1178
NO=https://ec.europa.eu/commission/presscorner/detail/fr/ip_26_2463
QC=https://www.quechoisir.org/enquete-temu-shein-petits-prix-maxi-risques-n172256/
CG=https://www.temu.com/fr/terms-of-use.html
DO=https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne
RC=https://rappel.conso.gouv.fr/fiche-rappel/16867/interne
IC=https://www.ici.fr/infos/societe/pres-de-la-moitie-des-produits-testes-sur-les-plateformes-shein-temu-aliexpress-sont-dangereux-selon-la-dgccrf-9137955
CL=https://laclepublique.fr/national/articles/2026/2026-11-01-petits-colis-douanes/
TX=https://taxation-customs.ec.europa.eu/customs/eu-customs-reform_en
FB=https://www.francebleu.fr/infos/societe/plus-de-la-moitie-des-produits-vendus-sur-shein-et-temu-presente-un-risque-pour-les-clients-denonce-l-ufc-que-choisir-5586055
export AM NO QC CG DO RC IC CL TX FB
cat <<'L' | grep -E "${1:-.}" > sec/caps.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < sec/caps.txt
c w_amende "$AM" "une amende de 200 millions d'euros"
c w_charg "$AM" "un pourcentage très élevé des chargeurs sélectionnés ne satisfaisaient pas aux essais de sécurité élémentaires"
c w_jouets "$AM" "une proportion élevée de jouets pour bébés testés présentait un risque moyen à élevé pour la sécurité"
c w_mystere "$AM" "un exercice de client mystère effectué par un organisme d'essai indépendant"
c w_nov "$NO" "Temu n'exige des vendeurs qu'ils fournissent des rapports d'essai que pour une très faible proportion de produits"
c w_enseigne "$NO" "un professionnel dont la boutique est fermée peut continuer à écouler ses produits par l'intermédiaire de ses autres enseignes"
c w_six "$NO" "une amende proportionnelle pouvant aller jusqu'à 6 % de son chiffre d'affaires mondial annuel"
c w_qc102 "$QC" "14 ont chauffé au-delà des températures maximales autorisées"
c w_qc102_ce "$QC" "21 n’arboraient pas le bon marquage"
c w_qc2 "$QC" "seuls 2 modèles (1 de chaque plateforme) ont répondu en tous points aux normes européennes"
c w_qcform "$QC" "des taux de formaldéhyde de 143 mg/kg et 164 mg/kg"
c w_qcsim "$QC" "des produits similaires sont toujours en ligne"
c w_qcbij "$QC" "seuls 6 achetés sur Shein et 1 sur Temu ont été déclarés non conformes"
c w_cgimp "$CG" "vous pouvez agir en tant qu'importateur pour certains produits achetés"
c w_cgcon "$CG" "le contrat d'achat de produits soit conclu uniquement entre vous et le Vendeur"
c w_cgresp "$CG" "nous ne serons en aucun cas responsables de toute action ou omission de tout tiers"
c w_cggar "$CG" "une garantie légale que le produit sera en conformité"
c w_dou "$DO" "un droit de douane forfaitaire de 3 € par catégorie d’article"
c w_dou2 "$DO" "des frais de traitement de 2 € par catégorie d'article"
c w_rc "$RC" "l'oeil se détache"
c w_dg "$IC" "75% de ces références ne sont pas conformes à la réglementation française"
c w_82 "$CL" "82 articles par million"
c w_cible "$CL" "Les prélèvements ciblaient volontairement les catégories présentant les risques les plus élevés"
c w_69 "$CL" "69 % de non-conformité"
c w_ref "$TX" "is no longer with the consumer but with the platforms, sellers or carriers"
c w_plat "$TX" "Online platforms become"
c w_rep "$FB" "rapidement retiré"
L
