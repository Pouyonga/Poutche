# Cartes sombres pour la vidéo (données Natural Earth via le paquet npm world-atlas). usage : python3 cartes.py countries-50m.json
import json,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
t=json.load(open(sys.argv[1]));sx,sy=t['transform']['scale'];tx,ty=t['transform']['translate'];A=[]
for a in t['arcs']:
    x=y=0;l=[]
    for dx,dy in a:x+=dx;y+=dy;l.append((x*sx+tx,y*sy+ty))
    A.append(l)
def ring(r):
    o=[]
    for i in r:
        l=A[i] if i>=0 else A[~i][::-1];o+=l[1:] if o else l
    return o
W,H=2600,1463;acc=(45,190,190)
F=lambda z:ImageFont.truetype('../../fabrique/polices/Poppins-SemiBold.ttf',z)
def carte(out,c,larg,hi,labels,point=None):
    k=W*2/larg/math.cos(math.radians(c[1]));M=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
    kx=W*2/larg;P=lambda p:(W+(p[0]-c[0])*kx,H-(M(max(-80,min(80,p[1])))-M(c[1]))*kx)
    im=Image.new('RGB',(W*2,H*2),(13,17,23));d=ImageDraw.Draw(im)
    for g in t['objects']['countries']['geometries']:
        ps=[g['arcs']] if g['type']=='Polygon' else g['arcs'] if g['type']=='MultiPolygon' else []
        on=g['properties']['name'] in hi
        for p in ps:
            r=[P(q) for q in ring(p[0])]
            if max(q[0] for q in r)<0 or min(q[0] for q in r)>2*W: continue
            d.polygon(r,fill=(24,92,94) if on else (40,46,54));d.line(r,fill=acc if on else (74,82,92),width=7 if on else 3)
    im=im.resize((W,H),Image.LANCZOS);d=ImageDraw.Draw(im)
    for n,p,z in labels:
        x,y=P(p);d.text((x/2,y/2),n,font=F(z),fill=(235,238,238),anchor='mm')
    if point:
        x,y=[v/2 for v in P(point)];g=Image.new('RGB',(W,H));ImageDraw.Draw(g).ellipse((x-60,y-60,x+60,y+60),fill=acc)
        from PIL import ImageChops;im=ImageChops.add(im,g.filter(ImageFilter.GaussianBlur(38)));ImageDraw.Draw(im).ellipse((x-13,y-13,x+13,y+13),fill=(255,255,255))
        print(out,'point',x/W,y/H)
    im.save(out,quality=93)
carte('assets/carte_vilnius.jpg',(20,53),34,['Lithuania'],[('LITUANIE',(23.6,55.75),30),('Vilnius',(26.6,54.68),34),('ALLEMAGNE',(10.5,51.2),26)],(25.28,54.69))
carte('assets/carte_invest.jpg',(-1,46.6),40,['Germany','Spain','Portugal'],[('ALLEMAGNE',(10.4,51.1),36),('ESPAGNE',(-3.7,40.2),36),('PORTUGAL',(-8.2,39.6),20),('FRANCE',(2.4,46.8),24)])
