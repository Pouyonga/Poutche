# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
cat <<X | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; case $2 in *larousse.fr*) export COOKIES=oui;; esac; LARGEUR=${4:-760} timeout 90 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
w_bede|https://www.gutenberg.org/cache/epub/38326/pg38326-images.html|coming over into Britain, as is reported, from Armorica|600
w_cesar|https://www.thelatinlibrary.com/caesar/gall7.shtml|Armoricae appellantur|560
w_liste|https://www.thelatinlibrary.com/caesar/gall7.shtml|Curiosolites, Redones, Ambibarii, Caletes, Osismi, Veneti|560
w_bleu|https://www.thelatinlibrary.com/caesar/gall5.shtml|Omnes vero se Britanni vitro inficiunt|560
w_gregoire|https://www.thelatinlibrary.com/gregorytours/gregorytours4.shtml|Brittanias petiit|560
w_larousse|https://www.larousse.fr/encyclopedie/autre-region/Bretagne/110137|les obligèrent à émigrer|640
w_jord|https://www.thelatinlibrary.com/iordanes1.html|duodecim milia|560
w_1604|https://archontology.org/nations/uk/england/king_england/01_kingstyle_1604.php|KING OF GREAT BRITTAINE
w_llydaw|https://en.wiktionary.org/wiki/Llydaw|Brittany|480
w_peints|https://en.wikipedia.org/wiki/Britain_(place_name)|painted ones
w_1604b|https://archontology.org/nations/uk/england/king_england/01_kingstyle_1604.php|, FRANCE, AND IRELAND
w_bedelat|https://www.thelatinlibrary.com/bede/bede1.shtml|ut fertur|560
X
