# Photos recadrées en 16:9 et liens vers les clips
import os,glob
from PIL import Image
def c(src,out,x0,y0,x1):
    im=Image.open(f'assets/{src}.jpg').convert('RGB');W,H=im.size;w=(x1-x0)*W;h=w*9/16;y=y0*H;assert y+h<=H+1,(src,y,h,H);im.crop((int(x0*W),int(y),int(x1*W),int(y+h))).resize((2304,1296),Image.LANCZOS).save(f'assets/ph_{out}.jpg',quality=88)
c('tentes_montagne','montagne',0,.12,1);c('tentes_foret','foret',0,.12,1);c('mefiant_roux','roux',0,.27,1);c('mefiant_vert','vert',0,.31,1);c('mefiant_gris','gris',0,.08,1);c('coureurs_kalenji','coureurs',0,.05,1)
N={'5994103':'tente','7815810':'rando','6317344':'toile','12344963':'marcheurs','13458396':'usine','15459708':'atelier','13380596':'plieuse','5993980':'arceau'}
for f in glob.glob('assets/*-*.mp4'):
    k=next(v for a,v in N.items() if a in f);l=f'assets/v_{k}.mp4'
    if not os.path.lexists(l): os.symlink(os.path.basename(f),l)
for f in glob.glob('mixkit/v_*.mp4'):
    l='assets/'+os.path.basename(f)
    if not os.path.lexists(l): os.symlink('../'+f,l)
