# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
SBS="https://newsdig.tbs.co.jp/articles/sbs/373392?display=1"
cat <<X | grep -E "${1:-.}" | xargs -P4 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; SURLIGNE="#ffc2b0" LARGEUR=${4:-760} timeout 90 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_sbs|$SBS|「2種類の電気」|1120
d_sbs2|$SBS|富士川右岸と左岸でヘルツが異なります|1120
d_sbs40|$SBS|40年以上|1120
d_apple|https://support.apple.com/fr-fr/120548|de 50 à 60 Hz|
d_chuden|https://www.chuden.co.jp/energy/ene_about/electric/chishiki/mame_area/|洗濯機、タイマー、電気時計、電子レンジ|1120
d_ascii|https://ascii.jp/elem/000/004/050/4050063/|50Hz|
d_entsoe|https://www.entsoe.eu/news/2018/03/06/press-release-continuing-frequency-deviation-in-the-continental-european-power-system-originating-in-serbia-kosovo-political-solution-urgently-needed-in-addition-to-technical/|close to six minutes|
d_jt|https://www.japantimes.co.jp/news/2011/07/19/reference/japans-incompatible-power-grids/|Who then could have imagined|
d_jtcap|https://www.japantimes.co.jp/news/2011/07/19/reference/japans-incompatible-power-grids/|about 1 million kilowatts|
d_kaken|https://kaken.nii.ac.jp/ja/grant/KAKENHI-PROJECT-09780031/|資金・資材・人員の調達の見込みが立たなかった|
d_kakenlast|https://kaken.nii.ac.jp/ja/grant/KAKENHI-PROJECT-09780031/|最後のもの|
d_nikkei|https://www.nikkei.com/article/DGXNASFS06025_W2A300C1EE2001/|約10兆円|
d_kyuden|https://www.kyuden.co.jp/english/company/outline/history.html|Frequency unification within Kyushu is completed|
d_pont|https://www.pref.shizuoka.jp/machizukuri/dobokujimusho/fujidoboku/1046023/1065031.html|399.4m|
d_taito|https://www.city.taito.lg.jp/gakushu/shogaigakushu/shakaikyoiku/bunkazai/yuukeibunkazai/koukosiryou/minamimotomati.html|50ヘルツの起源|
d_jtown|https://j-town.net/2022/10/20339792.html?p=all|うち50 ヘルツだけど、お隣さん60 ヘルツ|
X
