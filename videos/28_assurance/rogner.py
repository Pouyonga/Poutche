# Rogne les captures (pub voisine, bas de tableau) sans toucher au texte. fractions x0,y0,x1,y1
import json,os,shutil
from PIL import Image
R={'w_deux':(0,0,.8,1),'w_huit':(0,0,.8,1),'w_deux_titre':(0,.02,1,.55),'w_sfr':(.02,0,.66,1),'w_10m':(0,0,.9,1),'w_10m_titre':(0,0,.6,1),'w_eiopa':(.03,0,.93,1),'w_eiopa_titre':(.14,.0,.8,1),'w_60_titre':(0,0,1,1)}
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
