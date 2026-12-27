# vraies captures de sites : bash sources/captures.sh [filtre]   (nom|url|phrase|largeur)
cat <<X | grep -E "${1:-.}" | xargs -P4 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-700} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_resid|https://support.google.com/youtube/answer/72851?hl=fr|Vous devez résider dans un pays ou une région où le Programme Partenaire YouTube est disponible.|
d_seuil|https://support.google.com/youtube/answer/12843009?hl=fr|passeront à 8 000 heures de visionnage qualifiées au cours des 365 derniers jours|
d_russie|https://support.google.com/youtube/answer/7101720?hl=fr|les créateurs en Russie ne pourront pas s'inscrire|
d_marches|https://support.google.com/youtube/answer/1342206?hl=fr|les annonceurs peuvent uniquement ajouter des pays où YouTube a lancé un site monétisé|
d_afrique|https://africa.googleblog.com/2013/08/being-youtube-content-creator-just-got.html|l'extension du Programme de partenariat YouTube au Ghana, au Nigeria, au Sénégal et à l'Ouganda|
d_domaines|https://africa.googleblog.com/2013/08/being-youtube-content-creator-just-got.html|Lorsque nous avons lancé les domaines YouTube au niveau local au Kenya, en Ouganda, au Nigeria, au Ghana et au Sénégal|
p_rtbf|https://www.rtbf.be/article/l-artiste-tiakola-tacle-youtube-et-defend-les-talents-africains-11741711|YouTube n'a pas souhaité faire de commentaire|
p_himra|https://benews.ci/himra-interpelle-youtube-sur-la-monetisation-en-cote-divoire/|2,3 millions|
p_pulse|https://www.pulse.ci/article/je-suis-numero-1-sur-youtube-je-veux-mon-djai-le-rappeur-himra-pousse-un-coup-de-gueule-contre-la-plateforme-2026091708044029059|je veux mon djai|
d_tanz|https://blog.google/intl/en-africa/company-news/inside-google/youtube-launches-in-tanzania-and/|YouTube monetization is now launched in Tanzania and Zimbabwe|
p_jersey|https://www.bailiwickexpress.com/news/jersey-creators-blocked-from-earning-youtube-ad-revenue/|For some reason, YouTube decides|
p_jersey2|https://www.bailiwickexpress.com/news/jersey-creators-blocked-from-earning-youtube-ad-revenue/|They still run adverts|
p_seneplus|https://www.seneplus.com/article/sur-youtube-les-artistes-senegalais-privilegies-dun-systeme-qui-ignore-leurs-voisins|Remarck|
p_marteau|https://www.seneplus.com/article/sur-youtube-les-artistes-senegalais-privilegies-dun-systeme-qui-ignore-leurs-voisins|a dépassé les 177 millions de vues|
p_mille|https://www.seneplus.com/article/sur-youtube-les-artistes-senegalais-privilegies-dun-systeme-qui-ignore-leurs-voisins|plus des 50 % des vues mais a rapporté moins de 1 000 euros|
p_ecoutes|https://www.seneplus.com/article/sur-youtube-les-artistes-senegalais-privilegies-dun-systeme-qui-ignore-leurs-voisins|Les revenus du titre sont venus presque entièrement des écoutes hors du continent|
d_biot|https://www.biot.gov.io/about/|around 2000 people on Diego Garcia|
p_man|https://support.google.com/youtube/thread/474831123|not available in your current location|
d_imsee|https://www.imsee.mc/|38 857|
p_rwanda|https://allafrica.com/stories/202601150336.html|We have been wondering for so long why our country is not eligible|
p_sika|https://www.sikafinance.com/marches/cote-divoire-la-ministre-francoise-remarck-annonce-larrivee-historique-de-la-monetisation-des-contenus-numeriques-des-2027_66305|obtenir rapidement la monétisation sur YouTube|760
X
