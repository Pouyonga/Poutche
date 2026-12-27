# met les œuvres (domaine public : Nationalmuseum de Stockholm via Wikimedia Commons, Art Institute of Chicago) et les met en 16:9
import json,os,urllib.request as u,concurrent.futures as c
from PIL import Image,ImageFilter,ImageEnhance
Image.MAX_IMAGE_PIXELS=None
S='/tmp/claude-0/s/197924899783/scratchpad/an/';
W,H=2560,1440
def plein(o,n,cy=.5,box=None):
    i=Image.open(S+f'hd4/{n}.jpg').convert('RGB')
    if box:w,h=i.size;i=i.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    w,h=i.size;k=max(W/w,H/h);i=i.resize((round(w*k),round(h*k)),3);x=(i.width-W)//2;y=int((i.height-H)*cy);i.crop((x,y,x+W,y+H)).save(f'assets/{o}.jpg',quality=93)
def pose(o,n,box=None,cx=.5,ht=.92,fond=None):
    i=Image.open(S+f'hd4/{n}.jpg').convert('RGB')
    if box:w,h=i.size;i=i.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    w,h=i.size;k=max(W/w,H/h);b=i.resize((round(w*k),round(h*k)),3);x=(b.width-W)//2;y=(b.height-H)//2
    b=b.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(60));b=ImageEnhance.Brightness(b).enhance(.38)
    if fond:b=Image.new('RGB',(W,H),fond)
    k=min(H*ht/h,W*.9/w);i=i.resize((round(w*k),round(h*k)),3);X=int(W*cx-i.width/2);Y=(H-i.height)//2
    if not fond:
        s=Image.new('L',(W,H),0);s.paste(190,(X-6,Y+10,X+i.width+20,Y+i.height+34));b.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(24)))
    b.paste(i,(X,Y));b.save(f'assets/{o}.jpg',quality=93)
plein('p_roi','roi',.12,box=(.08,.08,.92,.95));pose('p_roi2','roi',box=(.07,.06,.93,.96))
plein('p_freres','freres',.4);pose('p_sacre','sacre',box=(.03,.02,.97,.97));plein('p_tasses','aic15079',.5);pose('p_the','aic13520',box=(.07,.1,.95,.88));pose('p_cafe','aic81548')
