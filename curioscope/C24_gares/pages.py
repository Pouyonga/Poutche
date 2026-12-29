# vraies pages scannées ou imprimées (PDF) -> assets/<nom>.png + position de la phrase entourée. python3 pages.py
# nom=(pdf, page, x0, x1 montrés, lignes surlignées [x0,y0,x1,y1] en points PDF, url)
import json,warnings;warnings.filterwarnings('ignore')
import fitz
from PIL import Image,ImageDraw,ImageChops
UM='https://ekeving.se/ext/F/Marchal_1907/1025.pdf';UG='https://www.arisal.org/wp-content/uploads/2022/03/5a82a6b98fe56f4a4310a94f.pdf'
Q=dict(
 r_cinq=('marchal1025',0,222,410,[(281,574,400,583),(227,582,290,591)],UM),
 r_exacte=('marchal1025',0,222,410,[(348,582,403,591),(227,590,367,599)],UM),
 r_rens=('marchal1025',0,222,410,[(229,597,403,605),(227,604,403,613)],UM),
 r_code=('marchal1025',0,60,410,[(100,64,306,78)],UM),
 r_resp=('marchal1025',1,40,240,[(216,74,231,84),(47,82,231,91),(47,89,196,99)],UM),
 r_recl=('pls',0,48,400,[(56,457,210,467),(56,468,172,478)],UG),
 r_dev=('pls',2,48,382,[(106,585,210,595),(56,597,210,607),(56,609,76,619)],UG),
 r_eiffel=('pls',2,214,548,[(465,293,540,303),(385,304,470,315)],UG),
 r_boud=('pls',2,48,382,[(221,223,374,233),(221,234,292,244)],UG),
)
for n,(f,pg,x0,x1,R,u) in Q.items():
    p=fitz.open(f'sources/{f}.pdf')[pg];L=x1-x0;h=L*760/1640;yc=(R[0][1]+R[-1][3])/2;y0=max(0,min(p.rect.height-h,yc-h*.5));k=2300/L
    px=p.get_pixmap(matrix=fitz.Matrix(k,k),clip=fitz.Rect(x0,y0,x1,y0+h));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
    o=Image.new('RGB',im.size,'white');g=ImageDraw.Draw(o)
    for a,b,c,d in R:g.rectangle([(a-x0)*k-4,(b-y0)*k,(c-x0)*k+4,(d-y0)*k],fill=(255,208,138))
    for q in range(64):
        for yy in (q,im.size[1]-1-q):
            l=im.crop((0,yy,im.size[0],yy+1));im.paste(Image.blend(Image.new('RGB',l.size,'white'),l,q/64),(0,yy))
    ImageChops.multiply(im,o).save(f'assets/{n}.png');X0=min(r[0] for r in R);X1=max(r[2] for r in R)
    json.dump(dict(hl=dict(x=(X0-x0)/L,y=(R[0][1]-y0)/h,w=(X1-X0)/L,h=(R[-1][3]-R[0][1])/h),url=u,page=pg+1,vraie_capture=True),open(f'assets/{n}.json','w'))
# fac-similé du Journal officiel, reproduit dans l'article de J. Gapaillard : r_loi (la phrase), r_titre (le titre)
d=fitz.open('sources/pls.pdf');px=d[0].get_pixmap(matrix=fitz.Matrix(8,8),clip=fitz.Rect(221.5,308.3,378,672));J=Image.frombytes('RGB',(px.width,px.height),px.samples);J=J.convert('L').convert('RGB')
for n,y0,R in (('r_loi',480,[(530,640,1190,694),(24,700,1190,760),(24,764,1190,826),(24,830,280,886)]),('r_titre',0,[(80,206,1190,262),(80,268,250,318)])):
    im=J.crop((0,y0,1230,y0+570));o=Image.new('RGB',im.size,'white');g=ImageDraw.Draw(o)
    for a,b,c,e in R:g.rectangle((a,b-y0,c,e-y0),fill=(255,208,138))
    im=ImageChops.multiply(im,o).resize((2460,1140),Image.LANCZOS);im.save(f'assets/{n}.png');X0=min(r[0] for r in R);X1=max(r[2] for r in R)
    json.dump(dict(hl=dict(x=X0/1230,y=(R[0][1]-y0)/570,w=(X1-X0)/1230,h=(R[-1][3]-R[0][1])/570),url=UG,vraie_capture=True),open(f'assets/{n}.json','w'))
