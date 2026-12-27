# rendu de toutes les animations (4 à la fois) : MODS=… bash anim/tout.sh
cat anim/base.js anim/scenes.js > anim/page.js
python3 -c "import json;print('\n'.join(k for k,v in sorted(json.load(open('anim/plan.json')).items(),key=lambda x:-x[1]['d'])))" | xargs -P4 -n1 node anim/rendu.js
