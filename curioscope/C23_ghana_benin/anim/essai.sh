# planche d'images des animations : V=nom bash anim/essai.sh "noms" t1 t2 …
export MODS=${MODS:-/tmp/claude-0/s/175042824820/scratchpad/nm/node_modules} SORTIE=/tmp/claude-0/s/175042824820/scratchpad/an
cat anim/base.js anim/scenes.js > anim/page.js
N="$1"; shift; export TT="$*"; echo $N | tr ' ' '\n' | xargs -P4 -n1 sh -c 'node anim/rendu.js "$@" --image $TT 2>&1 | grep -E "Error|ERREUR|at Object" | cut -c1-200' _
L=$(for n in $N; do for t in $TT; do [ -f $SORTIE/${n}_$t.jpg ] && echo "$SORTIE/${n}_$t.jpg"; done; done); montage -label '%t' $L -tile 6x -geometry 480x270+3+3 -quality 85 $SORTIE/../an${V:-}.jpg
