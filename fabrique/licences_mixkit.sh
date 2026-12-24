# Vérifie la licence des clips Mixkit d'une vidéo. usage : bash licences_mixkit.sh <mixkit.json>   (résultats mémorisés dans licences_mixkit.txt)
# Seuls les clips « Video Free License » sont permis. « Restricted License » = usage personnel : interdit sur la chaîne.
M="$(dirname "$0")/licences_mixkit.txt"; touch "$M"
for id in $(python3 -c "import json,sys;print(*dict.fromkeys(json.load(open(sys.argv[1])).values()))" "$1"); do
 grep -q "^$id " "$M" && continue
 for n in 1 2 3 4 5 6 7 8 9 10; do c=$(curl -sL -m 20 -A 'Mozilla/5.0' "https://mixkit.co/free-stock-video/x-$id/" -o /tmp/lic_$$.html -w '%{http_code}'); [ "$c" = 429 ] || break; sleep 45; done
 l=$(grep -oiE '(Restricted|Video Free) License' /tmp/lic_$$.html | sort -u | tr '\n' ' '); [ "$c" = 200 ] && echo "$id ${l:-inconnue}" >> "$M" || echo "$id erreur $c"
 sleep 7; done
python3 - "$1" "$M" <<'P'
import json,sys
L=dict(l.strip().split(' ',1) for l in open(sys.argv[2]))
for k,i in json.load(open(sys.argv[1])).items():
    if L.get(str(i),'').strip()!='Video Free License': print('✗',k,i,L.get(str(i),'non vérifié'))
P
