# rend toutes les animations (ou celles données)
cd "$(dirname "$0")/.."; export MODS=${MODS:-/tmp/claude-0/s/785593048643/scratchpad/nm/node_modules}
N="${*:-$(python3 -c "import json;p=json.load(open('anim/plan.json'));print(*sorted(p,key=lambda n:-p[n]['d']))")}"
echo $N | tr ' ' '\n' | xargs -P3 -n1 node anim/rendu.js; echo FINI
