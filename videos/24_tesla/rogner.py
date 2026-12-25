# Rogne les captures (pub voisine, bas de tableau) sans toucher au texte. fractions x0,y0,x1,y1
import json,os,shutil
from PIL import Image
R={'w_argus1':(0,0,.935,1),'w_argus3':(0,0,.935,1),'w_argus2':(0,0,.925,1),'w_argus4':(0,0,.925,1),'w_argus1_titre':(0,.02,.66,1),'n_ca':(0,0,1,.262),'w_immat':(0,.28,1,.68),'w_bourso':(0,.2,.86,.9),'w_bourso_titre':(0,.5,.62,.93),'w_geo':(0,0,.75,1)}
for n,(a,b,c,d) in R.items():
    q=f'assets/{n}.png';o=f'sec/avant_{n}'
    if not os.path.exists(o+'.png'):
        shutil.copy(q,o+'.png')
        if os.path.exists(q[:-3]+'json'): shutil.copy(q[:-3]+'json',o+'.json')
    im=Image.open(o+'.png').convert('RGB');W,H=im.size;im.crop((int(a*W),int(b*H),int(c*W),int(d*H))).save(q)
    if os.path.exists(o+'.json'):
        j=json.load(open(o+'.json'));h=j.get('hl')
        if h: h.update(x=(h['x']-a)/(c-a),w=h['w']/(c-a),y=(h['y']-b)/(d-b),h=h['h']/(d-b)); assert 0<=h['y'] and h['y']+h['h']<=1.01 and h['x']+h['w']<=1.01,n
        json.dump(j,open(q[:-3]+'json','w'),ensure_ascii=False)
