# un aperçu par plan (0,25 s avant sa fin), 6 processus ; planches de 20 dans sec/pl*.jpg
rm -f apercus/*.png
python3 -c "
import sys,json;sys.path.insert(0,'../../fabrique')
from temps import resolve
T=json.load(open('timings.json'));S=json.load(open('scenes.json'))['scenes'];a=[resolve(s['start'],T) for s in S]+[T[-1]['end']]
t=[round(b-.25,2) for b in a[1:]]
if len(sys.argv)>1: t=[x for x in t if any(abs(x-float(v))<.6 for v in sys.argv[1:])]
[print(*t[i::6]) for i in range(6) if t[i::6]]" "$@" | xargs -P 3 -I{} sh -c 'python3 ../../fabrique/montage.py . --apercu {} >/dev/null 2>sec/ap_$$.log || tail -3 sec/ap_$$.log'
rm -f apercus/planche.png sec/pl0*.jpg
ls apercus/*.png | split -l 20 - /tmp/plx_; n=0; for f in /tmp/plx_*; do montage -label '%t' $(cat $f) -resize 620x -geometry +3+3 -tile 4x sec/pl0$n.jpg; n=$((n+1)); done; rm /tmp/plx_*; ls apercus | wc -l
