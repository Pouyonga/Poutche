# coupe César VII, 75 avant le paragraphe [76] (il contient « in Britannia ») : à lancer une fois après captures.sh
import json
from PIL import Image
for n in('w_cesar','w_liste'):
    im=Image.open(f'assets/{n}.png');H=im.height
    if H<800:continue
    im.crop((0,0,im.width,745)).save(f'assets/{n}.png');j=json.load(open(f'assets/{n}.json'))
    j['hl']['y']*=H/745;j['hl']['h']*=H/745;json.dump(j,open(f'assets/{n}.json','w'))
