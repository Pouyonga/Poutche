# œuvres en accès libre (CC0 / domaine public : Art Institute of Chicago, Cleveland Museum of Art) -> assets/p_*.jpg en 16:9
# usage : python3 oeuvres.py <dossier avec art.json (résultat de la recherche)>
import json,os,sys,urllib.request as u,concurrent.futures as c
from PIL import Image,ImageFilter,ImageEnhance
Image.MAX_IMAGE_PIXELS=None
S=sys.argv[1];R=json.load(open(S+'/art.json'));os.makedirs(S+'/hd',exist_ok=True);W,H=2560,1440
# nom : (numéro, mode, cadrage vertical, boîte)
N=dict(cochons=(1,'plein',.5),vache=(9,'plein',.35),champi=(38,'plein',.8),ecureuil=(19,'pose',0),foyer=(32,'plein',.5,(.07,.1,.93,.88)),serment=(52,'plein',0,(0,0,1,.5)),roastbeef=(49,'plein',.5,(.16,.2,.84,.75)),
 tennis=(57,'pose',0),juges=(89,'plein',.5,(.05,.1,.95,.75)),proces=(93,'plein',.4),proces2=(91,'plein',.5),parlement=(94,'plein',.4),leopard=(146,'pose',0),noble=(224,'plein',.5),bourse=(133,'pose',0),
 manche=(186,'plein',.6),ciel=(191,'plein',.1),chateau=(218,'plein',.4,(.05,.08,.95,.92)),viking=(211,'pose',0),moisson=(112,'plein',.5),fou=(161,'plein',.3,(.03,.03,.97,.97)),chevalier=(66,'pose',0),bataille=(61,'plein',.55),
 manuscrit=(132,'pose',0),journal=(230,'pose',0),manoir=(169,'plein',.35),maisons=(167,'plein',.7),mouton=(153,'plein',.85),festin=(39,'plein',.7),cascade=(197,'plein',.6),demenage=(173,'plein',.8),normandie=(7,'plein',.6),festin2=(102,'plein',.75),page=(127,'pose',0),village=(117,'plein',.6),fete=(16,'plein',.5))
def f(x):
    n,(i,mode,cy,*b)=x;p=f'{S}/hd/{i}.jpg'
    if not os.path.exists(p):open(p,'wb').write(u.urlopen(u.Request(R[i][7],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
    a=Image.open(p).convert('RGB');s0=a.size
    if b:w,h=a.size;q=b[0];a=a.crop((int(q[0]*w),int(q[1]*h),int(q[2]*w),int(q[3]*h)))
    w,h=a.size;k=max(W/w,H/h);g=a.resize((round(w*k),round(h*k)),3)
    if mode=='plein':x=(g.width-W)//2;y=int((g.height-H)*cy);o=g.crop((x,y,x+W,y+H))
    else:
        x=(g.width-W)//2;y=(g.height-H)//2;o=ImageEnhance.Brightness(g.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(60))).enhance(.45)
        k=min(H*.94/h,W*.9/w);a=a.resize((round(w*k),round(h*k)),3);o.paste(a,((W-a.width)//2,(H-a.height)//2))
    o.save(f'assets/p_{n}.jpg',quality=92);return n,s0,R[i][3],R[i][4],R[i][5],R[i][1]
with c.ThreadPoolExecutor(8) as e:L=list(e.map(f,N.items()))
json.dump({'p_'+l[0]:dict(titre=l[2],date=l[3],artiste=l[4],musee={'aic':'Art Institute of Chicago','cle':'Cleveland Museum of Art'}[l[5]],licence='CC0 / domaine public') for l in L},open('assets/credits.json','w'),ensure_ascii=False,indent=1)
for l in L:print(l)
