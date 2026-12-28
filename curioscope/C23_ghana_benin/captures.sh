# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
HA=https://api.parliament.uk/historic-hansard/commons/1956/dec/11/ghana-independence-bill; MJ=https://mjp.univ-perp.fr/constit/bj1841.htm; JO=https://www.myjoyonline.com/the-mps-who-opposed-the-name-ghana-founders-day-special/; CI=https://citinewsroom.com/2026/03/from-gold-coast-to-ghana-history-memory-and-the-naming-of-a-nation/; AF=https://independance.africamuseum.be/en/node/174
cat <<X | grep -E "${1:-.}" | xargs -P3 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; SURLIGNE="#ffb8a6" LARGEUR=${4:-760} timeout 100 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_ha_royaume|$HA|ancient kingdom, in what is now French territory|900
d_ha_vote|$HA|passed by 72 votes to none|900
d_ha_romantic|$HA|certain romantic associations|900
d_ha_local|$HA|in accordance with local wishes|900
d_mj_1893|$MJ|La colonie du Bénin est créée par décret|620
d_mj_vocable|$MJ|plus justement aux vastes territoires anglais|620
d_mj_erreurs|$MJ|erreurs géographiques|620
d_mj_conquete|$MJ|consacrer le souvenir de la conquête|620
d_jo_romant|$JO|not out of romanticism|
d_jo_braimah|$JO|why should we accept the name of a nation defeated by us|620
d_jo_edusei|$JO|the people who first proposed the name|
d_jo_absent|$JO|the opposition boycotted this session|
d_ci_titre|$CI|title of the ruler|
d_ci_akan|$CI|suggested Akanland|
d_ci_preuve|$CI|has not established a direct migration link|
d_af_gloire|$AF|glorious past|
d_af_confus|$AF|should not be confused|
d_kou_ins|https://en.wikipedia.org/wiki/Koumbi_Saleh|no inscription to unambiguously identify|
d_kou_bakri|https://en.wikipedia.org/wiki/Koumbi_Saleh|Al-Bakri never visited the region|
d_pres|https://presidence.bj/le-benin/histoire/|le plus résistant|
d_mali|https://mjp.univ-perp.fr/constit/mali1960.htm|22 septembre|620
d_dah|https://en.wikipedia.org/wiki/Republic_of_Dahomey|politically neutral|
d_congress|$CI|Ghana Congress Party|
d_bight|https://en.wikipedia.org/wiki/Bight_of_Benin|Kingdom of Benin|
d_ho|https://citinewsroom.com/2026/03/from-gold-coast-to-ghana-history-memory-and-the-naming-of-a-nation/|New Ghana|
d_trib|https://lanouvelletribune.info/2022/11/dimanche-30-novembre-1975-le-dahomey-devint-benin/|sa première dénomination, le Bénin|
d_nl|https://www.government.nl/latest/news/2025/06/18/benin-bronzes-from-the-netherlands-returning-home-to-nigeria|119|
d_nl2|https://www.government.nl/latest/news/2025/02/19/netherlands-to-return-looted-benin-bronzes-to-nigeria|looted|
d_alj|https://www.aljazeera.com/news/2025/6/21/the-netherlands-returns-119-stolen-sculptures-to-nigeria|1897|
d_jo_conseils|$JO|three territorial councils|
X
