# surlignage jaune des captures -> corail de la vidéo (seulement dans la zone surlignée) + en-tête de la loi de 1974
import json,glob,subprocess
import numpy as np
from PIL import Image
for f in glob.glob('assets/d_*.json'):
    j=json.load(open(f));h=j.get('hl')
    if not h or j.get('corail'):continue
    im=Image.open(f[:-4]+'png').convert('RGB');a=np.array(im).astype(int);H,W=a.shape[:2]
    y0,y1=int(max(0,h['y']-.02)*H),int((h['y']+h['h']+.02)*H);z=a[y0:y1]
    m=(z[...,0]-z[...,2]>25)&(z[...,1]-z[...,2]>10);k=((z[...,0]-z[...,2])/170).clip(0,1)[...,None]
    n=z[...,:1]*np.array([1,.70,.62]);z[m]=(z*(1-k)+n*k)[m] if 0 else n[m]
    a[y0:y1]=z;Image.fromarray(a.clip(0,255).astype('uint8')).save(f[:-4]+'png');j['corail']=1;json.dump(j,open(f,'w'))
subprocess.run('pdftoppm -r 230 -f 9 -l 9 -png -singlefile sources/loi_1974_57_noms_senegal.pdf assets/_l',shell=True)
im=Image.open('assets/_l.png').convert('RGB');W,H=im.size;c=im.crop((int(.06*W),int(.03*H),int(.97*W),int(.03*H+.91*W*760/1640)));c.save('assets/e_loi.png')
json.dump(dict(hl=dict(x=.455,y=.375,w=.415,h=.105),url='http://www.dri.gouv.sn',vraie_capture=True),open('assets/e_loi.json','w'))
