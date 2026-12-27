# planche d'images des animations : bash anim/essai.sh "noms" t1 t2 …
export MODS=${MODS:-/tmp/claude-0/s/261772280566/scratchpad/onu/nm/node_modules} SORTIE=${SORTIE:-/tmp/claude-0/s/261772280566/scratchpad/an}
cat anim/base.js anim/ville.js anim/scenes.js > anim/page.js
N="$1"; shift; export TT="$*"; echo $N | tr ' ' '\n' | xargs -P4 -n4 sh -c 'node anim/rendu.js "$@" --image $TT' _
L=$(for n in $N; do for t in $TT; do echo "$SORTIE/${n}_$t.jpg"; done; done); montage -label '%t' $L -tile 6x -geometry 480x270+3+3 -quality 85 2>/dev/null $SORTIE/../an${V:-}.jpg
