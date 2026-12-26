C=https://www.chartsinfrance.net/Indila
cat > /tmp/claude-0/s/773321314082/scratchpad/liste3 <<X
d_milliard|https://www.radiofrance.fr/franceinter/grace-a-tiktok-ce-hit-d-indila-est-la-premiere-chanson-en-francais-a-depasser-le-milliard-de-vues-sur-youtube-4970420|est la première chanson en langue française à avoir franchi ce cap
d_hymne|https://www.radiofrance.fr/franceinter/grace-a-tiktok-ce-hit-d-indila-est-la-premiere-chanson-en-francais-a-depasser-le-milliard-de-vues-sur-youtube-4970420|a été choisie comme "hymne" de l'influenceur Andrew Tate
d_jamais|$C/news-132514.html|elle n'a jamais donné un seul concert, que ce soit dans l'Hexagone ou à l'étranger
d_fini|$C/news-132514.html|fini depuis décembre
d_feu|$C/news-132514.html|l'on ne sait jamais quand ils donneront le feu vert
d_label|$C/news-132514.html|des différends artistiques entre son label et son équipe auraient éclaté
d_age|https://www.leparisien.fr/musique/albums/video-indila-le-tube-surprise-de-l-hiver-27-01-2014-3532007.php|on lui donne de 26 à 33 ans
d_partout|https://www.leparisien.fr/musique/albums/video-indila-le-tube-surprise-de-l-hiver-27-01-2014-3532007.php|Elle est partout… et nulle part
d_nais|https://www.leparisien.fr/musique/albums/video-indila-le-tube-surprise-de-l-hiver-27-01-2014-3532007.php|Je nais avec cet album, avant je n'existais pas
d_ombre|https://www.leparisien.fr/musique/albums/video-indila-le-tube-surprise-de-l-hiver-27-01-2014-3532007.php|je me complaisais dans l'ombre des rappeurs que j'accompagnais, cela me sécurisait
d_troisans|https://www.terrafemina.com/article/indila-les-concerts-ce-nest-pas-pour-tout-de-suite_a197937/1|j'ai mis trois ans pour l'enregistrer
d_racine|https://www.booska-p.com/musique/indila-la-rarete-comme-manifeste-artistique/|premier album à détrôner Racine Carrée de Stromae
d_pologne|$C/news-95467.html|est la meilleure vente de l'année 2014 en Pologne
d_victoire|https://www.purepeople.com/article/victoires-2015-christine-indila-calogero-guetta-un-voyage-mouvemente_a155059/1|Merci aux votants
d_burn|$C/news-112143.html|Je n'ai pas vécu de burn-out
d_avance|$C/news-112143.html|très bien avancé
d_donne|$C/news-112143.html|j'avais plus ou moins proposé et donné l'essentiel de ce que j'avais à donner
d_discret|$C/news-112143.html|dans la plus grande des discrétions parce que c'est dans cet état-là que je me sens le mieux
d_reagi|$C/news-124917.html|qui n'a pas encore réagi à cette actualité
d_britney|$C/news-124917.html|Britney Spears utilise souvent ses chansons
d_usa|https://www.lalibre.be/culture/musique/2025/11/20/qui-sont-les-artistes-francaises-les-plus-streamees-aux-etats-unis-2N5MMW22UFEIZAEYCKQKZ7GRKQ/|est Indila
d_buc|https://24life.ro/indila-la-bucuresti-mini-show-maxi-dezamagire/|au fost înghesuite două concerte, unul la ora 16, altul la 19
d_buc2|https://adpm.ro/indila-criticata-dupa-concertul-de-la-bucuresti-video/|Indila a sustinut aseara primul sau concert la Sala Palatului din Bucuresti
d_anonymat|$C/news-117471.html|C’est essentiel pour moi de vivre dans l’anonymat pour cette raison. Je ne me suis jamais identifiée à mon succès
d_dizaines|$C/news-117471.html|J’ai énormément de chansons enregistrées, plusieurs dizaines
d_usa2|https://www.sortiraparis.com/en/what-to-see-in-paris/concerts-music-festival/articles/337212-music-female-artists-streaming-usa|The 9 most streamed French female artists in the United States in 2025
d_frein|https://www.purebreak.com/news/indila-absente-de-la-scene-mediatique-j-ai-decide-de-mettre-le-frein/87839|J'ai décidé de mettre le frein. Ca devient parfois nécessaire
d_pont|https://www.leparisien.fr/culture-loisirs/musique/lalbum-est-fini-une-tournee-se-prepare-indila-enfin-de-retour-onze-ans-apres-derniere-danse-07-05-2025-BAUZNX3BK5EZDAL25R5YKK3AXI.php|fonce sur un cheval au galop sur le pont Bir-Hakeim
X
S=/tmp/claude-0/s/773321314082/scratchpad
[ -n "$1" ] && grep -E "^($1)\|" $S/liste3 > $S/l3b || cp $S/liste3 $S/l3b
export S; xargs -a $S/l3b -d '\n' -P 6 -I{} bash -c 'IFS="|" read n u p <<< "$1"; LARGEUR=${LG:-760} timeout 75 node ../../fabrique/capture_web.js "$u" assets/$n.png "$p" >$S/cap_$n.log 2>&1 && echo "ok $n" || echo "KO $n $(tail -1 $S/cap_$n.log | cut -c1-140)"' _ {}
