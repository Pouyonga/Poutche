# planche d'images des animations : bash anim/essai.sh "noms" t1 t2 …
export MODS=/tmp/claude-0/s/126139746559/scratchpad/nm/node_modules SORTIE=/tmp/claude-0/s/126139746559/scratchpad/an
N="$1"; shift; export TT="$*"; echo $N | tr ' ' '\n' | xargs -P4 -n4 sh -c 'node anim/rendu.js "$@" --image $TT' _
L=$(for n in $N; do for t in $TT; do echo "$SORTIE/${n}_$t.jpg"; done; done); montage -label '%t' $L -tile 6x -geometry 480x270+3+3 -quality 85 $SORTIE/../an.jpg
