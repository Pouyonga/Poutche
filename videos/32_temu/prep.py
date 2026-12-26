# Prépare les images (1920x1080), les extraits de pages et relie les clips
import glob,os
from PIL import Image
P={'boite':('boite',.46,.5,.78),'boite2':('boite',.46,.52,.42),'fond':('boite',.8,.3,.4),'cartons':('cartons',.5,.72,1),'fragile':('fragile',.5,.55,1)}
for n,(f,cx,cy,z) in P.items():
    im=Image.open(f'photos/{f}.jpg').convert('RGB');W,H=im.size;w=min(W,H*16/9)*z;h=w*9/16
    x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h);im.crop((int(x),int(y),int(x+w),int(y+h))).resize((1920,1080),Image.LANCZOS).save(f'assets/ph_{n}.jpg',quality=93)
S='/tmp/claude-0/s/457797625623/scratchpad/img/'
for n,f in dict(charg='152092',jouet='152096',bijou='152088').items():
    if os.path.exists(S+f'q{f}.jpg'):
        im=Image.open(S+f'q{f}.jpg').convert('RGB');im.resize((im.width*2,im.height*2),Image.LANCZOS).save(f'assets/q_{n}.png')
        im.crop((0,0,760,284)).resize((1520,568),Image.LANCZOS).save(f'assets/q_{n}_haut.png')
rc=Image.open('sec/rc_haut.png').convert('RGB');k=rc.width/900
rc.crop((int(18*k),int(296*k),int(890*k),int(702*k))).save('assets/r_fiche.png')
rc.crop((0,0,rc.width,int(702*k))).save('assets/r_page.png')
for v in glob.glob('mixkit/v_*.mp4')+glob.glob('rushes/*.mp4'):
    b=os.path.basename(v);d='assets/'+(b if b[:2]=='v_' else 'v_'+b)
    if not os.path.exists(d): os.link(v,d)
