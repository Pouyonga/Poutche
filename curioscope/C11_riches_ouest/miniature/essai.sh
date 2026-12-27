# essais de miniature : MODS=… bash miniature/essai.sh m1 m2 … -> $SORTIE
export MODS=${MODS:-/tmp/claude-0/s/261772280566/scratchpad/onu/nm/node_modules} SORTIE=${SORTIE:-/tmp/claude-0/s/261772280566/scratchpad/an}
D=$(mktemp -d); mkdir -p $D/curioscope/C11/anim; for f in assets; do ln -s $PWD/$f $D/curioscope/C11/$f; done; ln -s $PWD/../../fabrique $D/fabrique; cp anim/rendu.js anim/papier.png $D/curioscope/C11/anim/
(cat anim/base.js anim/ville.js; grep -v '^window.dessine' anim/scenes.js; cat miniature/mini.js; grep '^window.dessine' anim/scenes.js) > $D/curioscope/C11/anim/page.js
python3 -c "import sys,json;json.dump({k:dict(t0=0,d=1,e={}) for k in sys.argv[1:]},open('$D/curioscope/C11/anim/plan.json','w'))" "$@"; node $D/curioscope/C11/anim/rendu.js "$@" --image 1
