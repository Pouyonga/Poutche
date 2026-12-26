# Recale le cadre de surlignage sur le jaune réellement présent dans la capture (police chargée après la mesure).
import glob,json,numpy as np
from PIL import Image
for q in sorted(glob.glob('assets/w_*.json')):
    if 'insee' in q: continue
    A=np.asarray(Image.open(q[:-4]+'png').convert('RGB')).astype(int);J=(A[...,0]>235)&(A[...,1]>215)&(A[...,2]<130)
    ys=np.where(J.sum(1)>8)[0];xs=np.where(J.sum(0)>3)[0]
    if not len(ys): print('pas de jaune',q);continue
    H,W=J.shape;j=json.load(open(q));n=dict(x=xs[0]/W,y=ys[0]/H,w=(xs[-1]-xs[0])/W,h=(ys[-1]-ys[0])/H)
    if any(abs(n[k]-j['hl'][k])>.012 for k in n): print(q,{k:(round(j['hl'][k],3),round(n[k],3)) for k in n})
    j['hl']={k:float(v) for k,v in n.items()};json.dump(j,open(q,'w'),ensure_ascii=False)
