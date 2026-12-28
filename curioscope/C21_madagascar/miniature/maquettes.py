# trois maquettes 1280x720 : photo réelle (Commons) + un mot. python3 miniature/maquettes.py
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
W,H=1280,720;F='../polices/Bricolage-800-etroit.ttf'
def ph(n,x0,y0,x1,c=1.08,s=1.18,b=1.0):
    im=Image.open(f'photos/{n}.jpg').convert('RGB');w,h=im.size;L=(x1-x0)*w;im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y0*h+L*H/W))).resize((W*2,H*2),Image.LANCZOS)
    for K,v in((ImageEnhance.Contrast,c),(ImageEnhance.Color,s),(ImageEnhance.Brightness,b)): im=K(im).enhance(v)
    return im
def police(t,l):
    s=100
    while ImageDraw.Draw(Image.new('L',(9,9))).textlength(t,ImageFont.truetype(F,s))<l*2: s+=4
    return ImageFont.truetype(F,s)
def etiquette(im,t,cx,cy,l,bg,fg,a=0,pad=(26,10)):
    f=police(t,l);b=f.getbbox(t);w,h=b[2]-b[0]+pad[0]*4,b[3]-b[1]+pad[1]*6
    e=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(e);d.rectangle((0,0,w,h),fill=bg);d.text((pad[0]*2-b[0],pad[1]*3-b[1]),t,font=f,fill=fg)
    e=e.rotate(a,expand=True,resample=Image.BICUBIC);o=Image.new('RGBA',im.size);p=(int(cx*2-e.width/2),int(cy*2-e.height/2))
    q=Image.new('RGBA',e.size,(0,0,0,0));q.putalpha(e.getchannel('A').point(lambda v:v*150//255));o.paste(q,(p[0]+10,p[1]+16),q);o=o.filter(ImageFilter.GaussianBlur(14))
    im=Image.alpha_composite(im.convert('RGBA'),o);im.alpha_composite(e,p) if p[0]>=0 and p[1]>=0 else im.paste(e,p,e);return im.convert('RGB')
fin=lambda im,n:im.resize((W,H),Image.LANCZOS).save(f'miniature/{n}.jpg',quality=93)
if __name__=='__main__':
    fin(etiquette(ph('riz_terrasses',.0,.17,1,1.12,1.25),'AFRIQUE',640,205,1010,(168,52,34),'white',-2),'A1')
    fin(etiquette(ph('riz_terrasses2',.0,.0,.8 if 0 else .79,1.12,1.2),'AFRIQUE',640,600,900,(168,52,34),'white',-2),'A2')
    fin(etiquette(ph('riz_terrasses3',.0,.05,1,1.1,1.2),'AFRIQUE',640,360,1000,(168,52,34),'white',-2),'A3')
    fin(etiquette(ph('zebu2',.10,.06,.72,1.1,1.15),'OMBY ?',420,600,640,(246,238,220),(23,35,31),-2),'B')
    fin(etiquette(ph('soleil',.0,.0,1,1.05,1.2),'ASIE ?',760,170,620,(246,238,220),(23,35,31),-2),'D')
