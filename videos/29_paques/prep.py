# Photos recadrées en 16:9, clips verticaux recadrés, liens vers les clips
import os,glob,subprocess
from PIL import Image
def c(src,out,x0,y0,x1):
    im=Image.open(f'assets/{src}.jpg').convert('RGB');W,H=im.size;w=(x1-x0)*W;h=w*9/16;y=y0*H;assert y+h<=H+1,(src,y,h,H);im.crop((int(x0*W),int(y),int(x1*W),int(y+h))).resize((2304,1296),Image.LANCZOS).save(f'assets/ph_{out}.jpg',quality=88)
c('choc_blonde','blonde',.12,.16,.92);c('choc_boucles','boucles',0,.06,1);c('lapin_lindt','lindt',0,.2,1);c('lapin_oeuf_casse','bleu',0,.1,1);c('lapins_dores','dores',0,.12,1)
c('lapins_verts','verts',0,.3,1);c('lindt_aldi','paniers',0,.38,1);c('oeufs_couleurs','oeufs',0,.06,1);c('panier_violet','violet',0,.08,1);c('rayon_oeufs','rayon',0,.12,1);c('boite_oeufs','boite',0,.58,1)
N={'7101082':'enfants','6605703':'tulipes','7277593':'panier','7040281':'casse','13026256':'lapin','6950118':'biscuits','6605708':'carte','src_feves':'feves','src_fondu':'fondu'}
for f in glob.glob('assets/*.mp4'):
    k=next((v for a,v in N.items() if a in f),None);l=f'assets/v_{k}.mp4'
    if k and not os.path.lexists(l): os.symlink(os.path.basename(f),l)
for a,k,crop in (('src_rayon','magasin','2160:1215:0:1500'),('6607844','mains','1080:608:0:520'),('6657887','surprise','1080:608:0:330')):
    f=next(x for x in glob.glob('assets/*.mp4') if a in x);l=f'assets/v_{k}.mp4'
    if not os.path.exists(l): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-vf',f'crop={crop},scale=1920:1080:flags=lanczos','-an','-crf','17','-preset','veryfast',l],check=True)
for f in glob.glob('mixkit/v_*.mp4'):
    l='assets/'+os.path.basename(f)
    if not os.path.lexists(l): os.symlink('../'+f,l)
