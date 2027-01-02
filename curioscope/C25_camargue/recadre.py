# captures de sites trop hautes : on ne garde que la bande autour de la phrase (rien n'est réécrit). python3 recadre.py, après captures.sh
import json,sys
from PIL import Image
for n in 'd_ha d_evap d_proces d_picon d_marquis d_envahi d_moust d_cabanes d_sable d_fos d_feu'.split():
    j=json.load(open(f'assets/{n}.json'));im=Image.open(f'assets/{n}.png');w,h=im.size;H=int(w*760/1640)
    if h<=H+8 or j.get('recadre'):continue
    q=j['hl'];c=(q['y']+q['h']/2)*h;y=int(max(0,min(h-H,c-H/2)));im.crop((0,y,w,y+H)).save(f'assets/{n}.png');q['y']=(q['y']*h-y)/H;q['h']=q['h']*h/H;j['recadre']=True;json.dump(j,open(f'assets/{n}.json','w'));print(n,w,H)
