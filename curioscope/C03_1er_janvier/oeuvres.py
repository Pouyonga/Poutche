# télécharge les œuvres (domaine public : Met Museum, Art Institute of Chicago) et les met en 16:9
import json,os,urllib.request as u,concurrent.futures as c
from PIL import Image,ImageFilter,ImageEnhance
Image.MAX_IMAGE_PIXELS=None
S='/tmp/claude-0/s/197924899783/scratchpad/an/';R={f'{x[0]}{x[1]}':x[5] for x in json.load(open(S+'art.json'))}
N=['met435922','met283081','aic6785','aic39277','aic5588','aic84247','aic82223','aic16327','aic184371','aic19336','met435912','met466372','met229025','met199313','aic131471','aic20233','aic56166']
os.makedirs(S+'hd',exist_ok=True)
def dl(n):
    f=S+f'hd/{n}.jpg'
    if not os.path.exists(f):
        r=u.Request(R[n],headers={'User-Agent':'Mozilla/5.0'});open(f,'wb').write(u.urlopen(r,timeout=70).read())
    return n,Image.open(f).size
with c.ThreadPoolExecutor(8) as e:
    for x in e.map(dl,N):print(x)
W,H=2560,1440
def plein(o,n,cy=.5,box=None):
    i=Image.open(S+f'hd/{n}.jpg').convert('RGB')
    if box:w,h=i.size;i=i.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    w,h=i.size;k=max(W/w,H/h);i=i.resize((round(w*k),round(h*k)),3);x=(i.width-W)//2;y=int((i.height-H)*cy);i.crop((x,y,x+W,y+H)).save(f'assets/{o}.jpg',quality=93)
def pose(o,n,box=None,cx=.5,ht=.92,fond=None):
    i=Image.open(S+f'hd/{n}.jpg').convert('RGB')
    if box:w,h=i.size;i=i.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    w,h=i.size;k=max(W/w,H/h);b=i.resize((round(w*k),round(h*k)),3);x=(b.width-W)//2;y=(b.height-H)//2
    b=b.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(60));b=ImageEnhance.Brightness(b).enhance(.38)
    if fond:b=Image.new('RGB',(W,H),fond)
    k=min(H*ht/h,W*.9/w);i=i.resize((round(w*k),round(h*k)),3);X=int(W*cx-i.width/2);Y=(H-i.height)//2
    if not fond:
        s=Image.new('L',(W,H),0);s.paste(190,(X-6,Y+10,X+i.width+20,Y+i.height+34));b.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(24)))
    b.paste(i,(X,Y));b.save(f'assets/{o}.jpg',quality=93)
plein('p_salis','met435922',.45);plein('p_nef','met283081',.5)
pose('p_cesar','aic39277');plein('p_senat','aic84247',.35);plein('p_consuls','aic82223',.45)
pose('p_annon','aic16327');pose('p_nativ','aic184371');pose('p_paques','aic19336');pose('p_charles','met435912',cx=.36,ht=1,fond=(10,10,12))
pose('p_mois','met466372');plein('p_semer','met229025',.5);pose('p_napo','met199313');plein('p_janustemple','aic131471',.4)
pose('p_janus','aic6785',box=(.06,.08,.46,.92),ht=.95,fond=(112,112,112));pose('p_cesarpiece','aic5588',box=(.04,.05,.5,.95),ht=.95,fond=(112,112,112));pose('p_heures','aic20233')
plein('p_guerrier','aic56166',.5,box=(.03,.05,.97,.95))
