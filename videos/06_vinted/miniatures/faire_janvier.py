# Miniature Vinted sans Noël. usage : python3 faire.py photo.jpg logo.jpg sortie.png
import sys;from PIL import Image,ImageDraw,ImageFilter,ImageEnhance as E
i=Image.open(sys.argv[1]).convert('RGB');k=i.width/1100
b=i.crop([int(v*k) for v in(55,122,915,606)]).resize((1280,720),3).filter(ImageFilter.UnsharpMask(2,90,2))
b=E.Color(E.Contrast(E.Brightness(b).enhance(.97)).enhance(1.08)).enhance(1.1)
m=Image.radial_gradient('L').resize((2200,1500)).crop((280,430,1560,1150)).point(lambda v:int(max(0,v-70)*.9));b.paste((0,0,0),(0,0),m)
# étiquette en carton aux couleurs de Vinted, 3x puis réduite
z=3;w,h=400*z,215*z;T=Image.new('RGBA',(w,h));d=ImageDraw.Draw(T);c=58*z;P=[(c,0),(w,0),(w,h),(c,h),(0,h-c),(0,c)]
lg=Image.open(sys.argv[2]).convert('RGB');vert=lg.getpixel((12,12));d.polygon(P,fill=(255,255,255,255));q=8*z
d.polygon([(c+3*z,q),(w-q,q),(w-q,h-q),(c+3*z,h-q),(q,h-c-3*z),(q,c+3*z)],fill=vert+(255,))
L=lg.crop((8,8,lg.width-8,lg.height-8));lw=300*z;L=L.resize((lw,L.height*lw//L.width),3);T.paste(L,(w-lw-14*z,(h-L.height)//2))
r=17*z;cx,cy=40*z,h//2;d.ellipse((cx-r-6*z,cy-r-6*z,cx+r+6*z,cy+r+6*z),fill=(235,235,235,255));d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(0,0,0,0))
T=T.rotate(-9,expand=True,resample=3);T=T.resize((T.width//z,T.height//z),1);x,y=835,160
o=Image.new('L',b.size);o.paste(T.split()[3],(x+8,y+20));o=o.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.65));b.paste((0,0,0),(0,0),o)
# ficelle, du col à l'œillet
S=Image.new('RGBA',(1280*2,1440));s=ImageDraw.Draw(S);ex,ey=x+52,y+92
for a in((912,14),(930,8)):
    pts=[((1-t)**2*a[0]+2*t*(1-t)*(a[0]-30)+t*t*ex,(1-t)**2*a[1]+2*t*(1-t)*(a[1]+120)+t*t*ey) for t in[j/30 for j in range(31)]]
    s.line([(u*2,v*2) for u,v in pts],fill=(120,85,45,255),width=8,joint='curve')
b.paste(T,(x,y),T);S=S.resize((1280,720),1);b.paste(S,(0,0),S);b.save(sys.argv[3])
