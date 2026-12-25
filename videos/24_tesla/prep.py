# Photos recadrées en 16:9 et liens vers les clips
import os,glob
from PIL import Image
def c(src,out,x0,y0,x1):
    im=Image.open(f'assets/{src}.jpg').convert('RGB');W,H=im.size;w=(x1-x0)*W;h=w*9/16;y=y0*H;assert y+h<=H+1,(src,y,h,H);im.crop((int(x0*W),int(y),int(x1*W),int(y+h))).resize((2304,1296),Image.LANCZOS).save(f'assets/ph_{out}.jpg',quality=88)
c('tesla_rouge_face','rouge',0,.48,1);c('tesla_rouge_rue','rougerue',0,.3,1);c('tesla_grise_rue','grise',0,.5,1);c('tesla_blanche','blanche',0,.12,1);c('interieur_ecran','ecran',0,.12,1);c('volant','volant',0,.12,1)
c('choc_chemise_bleue','choc1',0,0,1);c('choc_pull_blanc','choc2',0,.08,1);c('choc_rayures','choc3',0,.14,1)
N={'7154214':'concession','421be251':'dedans','14493664':'face','7154208':'cles','9790134':'bleue','9790002':'prise','4818143':'leaf','4817952':'trappe','8065325':'roue'}
for f in glob.glob('assets/*-*.mp4'):
    k=next(v for a,v in N.items() if a in f);l=f'assets/v_{k}.mp4'
    if not os.path.lexists(l): os.symlink(os.path.basename(f),l)
for f in glob.glob('mixkit/v_*.mp4'):
    l='assets/'+os.path.basename(f)
    if not os.path.lexists(l): os.symlink('../'+f,l)
