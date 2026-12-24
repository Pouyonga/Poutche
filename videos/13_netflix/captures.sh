# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-1000} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
H=https://help.netflix.com/fr/node/24926/fr
A=https://help.netflix.com/fr/node/407/fr
cat <<L | grep -v "^#" | grep -E "${1:-.}" > /tmp/caps13.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps13.txt
c w_std "$H" "Standard : 14,99 € par mois"
c w_pub "$H" "Standard avec pub : 7,99 € par mois"
c w_prem "$H" "Premium : 21,99 € par mois"
c w_fin "$H" "L'offre Essentiel n'est plus proposée."
c w_ecrans "$H" "Regardez Netflix sur 4 appareils compatibles à la fois"
# w_annul, w_24, w_pause : node ouvre.js (volets à déplier)
#c w_annul "$A" "vous pouvez utiliser Netflix jusqu'à l'annulation automatique de votre compte à la fin de la période de facturation"
c w_2014 "https://www.lyoncapitale.fr/?p=91825" "Netflix sur 4 écrans à la fois en HD et ultra-HD : 11,99 € par mois"
c w_arrivee "https://www.clubic.com/actualite-505870-netflix-augmente-le-prix-de-certains-de-ses-abonnements-en-france-etes-vous-concerne.html" "la formule Essentiel coûtait 7,99 euros, la Standard, 8,99 euros, et la Premium, 11,99 euros"
c w_2015 "https://www.ozap.com/actu/netflix-augmente-son-prix-en-france/475095" "L'offre standard passe de 8,99 à 9,99 euros par mois."
c w_2017 "https://www.quechoisir.org/actualite-netflix-les-tarifs-augmentent-deja-n47152" "passe de 9,99 € à 10,99 €"
c w_2019 "https://www.clubic.com/video-streaming/netflix-svod/actualite-860995-netflix-augmente-tarifs-france.html" "passe à 15,99€/mois contre 13,99€/mois auparavant"
c w_2021 "https://www.ozap.com/actu/netflix-augmente-tous-ses-tarifs-en-france/607626" "coûte désormais 13,49 euros, au lieu de 11,99 euros"
c w_2025 "https://www.clubic.com/actualite-562563-mauvaise-nouvelle-pour-les-abonnes-netflix-augmente-serieusement-ses-prix-en-france.html" "Standard : 14,99 € par mois (contre 13,49 € auparavant)"
c w_silence "https://www.quechoisir.org/actualite-tarifs-de-netflix-et-ca-continue-encore-et-encore-n166124/" "Par simple soustraction, Netflix valorise donc à 7 € par mois le prix de la pub"
c w_ess "https://www.phonandroid.com/?p=2563721" "désormais plus accessible, mais les utilisateurs actuels"
c w_ess2 "https://www.universfreebox.com/article/568928/netflix-annonce-la-fin-de-son-offre-essentiel-sans-pub-en-france-pour-les-abonnes-actuels-ils-devront-migrer-ou-partir" "les utilisateurs qui y sont toujours abonnés se verront très bientôt forcés à passer à l'offre avec publicité"
c w_foyer "https://about.netflix.com/fr/news/update-on-sharing-may-fr" "Un compte Netflix est destiné à être utilisé par les membres d'un même foyer."
c w_599 "https://siecledigital.fr/2023/05/24/le-partage-de-compte-gratuit-sur-netflix-cest-fini/" "il paiera 5,99 euros de supplément chaque mois"
c w_amour "https://global.techradar.com/fr-fr/news/amazon-prime-video-se-moque-de-netflix-et-de-ses-restrictions-sur-le-partage-de-mots-de-passe" "l'amour est de partager un mot de passe"
c w_italie "https://movimentoconsumatori.it/notizie/comunicati/elenco/1438-netflix-accolta-azione-rappresentativa-di-mc-illegittimi-gli-aumenti-da-2017-a-2024" "sono stati dichiarati illegittimi gli aumenti unilaterali degli abbonamenti"
c w_motif "https://movimentoconsumatori.it/notizie/comunicati/elenco/1438-netflix-accolta-azione-rappresentativa-di-mc-illegittimi-gli-aumenti-da-2017-a-2024" "consentivano modifiche senza indicare nel contratto un giustificato motivo"
c w_appel "https://en.ilsole24ore.com/art/netflix-appeal-halts-the-obligation-to-provide-information-on-price-rises-following-the-court-ruling-AJQvsYcB" "Appeal halts the requirement to provide information following the ruling on price rises"
c w_koln "https://www.verbraucherzentrale.de/wissen/vertraege-reklamation/kundenrechte/urteil-zu-netflix-preiserhoehungen-unwirksam-millionen-betroffene-moeglich-107248" "Rund 200 Euro an überhöhten Zahlungen seit 2019 muss Netflix dem Kläger zurückerstatten."
c w_308 "https://www.cbnews.fr/node/103229" "Netflix a investi 308 millions d'euros au total"
c w_20 "https://www.cbnews.fr/node/103229" "oblige chaque acteur à consacrer au moins 20% de son chiffre d'affaires à la création"
c w_churn "https://www.ariase.com/streaming/actualite/netflix-est-devenu-tres-cher-pourtant-ses-abonnes-sont-ceux-qui-resilient-le-moins" "Netflix tombe, lui, à seulement 5,62 %."
c w_churnt "https://www.ariase.com/streaming/actualite/netflix-est-devenu-tres-cher-pourtant-ses-abonnes-sont-ceux-qui-resilient-le-moins" "Netflix"
c w_insee "https://www.insee.fr/fr/statistiques/serie/011814630" "102,72"
L
