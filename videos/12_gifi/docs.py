# Captures du PDF officiel EY-Parthenon 2026 (surlignage jaune = seul ajout)
import pymupdf as f, json
d=f.open('sec/ey26.pdf')
def cap(nom,page,zone,hl=None,coul=(1,.93,.35)):
    d=f.open('sec/ey26.pdf'); p=d[page-1]; W,H=p.rect.width,p.rect.height
    c=f.Rect(zone[0]*W,zone[1]*H,zone[2]*W,zone[3]*H)
    if hl:
        h=f.Rect(hl[0]*W,hl[1]*H,hl[2]*W,hl[3]*H)
        p.draw_rect(h,color=None,fill=coul,fill_opacity=.38,overlay=True)
        json.dump({'hl':{'x':(h.x0-c.x0)/c.width,'y':(h.y0-c.y0)/c.height,'w':h.width/c.width,'h':h.height/c.height},'source':'EY'},open(f'assets/{nom}.json','w'))
    z=2200/c.width; p.get_pixmap(matrix=f.Matrix(z,z),clip=c).save(f'assets/{nom}.png'); print(nom)
cap('d_eytitre',1,(0,0,1,1))
cap('d_eyratio',13,(.05,.335,.95,.52),(.06,.38,.94,.404))
cap('d_eyfans',40,(.1,.49,.9,.72),(.12,.575,.875,.5915))
cap('d_eytab',40,(.1,.49,.9,.80))
cap('d_eytemu',29,(.05,.30,.527,.79))
p=d[2]; h=p.search_for('(petits plaisirs, chasse au trésor)'); r=h[0]
for x in h[1:]: r|=x
b=[q for q in p.get_text('blocks') if q[0]<=r.x0+1 and q[2]>=r.x1-1 and q[1]<=r.y0+1 and q[3]>=r.y1-1][0]
c=f.Rect(b[0]-14,r.y0-75,b[2]+14,r.y1+62)
for x in h: p.draw_rect(x,color=None,fill=(1,.93,.35),fill_opacity=.4)
json.dump({'hl':{'x':(r.x0-c.x0)/c.width,'y':(r.y0-c.y0)/c.height,'w':r.width/c.width,'h':r.height/c.height},'source':'EY'},open('assets/d_tresor.json','w'))
z=2200/c.width; p.get_pixmap(matrix=f.Matrix(z,z),clip=c).save('assets/d_tresor.png'); print('d_tresor',r,b[:4])
# Captures des deux sites côte à côte (aucune retouche, seulement la mise côte à côte)
from PIL import Image
for n,g,a in (('duo_80','p_g80','p_a80'),('duo_bac','p_gbac','p_a19'),('duo_13','p_g13','p_a12'),('duo_1','p_g1','p_a1')):
    A,B=[Image.open(f'assets/{x}.png').convert('RGB') for x in (g,a)]; h=800
    A,B=[q.resize((round(q.width*h/q.height),h),Image.LANCZOS) for q in (A,B)]
    im=Image.new('RGB',(A.width+B.width+240,h+60),'white'); im.paste(A,(80,30)); im.paste(B,(A.width+160,30)); im.save(f'assets/{n}.png')
