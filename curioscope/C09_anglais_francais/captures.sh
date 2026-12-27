# vraies captures de sites : bash captures.sh (nom|url|phrase, 5 à la fois)
C=https://www.cnrtl.fr/etymologie; M=https://www.merriam-webster.com/dictionary; W=https://en.wikipedia.org/wiki
cat <<L | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 70 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_budget|$C/budget|L'angl. budget a été empr. à l'a. fr. bougette « petit sac de cuir »
d_barbarie|$C/budget|Quelle barbarie!
d_tennis|$C/tennis|exclam. du joueur qui lançait la balle
d_sport|$C/sport|empr. à la var. desport
d_ticket|$C/ticket|issu de l'a. fr. qui est à l'orig. de étiquette
d_mousseron|$C/mousseron|1532 mousseron
d_quart|$W/Foreign-language_influences_in_English|French (including Old French: 11.66%; Anglo-French: 1.88%; and French: 14.77%): 28.30%;
d_sky|$M/sky|from Old Norse skȳ cloud
d_mushroom|$M/mushroom|from Anglo-French musherum, musseron
d_house|$M/house|from Old English hūs
d_squirrel|$M/squirrel|from Anglo-French escurel, esquirel
d_curfew|$M/curfew|signal given to bank the hearth fire
d_mortgage|$M/mortgage|from mort dead
d_mayday|$M/mayday|short for venez m'aider "come help me"
d_wardrobe|$M/wardrobe|from Anglo-French *warderobe, garderobe
d_war|$M/war|from Anglo-French werre, guerre
d_normands|https://www.merriam-webster.com/wordplay/norman-conquest-new-english-words|William put French-speaking Normans in nearly all of the positions of power
d_chic|https://www.merriam-webster.com/wordplay/norman-conquest-new-english-words|it's often the more formal- and fancy-sounding words that have the French pedigree
d_cent|$W/Most_common_words_in_English|all of the first hundred of the most common words in English are of either Old English or Old Norse origin
d_moitie|$W/Most_common_words_in_English|the first 100 words make up about half of all written English
d_ivanhoe|https://www.gutenberg.org/files/82/82-h/82-h.htm|and is called pork, when she is carried to the Castle-hall to feast among the nobles
d_beef|$M/beef|an ox, cow, or bull in a full-grown or nearly full-grown state
d_mutton|$M/mutton|from Anglo-French mutun ram, sheep, mutton
d_poignee|https://www.oed.com/discover/middle-english-an-overview|The securely identified pre-Conquest borrowings from French amount to barely a handful
d_pic|https://www.oed.com/discover/middle-english-an-overview|The greatest peak of first examples of French borrowings in English comes in the late fourteenth and early fifteenth centuries
d_domaines|https://www.oed.com/discover/middle-english-an-overview|law, government, business, and religion
d_elite|https://www.oed.com/discover/middle-english-an-overview|the ruling elite in England (in church as well as state) were French speakers
d_loi|$W/Pleading_in_English_Act_1362|largely unknown to the common people of England
d_loifr|https://user.keio.ac.jp/~rhotta/hellog/2018-04-05.html|Yet it does so in French
d_henri|$W/Henry_IV_of_England|Henry was the first English ruler whose mother tongue was English
d_mansion|$M/mansion|from Anglo-French
d_commence|$M/commence|from Anglo-French comencer
d_leroy|$W/Le_Roy_le_veult|is a Norman French phrase used in the Parliament of the United Kingdom
d_devise|$W/Royal_coat_of_arms_of_the_United_Kingdom|Dieu et mon droit
L
