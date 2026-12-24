# Nettoyage des captures web : retire seulement les lignes de texte coupées en haut et en bas.
import json,glob,os,shutil
import numpy as np
from PIL import Image
for q in sorted(glob.glob('assets/w_*.png')):
    n=os.path.basename(q)[:-4]
    if n.endswith('_titre'): continue
    f=q[:-3]+'json';b=f'sec/brut_{n}'
    if not os.path.exists(b+'.png') or os.path.getmtime(q)>os.path.getmtime(b+'.png')+1 and not os.path.exists(b+'.fait'): shutil.copy(q,b+'.png');shutil.copy(f,b+'.json')
    im=Image.open(b+'.png').convert('RGB');j=json.load(open(b+'.json'));h=j['hl'];A=np.asarray(im).astype(int);H=im.height
    x0=int(.03*im.width);x1=int(.93*im.width);vide=(A[:,x0:x1].max(1)-A[:,x0:x1].min(1)).max(1)<25
    y0=max(0,int(h['y']*H)-6);y1=min(H,int((h['y']+h['h'])*H)+6);t=0;e=H
    while t<y0 and not vide[t]: t+=1
    while e>y1 and not vide[e-1]: e-=1
    if t>=y0: t=0
    if e<=y1: e=H
    h['y']=(h['y']*H-t)/(e-t);h['h']=h['h']*H/(e-t)
    im.crop((0,t,im.width,e)).save(q);json.dump(j,open(f,'w'),ensure_ascii=False);open(b+'.fait','w')
    if t or e<H: print(n,t,H-e)
# colonnes vides à droite : recadrage pour lire plus gros
for n,k in (('w_2025',.56),('w_insee',.4),('w_annul',1),('w_2014',.86)):
    if k==1: continue
    im=Image.open(f'assets/{n}.png');j=json.load(open(f'assets/{n}.json'));im.crop((0,0,int(im.width*k),im.height)).save(f'assets/{n}.png')
    j['hl']['x']/=k;j['hl']['w']/=k;json.dump(j,open(f'assets/{n}.json','w'),ensure_ascii=False)
