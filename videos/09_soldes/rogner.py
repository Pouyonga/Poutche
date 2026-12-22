# Rogne les captures de site aux lignes blanches : aucune ligne de texte coupée en haut ou en bas. Contenu inchangé.
import glob,json,os,sys
import numpy as np
from PIL import Image
D={'pr_80':(0,.955),'pr_folie':(0,.955),'pr_perte':(0,.955),'pr_34':(.03,.97)}   # bords latéraux
for f in sys.argv[1:] or glob.glob('assets/pr_*.png')+glob.glob('assets/tjx_*.png'):
    n=os.path.basename(f)[:-4]
    if n in('tjx_net','tjx_couv') or n.endswith('_titre'): continue
    im=Image.open(f).convert('RGB'); W,H=im.size; j=f[:-4]+'.json'; M=json.load(open(j)) if os.path.exists(j) else None
    if M and M.get('rogne'): continue
    a,b=D.get(n,(0,1)); x0,x1=int(a*W),int(b*W); g=np.asarray(im.convert('L')).astype(int)[:,x0+6:x1-6]
    vide=(g.max(1)-g.min(1))<14
    h0,h1=(M['hl']['y']*H,(M['hl']['y']+M['hl']['h'])*H) if M else (H*.45,H*.55)
    y0,y1=0,H
    if n.startswith('tjx_') and M: y0,y1=max(0,int(h0)-(330 if n=='tjx_sales' else 250)),min(H,int(h1)+250)   # texte serré du 10-K : cadrage plus proche
    if n=='pr_80': y1=int(H*.87)
    if not vide[y0] and not n.endswith('_titre'):
        k=next((i for i in range(y0+1,int(h0)) if vide[i]),0); y0=k
    if not vide[y1-1]:
        k=next((i for i in range(y1-1,int(h1),-1) if vide[i]),H); y1=k+1
    marge=0; im.crop((x0,y0,x1,y1)).save(f)
    if M:
        q=M['hl']; w,h=x1-x0,y1-y0; M['hl']={'x':(q['x']*W-x0)/w,'y':(q['y']*H-y0)/h,'w':q['w']*W/w,'h':q['h']*H/h}; M['rogne']=True; json.dump(M,open(j,'w'))
    print(n,(W,H),'→',(x1-x0,y1-y0))
