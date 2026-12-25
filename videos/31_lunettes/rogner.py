# Rogne les captures (pub voisine, bas de tableau) sans toucher au texte. fractions x0,y0,x1,y1
import json,os,shutil
from PIL import Image
R={"d_internet":(.02,0,1,.8),"d_marges":(.02,0,1,.8),"d_coef":(.03,.09,1,.8),"d_coef2":(.03,.02,1,.77),"d_police":(.05,.0,1,.905),"d_90":(.07,.16,1,1),"d_mix":(.03,.17,1,.88),"d_2x1":(0,0,1,.68),"d_comptes":(0,.1,1,.88),"d_vingt":(0,.17,1,1),"d_licence":(0,.13,1,.9),"d_redev":(0,.05,1,.93),"d_appel":(0,.07,1,.88),"d_cass":(0,.05,1,.72),"w_conseil":(0,.05,1,.92),"w_remise":(0,.05,1,1),"w_retor":(0,.1,1,.9),"w_340":(0,0,1,.8),"w_95":(0,0,1,.93),"w_79":(.0,.0,.98,.74),"w_cible":(0,0,.98,.68),"w_devis":(.03,0,.97,.93),"w_devis_titre":(.02,0,.96,1),"w_79_titre":(.02,0,.96,1),"w_fn":(.05,.44,.8,1),"w_fn_titre":(.05,.3,.9,1),"w_essilor":(0,0,1,.96),"w_ol":(.04,.05,.96,.62),"w_ol_titre":(.03,.5,.76,1),"w_acuite":(0,.12,1,.8)}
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
